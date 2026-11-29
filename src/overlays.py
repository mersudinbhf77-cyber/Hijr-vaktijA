# -*- coding: utf-8 -*-
"""
Prozirni slojevi (RGBA) koji se stavljaju preko pokretne pozadine:
uvodni kadar, ajeti, završni kadar (s mjestom za YouTube end screen) i vertikalni Shorts slojevi.
Svaki sloj već sadrži blago zatamnjenje pozadine, pa su prelazi između njih glatki.
"""
from PIL import Image, ImageDraw, ImageFilter

from .compose import font, _accent, _shadow_text, _wrap, ayah_frames
from . import compose

DIM_AYAH = 70       # koliko se pozadina zatamni ispod teksta ajeta (0-255)
DIM_TITLE = 70


def _dim(W, H, alpha, vignette=True):
    img = Image.new("RGBA", (W, H), (0, 0, 0, alpha))
    if vignette:
        v = Image.new("L", (W, H), 0)
        ImageDraw.Draw(v).ellipse([-W * 0.25, -H * 0.35, W * 1.25, H * 1.35], fill=255)
        v = v.filter(ImageFilter.GaussianBlur(W // 10))
        edge = Image.new("RGBA", (W, H), (0, 0, 0, 120))
        edge.putalpha(Image.eval(v, lambda p: int((255 - p) * 0.55)))
        img.alpha_composite(edge)
    return img


def title_overlay(s, reciter_line, W=1920, H=1080):
    img = _dim(W, H, DIM_TITLE)
    band = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(band).rectangle([0, int(H * 0.50), W, H], fill=(0, 0, 0, 150))
    img.alpha_composite(band.filter(ImageFilter.GaussianBlur(50)))
    acc = _accent(s)
    _shadow_text(img, (W / 2, H * 0.30), "سُورَةُ " + s["name_ar"], font("ar_title", 150), (255, 255, 255, 255),
                 direction="rtl")
    _shadow_text(img, (W / 2, H * 0.575), f"Surah {s['transliteration']} · {s['meaning_en']}", font("display", 70),
                 (255, 255, 255, 255))
    d = ImageDraw.Draw(img)
    rev = "Meccan" if s["revelation"] == "meccan" else "Medinan"
    d.text((W / 2, H * 0.655), f"SURAH {s['number']} · {s['ayahs']} VERSES · {rev.upper()}", font=font("sans_semi", 30),
           fill=(*acc, 255), anchor="mm")
    f = font("sans", 36)
    for i, line in enumerate(_wrap(d, s["description_en"], f, W * 0.62)):
        d.text((W / 2, H * 0.735 + i * 50), line, font=f, fill=(236, 236, 236, 255), anchor="mm")
    d.text((W / 2, H * 0.925), reciter_line, font=font("sans_semi", 30), fill=(*acc, 255), anchor="mm")
    return img


def ayah_overlays(s, ayah_no, arabic, translations, W=1920, H=1080):
    base = _dim(W, H, DIM_AYAH)
    return ayah_frames(s, base, ayah_no, arabic, translations, rgba=True)


def outro_overlay(s, credit_lines, next_title=None, W=1920, H=1080):
    """
    Završni kadar (YouTube end screen traje 5-20 s): lijevo zahvala i zasluge,
    desno PRAZAN prostor gdje YouTube postavlja dugme za pretplatu i sljedeći video.
    """
    img = _dim(W, H, 150)
    acc = _accent(s)
    d = ImageDraw.Draw(img)
    x = 110
    d.text((x, 230), "صَدَقَ ٱللَّهُ ٱلْعَظِيمُ", font=font("ar_title", 76), fill=(*acc, 255), anchor="lm", direction="rtl")
    d.text((x, 345), "Thank you for listening", font=font("display", 60), fill=(255, 255, 255, 255), anchor="lm")
    f = font("sans", 30)
    y = 430
    for line in credit_lines:
        for part in _wrap(d, line, f, W * 0.40):
            d.text((x, y), part, font=f, fill=(225, 225, 225, 255), anchor="lm")
            y += 44
        y += 10
    if next_title:
        d.text((x, H - 170), "NEXT", font=font("sans_bold", 26), fill=(*acc, 255), anchor="lm")
        d.text((x, H - 128), next_title, font=font("sans_semi", 38), fill=(255, 255, 255, 255), anchor="lm")
    # vodilice za end screen (vrlo diskretne): krug za pretplatu i okvir za video
    d.rounded_rectangle([W - 860, 300, W - 110, 722], radius=18, outline=(255, 255, 255, 40), width=2)
    d.ellipse([W - 860 + 260, 760, W - 860 + 490, 990], outline=(255, 255, 255, 40), width=2)
    d.text((W - 110, H - 40), compose.BRAND, font=font("sans_semi", 24), fill=(255, 255, 255, 110), anchor="rm")
    return img


# ---------------------------------------------------------------- Shorts (1080x1920)
def _short_fit(d, arabic, english, W, H):
    for size_ar in range(78, 46, -4):
        fa = font("ar", size_ar)
        lines = _wrap(d, arabic, fa, W * 0.86)
        if len(lines) * size_ar * 1.8 <= H * 0.26:
            break
    else:
        return None
    for size_en in range(44, 30, -2):
        fe = font("sans", size_en)
        el = _wrap(d, english, fe, W * 0.84)
        if len(el) * size_en * 1.45 <= H * 0.15:
            break
    else:
        return None
    return fa, lines, size_ar, fe, el, size_en


def short_overlays(s, label, arabic, english, W=1080, H=1920, cta="Full surah on the channel"):
    """
    Vertikalni slojevi za Shorts. Vraća listu (slika, udio_trajanja); dugi ajeti (npr. Ajetul-kursija)
    se dijele na više kadrova.
    """
    from .compose import _split_words
    acc = _accent(s)
    base = _dim(W, H, 105)
    d = ImageDraw.Draw(base)
    arabic = arabic.replace("\u2009", " ")
    for parts in range(1, 6):
        ap, ep = _split_words(arabic, parts), _split_words(english, parts)
        fits = [_short_fit(d, ap[i], ep[i], W, H) for i in range(parts)]
        if all(fits):
            break
    total = sum(len(x) for x in ap) or 1
    out = []
    for i, (fa, lines, size_ar, fe, el, size_en) in enumerate(fits):
        img = base.copy()
        _shadow_text(img, (W / 2, 250), s["name_ar"], font("ar_title", 96), (*acc, 255), direction="rtl")
        d = ImageDraw.Draw(img)
        lab = label if parts == 1 else f"{label} ({i + 1}/{parts})"
        d.text((W / 2, 360), f"Surah {s['transliteration']} · {lab}", font=font("sans_semi", 40),
               fill=(255, 255, 255, 235), anchor="mm")
        lh = int(size_ar * 1.8)
        block = lh * len(lines)
        eh = int(size_en * 1.45) * len(el)
        y = 430 + max(0, (H - 600 - 430 - (block + 60 + eh)) / 2)  # između naslova i CTA dugmeta
        for j, line in enumerate(lines):
            _shadow_text(img, (W / 2, y + j * lh + lh / 2), line, fa, (255, 255, 255, 255), direction="rtl", shadow=6)
        y += block + 30
        d = ImageDraw.Draw(img)
        d.line([(W / 2 - 70, y), (W / 2 + 70, y)], fill=(*acc, 220), width=3)
        y += 30
        for line in el:
            d.text((W / 2, y + size_en * 0.7), line, font=fe, fill=(240, 240, 240, 255), anchor="mm")
            y += int(size_en * 1.45)
        # YouTube na telefonu prekriva donjih ~25% i desnu ivicu: CTA ide iznad te zone
        d.rounded_rectangle([W / 2 - 330, H - 560, W / 2 + 330, H - 480], radius=40, fill=(*acc, 235))
        d.text((W / 2, H - 520), cta, font=font("sans_bold", 34), fill=(12, 12, 16, 255), anchor="mm")
        d.text((W / 2, H - 435), compose.BRAND, font=font("sans_semi", 30), fill=(255, 255, 255, 150), anchor="mm")
        out.append((img, len(ap[i]) / total))
    return out
