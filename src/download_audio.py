# -*- coding: utf-8 -*-
"""
Preuzima BESPLATNE snimke svih 114 sura (Atcovi, Wikimedia Commons: CC0 ili CC BY-SA 4.0).
Obje licence dozvoljavaju komercijalnu upotrebu i monetizaciju na YouTubeu, bez ugovora.
CC BY-SA traži navođenje autora i licence u opisu – youtube_meta.py to radi automatski.

    python -m src.download_audio                # svih 114, murattal -> data/audio/atcovi/001.mp3 ...
    python -m src.download_audio 1 18 36        # samo odabrane
    python -m src.download_audio --style mujawwad   # mujawwad verzije (52 sure)

Zatim:
    python -m src.render_video 18 --surah-audio data/audio/atcovi
"""
import argparse
import json
import subprocess
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "data" / "audio_sources" / "atcovi.json"
UA = "QuranVideoBuilder/1.0 (educational YouTube project; contact via channel)"


def download(url, dest, tries=4):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=300) as r, open(dest, "wb") as f:
                while True:
                    chunk = r.read(1 << 20)
                    if not chunk:
                        break
                    f.write(chunk)
            return
        except Exception as e:  # 429 = previše zahtjeva: sačekaj pa pokušaj ponovo
            wait = 30 * (i + 1)
            print(f"  greška ({e}); novi pokušaj za {wait}s")
            time.sleep(wait)
    raise RuntimeError(f"Nije uspjelo preuzimanje: {url}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("surahs", nargs="*", type=int)
    ap.add_argument("--style", default="murattal", choices=["murattal", "mujawwad"])
    a = ap.parse_args()
    man = json.loads(MANIFEST.read_text(encoding="utf-8"))
    files = man[a.style]
    out = ROOT / "data" / "audio" / ("atcovi" if a.style == "murattal" else "atcovi_mujawwad")
    out.mkdir(parents=True, exist_ok=True)
    nums = a.surahs or [int(k) for k in files]
    for n in nums:
        e = files.get(str(n))
        if not e:
            print(f"{n:3d}: nema {a.style} snimka – preskačem")
            continue
        dest = out / f"{n:03d}.mp3"
        if dest.exists():
            continue
        print(f"{n:3d}: {e['title']}  [{e['license']}]", flush=True)
        tmp = out / ("tmp_" + Path(e["url"]).name.split("%")[-1][-8:].replace("/", ""))
        download(e.get("mp3_url", e["url"]), tmp)
        # sve u isti format: mp3 192 kbps, 44.1 kHz stereo (wav fajlovi su ogromni)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(tmp), "-ar", "44100", "-ac", "2", "-b:a", "192k", str(dest)],
                       check=True)
        tmp.unlink()
        time.sleep(3)  # pristojno prema Wikimedia serverima
    print(f"Gotovo: {out}")


if __name__ == "__main__":
    main()
