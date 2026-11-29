# Plan: od nule do monetizovanog kanala

Ovo je redoslijed koraka. Prvo pročitajte prvi dio (šta prije svega), pa ostalo po potrebi.

---

## 1. Šta prije svega (prva sedmica, do 6. decembra)

Ovih pet stvari najviše utiče na uspjeh i na sigurnost od banova:

1. **Potvrdite prava na audio prije javne objave.**
   - Uploadujte 2–3 videa kao **Private** i sačekajte da YouTube Studio završi korak **Checks**
     (provjera autorskih prava, 5–20 minuta).
   - Ako nema „Copyright claim“: nastavite sa šejhom Ayyubom.
   - Ako se pojavi claim: u `config.json` stavite `"audio_source": "atcovi"` (snimci CC0, sigurni) i
     ponovo renderujte.
   - Paralelno pošaljite e-mail Kompleksu kralja Fahda (KFGQPC) i tražite pisanu potvrdu
     (predložak je u tački 8). Pisana potvrda je vaša najbolja zaštita.
2. **Verifikujte kanal telefonom** (YouTube Studio → Settings → Channel → Feature eligibility).
   Bez toga ne možete uploadovati videe duže od 15 minuta, a ni postaviti vlastiti thumbnail.
3. **Odaberite ime i izgled kanala.** U projektu stoji „Nur Qur'an“ (promjena u
   `config.json` → `channel_name`). Provjerite je li ime slobodno na YouTubeu. Avatar i banner
   neka koriste iste boje kao thumbnaili.
4. **Preslušajte prva tri videa od početka do kraja** i pratite da li tekst prati učenje. Ako se
   negdje razilazi, javite koja sura i koji ajet (ili sami ispravite, vidi tačku 7).
5. **Neka opise sura pogleda imam ili teolog.** Kratki su, ali kredibilitet kanala vrijedi više
   od brzine.

## 2. Ritam objave i koliko uspjeh zavisi od njega

**Kalendar je spreman:** `docs/KALENDAR.md`. Za Google Calendar importujte
`output/calendar/kalendar.ics` (Google Calendar → Settings → Import & export).

- **Svaki dan jedna sura u 17:00** po bosanskom vremenu, od **7. decembra 2026.** do **30. marta 2027.**
- **Svaki dan jedan Short u 20:00:** isječak iz sure koja je već objavljena, s linkom na cijeli video.
- **Posebni dani:**
  - El-Kehf prvi četvrtak (10. 12.);
  - El-Bekare uoči Ramazana (7. 2. 2027), jer sadrži ajete o postu;
  - El-Kadr na 27. noć Ramazana (5. 3. 2027).
- **Duge sure idu vikendom**, kad ljudi imaju više vremena (Bekare traje 2 h 23 min).
- **Svakog petka** objavite *Community post*, podsjetnik za suru El-Kehf, s linkom na video.

**Koliko to zavisi od ritma:**
- **Redovnost je važnija od količine.** Algoritam i publika vole predvidiv raspored (isti sat,
  isti dani).
- **Shortsi najbrže donose pretplatnike**, a dugi videi donose **sate gledanja** (uslov za
  monetizaciju). Trebaju vam oboje.
- Ako vam je svaki dan previše, **4 dana sedmično** je sasvim dobro: serija tada traje oko 7
  mjeseci umjesto 4. Ne objavljujte više od 2 duga videa dnevno, jer to izgleda kao spam.
- Realno očekivanje: monetizacija za **3–12 mjeseci**. Vrijeme zavisi od toga koliko ljudi
  ostaje gledati, ne samo od broja videa.

## 3. Sedmični posao (oko 1 sat, subotom)

Automatika svake **subote u 03:00** napravi 7 videa i 7 Shortsa za narednu sedmicu i pošalje
vam obavijest (GitHub issue, stiže na e-mail i u GitHub aplikaciju na telefonu). Onda:

1. Otvorite issue i za svaki dan link „preuzmi“.
2. Preuzmite `video.mp4`, `thumbnail.jpg`, `subs_en.srt`, `short.mp4`.
3. U YouTube Studio uploadujte i kopirajte naslov, opis i tagove iz uputa na toj stranici.
4. Sačekajte *Checks*, pa **Schedule** za datum i sat iz uputa.
5. Kad sve zakažete, zatvorite issue.

Tokom sedmice samo odgovarate na komentare. Videi izlaze sami u zakazano vrijeme.

## 4. Pokretanje automatike (jednom, 10 minuta)

Vremenski raspored GitHub Actions radi samo kad je workflow na glavnoj grani (main).

1. Spojite granu `claude/quran-114-sura-multimedia-qhlrg7` u `main`: na GitHubu „Compare & pull
   request“ → „Merge“. Ako želite, ja mogu otvoriti pull request.
2. Na GitHubu: **Actions** → „Weekly render“ → **Run workflow**, upišite `start: 2026-12-07`.
   Za oko sat vremena stižu videi za prvu sedmicu.
3. Na telefon instalirajte **GitHub** aplikaciju i uključite obavijesti za repozitorij
   (Watch → All activity).
4. Drive folder s ZIP-ovima mora ostati podijeljen („Anyone with the link“), jer automatika iz
   njega uzima audio, suru po suru.

Isto se može pokrenuti i na vlastitom računaru (treba Python i ffmpeg):
```
pip install pillow numpy remotezip
python -m src.daily --week 2026-12-07     # 7 dana, rezultat u output/day/
```

## 5. Kako izbjeći probleme s monetizacijom (najvažnija pravila)

| Uradite | Ne radite |
|---|---|
| Svaki video ima vlastitu ilustraciju, scene, opis i poglavlja (sistem to radi sam) | Ne uploadujte tuđe videe niti isječke s drugih kanala |
| U opisu uvijek navedite učača, izdavača i izvor (sistem to radi sam) | Ne brišite zasluge iz opisa |
| Made for kids = **No**, Altered content = **No**, Category = Education | Ne kupujte preglede ni pretplatnike, bez „sub4sub“ |
| Odgovarajte na komentare i pinujte komentar | Ne stavljajte linkove na sumnjive stranice |
| Shortsi su isječci iz VAŠIH dugih videa | Ne objavljujte isti video dva puta |
| Mid-roll reklame samo na poglavljima, nikad usred ajeta | Bez muzike ispod učenja |
| Povremeno objavite i nešto „svoje“: npr. kratko objašnjenje sure (tekst ili vaš glas) | Ne mijenjajte naslove u clickbait („SHOCKING“, „must watch“) |

Kad aplicirate za YPP, YouTube ručno pregleda kanal i traži *originalan doprinos*. Vaš je
doprinos ovo: vlastite ilustracije za svaku suru, scene usklađene sa sadržajem, sinhronizovan
prijevod, opisi i poglavlja. Još jača preporuka je jedan **originalni video sedmično**, npr.
„Lessons from Surah Al-Kahf in 5 minutes“ (vaš tekst na ekranu ili vaš glas). Takvi videi
najjasnije pokazuju da kanal nije „masovna proizvodnja“.

## 6. Nakon prvog mjeseca: šta pratiti i poboljšavati

- **CTR thumbnaila** (YouTube Analytics → Reach). Ispod 3% znači da thumbnaile treba mijenjati.
  Probajte „Test & compare“ s dvije verzije.
- **Prosječno trajanje gledanja.** Ako ljudi odlaze u prvih 30 s, skratite uvod
  (`INTRO` u `src/render_video.py`).
- **Najgledanije sure:** napravite više Shortsa iz njih.
- **Kompilacije (puno sati gledanja):** „Juz 'Amma – full“ (1 h), „Before sleep: Al-Mulk, As-Sajda,
  Al-Waqi'a, Ya-Sin“, „Surah Al-Baqarah for protection of the home“. To su videi koje ljudi
  puštaju satima, a to najbrže skuplja 4.000 sati.
- **Ramazan** (8. 2. – 9. 3. 2027) je vrhunac gledanosti. Tada dodajte i drugi Short dnevno.

## 7. Ispravke i podešavanja

- **Tekst kasni ili žuri u nekoj suri:** napravite fajl
  `data/sync_overrides/ayyoub_SSS.json` s tačnim vremenima, ili mi javite suru i ajet.
- **Drugi učač:** `config.json` → `audio_source`: `ayyoub` ili `atcovi`.
- **Krava/slon bez životinja:** `config.json` → `"no_animals": true`.
- **Linkovi plejlisti u opisu:** kad napravite plejlistu, upišite link u `config.json` →
  `"playlist_links": {"complete": "https://www.youtube.com/playlist?list=..."}`.

## 8. Predložak e-maila za KFGQPC (pošaljite na info@qurancomplex.gov.sa)

```
Subject: Permission request – Sheikh Muhammad Ayyoub recitation on a YouTube channel

Assalamu alaikum wa rahmatullah,

I am preparing an educational YouTube channel that presents the complete Qur'an, surah by surah,
with the Arabic text and an English translation on screen. I would like to use the complete
recitation by Sheikh Muhammad Ayyoub (rahimahullah), Hafs 'an 'Asim, as published by the
King Fahd Glorious Qur'an Printing Complex.

The recitation will be used unaltered and in full. Every video will credit Sheikh Muhammad
Ayyoub and the Complex, with a link to your website. The videos contain no music.

The channel may show YouTube advertising in the future to cover production costs.
Could you please confirm in writing that this use is permitted under your general-use policy
for the Complex's recordings?

JazakumAllahu khayran,
[Your name]
[Channel name and link]
```
