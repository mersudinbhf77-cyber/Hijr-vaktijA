# -*- coding: utf-8 -*-
"""
Nove, mekše podloge (3840x2160) u tri stila:
  nature        – mirne prirodne scene: zvjezdano nebo, magla, planine, more s odsjajem
  architecture  – silueta džamije (kupole, minareti) u sumrak, svjetlo fenjera
  geometric     – zlatni islamski mozaik (8-krake zvijezde) na tamnoj podlozi
"""
import math
import random

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 3840, 2160


def _grad(top, bottom, h=H, w=W, power=1.0):
    t = (np.linspace(0, 1, h) ** power)[:, None, None]
    a = np.array(top, float) * (1 - t) + np.array(bottom, float) * t
    return np.broadcast_to(a, (h, w, 3)).copy()


def _glow(arr, cx, cy, r, color, strength):
    yy, xx = np.ogrid[0:H, 0:W]
    d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / r
    g = np.clip(1 - d, 0, 1) ** 2.2 * strength
    arr += (np.array(color, float) - arr) * g[..., None]
    return arr


def _stars(img, n, seed, ymax=0.6):
    rng = random.Random(seed)
    d = ImageDraw.Draw(img, "RGBA")
    for _ in range(n):
        x, y = rng.random() * W, (rng.random() ** 1.6) * H * ymax
        r = rng.choice([1.2, 1.6, 2.2, 3.0])
        a = rng.randint(90, 255)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 250, 235, a))


def _ridge(seed, base, amp, rough=3, n=200):
    rng = random.Random(seed)
    ph = [rng.random() * 6.28 for _ in range(6)]
    pts = []
    for i in range(n + 1):
        x = i / n
        v = sum(math.sin(x * f * 6.28 + ph[k]) / (k + 1) for k, f in enumerate([1.1, 2.3, 4.7, 9.1, 17.0][:rough + 2]))
        pts.append((x * W, base - amp * (0.55 + 0.35 * v)))
    return pts


def _soft_layer(img, poly, color, blur=0, alpha=255):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(lay).polygon(poly, fill=(*color, alpha))
    if blur:
        lay = lay.filter(ImageFilter.GaussianBlur(blur))
    img.alpha_composite(lay)


def nature(seed=1, mood="night"):
    """noćno nebo, slojevi planina u magli, more s odsjajem mjeseca"""
    palettes = {
        "night": dict(top=(6, 10, 32), mid=(28, 40, 86), horizon=(120, 110, 150), sea=(10, 16, 40), glow=(255, 236, 190)),
        "dawn": dict(top=(18, 24, 60), mid=(120, 90, 130), horizon=(250, 180, 120), sea=(30, 30, 60), glow=(255, 214, 150)),
        "desert": dict(top=(20, 18, 46), mid=(90, 60, 90), horizon=(230, 150, 100), sea=(70, 40, 40), glow=(255, 220, 160)),
    }
    p = palettes[mood]
    hz = int(H * 0.62)
    sky = _grad(p["top"], p["mid"], hz, W, 0.9)
    low = _grad(p["mid"], p["horizon"], H - hz, W, 1.6)
    arr = np.concatenate([sky, low])
    mx, my = W * 0.70, H * 0.24
    arr = _glow(arr, mx, my, W * 0.45, p["glow"], 0.35)
    img = Image.fromarray(arr.clip(0, 255).astype(np.uint8)).convert("RGBA")
    _stars(img, 900, seed)
    # mjesec
    d = ImageDraw.Draw(img, "RGBA")
    R = 95
    moon = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(moon).ellipse([mx - R, my - R, mx + R, my + R], fill=(255, 246, 220, 255))
    img.alpha_composite(moon.filter(ImageFilter.GaussianBlur(40)))
    img.alpha_composite(moon)
    # planine u magli (od daljih prema bližim)
    if mood == "desert":
        layers = [(hz + 40, 120, 2, 18), (hz + 160, 160, 1, 10), (hz + 300, 200, 1, 4)]
    else:
        layers = [(hz + 10, 420, 4, 10), (hz + 90, 330, 3, 5), (hz + 190, 260, 3, 2)]
    for k, (base, amp, rough, blur) in enumerate(layers):
        t = (k + 1) / (len(layers) + 1)
        col = tuple(int(p["horizon"][i] * (1 - t) * 0.55 + p["top"][i] * t) for i in range(3))
        poly = _ridge(seed * 10 + k, base, amp, rough) + [(W, H), (0, H)]
        _soft_layer(img, poly, col, blur)
        # magla
        mist = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(mist).rectangle([0, base - 60, W, base + 80], fill=(*p["horizon"], 40))
        img.alpha_composite(mist.filter(ImageFilter.GaussianBlur(70)))
    if mood != "desert":
        # more s odsjajem
        sea_top = int(H * 0.80)
        sea = _grad(tuple(int(c * 0.9) for c in p["mid"]), p["sea"], H - sea_top, W, 0.8)
        sea_img = Image.fromarray(sea.clip(0, 255).astype(np.uint8)).convert("RGBA")
        img.alpha_composite(sea_img, (0, sea_top))
        rng = random.Random(seed)
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        dl = ImageDraw.Draw(lay)
        for i in range(260):
            y = sea_top + (rng.random() ** 1.5) * (H - sea_top)
            spread = 40 + (y - sea_top) * 0.9
            x = mx + rng.gauss(0, spread)
            w = rng.uniform(20, 90) * (1 + (y - sea_top) / 400)
            dl.line([(x - w, y), (x + w, y)], fill=(255, 240, 200, rng.randint(40, 140)), width=3)
        img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(2)))
    return _finish(img)


def architecture(seed=2):
    """silueta džamije u sumrak: kupole, minareti, topla svjetla prozora i fenjeri"""
    hz = int(H * 0.74)
    arr = _grad((10, 12, 38), (74, 54, 96), hz, W, 1.0)
    arr = np.concatenate([arr, _grad((74, 54, 96), (210, 130, 100), H - hz, W, 1.2)])
    arr = _glow(arr, W * 0.5, H * 0.78, W * 0.6, (255, 190, 130), 0.45)
    img = Image.fromarray(arr.clip(0, 255).astype(np.uint8)).convert("RGBA")
    _stars(img, 500, seed, 0.45)
    # mladi mjesec
    cx, cy, R = W * 0.80, H * 0.18, 70
    m = Image.new("L", (W, H), 0)
    dm = ImageDraw.Draw(m)
    dm.ellipse([cx - R, cy - R, cx + R, cy + R], fill=255)
    dm.ellipse([cx - R + 36, cy - R - 12, cx + R + 36, cy + R - 12], fill=0)
    moon = Image.new("RGBA", (W, H), (255, 240, 200, 255))
    ml = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ml.paste(moon, (0, 0), m)
    img.alpha_composite(ml.filter(ImageFilter.GaussianBlur(25))); img.alpha_composite(ml)
    sil = (14, 12, 26)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    base = int(H * 0.86)
    # glavna zgrada
    d.rectangle([W * 0.30, base - 330, W * 0.70, H], fill=sil)

    def dome(cx, by, r, k=1.25):
        pts = [(cx + r * math.cos(a), by - r * k * math.sin(a)) for a in np.linspace(0, math.pi, 80)]
        d.polygon(pts + [(cx - r, by)], fill=sil)
        top = by - r * k
        d.rectangle([cx - 6, top - 70, cx + 6, top], fill=sil)
        d.ellipse([cx - 18, top - 110, cx + 18, top - 74], fill=sil)

    dome(W * 0.5, base - 330, 360)
    dome(W * 0.37, base - 330, 150)
    dome(W * 0.63, base - 330, 150)
    for mxp in (0.22, 0.78):
        x = W * mxp
        d.rectangle([x - 34, base - 980, x + 34, H], fill=sil)
        for f in (0.45, 0.72):
            y = base - 980 * f
            d.rectangle([x - 58, y - 16, x + 58, y + 16], fill=sil)
        d.polygon([(x - 40, base - 980), (x, base - 1180), (x + 40, base - 980)], fill=sil)
    d.rectangle([0, base, W, H], fill=(10, 9, 20))
    img.alpha_composite(lay)
    # topla svjetla prozora (lukovi)
    win = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dw = ImageDraw.Draw(win)
    for i in range(9):
        x = W * 0.33 + i * W * 0.0425
        y0 = base - 230
        dw.rectangle([x - 26, y0, x + 26, y0 + 150], fill=(255, 196, 110, 230))
        dw.ellipse([x - 26, y0 - 26, x + 26, y0 + 26], fill=(255, 196, 110, 230))
    img.alpha_composite(win.filter(ImageFilter.GaussianBlur(18)))
    img.alpha_composite(win)
    # refleks na vodi / trgu
    refl = img.crop((0, base - 400, W, base)).transpose(Image.FLIP_TOP_BOTTOM).resize((W, H - base))
    refl.putalpha(70)
    img.alpha_composite(refl.filter(ImageFilter.GaussianBlur(6)), (0, base))
    return _finish(img)


def geometric(seed=3):
    """zlatni islamski mozaik: 8-krake zvijezde (dva preklopljena kvadrata) povezane mrežom"""
    arr = _grad((8, 18, 26), (14, 34, 44), H, W, 1.0)
    arr = _glow(arr, W * 0.5, H * 0.45, W * 0.55, (40, 90, 100), 0.6)
    img = Image.fromarray(arr.clip(0, 255).astype(np.uint8)).convert("RGBA")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    s = 360
    gold = (226, 182, 96)
    r = s * 0.42
    for row in range(-1, H // s + 2):
        for col in range(-1, W // s + 2):
            cx, cy = col * s, row * s
            star = []
            for k in range(16):
                a = math.radians(22.5 * k)
                rr = r if k % 2 == 0 else r * 0.62
                star.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
            d.polygon(star, fill=(*gold, 26), outline=(*gold, 190), width=5)
            inner = [(cx + r * 0.38 * math.cos(math.radians(45 * k + 22.5)),
                      cy + r * 0.38 * math.sin(math.radians(45 * k + 22.5))) for k in range(8)]
            d.polygon(inner, outline=(*gold, 140), width=3)
            # veze između susjednih zvijezda (kvadratna mreža)
            d.line([(cx + r, cy), (cx + s - r, cy)], fill=(*gold, 150), width=4)
            d.line([(cx, cy + r), (cx, cy + s - r)], fill=(*gold, 150), width=4)
            # mali romb između četiri zvijezde
            mx, my = cx + s / 2, cy + s / 2
            q = s * 0.16
            d.polygon([(mx, my - q), (mx + q, my), (mx, my + q), (mx - q, my)], outline=(*gold, 120), width=3)
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(12)))
    img.alpha_composite(lay)
    v = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(v).ellipse([W * 0.12, H * 0.12, W * 0.88, H * 0.88], fill=(6, 14, 20, 130))
    img.alpha_composite(v.filter(ImageFilter.GaussianBlur(220)))
    return _finish(img)


def _finish(img):
    arr = np.asarray(img.convert("RGB"), float)
    yy, xx = np.mgrid[0:H, 0:W]
    dd = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    arr *= (1 - 0.45 * np.clip(dd - 0.6, 0, 1) ** 1.6)[..., None]
    return Image.fromarray(arr.clip(0, 255).astype(np.uint8))


STYLES = {"nature": nature, "architecture": architecture, "geometric": geometric}
