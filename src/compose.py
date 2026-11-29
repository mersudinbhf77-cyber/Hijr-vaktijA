# -*- coding: utf-8 -*-
"""
Slaganje gotovih slika:
  - hero:      čista ilustracija scene (1920x1080)
  - thumbnail: YouTube sličica 1280x720 s nazivom sure (veliki, čitljivi tekst)
  - title:     uvodni kadar videa (naziv, značenje, opis, učač)
  - ayah:      kadar za jedan ajet (arapski tekst + prijevod)
"""
import json
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

from .art.engine import Canvas
from .art.palettes import PALETTES, hex2rgb
from .art.scenes import SCENES

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "assets" / "fonts"
BRAND = "Nur Qur'an"  # promijenite u naziv svog kanala (config.json -> channel_name)


@lru_cache(None)
def font(name, size):
    files = {
        "ar": "amiri-quran-arabic-400-normal.woff",
        "ar_title": "amiri-arabic-700-normal.woff",
        "ar_fallback": "amiri-arabic-400-normal.woff",
        "sans": "Inter-Regular.otf",
        "sans_semi": "Inter-SemiBold.otf",
        "sans_bold": "Inter-Bold.otf",
        "display": "InterDisplay-Bold.otf",
    }
    return ImageFont.truetype(str(FONTS / files[name]), size, layout_engine=ImageFont.Layout.RAQM)


def load_surahs():
    return json.loads((ROOT / "data" / "surahs.json").read_text(encoding="utf-8"))


def ctx_for(s, no_animals=False):
    return dict(
        n=s["number"], translit=s["transliteration"], ayahs=s["ayahs"],
        revelation="Mekka" if s["revelation"] == "meccan" else "Medina",
        font_mono=font("sans_semi", 30), font_ar_big=font("ar_title", 140), font_ar_huge=font("ar_title", 420),
        no_animals=no_animals,
    )


def render_hero(s, width=1920, height=1080, ss=2, no_animals=False, scene=None, palette=None, hires=False, seed=0):
    """scene/palette: druga scena za dijelove duge sure; hires=True -> 3840x2160 za pokrete kamere"""
    c = Canvas(palette or s["palette"], width, height, ss, seed=s["number"] * 7919 + seed)
    SCENES[scene or s["scene"]](c, ctx_for(s, no_animals))
    c.girih(0.09)
    return c.finish(hires=hires, grain=0 if hires else 6)


# ---------------------------------------------------------------- tekst
def _wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def _wrap_ar(draw, text, fnt, max_w):
    return _wrap(draw, text, fnt, max_w)  # raqm sam slaže RTL unutar linije


def _shadow_text(img, xy, text, fnt, fill, anchor="mm", shadow=8, direction=None):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    kw = dict(font=fnt, anchor=anchor)
    if direction:
        kw["direction"] = direction
    d.text(xy, text, fill=(0, 0, 0, 200), **kw)
    lay = lay.filter(ImageFilter.GaussianBlur(shadow))
    img.alpha_composite(lay)
    ImageDraw.Draw(img).text(xy, text, fill=fill, **kw)


def _darken(img, amount=0.55, blur=0):
    if blur:
        img = img.filter(ImageFilter.GaussianBlur(blur))
    return Image.blend(img, Image.new("RGB", img.size, (0, 0, 0)), amount)


def _accent(s):
    return hex2rgb(PALETTES[s["palette"]]["line"])


# ---------------------------------------------------------------- thumbnail
def render_thumbnail(s, hero, lang="en"):
    """1280x720. Lijevo: broj + naziv; desno: ilustracija. Tekst kratak i krupan."""
    W, H = 1280, 720
    img = hero.resize((W, H), Image.LANCZOS).convert("RGBA")
    grad = Image.new("L", (W, 1))
    for x in range(W):
        grad.putpixel((x, 0), int(max(0, 235 - x * 0.42)))
    grad = grad.resize((W, H))
    img.alpha_composite(Image.merge("RGBA", (*[Image.new("L", (W, H), 0)] * 3, grad)))
    acc = _accent(s)
    d = ImageDraw.Draw(img)
    d.text((64, 70), f"SURAH {s['number']}", font=font("sans_bold", 34), fill=(*acc, 255), anchor="lm")
    _shadow_text(img, (64, 230), s["name_ar"], font("ar_title", 170), (255, 255, 255, 255), anchor="lm", direction="rtl")
    title = s["transliteration"] if lang == "en" else s["name_bs"]
    _shadow_text(img, (64, 420), title, font("display", 96), (255, 255, 255, 255), anchor="lm")
    sub = s["meaning_en"] if lang == "en" else s["meaning_bs"]
    _shadow_text(img, (66, 505), sub.upper(), font("sans_semi", 40), (*acc, 255), anchor="lm", shadow=6)
    d.rounded_rectangle([64, 590, 64 + 340, 646], radius=28, fill=(*acc, 235))
    d.text((64 + 170, 618), "ARABIC · ENGLISH", font=font("sans_bold", 26), fill=(10, 10, 14), anchor="mm")
    return img.convert("RGB")


# ---------------------------------------------------------------- uvodni kadar
def render_title_card(s, hero, reciter_name, lang="en"):
    W, H = hero.size
    img = _darken(hero, 0.35).convert("RGBA")
    over = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(over).rectangle([0, int(H * 0.52), W, H], fill=(0, 0, 0, 150))
    img.alpha_composite(over.filter(ImageFilter.GaussianBlur(40)))
    acc = _accent(s)
    d = ImageDraw.Draw(img)
    _shadow_text(img, (W / 2, H * 0.30), "سُورَةُ " + s["name_ar"], font("ar_title", 150), (255, 255, 255, 255),
                 direction="rtl")
    name = f"{s['name_bs']} · {s['meaning_bs']}" if lang == "bs" else f"{s['transliteration']} · {s['meaning_en']}"
    _shadow_text(img, (W / 2, H * 0.58), name, font("display", 72), (255, 255, 255, 255))
    rev = ("Mekanska" if s["revelation"] == "meccan" else "Medinska") if lang == "bs" else s["revelation"].capitalize()
    meta = f"Sura {s['number']} · {s['ayahs']} ajeta · {rev}" if lang == "bs" else f"Surah {s['number']} · {s['ayahs']} verses · {rev}"
    d.text((W / 2, H * 0.655), meta.upper(), font=font("sans_semi", 30), fill=(*acc, 255), anchor="mm")
    desc = s["description_bs"] if lang == "bs" else s["description_en"]
    f = font("sans", 36)
    for i, line in enumerate(_wrap(d, desc, f, W * 0.62)):
        d.text((W / 2, H * 0.74 + i * 50), line, font=f, fill=(235, 235, 235, 255), anchor="mm")
    d.text((W / 2, H * 0.93), ("Učač: " if lang == "bs" else "Reciter: ") + reciter_name, font=font("sans_semi", 30),
           fill=(*acc, 255), anchor="mm")
    return img.convert("RGB")


# ---------------------------------------------------------------- kadar ajeta
def video_background(hero):
    return _darken(hero, 0.42, blur=2)


PANEL_ALPHA = 150             # tamni panel iza teksta (čitljivost)
AR_MAX, AR_MIN = 84, 54        # veličina arapskog fonta
TR_MAX, TR_MIN = 38, 28        # veličina prijevoda


def _layout(d, arabic, translations, W, H):
    """pokuša složiti tekst u okvir; vraća raspored ili None ako ne stane ni s najmanjim fontom"""
    far = "ar_fallback" if "\u065e" in arabic else "ar"
    for size in range(AR_MAX, AR_MIN - 1, -4):
        fa = font(far, size)
        lines = _wrap_ar(d, arabic, fa, W * 0.86)
        lh = int(size * 1.8)
        if lh * len(lines) <= H * 0.46:
            break
    else:
        return None
    n_tr = max(1, len(translations))
    budget = H * 0.36 / n_tr
    blocks = []
    for lang, txt in translations:
        for ts in range(TR_MAX if n_tr == 1 else TR_MAX - 4, TR_MIN - 1, -2):
            ft = font("sans", ts)
            tl = _wrap(d, txt, ft, W * 0.80)
            if len(tl) * int(ts * 1.42) <= budget:
                break
        else:
            return None
        blocks.append((lang, tl, ft))
    return fa, lines, lh, blocks


def _split_words(text, parts):
    words = text.split()
    if parts <= 1 or len(words) < parts:
        return [text] + [""] * (parts - 1)
    total = sum(len(w) + 1 for w in words)
    out, cur, acc, k = [], [], 0, 1
    for w in words:
        cur.append(w)
        acc += len(w) + 1
        if acc >= total * k / parts and len(out) < parts - 1:
            out.append(" ".join(cur))
            cur = []
            k += 1
    out.append(" ".join(cur))
    while len(out) < parts:
        out.append("")
    return out


def ayah_frames(s, bg, ayah_no, arabic, translations, rgba=False):
    """
    Vraća listu (slika, udio_trajanja). Dugi ajeti (npr. 2:282) se dijele na više kadrova,
    a trajanje audija se raspoređuje proporcionalno dužini arapskog teksta.
    translations: lista (oznaka_jezika, tekst) – na ekranu najviše 2 jezika.
    """
    arabic = arabic.replace("\u2009", " ")
    translations = translations[:2]
    d = ImageDraw.Draw(bg)
    W, H = bg.size
    for parts in range(1, 10):
        ar_parts = _split_words(arabic, parts)
        tr_parts = [_split_words(t, parts) for _, t in translations]
        layouts = []
        for i in range(parts):
            lay = _layout(d, ar_parts[i], [(translations[j][0], tr_parts[j][i]) for j in range(len(translations))], W, H)
            if lay is None:
                break
            layouts.append(lay)
        if len(layouts) == parts:
            break
    total = sum(len(a) for a in ar_parts) or 1
    out = []
    for i, lay in enumerate(layouts):
        if ayah_no in ("", None):
            label = ""
        else:
            label = f"{ayah_no}" if parts == 1 else f"{ayah_no} · {i + 1}/{parts}"
        out.append((_draw_ayah(s, bg, label, lay, rgba), len(ar_parts[i]) / total))
    return out


def render_ayah_frame(s, bg, ayah_no, arabic, translations):
    return ayah_frames(s, bg, ayah_no, arabic, translations)[0][0]


def _draw_ayah(s, bg, label, lay, rgba=False):
    fa, lines, lh, blocks = lay
    W, H = bg.size
    img = bg.convert("RGBA")
    acc = _accent(s)
    d = ImageDraw.Draw(img)
    d.text((60, 52), f"{s['number']}. {s['transliteration']}", font=font("sans_semi", 28), fill=(*acc, 230), anchor="lm")
    d.text((W - 60, 52), s["name_ar"], font=font("ar_title", 40), fill=(*acc, 230), anchor="rm", direction="rtl")
    d.text((W - 60, H - 48), BRAND, font=font("sans_semi", 24), fill=(255, 255, 255, 110), anchor="rm")
    block = lh * len(lines)
    tr_h = sum(len(tl) * int(ft.size * 1.42) + 24 for _, tl, ft in blocks)
    total = block + 40 + tr_h
    y = (H - total) / 2 + 6
    panel = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(panel).rounded_rectangle([W * 0.05, y - 36, W * 0.95, y + total + 24], radius=36, fill=(0, 0, 0, PANEL_ALPHA))
    img.alpha_composite(panel.filter(ImageFilter.GaussianBlur(14)))
    for i, line in enumerate(lines):
        _shadow_text(img, (W / 2, y + i * lh + lh / 2), line, fa, (255, 255, 255, 255), direction="rtl", shadow=6)
    y += block + 30
    d = ImageDraw.Draw(img)
    d.line([(W / 2 - 80, y), (W / 2 + 80, y)], fill=(*acc, 200), width=2)
    y += 20
    for idx, (lang, tl, ft) in enumerate(blocks):
        col = (240, 240, 240, 255) if idx == 0 else (*acc, 245)
        for line in tl:
            d.text((W / 2, y + ft.size * 0.7), line, font=ft, fill=col, anchor="mm")
            y += int(ft.size * 1.42)
        y += 24
    if not label:
        return img if rgba else img.convert("RGB")
    cx, cy = W / 2, H - 52
    f = font("sans_bold", 24)
    tw = d.textlength(label, font=f)
    r = max(28, tw / 2 + 16)
    d.rounded_rectangle([cx - r, cy - 24, cx + r, cy + 24], radius=24, outline=(*acc, 255), width=3)
    d.text((cx, cy), label, font=f, fill=(*acc, 255), anchor="mm")
    return img if rgba else img.convert("RGB")
