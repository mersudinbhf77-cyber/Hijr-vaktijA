# -*- coding: utf-8 -*-
"""
Scene za svaku suru. Svaka funkcija prima Canvas `c` i kontekst `k` (fontovi, podaci o suri).
Pravilo: bez ljudskih likova i lica. Životinje (krava, slon) samo kao tehnički nacrt
bez očiju i crta lica – a uz --no-animals se zamjenjuju simboličnim motivom.
"""
import math
import random

SCENES = {}


def scene(name):
    def deco(f):
        SCENES[name] = f
        return f
    return deco


# ---------------- nebo / svjetlo ----------------
@scene("gate")
def _gate(c, k):
    c.horizon_glow(0.5, 0.62, 0.7, 0.6)
    c.stars(140, 0.5)
    c.rays(0.5, 0.55, 48, 1.3, alpha=18)
    c.door(0.5, 0.86, 0.26, 0.62, open_frac=0.8)
    c.polyline([(0, 0.86), (1, 0.86)], "line2", 1.2, 160)
    for i in range(7):  # sedam ajeta – sedam stepenica svjetla
        y = 0.86 + i * 0.018
        w = 0.14 + i * 0.03
        c.polyline([(0.5 - w, y), (0.5 + w, y)], "line2", 1.0, 200 - i * 20)


@scene("dawn")
def _dawn(c, k):
    c.horizon_glow(0.5, 0.78, 0.8, 0.8)
    c.stars(120, 0.35)
    c.rays(0.5, 0.78, 60, 1.4, alpha=16, spread=(180, 360))
    c.arc(0.5, 0.78, 0.12, 0.2, 180, 360, "line", 2.6)
    c.mountains(0.82, 0.12, 3, seed=k["n"])
    for i in range(10):  # deset noći
        c.circle(0.3 + i * 0.044, 0.18, 0.004, "line2", 1.0, fill="star", falpha=200 - i * 12)


@scene("daybreak")
def _daybreak(c, k):
    c.horizon_glow(0.5, 0.7, 0.6, 0.9)
    c.stars(200, 0.5)
    for i in range(6):
        c.arc(0.5, 0.7, 0.08 + i * 0.07, (0.08 + i * 0.07) * 1.2, 180, 360, "line" if i == 0 else "line2", 2 - i * 0.2, 230 - i * 30)
    c.light_fill([(0, 0.7), (1, 0.7), (1, 1), (0, 1)], "fill", 255)
    c.polyline([(0, 0.7), (1, 0.7)], "line", 2.0)
    c.waves(0.74, 6, 0.006, seed=3, fill=False)


@scene("sun")
def _sun(c, k):
    c.horizon_glow(0.5, 0.45, 0.7, 0.7)
    c.sun(0.5, 0.42, 0.08, 32, 0.07)
    c.circle(0.2, 0.22, 0.03, "line2", 1.5)  # mjesec koji ga slijedi
    c.moon(0.2, 0.22, 0.03, 0.4, "line2")
    c.dunes(0.78, 3, seed=7)


@scene("night")
def _night(c, k):
    c.stars(420, 0.9)
    c.moon(0.7, 0.25, 0.05, 0.38)
    c.mountains(0.85, 0.18, 4, seed=92, peaky=False)
    c.horizon_glow(0.7, 0.25, 0.3, 0.35)


@scene("morning_light")
def _morning(c, k):
    c.horizon_glow(0.75, 0.3, 0.9, 0.9)
    c.rays(0.75, 0.3, 50, 1.6, alpha=20)
    c.sun(0.75, 0.3, 0.05, 16, 0.04)
    c.tree(0.32, 0.9, 0.55, depth=8, seed=93)
    c.polyline([(0, 0.9), (1, 0.9)], "line2", 1.4)


@scene("opening_light")
def _opening(c, k):
    c.stars(150, 0.6)
    for i in range(14):
        r = 0.02 + i * 0.03
        c.arc(0.5, 0.5, r, r * 1.6, 0, 360, "line" if i < 2 else "line2", 2 - i * 0.1, 240 - i * 15)
    c.circle(0.5, 0.5, 0.025, None, fill="glow", falpha=240)
    c.rays(0.5, 0.5, 40, 0.9, alpha=20)


@scene("rising_light")
def _rising(c, k):
    c.horizon_glow(0.5, 0.95, 0.9, 0.9)
    c.rays(0.5, 1.0, 40, 1.4, alpha=22, spread=(200, 340))
    for i in range(9):  # nabori ogrtača kao apstraktni valovi
        c.arc(0.5, 1.05, 0.15 + i * 0.06, 0.25 + i * 0.07, 180, 360, "line2", 1.2, 200 - i * 18)
    c.stars(100, 0.3)


# ---------------- noćno nebo / kosmos ----------------
@scene("orbits")
def _orbits(c, k):
    c.stars(380, 1.0)
    c.sun(0.5, 0.5, 0.035, 20, 0.03)
    c.orbits(0.5, 0.5, 8, 0.06, 0.045, 0.32, seed=21)


@scene("seven_heavens")
def _seven(c, k):
    c.stars(300, 1.0)
    for i in range(7):
        r = 0.08 + i * 0.06
        c.arc(0.5, 0.95, r * 1.8, r * 1.9, 180, 360, "line" if i == 6 else "line2", 1.2 + i * 0.15, 120 + i * 18)
        for j in range(5 + i * 2):
            a = math.radians(185 + (170 / (4 + i * 2)) * j)
            c.circle(0.5 + r * 1.8 * math.cos(a), 0.95 + r * 1.9 * math.sin(a), 0.003, None, fill="star", falpha=230)
    c.horizon_glow(0.5, 0.95, 0.5, 0.5)


@scene("constellations")
def _const(c, k):
    c.stars(350, 1.0)
    rng = random.Random(85)
    for g in range(12):  # 12 burudža
        cx, cy = 0.1 + (g % 6) * 0.16, 0.25 + (g // 6) * 0.4
        pts = [(cx + rng.uniform(-0.06, 0.06), cy + rng.uniform(-0.1, 0.1)) for _ in range(5)]
        c.polyline(pts, "line2", 1.0, 150)
        for p in pts:
            c.circle(*p, 0.004, "line", 1.2, fill="star", falpha=255)


@scene("falling_star")
def _falling(c, k):
    c.stars(320, 1.0)
    c.polyline([(0.85, 0.1), (0.35, 0.62)], "line", 2.4)
    c.light_fill([(0.85, 0.1), (0.36, 0.6), (0.34, 0.63)], "glow", 160)
    c.circle(0.35, 0.62, 0.008, None, fill="star", falpha=255)
    c.circle(0.35, 0.62, 0.03, None, fill="glow", falpha=90)
    c.mountains(0.88, 0.1, 2, seed=53)


@scene("split_moon")
def _split(c, k):
    c.stars(300, 1.0)
    c.horizon_glow(0.5, 0.35, 0.4, 0.4)
    c.circle(0.44, 0.35, 0.07, "line", 2.0, fill="star", falpha=230)
    c.circle(0.56, 0.35, 0.07, "line", 2.0, fill="star", falpha=230)
    c.light_fill([(0.5, 0.0), (0.52, 0.0), (0.51, 1.0), (0.49, 1.0)], "fill", 255)
    c.mountains(0.85, 0.16, 3, seed=54)


@scene("meteors")
def _meteors(c, k):
    c.stars(380, 1.0)
    rng = random.Random(72)
    for _ in range(14):
        x, y = rng.uniform(0.1, 1.0), rng.uniform(0.0, 0.5)
        L = rng.uniform(0.08, 0.2)
        c.polyline([(x, y), (x - L, y + L * 0.9)], "line", 1.6, 220)
        c.circle(x - L, y + L * 0.9, 0.003, None, fill="star", falpha=255)
    # plavi bezdimni plamen
    c.flames(0.5, 0.95, 0.12, 0.3, n=5, seed=72, color="line2")


@scene("comets")
def _comets(c, k):
    c.stars(300, 1.0)
    for i in range(5):
        y = 0.15 + i * 0.13
        c.arc(1.1, y + 0.6, 1.0, 0.6, 200, 250, "line2" if i else "line", 1.4, 200)
        c.circle(1.1 + math.cos(math.radians(250)) * 1.0, y + 0.6 + math.sin(math.radians(250)) * 0.6, 0.006, None,
                 fill="star", falpha=255)


@scene("piercing_star")
def _piercing(c, k):
    c.stars(260, 1.0)
    c.horizon_glow(0.5, 0.35, 0.35, 0.7)
    for a in range(0, 360, 45):
        L = 0.4 if a % 90 == 0 else 0.15
        c.polyline([(0.5, 0.35), (0.5 + L * math.cos(math.radians(a)) * 0.56, 0.35 + L * math.sin(math.radians(a)))], "line", 2.0)
    c.circle(0.5, 0.35, 0.012, None, fill="star", falpha=255)
    c.mountains(0.88, 0.1, 2, seed=86, peaky=False)


@scene("eclipse")
def _eclipse(c, k):
    c.stars(250, 1.0)
    c.circle(0.5, 0.45, 0.11, None, fill="glow", falpha=120)
    c.circle(0.5, 0.45, 0.09, "line", 3.0, fill="glow", falpha=230)
    c.circle(0.515, 0.45, 0.088, None, fill=(4, 4, 6), falpha=255)
    c.rays(0.5, 0.45, 72, 0.5, alpha=20)


@scene("folded_sun")
def _folded(c, k):
    c.stars(260, 1.0)
    for i in range(8):
        r = 0.12 - i * 0.012
        c.arc(0.5, 0.42, r, r * 1.78, 20 * i, 20 * i + 300, "line" if i < 3 else "line2", 2.4 - i * 0.2, 240 - i * 20)
    c.circle(0.5, 0.42, 0.02, None, fill="glow", falpha=200)
    rng = random.Random(81)
    for _ in range(20):  # zvijezde koje padaju
        x, y = rng.uniform(0, 1), rng.uniform(0, 0.8)
        c.polyline([(x, y), (x + 0.005, y + 0.05)], "line2", 1.2, 180)


@scene("sky_cleft")
def _cleft(c, k):
    c.stars(320, 1.0)
    c.crack(0.15, 0.1, 0.9, seed=82, ang=0.6, branches=5)
    c.horizon_glow(0.5, 0.45, 0.5, 0.45)
    c.waves(0.82, 6, 0.01, seed=82)


@scene("twilight_split")
def _twisplit(c, k):
    c.horizon_glow(0.5, 0.85, 0.8, 0.9)
    c.stars(150, 0.4)
    c.crack(0.5, 0.0, 0.6, seed=84, ang=1.5, branches=3)
    c.mountains(0.88, 0.1, 3, seed=84, peaky=False)
    c.moon(0.8, 0.2, 0.025, 0.4)


@scene("cosmic_event")
def _cosmic(c, k):
    c.stars(300, 1.0)
    c.mountains(0.85, 0.3, 2, seed=56)
    c.particles(900, seed=56, region=(0, 0.2, 1, 0.9), color="line2", alpha=(40, 200))
    for i in range(3):  # tri skupine
        c.circle(0.3 + i * 0.2, 0.3, 0.03, "line", 1.6, fill="glow", falpha=60 + i * 50)


# ---------------- zemlja / pejzaži ----------------
@scene("dunes")
def _dunes(c, k):
    c.horizon_glow(0.5, 0.6, 0.7, 0.5)
    c.stars(120, 0.4)
    c.flow_lines(50, seed=46, field=lambda x, y: -0.2 + math.sin(x * 4) * 0.2, region=(0, 0.2, 1, 0.6), alpha=70)
    c.dunes(0.62, 5, seed=46, amp=0.09)


@scene("dunes_stars")
def _dstars(c, k):
    c.stars(400, 0.7)
    c.dunes(0.72, 4, seed=8)
    for x in (0.3, 0.55, 0.72):  # bunari Bedra
        c.arc(x, 0.82, 0.02, 0.008, 0, 360, "line", 1.6)
    c.horizon_glow(0.5, 0.7, 0.5, 0.3)


@scene("desert_stars")
def _desstars(c, k):
    c.stars(500, 0.9)
    c.flow_lines(30, seed=45, field=lambda x, y: 0.05, region=(0, 0.6, 1, 0.75), alpha=60)
    c.dunes(0.76, 3, seed=45)


@scene("pasture")
def _pasture(c, k):
    c.horizon_glow(0.6, 0.55, 0.7, 0.6)
    c.stars(80, 0.3)
    c.dunes(0.68, 4, seed=6, amp=0.05)
    rng = random.Random(6)
    for i in range(40):  # klasje
        x = rng.uniform(0.02, 0.98)
        b = 0.95 + rng.uniform(0, 0.04)
        h = rng.uniform(0.08, 0.16)
        c.polyline([(x, b), (x + 0.01, b - h)], "line2", 1.0, 200)
        for j in range(5):
            yy = b - h + j * 0.012
            c.polyline([(x + 0.01, yy), (x + 0.018, yy - 0.01)], "line", 1.0, 200)


@scene("pasture_seasons")
def _seasons(c, k):
    c.horizon_glow(0.5, 0.6, 0.8, 0.5)
    for i in range(60):
        x = i / 60
        t = x
        col = "line" if t < 0.5 else "line2"
        h = 0.18 * (1 - t * 0.7)
        c.polyline([(x, 0.9), (x + 0.01 * (1 + t * 3), 0.9 - h)], col, 1.2, int(230 - t * 140))
    c.polyline([(0, 0.9), (1, 0.9)], "line2", 1.2)
    c.sun(0.25, 0.3, 0.035, 12, 0.03)
    c.moon(0.8, 0.28, 0.03, 0.4)


@scene("mountains_pegs")
def _pegs(c, k):
    c.stars(200, 0.5)
    c.mountains(0.8, 0.35, 3, seed=78)
    rng = random.Random(78)
    for i in range(6):  # 'kočići' – korijeni planina
        x = 0.1 + i * 0.16
        c.polyline([(x, 0.82), (x + rng.uniform(-0.01, 0.01), 0.98)], "line2", 2.0, 180)
        c.polyline([(x - 0.02, 0.82), (x, 0.98), (x + 0.02, 0.82)], "line2", 1.0, 120)
    c.polyline([(0, 0.82), (1, 0.82)], "line", 1.4)


@scene("mountains_echo")
def _echo(c, k):
    c.stars(150, 0.5)
    c.horizon_glow(0.5, 0.6, 0.6, 0.5)
    c.mountains(0.85, 0.35, 4, seed=38)
    for i in range(7):  # jeka tesbiha
        c.arc(0.5, 0.45, 0.04 + i * 0.05, 0.03 + i * 0.04, 200, 340, "line2", 1.2, 200 - i * 25)
    rng = random.Random(38)
    for _ in range(9):  # ptice kao apstraktni potezi
        x, y = rng.uniform(0.2, 0.8), rng.uniform(0.15, 0.4)
        c.polyline([(x - 0.012, y - 0.006), (x, y), (x + 0.012, y - 0.006)], "line", 1.4)


@scene("mount_sinai")
def _sinai(c, k):
    c.stars(260, 0.55)
    c.horizon_glow(0.5, 0.35, 0.5, 0.6)
    c.mountains(0.88, 0.5, 2, seed=52)
    c.rays(0.5, 0.2, 30, 0.8, alpha=24, spread=(60, 120))
    c.scroll(0.82, 0.25, 0.1, 0.12, 5, seed=52)


@scene("strata")
def _strata(c, k):
    c.horizon_glow(0.5, 0.4, 0.6, 0.4)
    cols = ["line", "line2", "fill2", "line", "fill2", "line2"]
    for i in range(12):
        pts = c.ridge(0.4 + i * 0.05, 0.15 - i * 0.008, freq=1.2, seed=35, rough=0.15)
        c.poly_fill(pts + [(1, 1), (0, 1)], "fill" if i % 2 else "fill2")
        c.polyline(pts, cols[i % 6], 1.6, 220)


@scene("four_signs")
def _four(c, k):
    c.stars(250, 0.45)
    for i in range(5):  # nebo podignuto
        c.arc(0.5, 0.55, 0.45 - i * 0.04, 0.45 - i * 0.05, 180, 360, "line2", 1.0, 150 - i * 20)
    c.mountains(0.75, 0.25, 2, seed=88)
    c.dunes(0.86, 2, seed=88, amp=0.02)  # zemlja prostrta


@scene("quake_waves")
def _quake(c, k):
    c.stars(150, 0.5)
    for i in range(14):
        y = 0.4 + i * 0.04
        pts = [(x / 200, y + 0.015 * math.sin(x / 200 * 30 + i) * (1 + i * 0.1)) for x in range(201)]
        c.polyline(pts, "line" if i % 3 == 0 else "line2", 1.4, 220 - i * 10)


@scene("earthquake")
def _earth(c, k):
    c.horizon_glow(0.5, 0.6, 0.6, 0.5)
    c.mountains(0.65, 0.2, 2, seed=99)
    c.poly_fill([(0, 0.65), (1, 0.65), (1, 1), (0, 1)], "fill")
    c.crack(0.0, 0.8, 1.2, seed=99, ang=0.0, branches=6)
    for i in range(6):
        c.arc(0.5, 0.8, 0.05 + i * 0.07, 0.02 + i * 0.03, 0, 360, "line2", 1.0, 160 - i * 20)


@scene("scattered_moths")
def _moths(c, k):
    c.stars(150, 0.5)
    c.particles(700, seed=101, region=(0, 0, 1, 0.75), color="line", alpha=(80, 240), size=(0.8, 2.5))
    for x in (0.2, 0.5, 0.8):  # planine kao šarena vuna
        c.smoke(x, 0.82, 0.15, 18, seed=int(x * 100), alpha=70)
    c.mountains(0.92, 0.12, 2, seed=101, peaky=False)


@scene("sparks_dust")
def _sparks(c, k):
    c.horizon_glow(0.5, 0.85, 0.7, 0.8)
    c.smoke(0.5, 0.75, 0.6, 50, seed=100, alpha=60)
    c.particles(600, seed=100, region=(0, 0.45, 1, 0.95), color="line", alpha=(120, 255),
                flow=lambda x, y: -1.2 + math.sin(x * 9) * 0.4)
    c.dunes(0.9, 2, seed=100, amp=0.03)


# ---------------- voda ----------------
@scene("deep_sea")
def _deep(c, k):
    c.rays(0.5, -0.1, 24, 1.3, alpha=18, spread=(70, 110))
    c.waves(0.12, 5, 0.008, seed=10, fill=False)
    c.particles(400, seed=10, region=(0, 0.2, 1, 1), color="line2", alpha=(30, 140))
    c.circle(0.5, 0.62, 0.05, "line", 2.0, fill="glow", falpha=120)  # svjetlo u tami
    c.circle(0.5, 0.62, 0.12, None, fill="glow", falpha=30)
    for i in range(3):
        c.arc(0.5, 0.62, 0.07 + i * 0.03, 0.12 + i * 0.05, 0, 360, "line2", 1.0, 120 - i * 30)


@scene("two_seas")
def _seas(c, k):
    c.stars(120, 0.35)
    c.horizon_glow(0.5, 0.45, 0.5, 0.5)
    c.poly_fill([(0, 0.55), (0.5, 0.55), (0.5, 1), (0, 1)], "fill2")
    c.poly_fill([(0.5, 0.55), (1, 0.55), (1, 1), (0.5, 1)], "fill")
    c.waves(0.58, 8, 0.01, color="line2", seed=55, fill=False)
    c.polyline([(0.5, 0.55), (0.5, 1)], "line", 3.0)  # berzah
    rng = random.Random(55)
    for _ in range(30):
        x, y = rng.uniform(0.05, 0.95), rng.uniform(0.7, 0.98)
        c.circle(x, y, 0.004, "line", 1.0, fill="star", falpha=230)


@scene("river_basket")
def _basket(c, k):
    c.stars(150, 0.4)
    c.horizon_glow(0.3, 0.5, 0.5, 0.5)
    c.river(0.5, 0.45, 0.45, 1.0, 0.02, 0.7, seed=28)
    c.arc(0.48, 0.72, 0.05, 0.02, 0, 180, "line", 2.4)
    c.polyline([(0.43, 0.72), (0.53, 0.72)], "line", 2.4)
    c.circle(0.48, 0.7, 0.06, None, fill="glow", falpha=50)
    for x in (0.12, 0.85, 0.92):
        c.palm(x, 0.62, 0.22, seed=int(x * 10))


@scene("kawthar_river")
def _kawthar(c, k):
    c.stars(200, 0.5)
    c.horizon_glow(0.5, 0.4, 0.6, 0.6)
    c.river(0.5, 0.5, 0.3, 1.0, 0.01, 0.9, seed=108, falpha=90)
    rng = random.Random(108)
    for _ in range(40):
        x = 0.5 + rng.uniform(-0.3, 0.3)
        y = rng.uniform(0.5, 0.98)
        c.circle(x, y, 0.003, None, fill="star", falpha=200)
    for i in range(10):  # posude kao zvijezde
        a = math.radians(200 + 14 * i)
        c.circle(0.5 + 0.4 * math.cos(a), 0.3 + 0.3 * math.sin(a), 0.005, "line", 1.0, fill="star", falpha=255)


@scene("four_rivers")
def _rivers(c, k):
    c.stars(150, 0.4)
    c.horizon_glow(0.5, 0.35, 0.6, 0.6)
    for i, x in enumerate((0.2, 0.4, 0.6, 0.8)):
        c.river(0.5, x, 0.35, 1.0, 0.008, 0.14, seed=47 + i, falpha=40 + i * 25)
    c.tree(0.08, 0.7, 0.3, 7, seed=47)
    c.tree(0.93, 0.7, 0.3, 7, seed=48)


@scene("ark_flood")
def _ark(c, k):
    c.clouds(0.15, 8, seed=71)
    c.rain(260, 10, seed=71)
    c.waves(0.68, 9, 0.016, seed=71)
    c.ship(0.5, 0.7, 0.42)


@scene("mercy_rain")
def _mercy(c, k):
    c.clouds(0.12, 9, seed=40)
    c.rain(300, 6, seed=40, alpha=90)
    c.horizon_glow(0.5, 0.95, 0.7, 0.6)
    c.pasture = None
    rng = random.Random(40)
    for i in range(50):
        x = rng.uniform(0, 1)
        c.polyline([(x, 0.98), (x + 0.004, 0.98 - rng.uniform(0.03, 0.1))], "line", 1.2, 200)
    c.polyline([(0, 0.98), (1, 0.98)], "line2", 1.2)


# ---------------- vremenske pojave ----------------
@scene("thunder")
def _thunder(c, k):
    c.clouds(0.15, 9, seed=13)
    c.lightning(0.55, 0.2, 0.9, seed=13, branches=4)
    c.lightning(0.25, 0.22, 0.6, seed=14, branches=2, width=1.4)
    c.rain(200, 14, seed=13, alpha=80)
    c.mountains(0.92, 0.1, 2, seed=13)


@scene("storm_wind")
def _storm(c, k):
    c.clouds(0.18, 7, seed=11)
    c.flow_lines(90, seed=11, field=lambda x, y: math.sin(y * 9 + x * 3) * 0.5, region=(-0.1, 0.2, 1.0, 0.85), alpha=120)
    c.mountains(0.88, 0.14, 3, seed=11)


@scene("winds")
def _winds(c, k):
    c.stars(150, 0.6)
    c.flow_lines(140, seed=k["n"], field=lambda x, y: math.sin(x * 5 + y * 3) * 0.8, region=(-0.1, 0.05, 1.0, 0.95),
                 alpha=100, length=160)
    c.particles(300, seed=k["n"], region=(0, 0, 1, 1), color="line", alpha=(60, 200))


@scene("smoke")
def _smoke(c, k):
    c.horizon_glow(0.5, 0.9, 0.7, 0.6)
    c.smoke(0.5, 0.45, 0.9, 70, seed=44, alpha=55)
    c.flow_lines(70, seed=44, field=lambda x, y: -1.57 + math.sin(y * 8) * 0.6, region=(0, 0.3, 1, 1.0), alpha=90)
    c.mountains(0.92, 0.12, 2, seed=44)
    c.moon(0.78, 0.18, 0.025, 0.4)  # blagoslovljena noć


# ---------------- arhitektura ----------------
@scene("mihrab")
def _mihrab(c, k):
    c.girih(0.06, 30)
    c.ogee_arch(0.5, 0.92, 0.36, 0.78, "line", 3.0, fill="fill2")
    c.ogee_arch(0.5, 0.92, 0.3, 0.7, "line2", 1.6, fill="fill")
    c.lamp(0.5, 0.42, 0.045)
    # plodovi koje je Merjem nalazila u mihrabu
    for i, (x, y) in enumerate([(0.42, 0.78), (0.46, 0.8), (0.54, 0.8), (0.58, 0.78)]):
        c.circle(x, y, 0.01, "line", 1.4, fill="glow", falpha=140)


@scene("niche_lamp")
def _niche(c, k):
    c.horizon_glow(0.5, 0.45, 0.6, 0.5)
    c.ogee_arch(0.5, 0.9, 0.34, 0.74, "line", 3.0, fill="fill2")
    c.lamp(0.5, 0.47, 0.06)
    c.tree(0.5, 0.9, 0.22, 7, seed=24, spread=34)  # blagoslovljena maslina
    c.rays(0.5, 0.47, 40, 0.7, alpha=18)


@scene("prayer_lamp")
def _plamp(c, k):
    c.girih(0.07, 28)
    for i, x in enumerate((0.22, 0.5, 0.78)):
        c.ogee_arch(x, 0.95, 0.2, 0.55 + (0.12 if i == 1 else 0), "line", 2.0, fill="fill2")
        c.lamp(x, 0.45 - (0.06 if i == 1 else 0), 0.03)


@scene("chambers")
def _chambers(c, k):
    c.horizon_glow(0.5, 0.6, 0.7, 0.4)
    c.wall(0.04, 0.96, 0.32, 0.92, bricks=False)
    for i in range(9):
        x = 0.1 + i * 0.1
        c.ogee_arch(x, 0.88, 0.07, 0.36, "line", 1.8, fill="fill", light="glow" if i % 3 == 1 else None, lalpha=90)


@scene("friday_mosque")
def _jumua(c, k):
    c.horizon_glow(0.5, 0.75, 0.7, 0.6)
    c.stars(100, 0.3)
    c.dome(0.5, 0.62, 0.14)
    c.wall(0.3, 0.7, 0.62, 0.9, bricks=False)
    for x in (0.37, 0.5, 0.63):
        c.ogee_arch(x, 0.9, 0.06, 0.2, "line", 1.6, light="glow", lalpha=110)
    c.minaret(0.22, 0.9, 0.55)
    c.minaret(0.78, 0.9, 0.55)
    c.polyline([(0, 0.9), (1, 0.9)], "line2", 1.4)


@scene("byzantine")
def _byz(c, k):
    c.horizon_glow(0.5, 0.7, 0.7, 0.5)
    c.dome(0.5, 0.55, 0.12, finial=False)
    for i, x in enumerate((0.15, 0.25, 0.35, 0.65, 0.75, 0.85)):
        c.column(x, 0.9, 0.42, broken=0.3 if i in (0, 5) else 0)
    c.polyline([(0, 0.9), (1, 0.9)], "line", 1.6)


@scene("rock_city")
def _rock(c, k):
    c.horizon_glow(0.5, 0.5, 0.7, 0.5)
    c.mountains(0.95, 0.75, 1, seed=15, peaky=False)
    for x in (0.3, 0.55, 0.78):  # fasade isklesane u stijeni
        c.wall(x - 0.07, x + 0.07, 0.48, 0.85, bricks=False)
        c.column(x - 0.045, 0.85, 0.28, 0.012)
        c.column(x + 0.045, 0.85, 0.28, 0.012)
        c.poly_fill([(x - 0.08, 0.48), (x, 0.42), (x + 0.08, 0.48)], "fill2", outline="line", width=1.6)
        c.light_fill([(x - 0.015, 0.85), (x + 0.015, 0.85), (x + 0.015, 0.7), (x - 0.015, 0.7)], "glow", 140)


@scene("fortress")
def _fort(c, k):
    c.stars(150, 0.4)
    c.horizon_glow(0.5, 0.6, 0.6, 0.4)
    c.wall(0.15, 0.85, 0.5, 0.88, crenel=True)
    for x in (0.15, 0.85):
        c.wall(x - 0.05, x + 0.05, 0.38, 0.88, bricks=False, crenel=True)
    c.mountains(0.98, 0.1, 1, seed=59)
    for i in range(7):  # posječene palme
        x = 0.05 + i * 0.15
        c.polyline([(x, 0.98), (x, 0.92)], "line", 2.4)


@scene("solid_wall")
def _swall(c, k):
    c.horizon_glow(0.5, 0.3, 0.8, 0.5)
    c.wall(0.05, 0.95, 0.25, 0.9, bricks=True)
    c.rays(0.5, 0.0, 20, 1.0, alpha=14, spread=(60, 120))


@scene("trench")
def _trench(c, k):
    c.stars(220, 0.5)
    c.horizon_glow(0.5, 0.65, 0.6, 0.3)
    c.poly_fill([(0, 0.7), (1, 0.66), (1, 1), (0, 1)], "fill2", outline="line", width=1.4)
    c.poly_fill([(0, 0.78), (1, 0.74), (1, 0.84), (0, 0.88)], (2, 2, 4))
    c.polyline([(0, 0.78), (1, 0.74)], "line", 2.0)
    c.polyline([(0, 0.88), (1, 0.84)], "line", 2.0)
    for i in range(9):  # šatori saveznika
        x = 0.06 + i * 0.11
        c.poly_fill([(x - 0.03, 0.66), (x, 0.6), (x + 0.03, 0.66)], "fill", outline="line2", width=1.0)
    c.flow_lines(40, seed=33, field=lambda x, y: 0.3, region=(0, 0.1, 1, 0.5), alpha=60)


@scene("kaaba_tawaf")
def _kaaba(c, k):
    c.stars(200, 0.4)
    for i in range(9):
        c.arc(0.5, 0.66, 0.12 + i * 0.045, 0.06 + i * 0.024, 0, 360, "line2", 1.0, 200 - i * 18)
    c.particles(500, seed=22, region=(0.05, 0.55, 0.95, 0.95), color="line", alpha=(60, 160), size=(0.4, 1.2))
    c.kaaba(0.5, 0.56, 0.07)


@scene("gates")
def _gates(c, k):
    c.horizon_glow(0.5, 0.55, 0.8, 0.6)
    for i, x in enumerate((0.14, 0.32, 0.5, 0.68, 0.86)):
        c.door(x, 0.86, 0.12, 0.4 + (0.1 if i == 2 else 0), open_frac=0.6)
    c.flow_lines(40, seed=39, field=lambda x, y: -1.57, region=(0, 0.9, 1, 1), alpha=60, length=40)


@scene("victory_gate")
def _vgate(c, k):
    c.horizon_glow(0.5, 0.5, 0.8, 0.8)
    c.rays(0.5, 0.5, 60, 1.4, alpha=20)
    c.door(0.5, 0.88, 0.3, 0.66, open_frac=1.0)
    c.particles(220, seed=k["n"], region=(0, 0.8, 1, 1), color="line", alpha=(80, 200))


@scene("open_door")
def _odoor(c, k):
    c.girih(0.07, 24)
    c.door(0.5, 0.88, 0.22, 0.6, open_frac=0.4)
    c.polyline([(0, 0.88), (1, 0.88)], "line2", 1.2)


@scene("refuge_arch")
def _refuge(c, k):
    c.stars(260, 0.6)
    for i in range(5):
        c.ogee_arch(0.5, 0.95, 0.2 + i * 0.12, 0.45 + i * 0.1, "line" if i == 0 else "line2", 2.4 - i * 0.3,
                    light="glow" if i == 0 else None, lalpha=60)
    c.flow_lines(50, seed=114, field=lambda x, y: math.atan2(0.5 - y, x - 0.5) * 0 + math.sin(x * 10) * 0.4,
                 region=(0, 0.1, 1, 0.3), alpha=50)


@scene("garden_house")
def _ghouse(c, k):
    c.horizon_glow(0.5, 0.5, 0.7, 0.6)
    c.stars(100, 0.3)
    c.dome(0.5, 0.6, 0.08)
    c.wall(0.4, 0.6, 0.6, 0.8, bricks=False)
    c.ogee_arch(0.5, 0.8, 0.06, 0.15, "line", 1.6, light="glow", lalpha=160)
    for x in (0.18, 0.3, 0.7, 0.82):
        c.tree(x, 0.82, 0.22, 7, seed=int(x * 100))
    c.river(0.5, 0.5, 0.82, 1.0, 0.02, 0.4, seed=66)


@scene("hira")
def _hira(c, k):
    c.stars(400, 0.7)
    c.mountains(0.98, 0.6, 1, seed=96)
    c.circle(0.52, 0.55, 0.025, "line", 2.0, fill="glow", falpha=200)
    c.circle(0.52, 0.55, 0.08, None, fill="glow", falpha=40)
    c.rays(0.52, 0.55, 30, 0.6, alpha=22)
    c.text((0.52, 0.3), "اقْرَأْ", k["font_ar_big"], "line", 230)


@scene("cave")
def _cave(c, k):
    # unutrašnjost pećine: topla svjetlost odozdo, tamni kamen okolo
    c.horizon_glow(0.5, 0.95, 0.55, 0.55)
    rng = random.Random(18)
    rock = [(0, 0), (1, 0), (1, 1), (0, 1)]
    c.poly_fill(rock, "fill2", 235)
    for layer in range(5):  # slojevi stijene (konture)
        pts = c.ridge(0.12 + layer * 0.16, 0.05, freq=0.8 + layer * 0.3, seed=18 + layer, rough=0.3)
        c.polyline(pts, "line2", 0.9, 45)
    # otvor pećine – glatka, organska kontura
    mouth = []
    ph = [rng.random() * 6.28 for _ in range(3)]
    for i in range(140):
        a = math.pi + math.pi * i / 139
        r = 1 + 0.035 * math.sin(i * 0.11 + ph[0]) + 0.02 * math.sin(i * 0.31 + ph[1]) + 0.01 * math.sin(i * 0.9 + ph[2])
        mouth.append((0.5 + 0.25 * r * math.cos(a), 0.92 + 0.66 * r * math.sin(a)))
    mouth = [(0.23, 0.92)] + mouth + [(0.77, 0.92)]
    c.poly_fill(mouth, (6, 9, 26), 255)          # noćno nebo kroz otvor
    for _ in range(140):                           # zvijezde samo unutar otvora
        a = math.pi + rng.random() * math.pi
        rr = rng.random() ** 0.5 * 0.92
        x, y = 0.5 + 0.25 * rr * math.cos(a), 0.92 + 0.66 * rr * math.sin(a)
        if y < 0.8:
            c.circle(x, y, rng.uniform(0.0006, 0.0018), None, fill="star", falpha=rng.randint(90, 255))
    c.moon(0.56, 0.42, 0.028, 0.38)
    c.mountains(0.92, 0.12, 2, seed=181, peaky=False, outline=False)
    c.polyline(mouth, "line", 2.8)
    # 7 svjetiljki = 7 usnulih mladića (simbolično), u luku iznad tla
    for i in range(7):
        x = 0.38 + i * 0.04
        c.circle(x, 0.86 - 0.02 * math.sin(math.pi * i / 6), 0.0045, None, fill="glow", falpha=255)
        c.circle(x, 0.86 - 0.02 * math.sin(math.pi * i / 6), 0.008, None, fill="glow", falpha=40)
    c.light_fill([(0.3, 0.92), (0.7, 0.92), (0.95, 1.0), (0.05, 1.0)], "glow", 45)
    c.polyline([(0, 0.92), (1, 0.92)], "line2", 1.2, 140)


@scene("well")
def _well(c, k):
    c.stars(200, 0.5)
    for i in range(11):
        a = math.radians(200 + i * 14)
        c.circle(0.5 + 0.32 * math.cos(a), 0.36 + 0.3 * math.sin(a), 0.006, "line", 1.2, fill="star", falpha=255)
    c.sun(0.3, 0.2, 0.025, 14, 0.02)
    c.moon(0.7, 0.2, 0.025, 0.4)
    c.arc(0.5, 0.72, 0.16, 0.06, 0, 360, "line", 2.6)
    c.arc(0.5, 0.72, 0.13, 0.045, 0, 360, "line2", 1.6)
    c.circle(0.5, 0.72, 0.1, None, fill=(2, 2, 4), falpha=255, layer="fill")
    for i in range(8):
        y = 0.72 + i * 0.03
        c.arc(0.5, y, 0.16, 0.06, 0, 180, "line2", 1.0, 160 - i * 15)


# ---------------- predmeti ----------------
@scene("table")
def _table(c, k):
    c.girih(0.07, 22)
    c.horizon_glow(0.5, 0.5, 0.6, 0.4)
    c.arc(0.5, 0.55, 0.32, 0.3, 0, 360, "line", 2.6)
    c.arc(0.5, 0.55, 0.3, 0.28, 0, 360, "line2", 1.2)
    rng = random.Random(5)
    for i in range(12):
        a = 2 * math.pi * i / 12
        x, y = 0.5 + 0.22 * math.cos(a), 0.55 + 0.2 * math.sin(a)
        c.circle(x, y, 0.025, "line", 1.6, fill="glow", falpha=rng.randint(50, 140))
    c.circle(0.5, 0.55, 0.06, "line", 2.0, fill="glow", falpha=120)
    c.rays(0.5, -0.1, 18, 1.0, alpha=18, spread=(75, 105))


@scene("quill")
def _quill(c, k):
    c.horizon_glow(0.4, 0.6, 0.6, 0.4)
    c.scroll(0.45, 0.62, 0.42, 0.36, 9, seed=26)
    c.quill(0.66, 0.66, 0.86, 0.18)


@scene("pen_ink")
def _pen(c, k):
    c.girih(0.07, 22)
    c.quill(0.5, 0.72, 0.68, 0.16)
    c.circle(0.42, 0.8, 0.05, "line", 2.2, fill="fill", falpha=255, layer="line")
    c.text((0.3, 0.45), "ن", k["font_ar_huge"], "line", 220)


@scene("scroll")
def _scroll(c, k):
    c.horizon_glow(0.5, 0.5, 0.6, 0.5)
    c.scroll(0.5, 0.55, 0.5, 0.5, 11, seed=98)
    c.rays(0.5, 0.55, 30, 0.8, alpha=14)


@scene("scales")
def _scales(c, k):
    c.girih(0.07, 22)
    c.horizon_glow(0.5, 0.4, 0.5, 0.4)
    c.scales(0.5, 0.38, 0.14, tilt=0.15)


@scene("balance")
def _balance(c, k):
    c.stars(180, 0.6)
    c.scales(0.5, 0.36, 0.13, tilt=-0.12)
    c.particles(200, seed=64, region=(0.2, 0.7, 0.8, 0.95), color="line", alpha=(80, 200))


@scene("hourglass")
def _hglass(c, k):
    c.stars(200, 1.0)
    c.horizon_glow(0.5, 0.5, 0.4, 0.4)
    c.hourglass(0.5, 0.5, 0.13, 0.55)
    for i in range(3):
        c.arc(0.5, 0.5, 0.2 + i * 0.06, 0.36 + i * 0.1, 0, 360, "line2", 1.0, 120 - i * 30)


@scene("silver_vessels")
def _vessels(c, k):
    c.girih(0.06, 26)
    c.horizon_glow(0.5, 0.6, 0.6, 0.5)
    for i, x in enumerate((0.3, 0.5, 0.7)):
        s = 0.06 if i != 1 else 0.08
        base = 0.8
        body = [(x - s * 0.6, base), (x - s, base - 0.1), (x - s * 0.5, base - 0.22), (x - s * 0.3, base - 0.3),
                (x + s * 0.3, base - 0.3), (x + s * 0.5, base - 0.22), (x + s, base - 0.1), (x + s * 0.6, base)]
        c.poly_fill(body, "fill2", outline="line", width=2.0)
        c.light_fill(body[2:6], "glow", 60)
    c.tree(0.12, 0.85, 0.35, 7, seed=76)
    c.tree(0.88, 0.85, 0.35, 7, seed=77)


@scene("water_vessel")
def _water(c, k):
    c.girih(0.07, 22)
    x, base, s = 0.5, 0.82, 0.1
    body = [(x - s * 0.5, base), (x - s, base - 0.15), (x - s * 0.8, base - 0.32), (x - s * 0.25, base - 0.4),
            (x - s * 0.25, base - 0.5), (x + s * 0.25, base - 0.5), (x + s * 0.25, base - 0.4), (x + s * 0.8, base - 0.32),
            (x + s, base - 0.15), (x + s * 0.5, base)]
    c.poly_fill(body, "fill2", outline="line", width=2.4)
    c.arc(x + s * 0.95, base - 0.3, 0.03, 0.08, -90, 90, "line", 2.2)
    for i in range(4):  # kapi
        c.circle(0.5, 0.88 + i * 0.025, 0.004, None, fill="glow", falpha=230 - i * 40)


@scene("table_spread")
def _tspread(c, k):
    _table(c, k)


@scene("cow_blueprint")
def _cow(c, k):
    if k.get("no_animals"):
        return _pasture(c, k)
    c.pattern_alpha = 0
    c.blueprint_grid()
    body = [(0.12, 0.18), (0.30, 0.15), (0.55, 0.16), (0.70, 0.13), (0.79, 0.11), (0.84, 0.12), (0.87, 0.16),
            (0.93, 0.27), (0.96, 0.33), (0.955, 0.36), (0.92, 0.37), (0.88, 0.34), (0.83, 0.32), (0.79, 0.40),
            (0.75, 0.44), (0.74, 0.62),
            (0.76, 0.66), (0.70, 0.66), (0.70, 0.47), (0.62, 0.46), (0.45, 0.47), (0.38, 0.48), (0.36, 0.52), (0.32, 0.48),
            (0.28, 0.47), (0.27, 0.62), (0.28, 0.66), (0.23, 0.66), (0.22, 0.50), (0.14, 0.38), (0.12, 0.25), (0.12, 0.18)]
    box = (0.2, 0.18, 0.62, 0.95)
    c.shape(body, box, "line", 2.6, fill="fill2")
    for seg in ([(0.66, 0.47), (0.66, 0.64)], [(0.31, 0.47), (0.31, 0.64)], [(0.12, 0.19), (0.09, 0.30), (0.08, 0.45)],
                [(0.82, 0.12), (0.83, 0.07), (0.865, 0.045)],
                [(0.83, 0.15), (0.79, 0.19), (0.775, 0.17), (0.80, 0.145)], [(0.08, 0.45), (0.065, 0.49), (0.095, 0.49), (0.08, 0.45)], [(0.55, 0.16), (0.56, 0.46)], [(0.28, 0.16), (0.27, 0.47)]):
        c.shape(seg, box, "line2", 1.4)
    f = k["font_mono"]
    bx, by, bw, bh = box
    c.dimension((bx + 0.12 * bw, by + 0.70 * bh), (bx + 0.97 * bw, by + 0.70 * bh), "2 : 67 — 73", f, off=0.02)
    c.dimension((bx + 0.0, by + 0.13 * bh), (bx, by + 0.66 * bh), "286", f, off=0.03, vertical=True)
    c.circle(bx + 0.89 * bw, by + 0.25 * bh, 0.05, "line2", 1.0)
    c.polyline([(bx + 0.89 * bw + 0.036, by + 0.25 * bh - 0.06), (0.92, 0.12)], "line2", 1.0)
    c.text((0.92, 0.1), "DETAIL A", f, "line2", 220)
    _title_block(c, k)


@scene("elephant_blueprint")
def _elephant(c, k):
    if k.get("no_animals"):
        return _kaaba(c, k)
    c.pattern_alpha = 0
    c.blueprint_grid()
    body = [(0.15, 0.25), (0.30, 0.12), (0.50, 0.10), (0.62, 0.14), (0.66, 0.10), (0.75, 0.08), (0.84, 0.16), (0.88, 0.30),
            (0.89, 0.45), (0.91, 0.58), (0.94, 0.60), (0.93, 0.63), (0.87, 0.58), (0.85, 0.45), (0.80, 0.36), (0.76, 0.38),
            (0.72, 0.42), (0.72, 0.70), (0.73, 0.74), (0.63, 0.74), (0.63, 0.50), (0.40, 0.52), (0.35, 0.52), (0.35, 0.72),
            (0.36, 0.74), (0.25, 0.74), (0.24, 0.48), (0.17, 0.38), (0.15, 0.25)]
    box = (0.08, 0.2, 0.5, 0.9)
    c.shape(body, box, "line", 2.6, fill="fill2")
    for seg in ([(0.66, 0.14), (0.60, 0.20), (0.59, 0.34), (0.64, 0.40), (0.70, 0.36), (0.71, 0.22)],
                [(0.80, 0.37), (0.86, 0.42), (0.90, 0.40)], [(0.16, 0.27), (0.12, 0.40), (0.12, 0.50)]):
        c.shape(seg, box, "line2", 1.6)
    # jata ptica sa kamenčićima (apstraktni potezi)
    rng = random.Random(105)
    for _ in range(26):
        x, y = rng.uniform(0.55, 0.97), rng.uniform(0.08, 0.5)
        c.polyline([(x - 0.01, y - 0.006), (x, y), (x + 0.01, y - 0.006)], "line", 1.4)
        c.polyline([(x, y + 0.005), (x - 0.03, y + 0.09)], "line2", 0.8, 90)
        c.circle(x - 0.03, y + 0.09, 0.0025, None, fill="line", falpha=230)
    c.kaaba(0.8, 0.72, 0.035)
    f = k["font_mono"]
    c.dimension((0.08 + 0.24 * 0.5, 0.2 + 0.74 * 0.9 * 0.86), (0.08 + 0.73 * 0.5, 0.2 + 0.74 * 0.9 * 0.86), "105 : 1 — 5", f, 0.04)
    _title_block(c, k)


def _title_block(c, k):
    f = k["font_mono"]
    x0, y0, x1, y1 = 0.74, 0.86, 0.98, 0.97
    c.polyline([(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)], "line", 1.4)
    c.polyline([(x0, (y0 + y1) / 2), (x1, (y0 + y1) / 2)], "line2", 1.0)
    c.text((x0 + 0.01, y0 + 0.028), f"SURAH {k['n']:03d} · {k['translit'].upper()}", f, "line", 230, anchor="lm")
    c.text((x0 + 0.01, y1 - 0.025), f"{k['ayahs']} AYAT · {k['revelation'].upper()}", f, "line2", 220, anchor="lm")


# ---------------- biljke ----------------
@scene("good_tree")
def _gtree(c, k):
    c.horizon_glow(0.5, 0.4, 0.7, 0.5)
    c.stars(150, 0.5)
    c.tree(0.5, 0.72, 0.62, 10, seed=14, spread=24)
    c.polyline([(0.1, 0.72), (0.9, 0.72)], "line", 1.4)
    c.roots(0.5, 0.72, n=11, seed=14)


@scene("wisdom_tree")
def _wtree(c, k):
    c.horizon_glow(0.5, 0.75, 0.7, 0.6)
    c.tree(0.5, 0.85, 0.6, 9, seed=31, spread=30)
    c.polyline([(0, 0.85), (1, 0.85)], "line2", 1.2)
    for i in range(3):
        c.arc(0.5, 0.85, 0.1 + i * 0.08, 0.02 + i * 0.012, 0, 180, "line2", 1.0, 150 - i * 30)


@scene("palm_stream")
def _palmstream(c, k):
    c.horizon_glow(0.4, 0.6, 0.7, 0.6)
    c.stars(150, 0.4)
    c.palm(0.42, 0.82, 0.55, seed=19, lean=0.04)
    c.river(0.4, 0.7, 0.82, 1.0, 0.01, 0.3, seed=19)
    c.dunes(0.86, 2, seed=19, amp=0.02)


@scene("tall_palms")
def _tpalms(c, k):
    c.horizon_glow(0.5, 0.75, 0.7, 0.6)
    c.stars(120, 0.4)
    for i, x in enumerate((0.15, 0.3, 0.5, 0.7, 0.86)):
        c.palm(x, 0.92, 0.5 + 0.12 * (i % 2), seed=50 + i, lean=0.02 * (-1) ** i)
    c.polyline([(0, 0.92), (1, 0.92)], "line2", 1.2)


@scene("fig_olive")
def _fig(c, k):
    c.horizon_glow(0.5, 0.65, 0.7, 0.6)
    c.mountains(0.75, 0.2, 2, seed=95)
    c.tree(0.25, 0.92, 0.38, 8, seed=95, spread=34)
    c.tree(0.75, 0.92, 0.38, 8, seed=96, spread=22)
    c.circle(0.25, 0.45, 0.012, "line", 1.4, fill="glow", falpha=140)
    c.circle(0.75, 0.47, 0.008, "line", 1.4, fill="glow", falpha=140)
    c.polyline([(0, 0.92), (1, 0.92)], "line2", 1.2)


@scene("fruit_garden")
def _fruit(c, k):
    c.horizon_glow(0.5, 0.7, 0.8, 0.6)
    rng = random.Random(80)
    for i in range(6):
        x = 0.08 + i * 0.17
        if i % 2:
            c.palm(x, 0.9, 0.42, seed=80 + i)
        else:
            c.tree(x, 0.9, 0.32, 7, seed=80 + i)
    for _ in range(40):
        x = rng.uniform(0, 1)
        c.polyline([(x, 0.97), (x + 0.005, 0.92)], "line2", 1.0, 200)
    c.polyline([(0, 0.9), (1, 0.9)], "line2", 1.2)


@scene("dam_gardens")
def _dam(c, k):
    c.horizon_glow(0.5, 0.45, 0.7, 0.5)
    c.mountains(0.55, 0.25, 2, seed=34)
    c.wall(0.4, 0.6, 0.45, 0.62, bricks=True)
    c.crack(0.5, 0.45, 0.2, seed=34, ang=1.5, branches=2)
    c.river(0.5, 0.5, 0.62, 1.0, 0.05, 0.5, seed=34, falpha=70)
    for x in (0.1, 0.2, 0.8, 0.9):
        c.tree(x, 0.88, 0.25, 7, seed=int(x * 50))


@scene("palm_rope")
def _rope(c, k):
    c.girih(0.07, 20)
    c.horizon_glow(0.5, 0.5, 0.5, 0.4)
    for s in range(3):
        pts = [(0.5 + 0.03 * math.sin(t * 0.25 + s * 2.1), 0.05 + t * 0.0095) for t in range(100)]
        c.polyline(pts, "line" if s == 0 else "line2", 3.0, 230)
    c.flames(0.5, 1.02, 0.4, 0.25, n=4, seed=111)


# ---------------- apstraktno / geometrija ----------------
@scene("unity")
def _unity(c, k):
    c.stars(200, 1.0)
    asp = c.w / c.h
    for ring in range(1, 9):
        n = 8 * ring
        r = ring * 0.045
        pts = [(0.5 + r * math.cos(2 * math.pi * i / n), 0.5 + r * math.sin(2 * math.pi * i / n) * asp) for i in range(n)]
        c.polyline(pts, "line2", 1.0, 230 - ring * 20, closed=True)
        for p in pts:
            c.polyline([(0.5, 0.5), p], "line2", 0.5, 30)
    c.circle(0.5, 0.5, 0.012, None, fill="star", falpha=255)
    c.circle(0.5, 0.5, 0.05, None, fill="glow", falpha=90)


@scene("mosaic")
def _mosaic(c, k):
    c.girih(0.12, 120, "line")
    c.girih(0.06, 50)
    c.horizon_glow(0.5, 0.5, 0.5, 0.5)


@scene("gold_arabesque")
def _arab(c, k):
    c.girih(0.1, 90, "line")
    asp = c.w / c.h
    for i in range(6):
        a0 = i * 60
        for j in range(30):
            t = j / 30
            r = 0.05 + t * 0.3
            a = math.radians(a0 + t * 200)
            c.circle(0.5 + r * math.cos(a), 0.5 + r * math.sin(a) * asp, 0.003 + 0.004 * (1 - t), None, fill="line",
                     falpha=230)
    c.horizon_glow(0.5, 0.5, 0.5, 0.6)


@scene("council_circle")
def _council(c, k):
    c.girih(0.07, 24)
    c.horizon_glow(0.5, 0.55, 0.5, 0.5)
    asp = c.w / c.h
    for i in range(12):
        a = 2 * math.pi * i / 12
        x, y = 0.5 + 0.26 * math.cos(a), 0.55 + 0.26 * math.sin(a) * asp * 0.55
        c.circle(x, y, 0.018, "line", 1.8, fill="glow", falpha=80)
        c.polyline([(x, y), (0.5, 0.55)], "line2", 0.8, 80)
    c.circle(0.5, 0.55, 0.03, "line", 2.0, fill="glow", falpha=180)


@scene("dialogue")
def _dialogue(c, k):
    c.girih(0.07, 22)
    for i in range(8):
        c.arc(0.38, 0.5, 0.04 + i * 0.03, 0.07 + i * 0.05, -50, 50, "line", 1.6, 230 - i * 22)
        c.arc(0.62, 0.5, 0.04 + i * 0.03, 0.07 + i * 0.05, 130, 230, "line2", 1.6, 230 - i * 22)
    c.rays(0.5, -0.1, 16, 1.0, alpha=16, spread=(80, 100))


@scene("criterion")
def _criterion(c, k):
    c.light_fill([(0.5, 0), (1, 0), (1, 1), (0.5, 1)], "glow", 40)
    c.polyline([(0.5, 0.05), (0.5, 0.95)], "line", 3.0)
    c.stars(150, 1.0)
    c.flow_lines(50, seed=25, field=lambda x, y: 0 if x > 0.5 else math.sin(y * 20) * 1.2, region=(0, 0, 1, 1), alpha=70)


@scene("two_paths")
def _twopaths(c, k):
    c.horizon_glow(0.5, 0.45, 0.6, 0.5)
    c.polyline([(0.5, 0.98), (0.5, 0.75)], "line", 2.4)
    c.polyline([(0.5, 0.75), (0.25, 0.45), (0.15, 0.3)], "line", 2.4)
    c.polyline([(0.5, 0.75), (0.75, 0.45), (0.85, 0.3)], "line2", 2.4)
    c.stars(200, 0.4)


@scene("path_fork")
def _fork(c, k):
    c.horizon_glow(0.75, 0.4, 0.6, 0.6)
    c.dunes(0.6, 3, seed=65, amp=0.04)
    c.light_fill([(0.48, 1.0), (0.52, 1.0), (0.76, 0.42), (0.74, 0.42)], "glow", 140)
    c.polyline([(0.5, 1.0), (0.3, 0.62)], "line2", 1.6, 140)


@scene("city_paths")
def _city(c, k):
    c.stars(200, 0.4)
    c.horizon_glow(0.5, 0.55, 0.5, 0.4)
    for i in range(14):
        x = 0.25 + i * 0.037
        h = 0.06 + (i * 37 % 11) * 0.01
        c.poly_fill([(x, 0.6), (x, 0.6 - h), (x + 0.032, 0.6 - h), (x + 0.032, 0.6)], "fill2", outline="line", width=1.2)
    c.kaaba(0.5, 0.5, 0.025)
    c.polyline([(0.5, 0.62), (0.15, 1.0)], "line2", 1.8)
    c.polyline([(0.5, 0.62), (0.7, 0.8), (0.65, 0.9), (0.85, 1.0)], "line", 2.4)  # strmi put


@scene("bridge")
def _bridge(c, k):
    c.stars(200, 0.5)
    c.horizon_glow(0.5, 0.6, 0.6, 0.4)
    c.arc(0.5, 0.75, 0.42, 0.25, 180, 360, "line", 2.6)
    for i in range(1, 12):
        x = 0.08 + i * 0.07
        y = 0.75 - 0.25 * math.sqrt(max(0, 1 - ((x - 0.5) / 0.42) ** 2))
        c.polyline([(x, y), (x, 0.75)], "line2", 1.0, 160)
    c.polyline([(0.05, 0.75), (0.95, 0.75)], "line", 2.0)
    c.waves(0.82, 6, 0.008, seed=60)


@scene("hollow_timbers")
def _timbers(c, k):
    c.horizon_glow(0.5, 0.5, 0.6, 0.4)
    for i in range(7):
        x = 0.2 + i * 0.1
        c.poly_fill([(x - 0.025, 0.9), (x - 0.015, 0.2), (x + 0.015, 0.2), (x + 0.025, 0.9)], "fill2", outline="line", width=1.8)
        c.poly_fill([(x - 0.01, 0.85), (x - 0.006, 0.28), (x + 0.006, 0.28), (x + 0.01, 0.85)], (0, 0, 0))
        c.polyline([(x + 0.025, 0.9), (x + 0.06, 0.2)], "line2", 1.0, 120)


@scene("ranks")
def _ranks(c, k):
    c.stars(200, 0.6)
    for r in range(5):
        y = 0.45 + r * 0.1
        n = 9 + r * 2
        for i in range(n):
            x = 0.5 + (i - (n - 1) / 2) * (0.07 - r * 0.004)
            h = 0.12 - r * 0.012
            c.light_fill([(x - 0.004, y), (x + 0.004, y), (x + 0.002, y - h), (x - 0.002, y - h)], "glow", 200 - r * 30)


@scene("prostration_arcs")
def _prost(c, k):
    c.stars(260, 0.7)
    for i in range(10):
        c.arc(0.5, 0.95, 0.06 + i * 0.05, 0.03 + i * 0.03, 180, 360, "line" if i < 3 else "line2", 2.0 - i * 0.1, 240 - i * 18)
    c.polyline([(0, 0.95), (1, 0.95)], "line", 1.6)
    c.moon(0.8, 0.2, 0.025, 0.4)


@scene("stairways")
def _stairs(c, k):
    c.stars(320, 1.0)
    for i in range(18):
        x0 = 0.2 + i * 0.03
        y0 = 0.95 - i * 0.045
        c.polyline([(x0, y0), (x0 + 0.03, y0), (x0 + 0.03, y0 - 0.045)], "line", 1.8, 240 - i * 8)
    c.rays(0.75, 0.1, 30, 0.8, alpha=20)


@scene("moon_phases")
def _phases(c, k):
    c.stars(300, 1.0)
    for i in range(7):
        x = 0.14 + i * 0.12
        ph = 0.15 + i * 0.12 if i < 3 else (0 if i == 3 else 0.15 + (6 - i) * 0.12)
        c.circle(x, 0.42, 0.03, "line2", 1.0, alpha=120)
        if i == 3:
            c.circle(x, 0.42, 0.03, None, fill="star", falpha=255)
        else:
            c.moon(x, 0.42, 0.03, ph)
    c.arc(0.5, 1.1, 0.6, 0.5, 200, 340, "line2", 1.0, 120)
    c.ship(0.5, 0.88, 0.2, ark=False)
    c.waves(0.88, 5, 0.006, seed=36)


@scene("night_journey")
def _isra(c, k):
    c.stars(400, 0.9)
    c.moon(0.82, 0.18, 0.03, 0.4)
    c.arc(0.5, 0.9, 0.42, 0.75, 180, 360, "line", 2.0)  # putanja svjetla
    c.light_fill([(0.08, 0.9), (0.09, 0.9), (0.5, 0.15), (0.49, 0.15)], "glow", 30)
    c.dome(0.8, 0.88, 0.06)
    c.kaaba(0.15, 0.83, 0.025)
    c.polyline([(0, 0.9), (1, 0.9)], "line2", 1.2)


@scene("night_vigil")
def _vigil(c, k):
    c.stars(400, 0.85)
    c.moon(0.25, 0.22, 0.04, 0.4)
    c.horizon_glow(0.25, 0.22, 0.25, 0.4)
    c.ogee_arch(0.65, 0.92, 0.12, 0.3, "line", 2.0, light="glow", lalpha=120)
    c.mountains(0.95, 0.1, 2, seed=73, peaky=False)


@scene("night_of_decree")
def _qadr(c, k):
    c.stars(500, 1.0)
    rng = random.Random(97)
    for _ in range(60):
        x = rng.uniform(0, 1)
        y = rng.uniform(0, 0.6)
        L = rng.uniform(0.05, 0.25)
        c.polyline([(x, y), (x, y + L)], "line2", 1.0, rng.randint(60, 200))
        c.circle(x, y + L, 0.003, None, fill="star", falpha=255)
    c.lamp(0.5, 0.62, 0.04)
    c.dunes(0.88, 2, seed=97, amp=0.02)


@scene("piles")
def _piles(c, k):
    c.horizon_glow(0.5, 0.6, 0.6, 0.4)
    for i, x in enumerate((0.2, 0.38, 0.58, 0.8)):
        h = 0.12 + i * 0.07
        c.poly_fill([(x - 0.1, 0.88), (x, 0.88 - h), (x + 0.1, 0.88)], "fill2", outline="line", width=1.8)
        c.particles(80, seed=102 + i, region=(x - 0.06, 0.88 - h * 0.6, x + 0.06, 0.88), color="line", alpha=(100, 230))
    c.hourglass(0.9, 0.28, 0.04, 0.2)


@scene("pillars_fire")
def _pfire(c, k):
    for i, x in enumerate((0.2, 0.35, 0.5, 0.65, 0.8)):
        c.column(x, 0.9, 0.55, 0.035)
        c.flames(x, 0.36, 0.06, 0.12, n=3, seed=104 + i)
    c.horizon_glow(0.5, 0.4, 0.7, 0.6)


@scene("iron")
def _iron(c, k):
    c.horizon_glow(0.5, 0.5, 0.5, 0.5)
    asp = c.w / c.h
    rng = random.Random(57)
    for ring in range(6):
        r = 0.05 + ring * 0.05
        pts = [(0.5 + r * math.cos(math.radians(60 * i + 30)), 0.5 + r * math.sin(math.radians(60 * i + 30)) * asp)
               for i in range(6)]
        c.polyline(pts, "line" if ring % 2 == 0 else "line2", 2.4 - ring * 0.25, 240 - ring * 25, closed=True)
    c.particles(300, seed=57, region=(0.1, 0.1, 0.9, 0.9), color="line", alpha=(80, 230),
                flow=lambda x, y: math.atan2(y - 0.5, x - 0.5))


@scene("caravan_routes")
def _caravan(c, k):
    c.stars(300, 0.6)
    c.dunes(0.7, 3, seed=106, amp=0.05)
    c.kaaba(0.5, 0.55, 0.025)
    # zimska (jug, Jemen) i ljetna (sjever, Šam) ruta
    c.polyline([(0.5, 0.6), (0.4, 0.75), (0.25, 0.85), (0.05, 0.95)], "line", 1.6)
    c.polyline([(0.5, 0.6), (0.62, 0.72), (0.8, 0.8), (0.97, 0.9)], "line2", 1.6)
    for i in range(10):
        t = i / 9
        c.circle(0.5 - 0.45 * t, 0.6 + 0.35 * t, 0.003, None, fill="star", falpha=220)
        c.circle(0.5 + 0.47 * t, 0.6 + 0.3 * t, 0.003, None, fill="star", falpha=220)
    c.sun(0.12, 0.2, 0.02, 12, 0.02)
    c.moon(0.88, 0.2, 0.02, 0.4)


@scene("ant_valley")
def _ants(c, k):
    c.horizon_glow(0.5, 0.5, 0.7, 0.5)
    c.mountains(0.6, 0.2, 2, seed=27)
    c.poly_fill([(0, 0.6), (1, 0.6), (1, 1), (0, 1)], "fill")
    rng = random.Random(27)
    for trail in range(5):
        pts = []
        x, y = rng.uniform(0, 0.2), rng.uniform(0.65, 0.95)
        for _ in range(60):
            x += 0.015
            y += rng.uniform(-0.01, 0.01)
            pts.append((x, y))
        for p in pts[::2]:
            c.circle(*p, 0.0025, None, fill="line", falpha=230)
    for i in range(4):
        c.arc(0.85, 0.75, 0.03 + i * 0.02, 0.012 + i * 0.008, 180, 360, "line2", 1.2, 200 - i * 30)


@scene("spider_web")
def _spider(c, k):
    c.stars(160, 0.8)
    c.moon(0.85, 0.15, 0.03, 0.4)
    c.web(0.5, 0.5, 0.42, 16, 13, seed=29)


@scene("honeycomb")
def _honey(c, k):
    c.horizon_glow(0.7, 0.4, 0.8, 0.6)
    c.honeycomb((0.0, 0.0, 1.0, 1.0), 0.05, seed=16, fill_prob=0.3)
    c.particles(60, seed=16, region=(0.2, 0.2, 0.8, 0.8), color="star", alpha=(150, 255), size=(1.0, 2.2))


@scene("bonds")
def _bonds(c, k):
    c.girih(0.07, 22)
    asp = c.w / c.h
    for i in range(5):
        x = 0.3 + i * 0.1
        c.arc(x, 0.5, 0.07, 0.07 * asp, 0, 360, "line" if i % 2 == 0 else "line2", 2.4)
    c.horizon_glow(0.5, 0.5, 0.5, 0.5)


@scene("heights")
def _heights(c, k):
    c.light_fill([(0, 0), (0.5, 0), (0.5, 1), (0, 1)], "glow", 30)
    c.stars(150, 0.6)
    c.wall(0.44, 0.56, 0.25, 0.95, bricks=True, crenel=True)
    c.rays(0.15, 0.3, 30, 0.6, alpha=18)
    c.smoke(0.85, 0.85, 0.3, 20, seed=7, alpha=40)


@scene("burning_bush")
def _bush(c, k):
    c.stars(300, 0.6)
    c.mountains(0.95, 0.5, 2, seed=20)
    c.flames(0.52, 0.5, 0.08, 0.16, n=5, seed=20)
    c.circle(0.52, 0.44, 0.08, None, fill="glow", falpha=50)
    c.rays(0.52, 0.44, 30, 0.6, alpha=16)


@scene("cosmic_event_alt")
def _calt(c, k):
    _cosmic(c, k)
