# Nur Qur'an: 114 sura za YouTube

Ovo je sistem koji za svaku od 114 sura pravi:
- **originalnu ilustraciju** sa scenom vezanom za suru (Kehf: pećina, Bekare: nacrt krave,
  Ankebut: paukova mreža, Nahl: saće, Nur: niša sa svjetiljkom…), bez ljudskih likova;
- **YouTube thumbnail** na engleskom i bosanskom;
- **video 1920×1080**: uvodni kadar s opisom sure, pa ajet po ajet (arapski + 2 prijevoda),
  sinhronizovano s učenjem;
- **titlove** na 5 jezika (EN, BS, DE, TR, SQ), **poglavlja**, te **naslov, opis i tagove**
  s lokalizacijama;
- **plejliste** i skriptu za upload.

Svih 114 thumbnaila je već generisano u `output/art/`.

## Dokumenti (pročitajte prije objave)
- [`docs/PRAVA_I_PRAVILA.md`](docs/PRAVA_I_PRAVILA.md): autorska prava, Content ID, pravila
  monetizacije, adab
- [`docs/STRATEGIJA.md`](docs/STRATEGIJA.md): koji jezik, koji učači, plan objave

## Instalacija (na vašem računaru)
```bash
# potrebno: Python 3.10+, ffmpeg
pip install pillow numpy
# za upload preko API-ja (opcionalno):
pip install google-api-python-client google-auth-oauthlib
```

## Upotreba
```bash
python -m src.render_art                 # grafike + thumbnaili za svih 114 sura -> output/art/
python -m src.render_art 18 --preview    # brzi pregled jedne sure

python -m src.render_video 18            # video za Kehf (učač iz config.json)
python -m src.render_video 1 --reciter minshawi_m
python -m src.render_video 1 --own-audio snimci/   # vlastiti hafiz: 001001.mp3, 001002.mp3 ...
python -m src.render_video all           # svih 114 (traje dugo; Bekare ~2 h audija)

python -m src.youtube_meta               # naslovi, opisi, tagovi, plejliste -> output/youtube/
python -m src.youtube_upload 1 --privacy private   # upload (vidi upute u fajlu)
```

Podešavanja su u `config.json`: naziv kanala, učač, jezici, dozvole, `no_animals`.

## Struktura
```
src/surah_content.py   opisi (bs/en), scena i paleta za svaku suru (mjesto za izmjene teksta)
src/art/               grafički motor (engine), scene (114), palete
src/compose.py         thumbnail, uvodni kadar, kadar ajeta
src/render_video.py    audio (everyayah / vlastiti) + tekst (alquran.cloud) -> mp4 + srt
src/youtube_meta.py    YouTube metapodaci i plejliste
src/youtube_upload.py  upload preko YouTube Data API
data/surahs.json       podaci za 114 sura
assets/fonts/          Amiri Quran, Amiri, Inter (sve SIL Open Font License, dozvoljena komercijalna upotreba)
```

## Izvori
- Arapski tekst: Tanzil (Uthmani), preko api.alquran.cloud; u build_data: quran-json (QuranEnc)
- Audio: everyayah.com (samo uz dozvolu za monetizaciju) ili vlastiti snimci
- Fontovi: Amiri / Amiri Quran (Khaled Hosny), Inter (Rasmus Andersson), OFL 1.1
