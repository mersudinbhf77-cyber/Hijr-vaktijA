"""Otvori GitHub issue sa spiskom spremnih videa -> vlasnik repozitorija dobije obavijest (e-mail / GitHub app)."""
import json
import os
import subprocess
import sys

dates = json.loads(sys.argv[1])
result = sys.argv[2] if len(sys.argv) > 2 else ""
repo = os.environ["GITHUB_REPOSITORY"]
sch = {e["date"]: e for e in json.load(open("data/schedule.json", encoding="utf-8"))}
rows = []
for d in dates:
    e = sch[d]
    short = e.get("short", {}).get("hook", "–")
    rows.append(f"| {d} ({e['weekday'][:3]}) | Surah {e['name']} ({e['surah']}) | {short} | "
                f"[preuzmi](https://github.com/{repo}/releases/tag/day-{d}) |")
status = "✅ Sve je spremno." if result == "success" else f"⚠️ Neki dani nisu uspjeli (status: {result}) – pogledajte Actions."
body = "\n".join([
    status, "",
    "Za svaki dan otvorite link: tamo su `video.mp4`, `thumbnail.jpg`, `subs_en.srt`, `short.mp4` i kompletne upute "
    "(naslov, opis, tagovi, vrijeme objave).", "",
    "| Dan | Video (17:00) | Short (20:00) | Fajlovi |", "|---|---|---|---|", *rows, "",
    "**Postupak:** uploadujte sve u YouTube Studio, sačekajte *Checks*, zakažite po vremenu iz uputa. "
    "Kad završite, zatvorite ovaj issue.",
])
title = f"📦 Videi spremni za upload: {dates[0]} – {dates[-1]}"
cmd = ["gh", "issue", "create", "--repo", repo, "--title", title, "--body", body]
owner = os.environ.get("REPO_OWNER")
if owner:
    cmd += ["--assignee", owner]
subprocess.run(cmd, check=True)
