# -*- coding: utf-8 -*-
"""
Renderuje video za suru: uvodni kadar -> (Bismilla) -> ajet po ajet, sinhronizovano s učenjem.
Izlaz u output/videos/{SSS}_{Ime}/:
    video.mp4              1920x1080, H.264 + AAC, spremno za YouTube
    subs_{jezik}.srt       titlovi za svaki jezik (upload kao YouTube 'Subtitles')
    chapters.txt           poglavlja (timestampovi) za opis videa

Primjeri:
    python -m src.render_video 18                    # Kehf, učač iz config.json
    python -m src.render_video 1 112 113 114 --reciter minshawi_m
    python -m src.render_video all                   # svih 114 (traje satima)
    python -m src.render_video 1 --own-audio moj_folder/   # vlastiti snimci: 001001.mp3 ...
"""
import argparse
import json
import shutil
import subprocess
import urllib.request
from pathlib import Path

from .compose import (load_surahs, render_hero, render_title_card, ayah_frames, video_background, ROOT)
from . import compose
from .quran_text import fetch, LANG_LABEL
from .reciters import RECITERS, EVERYAYAH

CFG = json.loads((ROOT / "config.json").read_text(encoding="utf-8"))
AUDIO_CACHE = ROOT / "data" / "cache" / "audio"
BISMILLAH_AR = "بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ"
BISMILLAH_TR = {
    "en": "In the name of Allah, the Beneficent, the Merciful.",
    "de": "Im Namen Allahs, des Allerbarmers, des Barmherzigen.",
    "tr": "Rahmân ve Rahîm olan Allah'ın adıyla.",
    "sq": "Me emrin e Allahut, të Gjithëmëshirshmit, Mëshirëplotit!",
}


def sh(cmd):
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)


def duration(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
                         capture_output=True, text=True, check=True).stdout
    return float(out.strip())


def get_audio(reciter, s, a, own_dir=None, test=False):
    if own_dir:
        return Path(own_dir) / f"{s:03d}{a:03d}.mp3"
    folder = RECITERS[reciter][1]
    p = AUDIO_CACHE / folder / f"{s:03d}{a:03d}.mp3"
    if p.exists():
        return p
    p.parent.mkdir(parents=True, exist_ok=True)
    if test:  # offline test: tihi zvuk 2-6 s umjesto pravog učenja
        sh(["ffmpeg", "-y", "-f", "lavfi", "-i", f"sine=frequency=220:duration={2 + (a * 7) % 5}", "-af", "volume=0.05",
            "-ar", "44100", "-ac", "2", "-b:a", "128k", str(p)])
        return p
    req = urllib.request.Request(EVERYAYAH.format(folder=folder, s=s, a=a), headers={"User-Agent": "quran-video-builder"})
    with urllib.request.urlopen(req, timeout=60) as r, open(p, "wb") as f:
        shutil.copyfileobj(r, f)
    return p


def srt_time(t):
    h, rem = divmod(t, 3600)
    m, sec = divmod(rem, 60)
    return f"{int(h):02d}:{int(m):02d}:{int(sec):02d},{int((sec % 1) * 1000):03d}"


def yt_time(t):
    t = int(t)
    h, rem = divmod(t, 3600)
    m, s = divmod(rem, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"


def split_by_silence(path, weights):
    """
    Za snimak cijele sure: nađe pauze između ajeta (ffmpeg silencedetect) i vrati trajanje
    svakog segmenta. Uzima onoliko najdužih pauza koliko treba granica; ako ih nema dovoljno,
    dijeli proporcionalno dužini arapskog teksta.
    """
    total = duration(path)
    k = len(weights) - 1
    if k <= 0:
        return [total]
    gaps = []
    for noise, dmin in (("-35dB", 0.30), ("-30dB", 0.20), ("-25dB", 0.15)):
        err = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(path), "-af", f"silencedetect=noise={noise}:d={dmin}",
                              "-f", "null", "-"], capture_output=True, text=True).stderr
        starts, gaps = None, []
        for line in err.splitlines():
            if "silence_start:" in line:
                starts = float(line.split("silence_start:")[1].split()[0])
            elif "silence_end:" in line and starts is not None:
                end = float(line.split("silence_end:")[1].split()[0])
                if 0.5 < starts and end < total - 0.5:
                    gaps.append(((starts + end) / 2, end - starts))
                starts = None
        if len(gaps) >= k:
            break
    if len(gaps) >= k:
        cuts = sorted(t for t, _ in sorted(gaps, key=lambda g: -g[1])[:k])
    else:
        print(f"  upozorenje: našao {len(gaps)} pauza, trebalo {k} – dijelim proporcionalno tekstu")
        tw = sum(weights)
        acc, cuts = 0.0, []
        for w in weights[:-1]:
            acc += w
            cuts.append(total * acc / tw)
    bounds = [0.0] + cuts + [total]
    return [bounds[i + 1] - bounds[i] for i in range(len(weights))]


def render(n, reciter, own_audio=None, test=False, local_text=None, keep_frames=False, surah_audio=None):
    S = load_surahs()
    s = S[n - 1]
    compose.BRAND = CFG["channel_name"]
    out = ROOT / "output" / "videos" / f"{n:03d}_{s['transliteration'].replace(' ', '_').replace(chr(39), '')}"
    frames = out / "frames"
    frames.mkdir(parents=True, exist_ok=True)
    reciter_name = RECITERS[reciter][0] if not (own_audio or surah_audio) else CFG.get("own_reciter_name", "—")
    if not (own_audio or surah_audio or test) and CFG.get("audio_source") == "atcovi":
        surah_audio = ROOT / "data" / "audio" / "atcovi"
        reciter_name = "Atcovi"
        if not (surah_audio / f"{n:03d}.mp3").exists():
            raise SystemExit(f"Nema audija za suru {n}. Prvo pokrenite: python -m src.download_audio {n}")
    if surah_audio and Path(surah_audio).is_dir():
        surah_audio = Path(surah_audio) / f"{n:03d}.mp3"

    arabic = fetch(n, "quran-uthmani", local_text)
    disp_eds = CFG["display_translations"]
    sub_eds = list(dict.fromkeys(CFG["subtitle_translations"] + disp_eds))
    tr = {ed: fetch(n, ed, local_text) for ed in sub_eds}

    print(f"[{n}] grafika...", flush=True)
    hero = render_hero(s, no_animals=CFG.get("no_animals", False))
    bg = video_background(hero)
    title = render_title_card(s, hero, reciter_name, CFG.get("title_card_language", "en"))
    title_path = frames / "0000_title.jpg"
    title.save(title_path, quality=93)

    # segmenti: ([(slika, udio)], audio ili None, trajanje, {jezik: tekst}, oznaka poglavlja)
    segs = [([(title_path, 1.0)], None, CFG["title_card_seconds"], {}, None)]

    def save_frames(lst, stem):
        out_l = []
        for j, (im, w) in enumerate(lst):
            pth = frames / f"{stem}_{j}.jpg"
            im.save(pth, quality=93)
            out_l.append((pth, w))
        return out_l

    has_bism = n not in (1, 9)
    if has_bism:
        p = save_frames(ayah_frames(s, bg, "", BISMILLAH_AR,
                        [(LANG_LABEL[e.split(".")[0]], BISMILLAH_TR.get(e.split(".")[0], "")) for e in disp_eds]), "0001_bism")
        if surah_audio:
            a = "SURAH"
        else:
            a = get_audio(reciter, 1, 1, own_audio, test) if not own_audio else Path(own_audio) / "bismillah.mp3"
        segs.append((p, a, None, {e.split(".")[0]: BISMILLAH_TR.get(e.split(".")[0], "") for e in sub_eds}, "Bismillah"))

    print(f"[{n}] {s['ayahs']} ajeta: kadrovi i audio...", flush=True)
    for i in range(s["ayahs"]):
        ay = i + 1
        disp = [(LANG_LABEL[e.split(".")[0]], tr[e][i]) for e in disp_eds]
        p = save_frames(ayah_frames(s, bg, ay, arabic[i], disp), f"{ay + 1:04d}_ayah")
        a = "SURAH" if surah_audio else get_audio(reciter, n, ay, own_audio, test)
        segs.append((p, a, None, {e.split(".")[0]: tr[e][i] for e in sub_eds}, f"Ayah {ay}"))

    # trajanja + spajanje audija
    gap = CFG["gap_between_ayahs"]
    concat_audio = out / "audio_list.txt"
    concat_img = out / "image_list.txt"
    silence = out / "silence.mp3"
    sh(["ffmpeg", "-y", "-f", "lavfi", "-i", f"anullsrc=r=44100:cl=stereo", "-t", str(gap), "-b:a", "128k", str(silence)])
    title_sil = out / "title_silence.mp3"
    sh(["ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-t", str(CFG["title_card_seconds"]),
        "-b:a", "128k", str(title_sil)])
    t = 0.0
    timeline = []
    if surah_audio:
        weights = [sum(len(v) for v in sg[3].values()) or 1 for sg in segs[1:]]
        ar_w = ([len(BISMILLAH_AR)] if has_bism else []) + [len(x) for x in arabic]
        surah_durs = iter(split_by_silence(surah_audio, ar_w if len(ar_w) == len(segs) - 1 else weights))
    with open(concat_audio, "w") as fa, open(concat_img, "w") as fi:
        for imgs, audio, dur, texts, label in segs:
            if audio is None:
                fa.write(f"file '{title_sil}'\n")
                d = dur
            elif audio == "SURAH":
                if label == segs[1][4]:
                    fa.write(f"file '{Path(surah_audio).resolve()}'\n")
                d = next(surah_durs)
            else:
                d = duration(audio) + gap
                fa.write(f"file '{Path(audio).resolve()}'\nfile '{silence}'\n")
            for img, w in imgs:
                fi.write(f"file '{img.resolve()}'\nduration {d * w:.3f}\n")
            timeline.append((t, t + d, texts, label))
            t += d
        fi.write(f"file '{segs[-1][0][-1][0].resolve()}'\n")  # ffmpeg concat: zadnja slika se ponavlja

    print(f"[{n}] ffmpeg ({yt_time(t)})...", flush=True)
    audio_m4a = out / "audio.m4a"
    sh(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_audio), "-c:a", "aac", "-b:a", "192k",
        "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", str(audio_m4a)])
    video = out / "video.mp4"
    sh(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_img), "-i", str(audio_m4a),
        "-vf", "fps=25,format=yuv420p,fade=t=in:st=0:d=1", "-c:v", "libx264", "-preset", "medium", "-tune", "stillimage",
        "-crf", "20", "-c:a", "copy", "-shortest", "-movflags", "+faststart", str(video)])

    # titlovi
    for e in sub_eds:
        lang = e.split(".")[0]
        lines = []
        k = 1
        for a0, a1, texts, _ in timeline:
            if lang in texts and texts[lang]:
                lines.append(f"{k}\n{srt_time(a0)} --> {srt_time(a1 - 0.05)}\n{texts[lang]}\n")
                k += 1
        (out / f"subs_{lang}.srt").write_text("\n".join(lines), encoding="utf-8")

    # poglavlja (YouTube traži prvo 0:00, min. 3 poglavlja, svako >= 10 s)
    chapters = [(0.0, "Uvod / Intro")]
    step = max(1, s["ayahs"] // 12) if s["ayahs"] > 12 else 1
    for idx, (a0, a1, texts, label) in enumerate(timeline[1:], 1):
        if label and (label == "Bismillah" or (label.startswith("Ayah") and (int(label.split()[1]) - 1) % step == 0)):
            if a0 - chapters[-1][0] >= 10:
                chapters.append((a0, label.replace("Ayah", "Ajet / Ayah")))
    (out / "chapters.txt").write_text("\n".join(f"{yt_time(a)} {l}" for a, l in chapters), encoding="utf-8")
    hero.save(out / "hero.jpg", quality=92)
    for lang in ("en",):
        compose.render_thumbnail(s, hero, lang).save(out / "thumbnail.jpg", quality=92)
    json.dump(dict(surah=n, reciter=reciter, duration=t, file=str(video)), open(out / "render.json", "w"))
    if not keep_frames:
        shutil.rmtree(frames)
    print(f"[{n}] gotovo -> {video}")
    return video


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("surahs", nargs="+")
    ap.add_argument("--reciter", default=CFG["reciter"], choices=list(RECITERS))
    ap.add_argument("--own-audio", help="folder s vlastitim snimcima SSSAAA.mp3 (+ bismillah.mp3)")
    ap.add_argument("--surah-audio", help="jedan mp3 za cijelu suru, ili folder s fajlovima 001.mp3 ... 114.mp3 "
                    "(npr. CC0 / javno dobro snimci); tekst se sinhronizuje po pauzama")
    ap.add_argument("--test-audio", action="store_true", help="offline test s tihim tonom umjesto učenja")
    ap.add_argument("--local-text", help="offline: putanja do quran-json/dist")
    ap.add_argument("--keep-frames", action="store_true")
    a = ap.parse_args()
    nums = list(range(1, 115)) if a.surahs == ["all"] else [int(x) for x in a.surahs]
    for n in nums:
        render(n, a.reciter, a.own_audio, a.test_audio, a.local_text, a.keep_frames, a.surah_audio)


if __name__ == "__main__":
    main()
