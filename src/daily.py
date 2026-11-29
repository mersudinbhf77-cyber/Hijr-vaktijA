# -*- coding: utf-8 -*-
"""
Automatski "producent": za zadani dan iz kalendara napravi SVE što treba za upload.

    python -m src.daily --date 2026-12-07       # jedan dan
    python -m src.daily --week 2026-12-07       # 7 dana od tog datuma
    python -m src.daily --next                  # sljedeći dan iz kalendara koji još nije napravljen

Izlaz: output/day/YYYY-MM-DD/
    video.mp4, thumbnail.jpg, subs_en.srt         -> dugi video
    short.mp4, short_cover.jpg                     -> Short
    UPLOAD.md                                      -> tačno šta kopirati u YouTube Studio (naslov, opis, tagovi, vrijeme)
"""
import argparse
import json
import shutil
from datetime import date, timedelta

from .compose import load_surahs, ROOT
from .render_video import render
from .shorts import render_short
from .youtube_meta import meta_for

SCHEDULE = ROOT / "data" / "schedule.json"


def schedule():
    return {e["date"]: e for e in json.loads(SCHEDULE.read_text(encoding="utf-8"))}


def make_day(day, entry=None):
    sch = schedule()
    if entry is None and day not in sch:
        print(f"{day}: nema objave u kalendaru")
        return None
    e = entry or sch[day]
    S = load_surahs()
    s = S[e["surah"] - 1]
    out = ROOT / "output" / "day" / day
    out.mkdir(parents=True, exist_ok=True)

    vdir = render(e["surah"])
    for f in ("video.mp4", "thumbnail.jpg", "subs_en.srt", "chapters.txt"):
        shutil.copy(vdir / f, out / f)
    meta = meta_for(s, (vdir / "chapters.txt").read_text(encoding="utf-8"))

    sh_meta = None
    if "short" in e:
        k = [int(x) for x in e["short"]["key"].split("-")]
        a, b = k[1], (k[2] if len(k) > 2 else k[1])
        sdir = render_short(k[0], a, b, e["short"]["hook"])
        shutil.copy(sdir / "short.mp4", out / "short.mp4")
        shutil.copy(sdir / "cover.jpg", out / "short_cover.jpg")
        sh_meta = json.loads((sdir / "short.json").read_text(encoding="utf-8"))

    md = [f"# {day} ({e['weekday']}) – Surah {s['transliteration']}", ""]
    if e["notes"]:
        md += ["> " + " · ".join(e["notes"]), ""]
    md += [f"## 1. Dugi video – zakazati za {day} u {e['publish_utc']} UTC (17:00 kod nas)", "",
           "- [ ] Upload `video.mp4` u YouTube Studio",
           "- [ ] Naslov, opis i tagovi: kopirati ispod",
           "- [ ] Thumbnail: `thumbnail.jpg`",
           "- [ ] Titlovi: Subtitles → Upload file → `subs_en.srt` (English, With timing)",
           "- [ ] Made for kids: **No** · Altered/synthetic content: **No** · Category: **Education**",
           "- [ ] Video language: **Arabic** · Title & description language: **English**",
           "- [ ] Translations: dodati naslove za Deutsch/Türkçe/العربية (ispod)",
           "- [ ] End screen: Subscribe + 'Best for viewer' video (koristi zadnjih 16 s)",
           "- [ ] Dodati u plejlistu „Complete Qur'an” (+ tematske, ako pripada)",
           "- [ ] Sačekati da se završi **Checks** (autorska prava) → tek onda Schedule",
           "- [ ] Nakon objave: zakačiti (pin) komentar ispod", "",
           "### Naslov", "```", meta["title"], "```", "### Opis", "```", meta["description"], "```",
           "### Tagovi", "```", ", ".join(meta["tags"]), "```", "### Prevedeni naslovi (Translations)", "```"]
    md += [f"{lang}: {v['title']}" for lang, v in meta["localizations"].items()]
    md += ["```", "### Zakačeni komentar", "```", meta["pinned_comment"], "```", ""]
    if sh_meta:
        md += [f"## 2. Short – zakazati za {day} u {e['short']['publish_utc']} UTC (20:00 kod nas)", "",
               "- [ ] Upload `short.mp4` (YouTube ga sam prepoznaje kao Short: vertikalan, do 3 min)",
               "- [ ] U opis umjesto [LINK TO FULL VIDEO] staviti link dugog videa ove sure",
               "- [ ] Related video: povezati dugi video ove sure", "",
               "### Naslov", "```", sh_meta["title"], "```", "### Opis", "```", sh_meta["description"], "```",
               "### Zakačeni komentar", "```", sh_meta["pinned_comment"], "```"]
    (out / "UPLOAD.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    (out / "meta.json").write_text(json.dumps(dict(video=meta, short=sh_meta, plan=e), ensure_ascii=False, indent=1),
                                   encoding="utf-8")
    print(f"{day}: gotovo -> {out}")
    return out


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--date")
    g.add_argument("--week")
    g.add_argument("--next", action="store_true")
    a = ap.parse_args()
    if a.date:
        make_day(a.date)
    elif a.week:
        d0 = date.fromisoformat(a.week)
        for i in range(7):
            make_day((d0 + timedelta(days=i)).isoformat())
    else:
        for day in sorted(schedule()):
            if not (ROOT / "output" / "day" / day / "UPLOAD.md").exists():
                make_day(day)
                break


if __name__ == "__main__":
    main()
