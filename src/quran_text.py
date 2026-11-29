# -*- coding: utf-8 -*-
"""
Preuzimanje arapskog teksta i prijevoda (api.alquran.cloud = Tanzil tekst + prijevodi).
Rezultat se kešira u data/cache/text/{edition}_{sura}.json.

Edicije (provjerite listu: https://api.alquran.cloud/v1/edition?format=text):
  quran-uthmani   – arapski Uthmani tekst (Tanzil, smije se koristiti uz navođenje izvora, bez izmjena)
  en.pickthall    – Pickthall (1930) – JAVNO DOBRO, sigurno za monetizaciju
  en.yusufali     – Yusuf Ali (original 1934) – javno dobro u većini zemalja (ne koristiti revidirana izdanja)
  bs.korkut       – Besim Korkut – ZAŠTIĆENO autorskim pravom (do 2045.); za monetizaciju tražiti dozvolu
  bs.mlivo        – Mustafa Mlivo – zaštićeno
  de.bubenheim, tr.diyanet, sq.ahmeti ... – zaštićeno, tražiti dozvolu
"""
import json
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / "data" / "cache" / "text"
API = "https://api.alquran.cloud/v1/surah/{s}/{ed}"

LANG_LABEL = {"en": "English", "bs": "Bosanski", "de": "Deutsch", "tr": "Türkçe", "sq": "Shqip", "ar": "العربية"}


def fetch(surah, edition, local_quran_json=None):
    """vraća listu tekstova po ajetu (index 0 = ajet 1)"""
    local = ROOT / "data" / "text" / f"{edition}.json"   # tekst spremljen u projekat (offline)
    if local.exists():
        return json.loads(local.read_text(encoding="utf-8"))[str(surah)]
    CACHE.mkdir(parents=True, exist_ok=True)
    cp = CACHE / f"{edition}_{surah:03d}.json"
    if cp.exists():
        return json.loads(cp.read_text(encoding="utf-8"))
    if local_quran_json:  # test/offline: paket quran-json (dist/chapters/{lang}/{n}.json)
        base = Path(local_quran_json)
        lang = edition.split(".")[0]
        if edition == "quran-uthmani":
            d = json.loads((base / "chapters" / f"{surah}.json").read_text(encoding="utf-8"))
            texts = [v["text"] for v in d["verses"]]
        else:
            d = json.loads((base / "chapters" / lang / f"{surah}.json").read_text(encoding="utf-8"))
            texts = [v["translation"] for v in d["verses"]]
        return texts
    with urllib.request.urlopen(API.format(s=surah, ed=edition), timeout=60) as r:
        data = json.loads(r.read().decode("utf-8"))
    texts = [a["text"] for a in data["data"]["ayahs"]]
    if edition == "quran-uthmani" and surah not in (1, 9):
        # Tanzil stavlja Bismillu na početak 1. ajeta – izdvajamo je u poseban kadar
        words = texts[0].split()
        if words and words[0].startswith("بِسْمِ") and len(words) > 4:
            texts[0] = " ".join(words[4:])
    cp.write_text(json.dumps(texts, ensure_ascii=False), encoding="utf-8")
    return texts
