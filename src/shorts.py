# -*- coding: utf-8 -*-
"""
Shorts: vertikalni isječci (1080x1920) najpoznatijih ajeta, iz istog snimka i iste sinhronizacije.

    python -m src.shorts list                 # spisak planiranih Shortsa
    python -m src.shorts render 2-255         # Ajetul-kursija
    python -m src.shorts render 94-1-8 112-1-4
"""
import argparse
import json
import shutil
import subprocess

from PIL import Image

from . import compose
from .compose import load_surahs, render_hero, ROOT
from .download_audio import ensure, audio_path
from .overlays import short_overlays
from .render_video import build_timeline, sh, CFG, source_info, FPS

MAX_LEN = 59.0        # automatski Shortsi (početak sure)
MAX_LEN_CURATED = 90.0  # ručno birani odlomci: ne sijeći smislenu cjelinu (YouTube dozvoljava do 3 min)

# (sura, od_ajeta, do_ajeta, naslov/hook na engleskom)
SHORTS = [
    (1, 1, 7, "The prayer we repeat 17 times a day"),
    (2, 255, 255, "Ayat al-Kursi – the greatest verse of the Qur'an"),
    (2, 285, 286, "The last two verses of Al-Baqarah"),
    (2, 186, 186, "\"I am near\" – Allah answers every call"),
    (2, 152, 153, "Remember Me, I will remember you"),
    (2, 201, 201, "The most complete dua: Rabbana atina"),
    (3, 26, 27, "Say: O Allah, Owner of all sovereignty"),
    (3, 190, 191, "Signs for people who reflect"),
    (13, 28, 28, "Hearts find rest only in remembrance of Allah"),
    (14, 7, 7, "Be grateful and He will give you more"),
    (17, 23, 24, "How the Qur'an tells us to treat our parents"),
    (18, 109, 110, "If the sea were ink for the words of my Lord"),
    (20, 25, 28, "The dua of Musa: My Lord, expand my chest"),
    (21, 87, 87, "The dua of Yunus in the belly of the whale"),
    (24, 35, 35, "The Verse of Light"),
    (36, 78, 83, "\"Be!\" – and it is"),
    (39, 53, 53, "Never despair of the mercy of Allah"),
    (40, 60, 60, "Call upon Me, I will respond to you"),
    (49, 13, 13, "The most honoured of you in the sight of Allah"),
    (50, 16, 16, "Closer to you than your jugular vein"),
    (55, 1, 13, "Which of the favours of your Lord will you deny?"),
    (55, 26, 27, "Everyone on earth will perish – except His Face"),
    (59, 22, 24, "The Most Beautiful Names of Allah"),
    (65, 2, 3, "Whoever is mindful of Allah, He makes a way out"),
    (67, 1, 4, "Look again – do you see any flaw?"),
    (89, 27, 30, "O tranquil soul, return to your Lord"),
    (93, 1, 11, "Your Lord has not forsaken you"),
    (94, 1, 8, "With hardship comes ease"),
    (97, 1, 5, "The Night of Decree – better than a thousand months"),
    (99, 7, 8, "Even an atom's weight of good"),
    (103, 1, 3, "By time – the whole of life in three verses"),
    (108, 1, 3, "The shortest surah of the Qur'an"),
    (109, 1, 6, "To you your religion, to me mine"),
    (110, 1, 3, "When the victory of Allah comes"),
    (112, 1, 4, "Equal to one third of the Qur'an"),
    (113, 1, 5, "Protection from every evil"),
    (114, 1, 6, "Refuge from the whisperer"),
]


def key(sh_):
    n, a, b = sh_[:3]
    return f"{n}-{a}" if a == b else f"{n}-{a}-{b}"


def render_short(n, a, b, hook, max_len=None):
    if max_len is None:
        max_len = MAX_LEN_CURATED if any(x[:3] == (n, a, b) for x in SHORTS) else MAX_LEN
    S = load_surahs()
    s = S[n - 1]
    compose.BRAND = CFG["channel_name"]
    src, reciter_line, credits = source_info()
    ensure([n], src)
    audio = audio_path(n, src)
    segs = build_timeline(s, audio)
    ayahs = [x for x in segs if x["kind"] == "ayah" and a <= x["ayah"] <= b]
    # skrati na najviše 59 s (osim ako je samo jedan ajet)
    while len(ayahs) > 1 and ayahs[-1]["end"] - ayahs[0]["start"] > max_len:
        ayahs = ayahs[:-1]
    t0 = max(0.0, ayahs[0]["start"] - 0.15)
    t1 = ayahs[-1]["end"]
    dur = t1 - t0 + 0.6
    b = ayahs[-1]["ayah"]
    name = f"{n:03d}_{a:03d}-{b:03d}"
    out = ROOT / "output" / "shorts" / name
    work = out / "work"
    if work.exists():
        shutil.rmtree(work)
    work.mkdir(parents=True)

    # vertikalna pozadina iz glavne scene
    from .sections import sections_for
    sec = [x for x in sections_for(s) if x[0] <= a][-1]  # scena koja odgovara ovom dijelu sure
    style = CFG.get("bg_style", "")
    if style:
        from .art.styles import STYLES
        hero = STYLES[style](seed=n * 13)
    else:
        hero = render_hero(s, scene=sec[1], palette=sec[2], hires=True, no_animals=CFG.get("no_animals", False))
    W, H = hero.size
    cw = int(H * 9 / 16)
    vert = hero.crop(((W - cw) // 2, 0, (W + cw) // 2, H))
    bgp = work / "bg.jpg"
    vert.save(bgp, quality=93)

    items = []
    for x in ayahs:
        pages = short_overlays(s, f"{n}:{x['ayah']}", x["arabic"], x["english"])
        st, en = x["start"] - t0, x["end"] - t0
        t = st
        for j, (img, w) in enumerate(pages):
            p = work / f"ov_{x['ayah']:03d}_{j}.png"
            img.save(p, compress_level=3)
            t2 = en if j == len(pages) - 1 else t + (en - st) * w
            items.append([t, t2, p])
            t = t2
    items[0][0] = 0.0
    items[-1][1] = dur
    lines, K, XF = [], 10, 0.4
    for i, (s0, e0, p) in enumerate(items):
        s2 = s0 + (XF / 2 if i else 0)
        e2 = e0 - (XF / 2 if i < len(items) - 1 else 0)
        lines.append((s2, e2, p))
        if i < len(items) - 1:
            A, B = Image.open(p), Image.open(items[i + 1][2])
            for k in range(K):
                bp = work / f"xf_{i}_{k}.png"
                Image.blend(A, B, (k + 0.5) / K).save(bp, compress_level=3)
                lines.append((e2 + k * XF / K, e2 + (k + 1) * XF / K, bp))
    with open(work / "ov.txt", "w") as f:
        for s2, e2, p in lines:
            f.write(f"file '{p.resolve()}'\nduration {e2 - s2:.3f}\n")
        f.write(f"file '{lines[-1][2].resolve()}'\n")
    frames = int(dur * FPS) + 1
    fc = (f"[0:v]zoompan=z='1.0+0.08*on/{frames}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s=1080x1920:fps={FPS},"
          f"format=yuv420p,setsar=1[bg];[1:v]format=rgba,fps={FPS}[ov];"
          f"[bg][ov]overlay=0:0:eof_action=repeat,fade=t=in:st=0:d=0.3,fade=t=out:st={dur - 0.8:.3f}:d=0.8,format=yuv420p[v];"
          f"[2:a]atrim={t0:.3f}:{t1 + 0.5:.3f},asetpts=PTS-STARTPTS,aresample=48000,highpass=f=70,"
          f"equalizer=f=3200:t=q:w=1.2:g=2.5,loudnorm=I=-14:TP=-1.5:LRA=11,afade=t=in:d=0.15,"
          f"afade=t=out:st={dur - 0.9:.3f}:d=0.9,apad,atrim=0:{dur:.3f}[a]")
    sh(["ffmpeg", "-y", "-v", "error", "-i", str(bgp), "-f", "concat", "-safe", "0", "-i", str(work / "ov.txt"),
        "-i", str(audio), "-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "medium",
        "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", f"{dur:.3f}", "-movflags", "+faststart",
        str(out / "short.mp4")])
    vert.resize((1080, 1920)).save(out / "cover.jpg", quality=90)
    ref = f"{n}:{a}" if a == b else f"{n}:{a}-{b}"
    meta = dict(
        surah=n, ayahs=[a, b], duration=round(dur, 1),
        title=f"{hook} | Surah {s['transliteration']} {ref} #Shorts"[:100],
        description=(f"{hook}.\nSurah {s['transliteration']} ({s['meaning_en']}), {ref}.\n\n"
                     f"▶ Full surah: [LINK TO FULL VIDEO]\n\n"
                     + "\n".join(credits) +
                     "\nTranslation: M. M. Pickthall (public domain). Arabic text: Tanzil Project.\n\n"
                     f"#Quran #Surah{s['transliteration'].replace('-', '').replace(' ', '').replace(chr(39), '')} #QuranRecitation"),
        tags=[f"Surah {s['transliteration']}", "Quran", "Quran Shorts", "Quran recitation", "Islam", hook[:60]],
        pinned_comment=f"Listen to the full Surah {s['transliteration']} here: [LINK TO FULL VIDEO]",
    )
    (out / "short.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    shutil.rmtree(work)
    print(f"Short gotov: {out / 'short.mp4'} ({dur:.0f}s)")
    return out


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("list")
    r = sub.add_parser("render")
    r.add_argument("keys", nargs="+", help="npr. 2-255 ili 94-1-8")
    a = ap.parse_args()
    if a.cmd == "list":
        for x in SHORTS:
            print(f"{key(x):10s} {x[3]}")
        return
    for k in a.keys:
        parts = [int(p) for p in k.split("-")]
        n, fa = parts[0], parts[1]
        fb = parts[2] if len(parts) > 2 else fa
        hook = next((x[3] for x in SHORTS if x[:3] == (n, fa, fb)), f"Surah {n}, verse {fa}")
        render_short(n, fa, fb, hook)


if __name__ == "__main__":
    main()
