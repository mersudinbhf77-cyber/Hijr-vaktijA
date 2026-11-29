"""Ispiše dates=[...] za GitHub Actions: dani iz data/schedule.json koje treba renderovati."""
import json
import sys
from datetime import date, datetime, timedelta, timezone

start = sys.argv[1] if len(sys.argv) > 1 else ""
days = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2] else 7
if start:
    d0 = date.fromisoformat(start)
else:  # naredni ponedjeljak
    today = datetime.now(timezone.utc).date()
    d0 = today + timedelta(days=(7 - today.weekday()) % 7 or 7)
sch = {e["date"] for e in json.load(open("data/schedule.json", encoding="utf-8"))}
dates = [(d0 + timedelta(days=i)).isoformat() for i in range(days)]
print("dates=" + json.dumps([d for d in dates if d in sch]))
