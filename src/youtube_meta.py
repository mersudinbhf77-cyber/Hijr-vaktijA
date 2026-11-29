# -*- coding: utf-8 -*-
"""
YouTube metapodaci (engleski) za svih 114 sura + plejliste.

Struktura opisa (ono što YouTube i gledaoci najviše cijene):
  1. prve 2 rečenice = ključne riječi + o čemu je sura (to se vidi u pretrazi)
  2. poglavlja (timestampovi) – YouTube ih prikazuje kao "Key moments"
  3. šta video sadrži (arapski + engleski, bez muzike)
  4. zasluge i zahvala učaču / izdavaču, izvor teksta i prijevoda, licence
  5. linkovi na plejliste + 3 hashtaga

    python -m src.youtube_meta        -> output/youtube/{metadata.csv, surahs/*.json, playlists.json}
"""
import csv
import json

from .compose import load_surahs, ROOT

CFG = json.loads((ROOT / "config.json").read_text(encoding="utf-8"))
SRC = CFG.get("audio_source", "ayyoub")
AYYOUB = json.loads((ROOT / "data" / "audio_sources" / "ayyoub.json").read_text(encoding="utf-8"))
ATCOVI = json.loads((ROOT / "data" / "audio_sources" / "atcovi.json").read_text(encoding="utf-8"))["murattal"]
LICENSE_URL = {"CC0": "https://creativecommons.org/publicdomain/zero/1.0/",
               "CC BY-SA 4.0": "https://creativecommons.org/licenses/by-sa/4.0/"}
PLAYLIST_LINKS = CFG.get("playlist_links", {})  # popunite kad napravite plejliste: {"complete": "https://..."}


def reciter_names():
    if SRC == "ayyoub":
        return "Muhammad Ayyoub", "Sheikh Muhammad Ayyoub"
    return "Murattal Recitation", "Atcovi (Wikimedia Commons)"


def hashtag(s):
    return "#Surah" + s["transliteration"].replace("-", "").replace(" ", "").replace("'", "")


def title_en(s):
    rec, _ = reciter_names()
    t = f"Surah {s['transliteration']} ({s['number']}) | سورة {s['name_ar']} | {rec} | English Translation"
    if len(t) > 100:
        t = f"Surah {s['transliteration']} ({s['number']}) | {rec} | English Translation"
    return t[:100]


def credits_block(s):
    if SRC == "ayyoub":
        m = AYYOUB
        return (f"🎙 Recitation: {m['reciter']} ({m['reciter_ar']}), may Allah have mercy on him – {m['reading']}.\n"
                f"Recording published by the {m['publisher']}, shared by the publisher for free general use.\n"
                f"Source: {m['recording_page']}\nUsage rights: {m['rights_page']}\n"
                "May Allah reward the Sheikh and the Complex for making this recitation available to everyone.\n")
    e = ATCOVI[str(s["number"])]
    out = (f"🎙 Recitation: \"{e['title'].rsplit('.', 1)[0]}\" by Atcovi, via Wikimedia Commons, licensed {e['license']} "
           f"({LICENSE_URL[e['license']]})\n{e['page']}\nJazakAllahu khayran to Atcovi for sharing this recitation freely.\n")
    if e["license"] == "CC BY-SA 4.0":
        out += "This video is licensed under CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/).\n"
    return out


def description(s, chapters=""):
    rec, rec_full = reciter_names()
    rev = "Meccan" if s["revelation"] == "meccan" else "Medinan"
    head = (f"Surah {s['transliteration']} ({s['meaning_en']}) recited by {rec_full}, with the Arabic text and "
            f"English translation on screen. Surah {s['number']} of the Holy Qur'an · {s['ayahs']} verses · {rev}.\n\n"
            f"{s['description_en']}\n")
    ch = f"\n⏱ Chapters\n{chapters.strip()}\n" if chapters and chapters.strip().count("\n") >= 2 else ""
    about = ("\n📖 In this video\n"
             "• Full recitation of the surah, verse by verse, synchronised with the text\n"
             "• Arabic (Uthmani script) with English translation and English subtitles (CC)\n"
             "• Original artwork for every surah · no music, no human images\n")
    links = "\n▶ Complete Qur'an – all 114 surahs: " + PLAYLIST_LINKS.get("complete", "[PLAYLIST LINK]") + "\n"
    links += "🔔 Subscribe for a new surah every day.\n"
    sources = ("\n— Sources & thanks —\n" + credits_block(s) +
               "Arabic text: Tanzil Project (tanzil.net), Uthmani script, used unaltered.\n"
               "English translation: Marmaduke Pickthall, The Meaning of the Glorious Koran (1930), public domain.\n"
               "Artwork: original illustrations created for this channel.\n")
    tags_line = f"\n#Quran {hashtag(s)} #QuranRecitation"
    return (head + ch + about + links + sources + tags_line)[:5000]


def tags(s):
    rec, _ = reciter_names()
    t = [f"Surah {s['transliteration']}", f"سورة {s['name_ar']}", f"{s['transliteration']} {rec}",
         f"Surah {s['transliteration']} English translation", "Quran", "Quran recitation", "Quran with English translation",
         "Holy Quran", "beautiful Quran recitation", "emotional Quran recitation", rec, s["meaning_en"], "Islam",
         f"Surah {s['number']}", "Koran"]
    out, total = [], 0
    for x in t:  # YouTube: najviše 500 znakova ukupno
        if total + len(x) + 2 > 480:
            break
        out.append(x)
        total += len(x) + 2
    return out


def meta_for(s, chapters=""):
    rec, _ = reciter_names()
    desc = description(s, chapters)
    return dict(
        surah=s["number"],
        title=title_en(s),
        description=desc,
        tags=tags(s),
        categoryId="27",                 # Education
        defaultLanguage="en",
        defaultAudioLanguage="ar",
        madeForKids=False,
        containsSyntheticMedia=False,    # proceduralne, nerealistične ilustracije – oznaka nije potrebna
        license="creativeCommon" if (SRC == "atcovi" and ATCOVI[str(s["number"])]["license"] == "CC BY-SA 4.0") else "youtube",
        localizations={
            "de": dict(title=f"Sure {s['transliteration']} ({s['number']}) | {rec} | Koran mit Übersetzung"[:100], description=desc),
            "tr": dict(title=f"{s['transliteration']} Suresi ({s['number']}) | {rec} | Kur'an-ı Kerim"[:100], description=desc),
            "ar": dict(title=f"سورة {s['name_ar']} | {rec} | القرآن الكريم مترجم"[:100], description=desc),
        },
        pinned_comment=(f"📖 Surah {s['transliteration']} – {s['meaning_en']}. Which verse touched your heart the most? "
                        "May Allah accept from all of us."),
    )


def playlists():
    rec, _ = reciter_names()
    return [
        dict(key="complete", title=f"Complete Qur'an – All 114 Surahs | {rec} | English Translation", surahs=list(range(1, 115))),
        dict(key="juz_amma", title="Juz 'Amma (Surah 78–114) | Short Surahs with English Translation", surahs=list(range(78, 115))),
        dict(key="friday", title="Friday – Surah Al-Kahf", surahs=[18]),
        dict(key="night", title="Before Sleep – Al-Mulk, As-Sajda, Al-Waqi'a, Ya-Sin", surahs=[67, 32, 56, 36]),
        dict(key="protection", title="Protection – Al-Fatiha, Al-Baqarah, Al-Ikhlas, Al-Falaq, An-Nas", surahs=[1, 2, 112, 113, 114]),
        dict(key="prophets", title="Stories of the Prophets in the Qur'an", surahs=[10, 11, 12, 14, 18, 19, 20, 21, 26, 27, 28, 71]),
        dict(key="shorts", title="Qur'an Shorts – Verses that Touch the Heart", surahs=[]),
    ]


def build():
    S = load_surahs()
    od = ROOT / "output" / "youtube"
    (od / "surahs").mkdir(parents=True, exist_ok=True)
    rows = []
    for s in S:
        vdir = next((ROOT / "output" / "videos").glob(f"{s['number']:03d}_*"), None) \
            if (ROOT / "output" / "videos").exists() else None
        chapters = (vdir / "chapters.txt").read_text(encoding="utf-8") if vdir and (vdir / "chapters.txt").exists() else ""
        meta = meta_for(s, chapters)
        (od / "surahs" / f"{s['number']:03d}.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
        rows.append([s["number"], meta["title"], ", ".join(meta["tags"])])
    with open(od / "metadata.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["sura", "naslov", "tagovi"])
        w.writerows(rows)
    (od / "playlists.json").write_text(json.dumps(playlists(), ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Metapodaci: {od}")


if __name__ == "__main__":
    build()
