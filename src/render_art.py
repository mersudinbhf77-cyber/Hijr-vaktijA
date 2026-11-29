# -*- coding: utf-8 -*-
"""
Generiše grafike za sure: hero (1920x1080), thumbnail EN i BS (1280x720).

    python -m src.render_art                 # sve 114 sure
    python -m src.render_art 18 2 105        # samo odabrane
    python -m src.render_art --preview       # brzi pregled (manja kvaliteta) + kontakt-list
    python -m src.render_art --no-animals    # krava/slon zamijenjeni simboličnim motivom
"""
import argparse
from pathlib import Path

from PIL import Image

from .compose import load_surahs, render_hero, render_thumbnail, ROOT


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("surahs", nargs="*", type=int)
    ap.add_argument("--preview", action="store_true")
    ap.add_argument("--no-animals", action="store_true")
    ap.add_argument("--out", default=str(ROOT / "output" / "art"))
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    S = load_surahs()
    nums = a.surahs or list(range(1, 115))
    thumbs = []
    for n in nums:
        s = S[n - 1]
        hero = render_hero(s, ss=1 if a.preview else 2, no_animals=a.no_animals)
        hero.save(out / f"{n:03d}_hero.jpg", quality=92)
        for lang in ("en", "bs"):
            t = render_thumbnail(s, hero, lang)
            t.save(out / f"{n:03d}_thumb_{lang}.jpg", quality=92)
            if lang == "en":
                thumbs.append(t)
        print(f"{n:3d} {s['transliteration']:<16} scena={s['scene']}", flush=True)
    if a.preview and len(thumbs) > 1:
        cols = 8
        tw, th = 320, 180
        rows = (len(thumbs) + cols - 1) // cols
        sheet = Image.new("RGB", (cols * tw, rows * th))
        for i, t in enumerate(thumbs):
            sheet.paste(t.resize((tw, th)), ((i % cols) * tw, (i // cols) * th))
        sheet.save(out / "contact_sheet.jpg", quality=85)
        print("kontakt-list:", out / "contact_sheet.jpg")


if __name__ == "__main__":
    main()
