# -*- coding: utf-8 -*-
"""
Plan objave: kalendar za svih 114 sura + Shorts, usklađen s Ramazanom 2027.

    python -m src.plan                       # -> data/schedule.json, output/calendar/kalendar.ics, docs/KALENDAR.md
    python -m src.plan --start 2026-12-07    # drugi datum početka

Pravila:
  - 1 sura dnevno u 17:00 po bosanskom vremenu (16:00 UTC zimi): popodne u Evropi, jutro u Americi,
    veče na Bliskom istoku
  - 1 Short dnevno u 20:00 (samo iz sura koje su već objavljene, da Short vodi na cijeli video)
  - duge sure (> 45 min) idu vikendom, kad ljudi imaju više vremena za gledanje
  - Kehf prvi četvrtak, Bekare uoči Ramazana (ajeti o postu 2:183), El-Kadr na 27. noć Ramazana
  - svake subote automatika renderuje sedmicu unaprijed; nedjelja je dan za upload i zakazivanje
"""
import argparse
import json
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

from .compose import load_surahs, ROOT
from .shorts import SHORTS, key as short_key

RAMADAN_START = date(2027, 2, 8)     # očekivano (zavisi od viđenja mlađaka)
EID_AL_FITR = date(2027, 3, 9)
QADR_NIGHT = date(2027, 3, 5)        # uveče 26. dana = 27. noć
PRIORITY = [1, 18, 36, 67, 55, 112, 113, 114, 56, 19, 12, 32, 78, 93, 94, 103, 108, 109, 110, 99, 102, 105, 107, 111,
            73, 89, 87, 88, 91, 92, 95, 96, 98, 100, 101, 104, 106, 90, 86, 85, 84, 83, 82, 81, 80, 79, 77, 76, 75, 74,
            72, 71, 70, 69, 68, 66, 65, 64, 63, 62, 61, 60, 59, 58, 57, 54, 53, 52, 51, 50, 49, 48, 47, 46, 45, 44, 43,
            42, 41, 40, 39, 38, 37, 35, 34, 33, 31, 30, 29, 28, 27, 26, 25, 24, 23, 22, 21, 20, 17, 16, 15, 14, 13, 11,
            10, 9, 8, 7, 6, 5, 4, 3, 2, 97]
FIXED = {date(2026, 12, 10): 18, date(2027, 2, 7): 2, QADR_NIGHT: 97}
PUBLISH_UTC = (16, 0)    # 17:00 CET
SHORT_UTC = (19, 0)      # 20:00 CET


def durations():
    p = ROOT / "data" / "audio_sources" / "ayyoub_durations.json"
    return {int(k): v for k, v in json.loads(p.read_text()).items()} if p.exists() else {}


def build(start):
    S = load_surahs()
    dur = durations()
    queue = [n for n in dict.fromkeys(PRIORITY) if n not in FIXED.values()]
    assert len(queue) + len(FIXED) == 114, len(queue)
    long_ = {n for n, d in dur.items() if d > 2700}
    days, d = [], start
    published = {}
    shorts_left = list(SHORTS)
    auto_used = {x[0] for x in SHORTS}
    while queue or any(fd >= d for fd in FIXED):
        if d in FIXED:
            n = FIXED[d]
        elif not queue:
            d += timedelta(days=1)
            continue
        else:
            weekend = d.weekday() >= 5
            pick = None
            if weekend:
                pick = next((x for x in queue if x in long_), None)
            if pick is None:
                pick = next((x for x in queue if x not in long_), queue[0])
            n = pick
            queue.remove(n)
        s = S[n - 1]
        entry = dict(date=d.isoformat(), weekday=d.strftime("%A"), surah=n, name=s["transliteration"],
                     meaning=s["meaning_en"], minutes=round(dur.get(n, 0) / 60), publish_utc="%02d:%02d" % PUBLISH_UTC)
        tags = []
        if RAMADAN_START <= d <= EID_AL_FITR:
            tags.append(f"Ramazan, dan {(d - RAMADAN_START).days + 1}")
        if d == QADR_NIGHT:
            tags.append("27. noć Ramazana (Lejletul-kadr)")
        if d.weekday() == 4:
            tags.append("petak: podsjetnik za El-Kehf (community post)")
        entry["notes"] = tags
        published[n] = d
        # Short: iz liste, samo za već objavljene sure (najmanje 1 dan ranije)
        sh = next((x for x in shorts_left if x[0] in published and published[x[0]] <= d), None)
        if sh:
            shorts_left.remove(sh)
            entry["short"] = dict(key=short_key(sh), surah=sh[0], hook=sh[3], publish_utc="%02d:%02d" % SHORT_UTC)
        else:  # automatski Short: početak već objavljene sure koja još nema Short
            cand = next((m for m in published if m not in auto_used and published[m] <= d), None)
            if cand:
                auto_used.add(cand)
                cs = S[cand - 1]
                entry["short"] = dict(key=f"{cand}-1-{cs['ayahs']}", surah=cand,
                                      hook=f"Surah {cs['transliteration']} – {cs['meaning_en']}",
                                      publish_utc="%02d:%02d" % SHORT_UTC)
        days.append(entry)
        d += timedelta(days=1)
    return days


def to_ics(days):
    def dt(day, hm):
        y, m, dd = map(int, day.split("-"))
        return datetime(y, m, dd, hm[0], hm[1], tzinfo=timezone.utc).strftime("%Y%m%dT%H%M%SZ")

    lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//NurQuran//Plan//EN", "CALSCALE:GREGORIAN",
             "X-WR-CALNAME:Nur Qur'an – plan objave"]
    for e in days:
        desc = f"Objava: Surah {e['name']} ({e['surah']}) – {e['meaning']}, {e['minutes']} min. " + " ".join(e["notes"])
        lines += ["BEGIN:VEVENT", f"UID:quran-{e['date']}@nurquran", f"DTSTAMP:{dt(e['date'], (0, 0))}",
                  f"DTSTART:{dt(e['date'], PUBLISH_UTC)}", f"DTEND:{dt(e['date'], (PUBLISH_UTC[0], 30))}",
                  f"SUMMARY:▶ Surah {e['name']} ({e['surah']})", f"DESCRIPTION:{desc}",
                  "BEGIN:VALARM", "TRIGGER:-PT60M", "ACTION:DISPLAY", "DESCRIPTION:Provjeri da je video zakazan", "END:VALARM",
                  "END:VEVENT"]
        if "short" in e:
            sh = e["short"]
            lines += ["BEGIN:VEVENT", f"UID:short-{e['date']}@nurquran", f"DTSTAMP:{dt(e['date'], (0, 0))}",
                      f"DTSTART:{dt(e['date'], SHORT_UTC)}", f"DTEND:{dt(e['date'], (SHORT_UTC[0], 15))}",
                      f"SUMMARY:⚡ Short {sh['key']}", f"DESCRIPTION:{sh['hook']}", "END:VEVENT"]
        if e["weekday"] == "Saturday":
            lines += ["BEGIN:VEVENT", f"UID:batch-{e['date']}@nurquran", f"DTSTAMP:{dt(e['date'], (0, 0))}",
                      f"DTSTART:{dt(e['date'], (9, 0))}", f"DTEND:{dt(e['date'], (10, 0))}",
                      "SUMMARY:📦 Upload i zakazivanje videa za narednu sedmicu",
                      "DESCRIPTION:Automatika je u subotu ujutro napravila 7 videa i 7 Shortsa (GitHub obavijest). "
                      "Uploadujte ih u YouTube Studio i zakažite po kalendaru.",
                      "BEGIN:VALARM", "TRIGGER:-PT15M", "ACTION:DISPLAY", "DESCRIPTION:Sedmični upload", "END:VALARM",
                      "END:VEVENT"]
    lines.append("END:VCALENDAR")
    return "\r\n".join(lines) + "\r\n"


def to_md(days):
    out = ["# Kalendar objava", "",
           "Sura u **17:00**, Short u **20:00** (bosansko vrijeme). Subotom ujutro stižu gotovi videi za narednu "
           "sedmicu; tada ih uploadujte i zakažite. Datumi oko Ramazana zavise od viđenja mlađaka.", "",
           "| Datum | Dan | Sura | Trajanje | Short (20:00) | Napomena |", "|---|---|---|---|---|---|"]
    days_bs = dict(Monday="pon", Tuesday="uto", Wednesday="sri", Thursday="čet", Friday="pet", Saturday="sub", Sunday="ned")
    for e in days:
        sh = f"{e['short']['key']} – {e['short']['hook']}" if "short" in e else "–"
        out.append(f"| {e['date']} | {days_bs[e['weekday']]} | {e['surah']}. {e['name']} | {e['minutes']} min | {sh} | "
                   f"{'; '.join(e['notes'])} |")
    return "\n".join(out) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--start", default="2026-12-07")
    a = ap.parse_args()
    days = build(date.fromisoformat(a.start))
    (ROOT / "data" / "schedule.json").write_text(json.dumps(days, ensure_ascii=False, indent=1), encoding="utf-8")
    (ROOT / "output" / "calendar").mkdir(parents=True, exist_ok=True)
    (ROOT / "output" / "calendar" / "kalendar.ics").write_text(to_ics(days), encoding="utf-8")
    (ROOT / "docs" / "KALENDAR.md").write_text(to_md(days), encoding="utf-8")
    print(f"{len(days)} dana: {days[0]['date']} → {days[-1]['date']}; Shortsa: {sum('short' in e for e in days)}")


if __name__ == "__main__":
    main()
