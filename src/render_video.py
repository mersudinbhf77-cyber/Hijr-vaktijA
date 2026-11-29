# -*- coding: utf-8 -*-
"""
Video renderer v2: profesionalan izgled, sve automatski.

  - pokretna pozadina (spori zum i pomak kamere, "Ken Burns"), novi kadar svakih ~3 min
  - kod dugih sura scene se mijenjaju prema sadržaju (Kehf: pećina → bašče → dva mora → bedem)
  - glatki prelazi (crossfade) između ajeta i između scena
  - tekst sinhronizovan s učenjem (src/sync.py), dugi ajeti podijeljeni na više kadrova
  - uvodni kadar, završni kadar sa zahvalom i mjestom za YouTube end screen
  - obrada zvuka: uklanjanje brujanja, blago pojačanje jasnoće, ujednačena glasnoća (-15 LUFS)
  - izlaz: video.mp4, subs_en.srt, chapters.txt, thumbnail.jpg, render.json

    python -m src.render_video 18              # Kehf
    python -m src.render_video 1 112 113 114
    python -m src.render_video 18 --preview 60 # samo prvih 60 s (brza provjera)
"""
import argparse
import json
import math
import os
import shutil
from concurrent.futures import ProcessPoolExecutor
import subprocess
from pathlib import Path

from PIL import Image

from . import compose
from .compose import load_surahs, render_hero, render_thumbnail, ROOT
from .download_audio import ensure, audio_path
from .overlays import title_overlay, ayah_overlays, outro_overlay
from .quran_text import fetch
from .sections import sections_for
from .sync import align, text_weight

CFG = json.loads((ROOT / "config.json").read_text(encoding="utf-8"))
SOURCES = {k: json.loads((ROOT / "data" / "audio_sources" / f"{k}.json").read_text(encoding="utf-8"))
           for k in ("ayyoub", "atcovi")}
BISMILLAH_AR = "بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ"
BISMILLAH_EN = "In the name of Allah, the Beneficent, the Merciful."
ISTIADHA_AR = "أَعُوذُ بِٱللَّهِ مِنَ ٱلشَّيْطَٰنِ ٱلرَّجِيمِ"
ISTIADHA_EN = "I seek refuge in Allah from Satan, the outcast."
FPS = 25
INTRO = 6.0          # uvodni kadar (s)
OUTRO = 16.0         # završni kadar (YouTube end screen: 5-20 s)
XF = 0.5             # prelaz između ajeta (s)
XF_SCENE = 2.0       # prelaz između scena (s)
SHOT_MAX = 180.0     # najduži kadar kamere (s)
STYLE = None         # "nature" | "architecture" | "geometric" (prepisuje config.json -> bg_style)


def sh(cmd, **kw):
    r = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, **kw)
    if r.returncode != 0:
        raise RuntimeError("ffmpeg greška:\n" + r.stderr[-3000:])
    return r


def srt_time(t):
    h, rem = divmod(max(0.0, t), 3600)
    m, s = divmod(rem, 60)
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int(round((s % 1) * 1000)) % 1000:03d}"


def yt_time(t):
    t = int(t)
    h, rem = divmod(t, 3600)
    m, s = divmod(rem, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"


def source_info():
    src = CFG.get("audio_source", "ayyoub")
    if src == "ayyoub":
        m = SOURCES["ayyoub"]
        return src, f"Reciter: {m['reciter']}", [
            f"Recitation: {m['reciter']} (may Allah have mercy on him), {m['reading']}.",
            f"Recording: {m['publisher']}.",
            "May Allah reward them for making this recitation available to all.",
        ]
    return src, "Reciter: Atcovi", ["Recitation: Atcovi, shared freely on Wikimedia Commons.",
                                    "JazakAllahu khayran for sharing it with everyone."]


# ------------------------------------------------------------------ vremenska linija
def build_timeline(s, audio):
    """lista segmenata: dict(start, end, kind, ayah, arabic, english) u vremenu SNIMKA"""
    n = s["number"]
    arabic = fetch(n, "quran-uthmani")
    english = fetch(n, "en.pickthall")
    segs = []
    if n not in (1, 9):
        segs.append(dict(kind="bismillah", ayah=0, arabic=BISMILLAH_AR, english=BISMILLAH_EN))
    for i in range(s["ayahs"]):
        segs.append(dict(kind="ayah", ayah=i + 1, arabic=arabic[i], english=english[i]))
    src = CFG.get("audio_source", "ayyoub")
    cache = ROOT / "data" / "cache" / "sync" / f"{src}_{n:03d}.json"
    override = ROOT / "data" / "sync_overrides" / f"{src}_{n:03d}.json"
    if override.exists():  # ručna ispravka granica: lista [početak, kraj] po segmentu
        data = json.loads(override.read_text())
    elif cache.exists():
        data = json.loads(cache.read_text())
    else:
        data = choose_alignment(n, segs, audio)
        cache.parent.mkdir(parents=True, exist_ok=True)
        cache.write_text(json.dumps(data))
    if isinstance(data, dict):            # novi format: {"istiadha": bool, "times": [...]}
        if data.get("istiadha"):
            segs.insert(0, dict(kind="istiadha", ayah=0, arabic=ISTIADHA_AR, english=ISTIADHA_EN))
        times = data["times"]
    else:
        times = data
    for x, (a, b) in zip(segs, times):
        x["start"], x["end"] = a, b
    return segs


def choose_alignment(n, segs, audio):
    """
    Neki snimci počinju euzubillom (npr. Fatiha). Probamo oba slučaja i biramo onaj čija se
    trajanja ajeta bolje slažu sa stvarnim trajanjima istog učača (referenca).
    """
    from . import sync
    ref = ROOT / "data" / "timings_ref" / f"mp3quran_ayyub_{n:03d}.json"
    rd = [e - b for a, b, e in json.loads(ref.read_text())] if ref.exists() else None
    best = None
    for ist in (False, True):
        sv = ([dict(kind="istiadha", ayah=0, arabic=ISTIADHA_AR)] if ist else []) + segs
        w = segment_weights(n, sv)
        has_ref = w != [text_weight(x["arabic"]) for x in sv]
        sync.PARAMS.update(dict(lam_k=0.0, mu=0.0, beta=0.1) if has_ref else dict(lam_k=1.0, mu=0.3, beta=0.7))
        times = align(audio, w)
        if rd:
            ay = [t for x, t in zip(sv, times) if x["kind"] == "ayah"]
            score = sum(0.8 < (b - a) / r < 1.25 for (a, b), r in zip(ay, rd)) / len(rd)
        else:
            score = 1.0 if ist == (n == 1) else 0.0
        print(f"  [{n}] euzubilla={ist}: slaganje {score:.2f}", flush=True)
        if best is None or score > best[0] + 0.02:
            best = (score, ist, times)
    return dict(istiadha=best[1], times=best[2])


def segment_weights(n, segs):
    """
    Očekivano trajanje svakog segmenta. Najbolje: stvarna trajanja ajeta istog učača
    (data/timings_ref/mp3quran_ayyub_SSS.json, s mp3quran.net). Inače: procjena iz broja slova.
    """
    lw = [text_weight(x["arabic"]) for x in segs]
    ref = ROOT / "data" / "timings_ref" / f"mp3quran_ayyub_{n:03d}.json"
    if CFG.get("audio_source", "ayyoub") != "ayyoub" or not ref.exists():
        return lw
    rd = {a: e - b for a, b, e in json.loads(ref.read_text())}
    ay = [(i, x) for i, x in enumerate(segs) if x["kind"] == "ayah"]
    if len(rd) != len(ay):
        return lw
    k = sum(lw[i] for i, _ in ay) / sum(rd.values())
    w = list(lw)
    for i, x in ay:
        w[i] = rd[x["ayah"]] * k
    return w


# ------------------------------------------------------------------ pozadina
MOVES = ["zoom_in", "pan_lr", "zoom_out", "pan_rl", "drift"]


def zoompan_expr(move, frames, out_w, out_h):
    N = max(1, frames)
    if move == "zoom_in":
        z, x, y = f"1.0+0.10*on/{N}", "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"
    elif move == "zoom_out":
        z, x, y = f"1.10-0.10*on/{N}", "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"
    elif move == "pan_lr":
        z, x, y = "1.12", f"(iw-iw/zoom)*on/{N}", "ih/2-(ih/zoom/2)"
    elif move == "pan_rl":
        z, x, y = "1.12", f"(iw-iw/zoom)*(1-on/{N})", "ih/2-(ih/zoom/2)"
    else:  # drift: lagano "disanje" kamere
        z = "1.07+0.02*sin(2*PI*on/1000)"
        x = "(iw-iw/zoom)/2*(1+0.7*sin(2*PI*on/2250))"
        y = "(ih-ih/zoom)/2*(1+0.5*sin(2*PI*on/1600))"
    return f"zoompan=z='{z}':x='{x}':y='{y}':d={N}:s={out_w}x{out_h}:fps={FPS}"


def plan_shots(s, segs, total, intro):
    """kadrovi kamere: dict(start, end, key, scene, palette, move, label, section_start)"""
    starts = []
    for a, scene, pal, label in sections_for(s):
        if a == 1:
            t = 0.0
        else:
            seg = next(x for x in segs if x["kind"] == "ayah" and x["ayah"] == a)
            t = intro + seg["start"]
        if t < total:
            starts.append((t, scene, pal, label))
    shots, k = [], 0
    for i, (t, scene, pal, label) in enumerate(starts):
        end = starts[i + 1][0] if i + 1 < len(starts) else total
        span = end - t
        nshots = max(1, math.ceil(span / SHOT_MAX))
        for j in range(nshots):
            shots.append(dict(start=t + span * j / nshots, end=t + span * (j + 1) / nshots, key=f"{scene}_{pal}",
                              scene=scene, palette=pal, move=MOVES[k % len(MOVES)], label=label, section_start=(j == 0)))
            k += 1
    return shots


# ------------------------------------------------------------------ slojevi s tekstom
def build_overlays(s, segs, total_audio, work, reciter_line, credits, next_title):
    """vraća listu (početak, kraj, png) u vremenu VIDEA, uključujući crossfade međukadrove"""
    W, H = 1920, 1080
    items = []
    p = work / "ov_title.png"
    title_overlay(s, reciter_line).save(p, compress_level=3)
    items.append([0.0, INTRO, p])
    for idx, x in enumerate(segs):
        label = "" if x["kind"] != "ayah" else x["ayah"]
        pages = ayah_overlays(s, label, x["arabic"], [("English", x["english"])], W, H)
        a = INTRO + (0.0 if idx == 0 else x["start"])
        b = INTRO + (total_audio if idx == len(segs) - 1 else x["end"])
        t = a
        for j, (img, w) in enumerate(pages):
            pp = work / f"ov_{idx:04d}_{j}.png"
            img.save(pp, compress_level=1)
            t2 = b if j == len(pages) - 1 else t + (b - a) * w
            items.append([t, t2, pp])
            t = t2
    p = work / "ov_outro.png"
    outro_overlay(s, credits, next_title).save(p, compress_level=3)
    items.append([INTRO + total_audio, INTRO + total_audio + OUTRO, p])
    out = []
    K = int(XF * FPS)
    tasks = []
    for i, (a, b, path) in enumerate(items):
        a2 = a + (XF / 2 if i > 0 else 0)
        b2 = b - (XF / 2 if i < len(items) - 1 else 0)
        out.append((a2, max(a2 + 0.04, b2), path))
        if i < len(items) - 1:
            names = [work / f"xf_{i:04d}_{k}.png" for k in range(K)]
            tasks.append((str(path), str(items[i + 1][2]), [str(x) for x in names]))
            for k, bp in enumerate(names):
                out.append((b2 + k / FPS, b2 + (k + 1) / FPS, bp))
    # prelazi se prave paralelno na svim jezgrama procesora
    with ProcessPoolExecutor(max_workers=os.cpu_count() or 2) as ex:
        list(ex.map(_blend_task, tasks, chunksize=4))
    return out


def _blend_task(t):
    pa, pb, names = t
    A = Image.open(pa).convert("RGBA")
    B = Image.open(pb).convert("RGBA")
    K = len(names)
    for k, bp in enumerate(names):
        Image.blend(A, B, (k + 0.5) / K).save(bp, compress_level=1)


def chapters_for(s, segs):
    """YouTube poglavlja: 0:00 prvo, min. 3, svako >= 10 s"""
    ch = [(0.0, "Introduction")]
    secs = sections_for(s)
    if len(secs) > 1:
        for a, scene, pal, label in secs:
            seg = next(x for x in segs if x["kind"] == "ayah" and x["ayah"] == a)
            ch.append((INTRO + (0 if a == 1 else seg["start"]), f"{label} ({s['number']}:{a})"))
    else:
        ayahs = [x for x in segs if x["kind"] == "ayah"]
        step = max(1, math.ceil(len(ayahs) / 10))
        for x in ayahs[::step]:
            ch.append((INTRO + x["start"], f"Verse {x['ayah']}"))
    clean = []
    for t, l in ch:
        if not clean or t - clean[-1][0] >= 10:
            clean.append((t, l))
    return clean if len(clean) >= 3 else []


# ------------------------------------------------------------------ glavno
def render(n, preview=None, keep=False):
    S = load_surahs()
    s = S[n - 1]
    compose.BRAND = CFG["channel_name"]
    src, reciter_line, credits = source_info()
    ensure([n], src)
    audio = audio_path(n, src)
    out = ROOT / "output" / "videos" / f"{n:03d}_{s['transliteration'].replace(' ', '_').replace(chr(39), '')}"
    work = out / "work"
    if work.exists():
        shutil.rmtree(work)
    work.mkdir(parents=True)

    print(f"[{n}] sinhronizacija teksta i zvuka...", flush=True)
    segs = build_timeline(s, audio)
    total_audio = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                        str(audio)], capture_output=True, text=True).stdout)
    full_total = INTRO + total_audio + OUTRO
    total = min(full_total, preview) if preview else full_total

    nxt = S[n] if n < 114 else None
    next_title = f"Surah {nxt['transliteration']} · {nxt['meaning_en']}" if nxt else None

    print(f"[{n}] slojevi s tekstom ({len(segs)} segmenata)...", flush=True)
    ovs = [o for o in build_overlays(s, segs, total_audio, work, reciter_line, credits, next_title) if o[0] < total]
    with open(work / "overlays.txt", "w") as f:
        for a, b, p in ovs:
            f.write(f"file '{p.resolve()}'\nduration {min(b, total) - a:.3f}\n")
        f.write(f"file '{ovs[-1][2].resolve()}'\n")

    print(f"[{n}] scene i kadrovi...", flush=True)
    shots = plan_shots(s, segs, total, INTRO)
    heroes = {}
    for sh_ in shots:
        if sh_["key"] not in heroes:
            style = STYLE or CFG.get("bg_style", "")
            if style:
                from .art.styles import STYLES
                moods = ["night", "dawn", "desert"]
                k = len(heroes)
                img = STYLES[style](seed=n * 13 + k) if style != "nature" else STYLES[style](seed=n * 13 + k, mood=moods[k % 3])
            else:
                img = render_hero(s, scene=sh_["scene"], palette=sh_["palette"], hires=True,
                                  no_animals=CFG.get("no_animals", False))
            hp = work / f"bg_{sh_['key']}.jpg"
            img.save(hp, quality=93)
            heroes[sh_["key"]] = hp

    inputs, fc = [], []
    for i, sh_ in enumerate(shots):
        last = i == len(shots) - 1
        length = (sh_["end"] - sh_["start"]) + (0 if last else XF_SCENE)
        frames = int(round(length * FPS))
        inputs += ["-i", str(heroes[sh_["key"]])]
        fc.append(f"[{i}:v]{zoompan_expr(sh_['move'], frames, 1920, 1080)},format=yuv420p,setsar=1,"
                  f"trim=duration={length:.3f}[s{i}]")
    cur = "s0"
    for i in range(1, len(shots)):
        dur = XF_SCENE if shots[i]["section_start"] else 1.2
        fc.append(f"[{cur}][s{i}]xfade=transition=fade:duration={dur}:offset={shots[i]['start']:.3f}[x{i}]")
        cur = f"x{i}"
    k = len(shots)
    inputs += ["-f", "concat", "-safe", "0", "-i", str(work / "overlays.txt"), "-i", str(audio)]
    fc.append(f"[{k}:v]format=rgba,fps={FPS}[ov]")
    fc.append(f"[{cur}][ov]overlay=0:0:eof_action=repeat,fade=t=in:st=0:d=1,"
              f"fade=t=out:st={total - 1.5:.3f}:d=1.5,format=yuv420p[v]")
    # VAŽNO: adelay mora biti PRIJE loudnorm-a (loudnorm inače poništi kašnjenje i zvuk krene 6 s ranije)
    fc.append(f"[{k + 1}:a]aresample=48000,afade=t=in:d=0.4,adelay={int(INTRO * 1000)}|{int(INTRO * 1000)},"
              f"highpass=f=70,equalizer=f=3200:t=q:w=1.2:g=2.5,"
              f"acompressor=threshold=-21dB:ratio=2:attack=15:release=300,loudnorm=I=-15:TP=-1.5:LRA=11,"
              f"aresample=48000,apad,atrim=0:{total:.3f}[a]")
    # bitrate: kvalitetno, ali da i Bekare stane ispod ~1.9 GB (limit za GitHub izdanje)
    vb = min(6000, int(1.85e9 * 8 / max(total, 1) / 1000) - 200)
    target = out / ("preview.mp4" if preview else "video.mp4")
    cmd = ["ffmpeg", "-y", "-v", "error", *inputs, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]",
           "-c:v", "libx264", "-preset", CFG.get("x264_preset", "veryfast"), "-crf", "19",
           "-maxrate", f"{vb}k", "-bufsize", f"{vb * 2}k", "-pix_fmt", "yuv420p", "-r", str(FPS),
           "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", f"{total:.3f}", "-movflags", "+faststart", str(target)]
    print(f"[{n}] renderovanje {yt_time(total)} ({len(shots)} kadrova)...", flush=True)
    (work / "ffmpeg_cmd.txt").write_text(" ".join(cmd))
    sh(cmd)

    lines = [f"{i + 1}\n{srt_time(INTRO + x['start'])} --> {srt_time(INTRO + x['end'] - 0.05)}\n{x['english']}\n"
             for i, x in enumerate(segs)]
    (out / "subs_en.srt").write_text("\n".join(lines), encoding="utf-8")
    chapters = chapters_for(s, segs)
    (out / "chapters.txt").write_text("".join(f"{yt_time(a)} {l}\n" for a, l in chapters), encoding="utf-8")
    style = STYLE or CFG.get("bg_style", "")
    if style:
        from .art.styles import STYLES
        thumb_bg = STYLES[style](seed=n * 13).resize((1920, 1080))
    else:
        thumb_bg = render_hero(s, no_animals=CFG.get("no_animals", False))
    render_thumbnail(s, thumb_bg, "en").save(out / "thumbnail.jpg", quality=92)
    json.dump(dict(surah=n, duration=full_total, audio_source=src, shots=len(shots), intro=INTRO,
                   segments=[[round(x["start"], 2), round(x["end"], 2)] for x in segs]),
              open(out / "render.json", "w"))
    if not keep:
        shutil.rmtree(work)
    print(f"[{n}] gotovo -> {target}")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("surahs", nargs="+")
    ap.add_argument("--preview", type=float, help="renderuj samo prvih N sekundi")
    ap.add_argument("--keep", action="store_true", help="zadrži radne fajlove")
    a = ap.parse_args()
    nums = list(range(1, 115)) if a.surahs == ["all"] else [int(x) for x in a.surahs]
    for n in nums:
        render(n, a.preview, a.keep)


if __name__ == "__main__":
    main()
