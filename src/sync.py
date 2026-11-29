# -*- coding: utf-8 -*-
"""
Sinhronizacija teksta sa snimkom cijele sure.

Problem: učač pravi pauze između ajeta, ali i UNUTAR dugih ajeta (vakf), a ponekad dva kratka
ajeta veže bez pauze. Zato ne biramo samo "najduže pauze", nego dinamičkim programiranjem
tražimo raspored granica koji najbolje odgovara dužini teksta svakog ajeta:

  trošak = Σ (log(trajanje_segmenta / očekivano))²      (segment proporcionalan broju slova)
         + λ · Σ (odstupanje granice od očekivanog mjesta)²   (sprječava "klizanje")
         − μ · Σ log(dužina pauze)                         (duže pauze su vjerovatnije granice)
"""
import functools
import math
import re
import subprocess

PARAMS = dict(lam_k=1.0, mu=0.3, beta=0.7)  # podešavanje poravnanja

AR_LETTERS = re.compile(r"[ء-يٱ-ۓ]")


def text_weight(arabic):
    """
    Procjena trajanja ajeta: slova (bez harakata) + dodatak za medd (ٓ) i dugi elif (ٰ)
    + dodatak za razvlačenje na kraju ajeta (medd 'arid lis-sukun).
    """
    letters = len(AR_LETTERS.findall(arabic))
    madd = arabic.count("\u0653") * 3 + arabic.count("\u0670") * 1
    return letters + madd + 12


def duration(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
                         capture_output=True, text=True, check=True).stdout
    return float(out.strip())


@functools.lru_cache(maxsize=64)
def detect_silences(path, noise="-35dB", dmin=0.22):
    err = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(path), "-af", f"silencedetect=noise={noise}:d={dmin}",
                          "-f", "null", "-"], capture_output=True, text=True).stderr
    out, start = [], None
    for line in err.splitlines():
        if "silence_start:" in line:
            start = float(line.split("silence_start:")[1].split()[0])
        elif "silence_end:" in line and start is not None:
            end = float(line.split("silence_end:")[1].split()[0])
            out.append((max(0.0, start), end))
            start = None
    return tuple(out)


def align(path, weights):
    """
    Vraća listu (početak, kraj) za svaki segment (Bismilla + ajeti), u sekundama.
    Kraj segmenta = sredina pauze iza njega, tako da tekst ostaje na ekranu do sljedećeg ajeta.
    """
    total = duration(path)
    k = len(weights) - 1
    sil = detect_silences(path)
    if not sil:
        sil = detect_silences(path, "-30dB", 0.15)
    # početak i kraj govora
    t0 = sil[0][1] if sil and sil[0][0] < 0.05 else 0.0
    t1 = sil[-1][0] if sil and sil[-1][1] > total - 0.05 else total
    gaps = [((s + e) / 2, e - s) for s, e in sil if s > t0 + 0.2 and e < t1 - 0.2]
    if k == 0:
        return [(0.0, total)]
    if len(gaps) < k:  # premalo pauza: probaj osjetljivije, pa proporcionalno
        sil2 = detect_silences(path, "-30dB", 0.12)
        gaps2 = [((s + e) / 2, e - s) for s, e in sil2 if s > t0 + 0.2 and e < t1 - 0.2]
        if len(gaps2) >= k:
            gaps = gaps2
    W = float(sum(weights))
    span = t1 - t0
    cum, acc = [], 0.0
    for w in weights[:-1]:
        acc += w
        cum.append(t0 + span * acc / W)  # očekivano mjesto svake granice
    rate = span / W
    if len(gaps) < k:
        cuts = cum
    else:
        cuts = _dp(gaps, weights, cum, rate, t0, t1, span)
    bounds = [0.0] + cuts + [total]
    return [(bounds[i], bounds[i + 1]) for i in range(len(weights))]


def _dp(gaps, weights, expected, rate, t0, t1, span):
    k = len(expected)
    m = len(gaps)
    times = [g[0] for g in gaps]
    INF = float("inf")
    lam = PARAMS['lam_k'] / max(60.0, span * 0.10) ** 2
    mu = PARAMS['mu']
    window = max(45.0, span * 0.15)

    beta = PARAMS['beta']
    wavg = sum(weights) / len(weights)

    def seg_cost(dur, w, skipped=0):
        # skipped = pauze unutar segmenta (vakf). Kod dugih ajeta su očekivane, kod kratkih rijetke.
        exp = max(0.4, w * rate)
        return math.log(max(0.15, dur) / exp) ** 2 + beta * skipped * min(2.0, wavg / w)

    # kandidati za svaku granicu j (ograničeni prozorom oko očekivanog mjesta)
    cand = []
    for j in range(k):
        lo, hi = expected[j] - window, expected[j] + window
        cand.append([c for c in range(m) if lo <= times[c] <= hi])
    prev_cost = {}
    back = [dict() for _ in range(k)]
    for c in cand[0]:
        prev_cost[c] = seg_cost(times[c] - t0, weights[0], c) + lam * (times[c] - expected[0]) ** 2 \
            - mu * math.log(gaps[c][1] + 0.05)
    for j in range(1, k):
        cur = {}
        prev_items = sorted(prev_cost.items())
        for c in cand[j]:
            best, arg = INF, None
            for pc, pv in prev_items:
                if pc >= c:
                    break
                v = pv + seg_cost(times[c] - times[pc], weights[j], c - pc - 1)
                if v < best:
                    best, arg = v, pc
            if arg is not None:
                cur[c] = best + lam * (times[c] - expected[j]) ** 2 - mu * math.log(gaps[c][1] + 0.05)
                back[j][c] = arg
        if not cur:  # nema valjanog puta (npr. učač je spojio mnogo ajeta) – proporcionalno
            return expected
        prev_cost = cur
    # zadnji segment do kraja govora
    best, arg = INF, None
    for c, v in prev_cost.items():
        v2 = v + seg_cost(t1 - times[c], weights[-1], m - 1 - c)
        if v2 < best:
            best, arg = v2, c
    path = [arg]
    for j in range(k - 1, 0, -1):
        path.append(back[j][path[-1]])
    path.reverse()
    return [times[c] for c in path]
