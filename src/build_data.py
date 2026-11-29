# -*- coding: utf-8 -*-
"""
Gradi data/surahs.json: spaja naš sadržaj (src/surah_content.py) sa arapskim nazivima,
brojem ajeta i mjestom objave iz paketa `quran-json` (Uthmani tekst, QuranEnc).

Upotreba:
    python -m src.build_data                       # preuzme sa jsDelivr CDN-a
    python -m src.build_data --local putanja/quran.json
"""
import argparse
import json
import urllib.request
from pathlib import Path

from .surah_content import SURAHS

CDN = "https://cdn.jsdelivr.net/npm/quran-json@3.1.2/dist/chapters/index.json"
ROOT = Path(__file__).resolve().parent.parent


def load_index(local=None):
    if local:
        data = json.loads(Path(local).read_text(encoding="utf-8"))
    else:
        with urllib.request.urlopen(CDN, timeout=30) as r:
            data = json.loads(r.read().decode("utf-8"))
    return {s["id"]: s for s in data}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--local", help="lokalni quran.json ili chapters/index.json")
    a = ap.parse_args()
    idx = load_index(a.local)
    out = []
    for n, name_bs, mean_bs, mean_en, scene, pal, d_bs, d_en in SURAHS:
        s = idx[n]
        out.append(dict(
            number=n,
            name_ar=s["name"],
            transliteration=s["transliteration"],
            name_bs=name_bs,
            meaning_bs=mean_bs,
            meaning_en=mean_en,
            ayahs=s["total_verses"],
            revelation=s["type"],  # meccan / medinan
            scene=scene,
            palette=pal,
            description_bs=d_bs,
            description_en=d_en,
        ))
    p = ROOT / "data" / "surahs.json"
    p.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Zapisano {len(out)} sura u {p}")


if __name__ == "__main__":
    main()
