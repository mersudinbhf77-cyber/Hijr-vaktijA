# -*- coding: utf-8 -*-
"""
YouTube metapodaci za svih 114 sura + plejliste.

Strategija jezika (vidi docs/STRATEGIJA.md):
  - naslov i opis na ENGLESKOM (najveća publika, najviši CPM za monetizaciju)
  - lokalizovani naslovi: njemački, turski, arapski (opis ostaje engleski)
  - YouTube automatski prikazuje lokalizovan naslov gledaocima prema jeziku njihovog uređaja

    python -m src.youtube_meta            -> output/youtube/{metadata.csv, surahs/*.json, playlists.json}
"""
import csv
import json
from pathlib import Path

from .compose import load_surahs, ROOT
from .reciters import RECITERS

CFG = json.loads((ROOT / "config.json").read_text(encoding="utf-8"))

REV = {"meccan": ("Meccan", "mekanska", "Mekkanisch", "Mekki"), "medinan": ("Medinan", "medinska", "Medinensisch", "Medeni")}

TR_NAMES_DE = {}  # po želji dopuniti


def short_reciter(key):
    full = RECITERS[key][0]
    return full.split(" (")[0]


def title_en(s, rec):
    t = f"Surah {s['transliteration']} ({s['number']}) | سورة {s['name_ar']} | {rec} | English Translation"
    if len(t) > 100:
        t = f"Surah {s['transliteration']} ({s['number']}) | {rec} | English Translation"
    return t[:100]


def title_de(s, rec):
    return f"Sure {s['transliteration']} ({s['number']}) | {rec} | Koran mit Übersetzung"[:100]


def title_tr(s, rec):
    return f"{s['transliteration']} Suresi ({s['number']}) | {rec} | Kur'an-ı Kerim"[:100]


def title_ar(s, rec):
    return f"سورة {s['name_ar']} | {rec} | القرآن الكريم مترجم"[:100]


ATCOVI = None
if CFG.get("audio_source") == "atcovi":
    ATCOVI = json.loads((ROOT / "data" / "audio_sources" / "atcovi.json").read_text(encoding="utf-8"))["murattal"]
LICENSE_URL = {"CC0": "https://creativecommons.org/publicdomain/zero/1.0/",
               "CC BY-SA 4.0": "https://creativecommons.org/licenses/by-sa/4.0/"}


def description(s, rec_full, chapters=""):
    rev = REV[s["revelation"]]
    tags_line = f"#Quran #Surah{s['transliteration'].replace('-', '').replace(' ', '').replace(chr(39), '')} #QuranRecitation"
    head = (f"Surah {s['transliteration']} ({s['meaning_en']}) – Surah {s['number']} of the Holy Qur'an, "
            f"{s['ayahs']} verses, {rev[0]}.\n\n{s['description_en']}\n\n"
            f"🎧 Reciter: {rec_full}\n📖 Arabic text with English translation on screen and English subtitles (CC).\n")
    ch = f"\n⏱ Chapters\n{chapters}\n" if chapters and chapters.count("\n") >= 2 else ""
    perm = CFG.get("permissions", {})
    if ATCOVI:
        e = ATCOVI[str(s["number"])]
        rec_line = (f"Recitation: \"{e['title'].rsplit('.', 1)[0]}\" by Atcovi, via Wikimedia Commons, "
                    f"licensed {e['license']} ({LICENSE_URL[e['license']]})\n{e['page']}\n")
        if e["license"] == "CC BY-SA 4.0":  # share-alike: video s ovim audiom dijeli istu licencu
            rec_line += "This video is licensed under CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/).\n"
    elif perm.get("recitation"):
        rec_line = f"Recitation: {rec_full} – {perm['recitation']}.\n"
    else:
        rec_line = f"Recitation: {rec_full} – all rights belong to the reciter; non-commercial use.\n"
    credits = ("\n— Sources —\n"
               "Arabic text: Tanzil Project (tanzil.net), Uthmani script – used unaltered.\n"
               "English translation: M. M. Pickthall (1930), public domain.\n"
               + rec_line +
               "Artwork: original illustrations, created for this channel.\n")
    playlist = "\n▶ Complete Qur'an playlist (114 surahs): [LINK]\n🔔 Subscribe for a new surah every day.\n"
    return (head + ch + playlist + credits + "\n" + tags_line)[:5000]


def tags(s, rec):
    t = [f"Surah {s['transliteration']}", f"سورة {s['name_ar']}", f"{s['transliteration']} {rec}",
         "Quran", "Quran recitation", "Quran with English translation", "Quran English subtitles",
         "Holy Quran", "beautiful Quran recitation", "emotional Quran recitation", rec, "Islam", "Koran", "Kuran-ı Kerim",
         s["meaning_en"], f"Surah {s['number']}"]
    out, total = [], 0
    for x in t:  # YouTube limit: 500 znakova ukupno
        if total + len(x) + 2 > 480:
            break
        out.append(x)
        total += len(x) + 2
    return out


def playlists(S):
    rec = "Murattal" if ATCOVI else short_reciter(CFG["reciter"])
    juz_amma = list(range(78, 115))
    return [
        dict(title=f"Complete Qur'an – All 114 Surahs | {rec} | English Translation", surahs=list(range(1, 115))),
        dict(title="Juz 'Amma (Surah 78–114) | Short Surahs for Memorization", surahs=juz_amma),
        dict(title="Friday – Surah Al-Kahf", surahs=[18]),
        dict(title="Night Surahs – Al-Mulk, As-Sajda, Al-Waqi'a, Ya-Sin",
             surahs=[67, 32, 56, 36]),
        dict(title="Protection – Al-Fatiha, Ayat al-Kursi (Al-Baqara), Al-Ikhlas, Al-Falaq, An-Nas", surahs=[1, 2, 112, 113, 114]),
        dict(title="Stories of the Prophets in the Qur'an",
             surahs=[10, 11, 12, 14, 18, 19, 20, 21, 26, 27, 28, 71]),
        dict(title="Most Emotional Qur'an Recitations",
             surahs=[], note="ista sura s različitim učačima (minshawi_m, abdulbasit_m, dossari, qatami...) – vidi reciters.MOST_EMOTIONAL"),
    ]


def build():
    S = load_surahs()
    rec_key = CFG["reciter"]
    if ATCOVI:
        rec, rec_full = "Murattal Recitation", "Atcovi (Wikimedia Commons)"
    else:
        rec, rec_full = short_reciter(rec_key), RECITERS[rec_key][0]
    od = ROOT / "output" / "youtube"
    (od / "surahs").mkdir(parents=True, exist_ok=True)
    rows = []
    # redoslijed objave: prvo kratke i najtraženije (brži rast), zatim ostale
    priority = [1, 18, 36, 55, 67, 112, 113, 114, 2, 56, 19, 12, 32, 78, 110, 103, 108, 109, 97, 93, 94, 99, 102, 105, 107]
    order = priority + [n for n in range(1, 115) if n not in priority]
    for s in S:
        vdir = next((ROOT / "output" / "videos").glob(f"{s['number']:03d}_*"), None) if (ROOT / "output" / "videos").exists() else None
        chapters = (vdir / "chapters.txt").read_text(encoding="utf-8") if vdir and (vdir / "chapters.txt").exists() else ""
        desc = description(s, rec_full, chapters)
        meta = dict(
            surah=s["number"],
            publish_order=order.index(s["number"]) + 1,
            title=title_en(s, rec),
            description=desc,
            tags=tags(s, rec),
            categoryId="27",  # Education
            defaultLanguage="en",
            defaultAudioLanguage="ar",
            madeForKids=False,
            containsSyntheticMedia=False,  # ilustracije su proceduralne, ne realistične – AI oznaka nije potrebna
            localizations={
                "de": dict(title=title_de(s, rec), description=desc),
                "tr": dict(title=title_tr(s, rec), description=desc),
                "ar": dict(title=title_ar(s, rec), description=desc),
            },
            thumbnail=f"output/art/{s['number']:03d}_thumb.jpg",
        )
        (od / "surahs" / f"{s['number']:03d}.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
        rows.append([meta["publish_order"], s["number"], meta["title"], meta["localizations"]["de"]["title"], ", ".join(meta["tags"])])
    with open(od / "metadata.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["redoslijed_objave", "sura", "naslov_EN", "naslov_DE", "tagovi"])
        w.writerows(sorted(rows))
    (od / "playlists.json").write_text(json.dumps(playlists(S), ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Metapodaci: {od}")


if __name__ == "__main__":
    build()
