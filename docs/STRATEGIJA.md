# Strategija kanala: jezik, učači, plan objave

## Jezik: engleski

Sve je na **engleskom**: naslov, opis, prijevod na ekranu (Pickthall) i titlovi.
- Najveća publika: pretraga „Surah Al-Kahf“ dolazi iz cijelog svijeta.
- Najviša zarada od reklama (gledaoci iz SAD-a, UK-a, Njemačke, zemalja Zaljeva).
- Pickthall je javno dobro, pa prijevod nikad ne blokira monetizaciju.
- Skripta dodaje i **naslove na njemačkom, turskom i arapskom**: YouTube ih sam pokazuje
  gledaocima čiji je uređaj na tom jeziku. To su vaši tekstovi, pa nema problema s pravima.

## Učač

**Glavni:** šejh **Muhammad Ayyub** (rahimehullah), imam Poslanikove džamije, poznat po mehkom i
dirljivom učenju. Snimak je izdanje Kompleksa kralja Fahda (KFGQPC), iz vašeg Drive foldera.
**Rezerva:** Atcovi (Wikimedia Commons, CC0 / CC BY-SA). Prebacivanje: `config.json` → `audio_source`.

Za seriju „najemotivnija učenja“ s drugim poznatim učačima (Minshawi, Abdul Basit…) treba
pisana dozvola. Bez nje takve videe ne monetizujte.

## Plan objave

Detaljan kalendar je u `docs/KALENDAR.md`, a postupak u `docs/PLAN.md`.


- **Jedna sura dnevno**, uvijek u isto vrijeme (npr. 18:00 po srednjoevropskom vremenu, poslije
  posla u Evropi). Kroz 114 dana imate cijeli Kur'an.
- Redoslijed je u `output/youtube/metadata.csv` (kolona `redoslijed_objave`): prvo najtraženije
  sure (Fatiha, Kehf, Ja-Sin, Rahman, Mulk, Ihlas, Felek, Nas, Bekare…), pa ostale po redu.
- **Kehf objavite u četvrtak navečer**, jer se uči petkom.
- **Shorts:** iz svakog videa isijecite 1–3 najljepša ajeta (30–60 s, vertikalno). Shortsi
  najbrže donose pretplatnike (YPP put: 10 miliona pregleda Shortsa za 90 dana).
- **Ramazan** je vrhunac gledanosti. Do Ramazana neka cijela kolekcija bude objavljena, a
  tokom Ramazana objavljujte dnevni džuz (30 dugih videa).

## Plejliste (generiše `src/youtube_meta.py` → `playlists.json`)

1. Complete Qur'an – All 114 Surahs
2. Juz 'Amma (78–114) – kratke sure za učenje napamet
3. Friday – Surah Al-Kahf
4. Night Surahs – Al-Mulk, As-Sajda, Al-Waqi'a, Ya-Sin
5. Protection – Al-Fatiha, Al-Baqara (Ayat al-Kursi), Al-Ikhlas, Al-Falaq, An-Nas
6. Stories of the Prophets
7. Most Emotional Recitations (ista sura, različiti učači)
