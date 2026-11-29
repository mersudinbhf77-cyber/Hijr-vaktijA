# -*- coding: utf-8 -*-
"""
Proceduralni grafički motor: 'line-art + glow' ilustracije bez ljudskih likova.

Sve koordinate su normalizirane: x i y u rasponu 0..1 (0,0 = gore lijevo).
Slike se crtaju u većoj rezoluciji (supersampling) pa se smanjuju radi glatkih ivica.
Sve što ovaj kod nacrta je 100% vaše autorsko djelo – nema tuđih slika ni AI modela.
"""
import math
import random

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops

from .palettes import PALETTES, hex2rgb


def _lerp(a, b, t):
    return a + (b - a) * t


def _mix(c1, c2, t):
    return tuple(int(_lerp(a, b, t)) for a, b in zip(c1, c2))


class Canvas:
    def __init__(self, palette, width=1920, height=1080, ss=2, seed=1):
        self.pal = {k: hex2rgb(v) for k, v in PALETTES[palette].items()}
        self.W, self.H, self.S = width, height, ss
        self.w, self.h = width * ss, height * ss
        self.rng = random.Random(seed)
        self.np_rng = np.random.default_rng(seed)
        self.base = self._sky()
        self.fill = Image.new("RGBA", (self.w, self.h), (0, 0, 0, 0))
        self.line = Image.new("RGBA", (self.w, self.h), (0, 0, 0, 0))
        self.df = ImageDraw.Draw(self.fill)
        self.dl = ImageDraw.Draw(self.line)
        self.pattern_alpha = 22
        self.grid = False

    # ---------- osnovne konverzije ----------
    def P(self, x, y):
        return (x * self.w, y * self.h)

    def pts(self, points):
        return [self.P(x, y) for x, y in points]

    def px(self, v):
        """debljina u pikselima (na 1080p) -> pikseli platna"""
        return max(1, int(round(v * self.S)))

    def c(self, name, alpha=255):
        col = self.pal[name] if isinstance(name, str) else name
        return (*col[:3], alpha)

    # ---------- nebo ----------
    def _sky(self):
        top, bot = np.array(self.pal["sky_top"], float), np.array(self.pal["sky_bottom"], float)
        t = np.linspace(0, 1, self.h)[:, None, None] ** 1.3
        grad = top * (1 - t) + bot * t
        img = np.broadcast_to(grad, (self.h, self.w, 3)).copy()
        return Image.fromarray(img.clip(0, 255).astype(np.uint8), "RGB")

    def horizon_glow(self, x=0.5, y=0.75, r=0.6, strength=0.55, color="glow"):
        yy, xx = np.mgrid[0:self.h, 0:self.w]
        d = np.sqrt(((xx - x * self.w) / self.w) ** 2 + ((yy - y * self.h) / self.w) ** 2) / r
        a = np.clip(1 - d, 0, 1) ** 2 * strength
        col = np.array(self.pal[color], float)
        base = np.asarray(self.base, float)
        out = base + (col - base) * a[..., None] * 0.9
        self.base = Image.fromarray(out.clip(0, 255).astype(np.uint8), "RGB")

    # ---------- crtanje ----------
    def polyline(self, points, color="line", width=2.0, alpha=255, closed=False):
        p = self.pts(points)
        if closed:
            p = p + [p[0]]
        self.dl.line(p, fill=self.c(color, alpha), width=self.px(width), joint="curve")

    def poly_fill(self, points, color="fill", alpha=255, outline=None, width=2.0, oalpha=255):
        self.df.polygon(self.pts(points), fill=self.c(color, alpha))
        if outline:
            self.polyline(points, outline, width, oalpha, closed=True)

    def light_fill(self, points, color="glow", alpha=120):
        self.dl.polygon(self.pts(points), fill=self.c(color, alpha))

    def circle(self, cx, cy, r, color="line", width=2.0, alpha=255, fill=None, falpha=255, layer="line"):
        x, y = self.P(cx, cy)
        R = r * self.w
        d = self.dl if layer == "line" else self.df
        d.ellipse([x - R, y - R, x + R, y + R],
                  fill=self.c(fill, falpha) if fill else None,
                  outline=self.c(color, alpha) if color else None,
                  width=self.px(width) if color else 0)

    def arc(self, cx, cy, rx, ry, a0, a1, color="line", width=2.0, alpha=255, steps=120):
        pts = [(cx + rx * math.cos(math.radians(a)), cy + ry * math.sin(math.radians(a)))
               for a in np.linspace(a0, a1, steps)]
        self.polyline(pts, color, width, alpha)

    def text(self, xy, s, font, color="line", alpha=255, anchor="mm"):
        self.dl.text(self.P(*xy), s, font=font, fill=self.c(color, alpha), anchor=anchor)

    # ---------- primitivi pejzaža ----------
    def stars(self, n=180, y_max=0.65, size=(0.4, 1.8), alpha=(80, 255)):
        for _ in range(n):
            x, y = self.rng.random(), self.rng.random() ** 1.4 * y_max
            r = self.rng.uniform(*size) * self.S
            a = self.rng.randint(*alpha)
            X, Y = self.P(x, y)
            self.dl.ellipse([X - r, Y - r, X + r, Y + r], fill=self.c("star", a))

    def moon(self, cx, cy, r, phase=0.35, color="star"):
        """polumjesec: puni disk minus pomjereni disk"""
        mask = Image.new("L", (self.w, self.h), 0)
        md = ImageDraw.Draw(mask)
        x, y = self.P(cx, cy)
        R = r * self.w
        md.ellipse([x - R, y - R, x + R, y + R], fill=255)
        off = R * 2 * phase
        md.ellipse([x - R + off, y - R - R * 0.1, x + R + off, y + R - R * 0.1], fill=0)
        layer = Image.new("RGBA", (self.w, self.h), self.c(color, 255))
        self.line.paste(layer, (0, 0), mask)

    def sun(self, cx, cy, r, rays=24, ray_len=0.08, color="line"):
        self.circle(cx, cy, r, color=color, width=2.5, fill="glow", falpha=200)
        for i in range(rays):
            a = 2 * math.pi * i / rays
            r0 = r * 1.35
            r1 = r0 + ray_len * (1 if i % 2 == 0 else 0.6)
            asp = self.w / self.h
            self.polyline([(cx + r0 * math.cos(a), cy + r0 * math.sin(a) * asp),
                           (cx + r1 * math.cos(a), cy + r1 * math.sin(a) * asp)], color, 1.8, 200)

    def rays(self, cx, cy, n=36, length=1.2, color="glow", alpha=26, spread=(0, 360)):
        asp = self.w / self.h
        if spread != (0, 360):
            alpha = max(6, alpha // 3)
        for i in range(n):
            a = math.radians(_lerp(spread[0], spread[1], i / max(1, n - 1)) if spread != (0, 360) else 360 * i / n)
            w = math.radians(1.2)
            p = [(cx, cy),
                 (cx + length * math.cos(a - w), cy + length * math.sin(a - w) * asp),
                 (cx + length * math.cos(a + w), cy + length * math.sin(a + w) * asp)]
            self.light_fill(p, color, alpha)

    def ridge(self, y0, amp, freq=3, seed=0, rough=0.25):
        rng = random.Random(seed)
        ph = [rng.random() * 6.28 for _ in range(4)]
        pts = []
        for i in range(161):
            x = i / 160
            v = (math.sin(x * freq * 6.28 + ph[0]) * 0.5 + math.sin(x * freq * 2.3 * 6.28 + ph[1]) * 0.3 * rough * 3
                 + math.sin(x * freq * 5.1 * 6.28 + ph[2]) * 0.12 * rough * 3)
            pts.append((x, y0 - amp * (0.5 + 0.5 * v)))
        return pts

    def mountains(self, y0=0.78, amp=0.25, layers=3, seed=0, peaky=True, outline=True):
        for k in range(layers):
            t = k / max(1, layers - 1)
            rng = random.Random(seed * 31 + k)
            pts = []
            n = rng.randint(4, 7)
            xs = sorted([0, 1] + [rng.random() for _ in range(n)])
            for i, x in enumerate(xs):
                h = amp * (1 - 0.35 * t) * (rng.uniform(0.35, 1.0) if i % 2 else rng.uniform(0.05, 0.4))
                pts.append((x, y0 + 0.06 * t - h))
            if not peaky:
                pts = self._smooth(pts, 6)
            col = _mix(self.pal["fill2"], self.pal["fill"], t)
            self.poly_fill(pts + [(1, 1), (0, 1)], col)
            if outline:
                self.polyline(pts, "line" if k == layers - 1 else "line2", 1.6 if k == layers - 1 else 1.0,
                              230 if k == layers - 1 else 120)

    def _smooth(self, pts, sub=6):
        out = []
        for i in range(len(pts) - 1):
            (x0, y0), (x1, y1) = pts[i], pts[i + 1]
            for s in range(sub):
                t = s / sub
                tt = (1 - math.cos(t * math.pi)) / 2
                out.append((_lerp(x0, x1, t), _lerp(y0, y1, tt)))
        out.append(pts[-1])
        return out

    def dunes(self, y0=0.75, layers=4, seed=0, amp=0.07):
        for k in range(layers):
            t = k / max(1, layers - 1)
            pts = self.ridge(y0 + k * 0.06, amp * (1 + 0.3 * k), freq=1.1 + 0.4 * k, seed=seed + k, rough=0.08)
            col = _mix(self.pal["fill2"], self.pal["fill"], t)
            self.poly_fill(pts + [(1, 1), (0, 1)], col)
            self.polyline(pts, "line2" if k < layers - 1 else "line", 1.2, 110 + 40 * k)

    def waves(self, y0=0.8, rows=7, amp=0.012, color="line2", spacing=0.025, freq=9, seed=0, fill=True):
        rng = random.Random(seed)
        if fill:
            self.poly_fill([(0, y0 - amp), (1, y0 - amp), (1, 1), (0, 1)], "fill2", 200)
        for r in range(rows):
            y = y0 + r * spacing * (1 + r * 0.25)
            ph = rng.random() * 6.28
            pts = [(i / 200, y + amp * (1 + r * 0.3) * math.sin(i / 200 * freq * 6.28 + ph)) for i in range(201)]
            self.polyline(pts, color, 1.0 + r * 0.25, int(70 + 140 * (1 - r / rows)))

    def river(self, x0, x1, y_top, y_bot, width0, width1, color="line2", seed=0, fillc="glow", falpha=60):
        rng = random.Random(seed)
        ph = rng.random() * 6.28
        left, right = [], []
        for i in range(81):
            t = i / 80
            y = _lerp(y_top, y_bot, t)
            cx = _lerp(x0, x1, t) + 0.04 * math.sin(t * 5 + ph) * t
            w = _lerp(width0, width1, t ** 1.4)
            left.append((cx - w / 2, y))
            right.append((cx + w / 2, y))
        self.light_fill(left + right[::-1], fillc, falpha)
        self.polyline(left, color, 1.4, 200)
        self.polyline(right, color, 1.4, 200)

    # ---------- arhitektura ----------
    def ogee_arch(self, cx, base, w, h, color="line", width=2.4, fill=None, falpha=255, light=None, lalpha=90):
        """šiljasti (dvocentrični) islamski luk; računa se u pikselima da ne bude izobličen"""
        W, H = self.w, self.h
        hw = w / 2 * W
        hh = h * 0.42 * H                     # visina samog luka
        spring = (base - h) * H + hh          # y gdje počinje luk
        R = (hw * hw + hh * hh) / (2 * hw)
        ccx = cx * W - hw + R
        a1 = math.atan2(-hh, hw - R) + 2 * math.pi
        pts = [((ccx + R * math.cos(a)) / W, (spring + R * math.sin(a)) / H) for a in np.linspace(math.pi, a1, 40)]
        left = [(cx - w / 2, base)] + pts
        right = [(2 * cx - x, y) for x, y in left[::-1]]
        outline = left + right[1:]
        if fill:
            self.poly_fill(outline, fill, falpha)
        if light:
            self.light_fill(outline, light, lalpha)
        self.polyline(outline, color, width)
        return outline

    def dome(self, cx, base, r, color="line", fill="fill", width=2.0, finial=True):
        asp = self.w / self.h
        pts = []
        for i in range(61):
            a = math.pi * i / 60
            k = 1 + 0.18 * math.sin(a) ** 6
            pts.append((cx - r * math.cos(a), base - r * asp * math.sin(a) * k))
        self.poly_fill(pts, fill)
        self.polyline(pts, color, width)
        top = base - r * asp * 1.18
        if finial:
            self.polyline([(cx, top), (cx, top - 0.04)], color, width)
            self.moon(cx + 0.004, top - 0.05, 0.006, 0.45, "line")

    def minaret(self, x, base, h, w=0.018, color="line", fill="fill"):
        self.poly_fill([(x - w / 2, base), (x - w / 2, base - h), (x + w / 2, base - h), (x + w / 2, base)], fill,
                       outline=color, width=1.6)
        for f in (0.45, 0.75):
            yb = base - h * f
            self.polyline([(x - w * 0.9, yb), (x + w * 0.9, yb)], color, 1.6)
        tip = base - h
        self.poly_fill([(x - w * 0.6, tip), (x, tip - h * 0.18), (x + w * 0.6, tip)], fill, outline=color, width=1.6)

    def kaaba(self, cx, cy, s, color="line"):
        asp = self.w / self.h
        f = [(cx - s, cy - s * 0.4 * asp), (cx + s * 0.25, cy - s * 0.55 * asp), (cx + s * 0.25, cy + s * 0.9 * asp),
             (cx - s, cy + s * 1.05 * asp)]
        side = [(cx + s * 0.25, cy - s * 0.55 * asp), (cx + s, cy - s * 0.35 * asp), (cx + s, cy + s * 1.0 * asp),
                (cx + s * 0.25, cy + s * 0.9 * asp)]
        top = [f[0], f[1], (cx + s, cy - s * 0.35 * asp), (cx - s * 0.25, cy - s * 0.25 * asp)]
        self.poly_fill(f, (8, 8, 10))
        self.poly_fill(side, (16, 16, 20))
        self.poly_fill(top, (24, 24, 28))
        for poly in (f, side, top):
            self.polyline(poly, color, 1.6, 200, closed=True)
        band = 0.28
        self.polyline([(_lerp(f[0][0], f[3][0], band), _lerp(f[0][1], f[3][1], band)),
                       (_lerp(f[1][0], f[2][0], band), _lerp(f[1][1], f[2][1], band)),
                       (_lerp(side[1][0], side[2][0], band), _lerp(side[1][1], side[2][1], band))], "line", 5, 255)

    def door(self, cx, base, w, h, open_frac=0.6, light="glow"):
        out = self.ogee_arch(cx, base, w, h, "line", 2.6, fill="fill")
        inner = self.ogee_arch(cx, base, w * 0.82, h * 0.9, "line2", 1.4, light=light, lalpha=150)
        # svjetlo koje se prosipa po podu
        self.light_fill([(cx - w * 0.41, base), (cx + w * 0.41, base), (cx + w * 1.6, 1.0), (cx - w * 1.6, 1.0)],
                        light, 50)
        # otvorena krila
        ow = w * 0.41 * open_frac
        self.poly_fill([(cx - w * 0.41, base), (cx - w * 0.41 - ow, base + 0.02), (cx - w * 0.41 - ow, base - h * 0.62),
                        (cx - w * 0.41, base - h * 0.56)], "fill2", outline="line2", width=1.2)
        self.poly_fill([(cx + w * 0.41, base), (cx + w * 0.41 + ow, base + 0.02), (cx + w * 0.41 + ow, base - h * 0.62),
                        (cx + w * 0.41, base - h * 0.56)], "fill2", outline="line2", width=1.2)
        return out

    def wall(self, x0, x1, y0, y1, bricks=True, crenel=False, color="line2"):
        self.poly_fill([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], "fill2", outline="line", width=1.6)
        if bricks:
            rows = 8
            for r in range(rows):
                y = _lerp(y0, y1, r / rows)
                self.polyline([(x0, y), (x1, y)], color, 0.8, 90)
                off = 0.5 * (r % 2)
                n = 14
                for i in range(n):
                    x = _lerp(x0, x1, (i + off) / n)
                    if x0 < x < x1:
                        self.polyline([(x, y), (x, _lerp(y0, y1, (r + 1) / rows))], color, 0.8, 90)
        if crenel:
            n = 16
            for i in range(n):
                if i % 2 == 0:
                    a, b = _lerp(x0, x1, i / n), _lerp(x0, x1, (i + 1) / n)
                    self.poly_fill([(a, y0), (a, y0 - 0.03), (b, y0 - 0.03), (b, y0)], "fill2", outline="line", width=1.4)

    def column(self, x, base, h, w=0.02, broken=0.0):
        top = base - h * (1 - broken)
        self.poly_fill([(x - w / 2, base), (x - w / 2, top), (x + w / 2, top), (x + w / 2, base)], "fill2",
                       outline="line", width=1.4)
        for i in range(1, 4):
            xx = x - w / 2 + w * i / 4
            self.polyline([(xx, base), (xx, top)], "line2", 0.7, 110)
        self.poly_fill([(x - w * 0.8, base), (x + w * 0.8, base), (x + w * 0.7, base - 0.015), (x - w * 0.7, base - 0.015)],
                       "fill2", outline="line", width=1.2)
        if not broken:
            self.poly_fill([(x - w * 0.8, top), (x + w * 0.8, top), (x + w * 0.7, top + 0.015), (x - w * 0.7, top + 0.015)],
                           "fill2", outline="line", width=1.2)

    # ---------- priroda ----------
    def palm(self, x, base, h, seed=0, lean=0.03):
        rng = random.Random(seed)
        trunk = [(x + lean * math.sin(t * 1.6) * t, base - h * t) for t in np.linspace(0, 1, 30)]
        for i in range(0, 29, 2):
            px_, py_ = trunk[i]
            self.polyline([(px_ - 0.006, py_), (px_ + 0.006, py_ - 0.004)], "line2", 1.0, 160)
        self.polyline([(a - 0.004, b) for a, b in trunk], "line", 1.8)
        self.polyline([(a + 0.004, b) for a, b in trunk], "line", 1.8)
        tx, ty = trunk[-1]
        asp = self.w / self.h
        for k in range(9):
            ang = math.radians(-180 + k * 22.5 + rng.uniform(-6, 6))
            L = h * rng.uniform(0.32, 0.45)
            fr = []
            for t in np.linspace(0, 1, 18):
                droop = 0.35 * t * t * L * asp
                fr.append((tx + L * t * math.cos(ang), ty + L * t * math.sin(ang) * asp * 0.6 + droop))
            self.polyline(fr, "line", 1.6)
            for j in range(3, 17):
                fx, fy = fr[j]
                ln = 0.012 * (1 - j / 18) + 0.004
                self.polyline([(fx, fy), (fx + ln * math.cos(ang + 1.2), fy + ln * asp * 0.8)], "line2", 1.0, 170)
                self.polyline([(fx, fy), (fx + ln * math.cos(ang - 1.2), fy + ln * asp * 0.8)], "line2", 1.0, 170)
        for d in range(7):
            self.circle(tx + rng.uniform(-0.008, 0.008), ty + 0.012 + rng.uniform(0, 0.02), 0.0028, None,
                        fill="line2", falpha=230)

    def tree(self, x, base, h, depth=8, seed=0, spread=26, leaves=True, color="line"):
        rng = random.Random(seed)
        asp = self.w / self.h

        def br(x0, y0, ang, L, d):
            x1 = x0 + L * math.cos(math.radians(ang)) / asp
            y1 = y0 - L * math.sin(math.radians(ang))
            self.polyline([(x0, y0), (x1, y1)], color, max(0.6, d * 0.45), 230)
            if d <= 1:
                if leaves:
                    self.circle(x1, y1, 0.0012 + rng.random() * 0.0016, None, fill="line2", falpha=150)
                return
            for s in (-1, 1):
                br(x1, y1, ang + s * rng.uniform(spread * 0.6, spread * 1.2), L * rng.uniform(0.68, 0.8), d - 1)
            if rng.random() < 0.3:
                br(x1, y1, ang + rng.uniform(-8, 8), L * 0.7, d - 1)

        br(x, base, 90, h * 0.28, depth)

    def roots(self, x, base, depth=0.18, n=7, seed=0):
        rng = random.Random(seed)
        for i in range(n):
            ang = math.radians(200 + 140 * i / (n - 1))
            pts, cx, cy = [], x, base
            for t in range(20):
                ang += rng.uniform(-0.15, 0.15)
                cx += 0.006 * math.cos(ang)
                cy -= 0.006 * math.sin(ang) * 1.6
                pts.append((cx, cy))
            self.polyline([(x, base)] + pts, "line2", 1.2, 150)

    def flames(self, cx, base, w, h, n=5, seed=0, color="line"):
        rng = random.Random(seed)
        for k in range(n):
            ww = w * (1 - k / n * 0.6)
            hh = h * (1 - k / n * 0.5) * rng.uniform(0.85, 1.1)
            off = rng.uniform(-w * 0.1, w * 0.1)
            pts = []
            for t in np.linspace(0, 1, 40):
                y = base - hh * t
                xw = ww / 2 * math.sin(math.pi * (1 - t) ** 0.8) * (1 - t * 0.2)
                wig = 0.01 * math.sin(t * 14 + k) * t
                pts.append((cx + off + xw + wig, y))
            left = [(2 * (cx + off) - x + 2 * (0.01 * math.sin(i)), y) for i, (x, y) in enumerate(pts)]
            poly = left[::-1] + pts
            self.light_fill(poly, "glow", 40 + 25 * k)
            self.polyline(poly, color if k == 0 else "line2", 1.4, 200)

    def smoke(self, cx, cy, spread=0.4, n=40, seed=0, alpha=50):
        rng = random.Random(seed)
        lay = Image.new("RGBA", (self.w, self.h), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        for _ in range(n):
            x = cx + rng.gauss(0, spread * 0.5)
            y = cy + rng.gauss(0, spread * 0.25)
            r = rng.uniform(0.03, 0.12) * self.w
            X, Y = self.P(x, y)
            d.ellipse([X - r, Y - r * 0.6, X + r, Y + r * 0.6], fill=self.c("line2", alpha))
        lay = lay.filter(ImageFilter.GaussianBlur(30 * self.S))
        self.fill = Image.alpha_composite(self.fill, lay)
        self.df = ImageDraw.Draw(self.fill)

    def lightning(self, x0, y0, y1, seed=0, branches=3, width=2.4):
        rng = random.Random(seed)

        def bolt(x, y, ye, w, br):
            pts = [(x, y)]
            while y < ye:
                y += rng.uniform(0.02, 0.05)
                x += rng.uniform(-0.025, 0.025)
                pts.append((x, min(y, ye)))
                if br > 0 and rng.random() < 0.18:
                    bolt(x, y, y + (ye - y) * 0.5, w * 0.55, br - 1)
            self.polyline(pts, "line", w)

        bolt(x0, y0, y1, width, branches)

    def clouds(self, y=0.2, n=6, seed=0, color="fill2", alpha=230):
        rng = random.Random(seed)
        for i in range(n):
            cx = rng.uniform(-0.1, 1.1)
            cy = y + rng.uniform(-0.06, 0.06)
            for j in range(6):
                r = rng.uniform(0.04, 0.09)
                self.circle(cx + (j - 3) * 0.045, cy + rng.uniform(-0.02, 0.02), r, None, fill=color, falpha=alpha,
                            layer="fill")
            self.arc(cx, cy + 0.01, 0.16, 0.05, 200, 340, "line2", 1.0, 90)

    def rain(self, n=220, angle=12, seed=0, alpha=110, y0=0.25):
        rng = random.Random(seed)
        for _ in range(n):
            x, y = rng.uniform(-0.1, 1.1), rng.uniform(y0, 1)
            L = rng.uniform(0.02, 0.05)
            self.polyline([(x, y), (x - L * math.tan(math.radians(angle)) * 0.56, y + L)], "line2", 0.9, alpha)

    def particles(self, n=400, seed=0, region=(0, 0, 1, 1), size=(0.6, 2.2), color="line2", alpha=(60, 220), flow=None):
        rng = random.Random(seed)
        x0, y0, x1, y1 = region
        for _ in range(n):
            x, y = rng.uniform(x0, x1), rng.uniform(y0, y1)
            if flow:
                L = rng.uniform(0.005, 0.03)
                a = flow(x, y)
                self.polyline([(x, y), (x + L * math.cos(a), y + L * math.sin(a))], color, rng.uniform(*size) * 0.6,
                              rng.randint(*alpha))
            else:
                r = rng.uniform(*size) * self.S
                X, Y = self.P(x, y)
                self.dl.ellipse([X - r, Y - r, X + r, Y + r], fill=self.c(color, rng.randint(*alpha)))

    def flow_lines(self, n=60, seed=0, field=None, length=120, color="line2", alpha=110, step=0.004, region=(0, 0, 1, 1)):
        rng = random.Random(seed)
        field = field or (lambda x, y: math.sin(y * 6) * 0.6)
        for _ in range(n):
            x, y = rng.uniform(region[0], region[2]), rng.uniform(region[1], region[3])
            pts = [(x, y)]
            for _ in range(length):
                a = field(x, y)
                x += step * math.cos(a)
                y += step * math.sin(a) * 1.7
                pts.append((x, y))
            self.polyline(pts, color, 1.0, alpha)

    # ---------- geometrija i objekti ----------
    def web(self, cx, cy, r, spokes=14, rings=11, seed=0):
        rng = random.Random(seed)
        asp = self.w / self.h
        angs = [2 * math.pi * i / spokes + rng.uniform(-0.08, 0.08) for i in range(spokes)]
        for a in angs:
            self.polyline([(cx, cy), (cx + r * math.cos(a), cy + r * math.sin(a) * asp)], "line", 1.2, 220)
        for k in range(1, rings + 1):
            rr = r * (k / rings) ** 1.1
            pts = []
            for a in angs + [angs[0]]:
                sag = 0.92
                pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a) * asp))
            seg = []
            for i in range(len(pts) - 1):
                (x0, y0), (x1, y1) = pts[i], pts[i + 1]
                mx, my = (x0 + x1) / 2, (y0 + y1) / 2
                mx, my = cx + (mx - cx) * sag, cy + (my - cy) * sag
                seg += [(x0, y0), (mx, my)]
            seg.append(pts[-1])
            self.polyline(self._smooth(seg, 3), "line2", 1.0, 200)
        # kapi rose
        for _ in range(40):
            a = rng.choice(angs)
            rr = r * rng.random()
            self.circle(cx + rr * math.cos(a), cy + rr * math.sin(a) * asp, 0.0018, None, fill="star", falpha=230)

    def honeycomb(self, region=(0, 0, 1, 1), size=0.045, seed=0, fill_prob=0.25):
        rng = random.Random(seed)
        asp = self.w / self.h
        x0, y0, x1, y1 = region
        dx = size * 1.5
        dy = size * math.sqrt(3) / 2 * asp
        j = 0
        y = y0
        while y < y1 + dy:
            x = x0 + (dx / 2 if j % 2 else 0)
            while x < x1 + dx:
                hexp = [(x + size * math.cos(math.radians(60 * k)) * 0.98,
                         y + size * math.sin(math.radians(60 * k)) * asp * 0.98) for k in range(6)]
                if rng.random() < fill_prob:
                    self.light_fill(hexp, "glow", rng.randint(60, 160))
                self.polyline(hexp, "line", 1.4, 210, closed=True)
                x += dx * 2 / 1.0
            y += dy
            j += 1

    def orbits(self, cx, cy, n=6, r0=0.06, dr=0.05, tilt=0.35, seed=0):
        rng = random.Random(seed)
        asp = self.w / self.h
        for i in range(n):
            r = r0 + dr * i
            self.arc(cx, cy, r, r * tilt * asp, 0, 360, "line2", 1.0, 150)
            a = rng.uniform(0, 2 * math.pi)
            px_, py_ = cx + r * math.cos(a), cy + r * tilt * asp * math.sin(a)
            self.circle(px_, py_, 0.004 + 0.003 * rng.random(), "line", 1.2, fill="glow", falpha=220)

    def girih(self, size=0.08, alpha=None, color="line2"):
        """suptilni preklop: 8-krake islamske zvijezde u mreži"""
        a = alpha if alpha is not None else self.pattern_alpha
        if a <= 0:
            return
        asp = self.w / self.h
        lay = Image.new("RGBA", (self.w, self.h), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        col = self.c(color, a)
        y = 0
        while y < 1 + size:
            x = 0
            while x < 1 + size:
                for rot in (0, 45):
                    pts = []
                    for k in range(4):
                        ang = math.radians(rot + 90 * k)
                        pts.append(self.P(x + size * 0.5 * math.cos(ang), y + size * 0.5 * math.sin(ang) * asp))
                    d.line(pts + [pts[0]], fill=col, width=self.px(0.8))
                x += size
            y += size / asp
        self.line = Image.alpha_composite(lay, self.line)
        self.dl = ImageDraw.Draw(self.line)

    def lamp(self, cx, cy, s):
        asp = self.w / self.h
        # staklo
        glass = [(cx + s * 0.55 * math.cos(math.radians(a)), cy + s * 0.55 * math.sin(math.radians(a)) * asp)
                 for a in range(0, 361, 6)]
        self.light_fill(glass, "glow", 170)
        self.polyline(glass, "line", 2.0)
        self.polyline([(cx - s * 0.25, cy - s * 0.5 * asp), (cx - s * 0.18, cy - s * 0.95 * asp),
                       (cx + s * 0.18, cy - s * 0.95 * asp), (cx + s * 0.25, cy - s * 0.5 * asp)], "line", 2.0)
        self.polyline([(cx, cy - s * 0.95 * asp), (cx, cy - s * 2.2 * asp)], "line2", 1.2)
        self.polyline([(cx - s * 0.35, cy + s * 0.55 * asp), (cx + s * 0.35, cy + s * 0.55 * asp)], "line", 2.0)
        self.flames(cx, cy + s * 0.1 * asp, s * 0.25, s * 0.45 * asp, n=3)
        self.circle(cx, cy, s * 1.6, None, fill="glow", falpha=35)

    def scales(self, cx, cy, s, tilt=0.0):
        asp = self.w / self.h
        self.polyline([(cx, cy + s * 1.5 * asp), (cx, cy - s * 0.2 * asp)], "line", 2.4)
        self.polyline([(cx - s * 0.4, cy + s * 1.5 * asp), (cx + s * 0.4, cy + s * 1.5 * asp)], "line", 2.4)
        lx, ly = cx - s, cy + tilt * s
        rx, ry = cx + s, cy - tilt * s
        self.polyline([(lx, ly), (rx, ry)], "line", 2.4)
        self.circle(cx, cy - s * 0.25 * asp, s * 0.06, "line", 2.0)
        for px_, py_ in ((lx, ly), (rx, ry)):
            self.polyline([(px_, py_), (px_ - s * 0.35, py_ + s * 0.8 * asp)], "line2", 1.2)
            self.polyline([(px_, py_), (px_ + s * 0.35, py_ + s * 0.8 * asp)], "line2", 1.2)
            self.arc(px_, py_ + s * 0.8 * asp, s * 0.38, s * 0.12 * asp, 0, 180, "line", 2.2)
            self.light_fill([(px_ - s * 0.38, py_ + s * 0.8 * asp), (px_ + s * 0.38, py_ + s * 0.8 * asp),
                             (px_, py_ + s * 0.92 * asp)], "glow", 90)

    def hourglass(self, cx, cy, s, sand=0.6):
        asp = self.w / self.h
        t, b = cy - s * asp, cy + s * asp
        left = [(cx - s * 0.55, t), (cx - s * 0.5, t + s * 0.2 * asp), (cx - s * 0.06, cy), (cx - s * 0.5, b - s * 0.2 * asp),
                (cx - s * 0.55, b)]
        right = [(2 * cx - x, y) for x, y in left]
        self.polyline(left, "line", 2.2)
        self.polyline(right, "line", 2.2)
        for y in (t, b):
            self.polyline([(cx - s * 0.7, y), (cx + s * 0.7, y)], "line", 3.0)
        top_sand = [(cx - s * 0.42 * (1 - sand) - 0.005, cy - s * asp * 0.75 * (1 - sand)), (cx + s * 0.42 * (1 - sand) + 0.005,
                    cy - s * asp * 0.75 * (1 - sand)), (cx, cy - s * 0.05 * asp)]
        self.light_fill(top_sand, "glow", 190)
        self.light_fill([(cx - s * 0.48, b - s * 0.02 * asp), (cx + s * 0.48, b - s * 0.02 * asp),
                         (cx, b - s * 0.55 * sand * asp)], "glow", 190)
        self.polyline([(cx, cy), (cx, b - s * 0.5 * sand * asp)], "glow", 1.2, 200)

    def scroll(self, cx, cy, w, h, lines=9, seed=0):
        rng = random.Random(seed)
        self.poly_fill([(cx - w / 2, cy - h / 2), (cx + w / 2, cy - h / 2), (cx + w / 2, cy + h / 2), (cx - w / 2, cy + h / 2)],
                       "fill2", outline="line", width=1.8)
        for x in (cx - w / 2, cx + w / 2):
            self.poly_fill([(x - 0.012, cy - h / 2 - 0.02), (x + 0.012, cy - h / 2 - 0.02), (x + 0.012, cy + h / 2 + 0.02),
                            (x - 0.012, cy + h / 2 + 0.02)], "fill", outline="line", width=1.8)
        for i in range(lines):
            y = cy - h / 2 + h * (i + 1) / (lines + 1)
            L = w * rng.uniform(0.55, 0.8)
            self.polyline([(cx + w * 0.4 - L, y), (cx + w * 0.4, y)], "line2", 1.4, 180)
            for d in range(rng.randint(2, 5)):
                xx = cx + w * 0.4 - rng.random() * L
                self.circle(xx, y - 0.008, 0.0016, None, fill="line2", falpha=180)

    def quill(self, x0, y0, x1, y1):
        self.polyline([(x0, y0), (x1, y1)], "line", 2.2)
        dx, dy = x1 - x0, y1 - y0
        n = 26
        for i in range(4, n):
            t = i / n
            px_, py_ = x0 + dx * t, y0 + dy * t
            L = 0.05 * math.sin(math.pi * (t - 0.12) / 0.88) + 0.004
            self.polyline([(px_, py_), (px_ - L * 0.8, py_ + L * 0.9 + 0.02 * t)], "line2", 1.0, 170)
            self.polyline([(px_, py_), (px_ + L * 0.6, py_ + L * 1.1 + 0.02 * t)], "line2", 1.0, 170)
        self.light_fill([(x0, y0), (x0 + 0.004, y0 - 0.02), (x0 - 0.004, y0 - 0.02)], "glow", 230)

    def ship(self, cx, base, w, ark=True):
        asp = self.w / self.h
        hull = [(cx - w / 2, base - 0.06), (cx - w * 0.38, base), (cx + w * 0.38, base), (cx + w / 2, base - 0.06)]
        self.poly_fill(hull + [(cx + w * 0.45, base - 0.07), (cx - w * 0.45, base - 0.07)], "fill2", outline="line", width=2)
        for i in range(1, 4):
            y = base - 0.015 * i
            self.polyline([(cx - w * (0.38 + 0.03 * i), y), (cx + w * (0.38 + 0.03 * i), y)], "line2", 0.9, 140)
        if ark:
            hx0, hx1 = cx - w * 0.28, cx + w * 0.22
            self.poly_fill([(hx0, base - 0.07), (hx0, base - 0.15), (hx1, base - 0.15), (hx1, base - 0.07)], "fill2",
                           outline="line", width=1.8)
            self.poly_fill([(hx0 - 0.02, base - 0.15), ((hx0 + hx1) / 2, base - 0.21), (hx1 + 0.02, base - 0.15)], "fill2",
                           outline="line", width=1.8)
            for k in range(4):
                wx = _lerp(hx0 + 0.02, hx1 - 0.02, k / 3)
                self.light_fill([(wx - 0.008, base - 0.12), (wx + 0.008, base - 0.12), (wx + 0.008, base - 0.105),
                                 (wx - 0.008, base - 0.105)], "glow", 220)
        else:
            self.polyline([(cx, base - 0.07), (cx, base - 0.32)], "line", 2)
            self.light_fill([(cx + 0.004, base - 0.3), (cx + w * 0.3, base - 0.1), (cx + 0.004, base - 0.1)], "glow", 70)
            self.polyline([(cx + 0.004, base - 0.3), (cx + w * 0.3, base - 0.1), (cx + 0.004, base - 0.1)], "line", 1.6)

    def crack(self, x0, y0, length=0.4, seed=0, ang=0.0, branches=4):
        rng = random.Random(seed)

        def go(x, y, a, L, br, w):
            pts = [(x, y)]
            steps = int(L / 0.012)
            for _ in range(steps):
                a += rng.uniform(-0.5, 0.5)
                x += 0.012 * math.cos(a)
                y += 0.012 * math.sin(a) * 1.7
                pts.append((x, y))
                if br > 0 and rng.random() < 0.12:
                    go(x, y, a + rng.choice([-1, 1]) * rng.uniform(0.5, 1.1), L * 0.4, br - 1, w * 0.6)
            self.polyline(pts, "line", w)

        go(x0, y0, ang, length, branches, 2.2)

    def blueprint_grid(self, step=0.025):
        asp = self.w / self.h
        i = 0
        x = 0
        while x <= 1.0001:
            self.polyline([(x, 0), (x, 1)], "line2", 0.6 if i % 4 else 1.0, 40 if i % 4 else 80)
            x += step
            i += 1
        i = 0
        y = 0
        while y <= 1.0001:
            self.polyline([(0, y), (1, y)], "line2", 0.6 if i % 4 else 1.0, 40 if i % 4 else 80)
            y += step * asp
            i += 1

    def dimension(self, a, b, label, font, off=0.03, vertical=False):
        (x0, y0), (x1, y1) = a, b
        if vertical:
            x = x0 - off
            self.polyline([(x, y0), (x, y1)], "line2", 1.0, 200)
            for y in (y0, y1):
                self.polyline([(x - 0.008, y), (x + 0.008, y)], "line2", 1.0, 200)
            self.text((x - 0.012, (y0 + y1) / 2), label, font, "line2", 220, anchor="rm")
        else:
            y = y0 + off
            self.polyline([(x0, y), (x1, y)], "line2", 1.0, 200)
            for x in (x0, x1):
                self.polyline([(x, y - 0.012), (x, y + 0.012)], "line2", 1.0, 200)
            self.text(((x0 + x1) / 2, y + 0.022), label, font, "line2", 220)

    def shape(self, outline, box, color="line", width=2.4, fill=None):
        """crtež iz normaliziranih točaka (0..1) unutar box=(x,y,w,h)"""
        bx, by, bw, bh = box
        pts = [(bx + x * bw, by + y * bh) for x, y in outline]
        if fill:
            self.poly_fill(pts, fill, 255)
        self.polyline(pts, color, width)
        return pts

    # ---------- završni sloj ----------
    def finish(self, glow=0.9, vignette=0.55, grain=6, hires=False):
        """hires=True vraća sliku u punoj (supersampled) rezoluciji, npr. 3840x2160 za pokrete kamere"""
        g = self.line.filter(ImageFilter.GaussianBlur(14 * self.S))
        g2 = self.line.filter(ImageFilter.GaussianBlur(4 * self.S))
        img = self.base.convert("RGBA")
        img = Image.alpha_composite(img, self.fill)
        rgb = np.asarray(img, float)[..., :3]
        for layer, k in ((g, glow), (g2, glow * 0.6)):
            arr = np.asarray(layer, float)
            a = arr[..., 3:4] / 255.0
            rgb = rgb + arr[..., :3] * a * k  # aditivni sjaj
        img = Image.fromarray(rgb.clip(0, 255).astype(np.uint8), "RGB").convert("RGBA")
        img = Image.alpha_composite(img, self.line).convert("RGB")
        if not hires:
            img = img.resize((self.W, self.H), Image.LANCZOS)
        OW, OH = img.size
        arr = np.asarray(img, float)
        yy, xx = np.mgrid[0:OH, 0:OW]
        d = np.sqrt(((xx - OW / 2) / (OW / 2)) ** 2 + ((yy - OH / 2) / (OH / 2)) ** 2)
        arr *= (1 - vignette * np.clip(d - 0.55, 0, 1) ** 1.5)[..., None]
        if grain:
            arr += self.np_rng.normal(0, grain, arr.shape[:2])[..., None]
        return Image.fromarray(arr.clip(0, 255).astype(np.uint8), "RGB")
