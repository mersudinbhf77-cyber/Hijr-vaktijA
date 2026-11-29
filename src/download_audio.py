# -*- coding: utf-8 -*-
"""
Preuzima audio za sure u data/audio/{izvor}/SSS.mp3.

Izvori (config.json -> audio_source):
  ayyoub  – Sheikh Muhammad Ayyoub (KFGQPC), iz vašeg Google Drive ZIP-a; preuzima se SAMO
            tražena sura (nije potrebno skidati cijeli ZIP od 0,9 GB)
  atcovi  – Atcovi, Wikimedia Commons (CC0 / CC BY-SA 4.0)

    python -m src.download_audio              # sve sure za izvor iz config.json
    python -m src.download_audio 1 18 36      # samo odabrane
    python -m src.download_audio --source atcovi
"""
import argparse
import json
import subprocess
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CFG = json.loads((ROOT / "config.json").read_text(encoding="utf-8"))
UA = "QuranVideoBuilder/1.0 (educational YouTube project)"


def audio_path(n, source=None):
    source = source or CFG.get("audio_source", "ayyoub")
    return ROOT / "data" / "audio" / source / f"{n:03d}.mp3"


def _http(url, dest, tries=4):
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
        except Exception as e:
            print(f"  greška ({e}); novi pokušaj za {30 * (i + 1)}s")
            time.sleep(30 * (i + 1))
    raise RuntimeError(f"Preuzimanje nije uspjelo: {url}")


def fetch_ayyoub(nums):
    from remotezip import RemoteZip  # pip install remotezip
    man = json.loads((ROOT / "data" / "audio_sources" / "ayyoub.json").read_text(encoding="utf-8"))
    todo = [n for n in nums if not audio_path(n, "ayyoub").exists()]
    if not todo:
        return
    for url in (man["drive_zip_url"], man["publisher_zip_mirror"]):
        try:
            with RemoteZip(url, headers={"User-Agent": UA}) as z:
                names = {}
                for i in z.infolist():
                    base = i.filename.split("/")[-1]
                    if not base.lower().endswith(".mp3"):
                        continue
                    # Drive ZIP: 001-al-fatihah.mp3 ; izdavačev ZIP: 10-001D00-A03.mp3
                    num = base[:3] if base[:3].isdigit() else base.split("-")[1][:3]
                    names[int(num)] = i.filename
                for n in todo:
                    dest = audio_path(n, "ayyoub")
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    print(f"{n:3d}: {names[n]}", flush=True)
                    dest.write_bytes(z.read(names[n]))
            return
        except Exception as e:
            print(f"Izvor nedostupan ({url[:60]}...): {e}")
    raise SystemExit("Nijedan izvor za Ayyoub audio nije dostupan.")


def fetch_atcovi(nums):
    man = json.loads((ROOT / "data" / "audio_sources" / "atcovi.json").read_text(encoding="utf-8"))["murattal"]
    for n in nums:
        dest = audio_path(n, "atcovi")
        if dest.exists():
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        e = man[str(n)]
        print(f"{n:3d}: {e['title']}  [{e['license']}]", flush=True)
        tmp = dest.with_suffix(".tmp")
        _http(e.get("mp3_url", e["url"]), tmp)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(tmp), "-ar", "44100", "-ac", "2", "-b:a", "192k",
                        str(dest)], check=True)
        tmp.unlink()
        time.sleep(3)


def ensure(nums, source=None):
    source = source or CFG.get("audio_source", "ayyoub")
    {"ayyoub": fetch_ayyoub, "atcovi": fetch_atcovi}[source](list(nums))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("surahs", nargs="*", type=int)
    ap.add_argument("--source", default=CFG.get("audio_source", "ayyoub"), choices=["ayyoub", "atcovi"])
    a = ap.parse_args()
    ensure(a.surahs or range(1, 115), a.source)
    print("Gotovo:", audio_path(1, a.source).parent)


if __name__ == "__main__":
    main()
