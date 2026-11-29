# Prava i pravila – šta smijete objaviti i monetizovati

> Ovo je pregled stanja, a ne pravni savjet. Prije monetizacije provjerite uslove kod
> nosilaca prava i, ako je moguće, pitajte pravnika za autorsko pravo u BiH/EU.
> Stanje pravila YouTubea: novembar 2026.

## 1. Kratki odgovor

| Element | Smijete li objaviti? | Smijete li **monetizovati**? |
|---|---|---|
| Arapski tekst Kur'ana | Da | Da. Tekst je javno dobro. Tanzil traži da ga ne mijenjate i da navedete izvor |
| Ilustracije iz ovog projekta | Da | Da. Generiše ih vaš kod, nema tuđih slika ni AI modela, pa su vaše |
| Engleski prijevod **Pickthall** (1930) | Da | Da. Javno dobro |
| Engleski prijevod **Yusuf Ali**, original iz 1934. | Da | Uglavnom da (autor je umro 1953). Revidirana izdanja (Amana, King Fahd) **nisu** slobodna |
| Engleski **Sahih International** | Uz navođenje izvora | **Ne** bez pisane dozvole (© Dar Abul-Qasim) |
| **Učenje učača** (Alafasy, Minshawi, Abdul Basit…) | Rizično | **Ne** bez pisane dozvole |

**Zaključak:** projekat koristi samo arapski tekst, Pickthallov engleski prijevod i vlastite
ilustracije, pa je sve osim **audija** već „čisto“ za monetizaciju.

## 2. Audio (učenje): najveći rizik

- Snimci pripadaju učačima ili izdavačima. Kur'an nije zaštićen, ali **snimak** (izvedba i
  fonogram) jeste.
- everyayah.com i slični servisi daju snimke za ličnu i nekomercijalnu upotrebu.
- Mnogi učači i njihove izdavačke kuće prijavljuju svoje snimke u **Content ID**. Posljedice:
  - zahtjev (*claim*): prihod od reklama ide nosiocu prava, a ne vama;
  - kod ponavljanja mogu doći opomene (*copyright strike*), a 3 opomene znače gašenje kanala.
- Kanal koji je pun tuđeg audija YouTube često odbije za YPP zbog **reused content** pravila
  (vidi tačku 4).

### Glavni izbor: šejh Muhammad Ayyub (KFGQPC), iz vašeg Drive foldera

- Snimak cijelog Kur'ana (hafs an Asim), u izdanju **Kompleksa kralja Fahda za štampanje
  Mushafa** (KFGQPC, Medina).
- Prema arhiviranoj obavijesti izdavača (link je u `data/audio_sources/ayyoub.json`), snimci
  su ponuđeni za **slobodnu opću upotrebu**: u aplikacijama, emitovanju i na web stranicama, u
  Saudijskoj Arabiji i van nje.
- **YouTube monetizacija i Content ID nisu izričito spomenuti.** Zato:
  1. prva 2–3 videa uploadujte kao Private i provjerite korak *Checks*;
  2. pošaljite KFGQPC-u e-mail i tražite pisanu potvrdu (predložak je u `docs/PLAN.md`, tačka 8);
  3. ako stigne claim, prebacite `audio_source` na `atcovi` (CC0, potpuno sigurno).
- Originalna obavijest na qurancomplex.gov.sa trenutno nije dostupna, jer je sajt u
  redizajnu. Arhivirane linkove čuvajte uz projekat.
- Kvalitet snimka je 64 kbps / 24 kHz. Sistem ga čisti i ujednačava glasnoću, ali to nije
  studijski kvalitet.
- Zasluge i zahvala šejhu i Kompleksu automatski idu u završni kadar svakog videa i u opis.

### Rezerva: Atcovi, svih 114 sura, besplatno i za monetizaciju

**Atcovi (Wikimedia Commons)** je volonter koji snima vlastito učenje (hafs an Asim) i
objavljuje ga kao „own work“. Ima **svih 114 sura** u murattal stilu i 52 sure u mujawwad
stilu. Spisak: `data/audio_sources/atcovi.json`.
- 90 sura je **CC0**: koristite slobodno, bez ikakvih uslova.
- 24 sure su **CC BY-SA 4.0**: dozvoljena je i monetizacija, ali u opisu morate navesti autora
  i licencu, a video nosi istu licencu (CC BY-SA). `youtube_meta.py` sve to automatski upisuje
  u opis.
- Preuzimanje: `python -m src.download_audio`. Nakon toga `python -m src.render_video 18`
  automatski koristi te snimke.
- Prije objave preslušajte suru 14 (u opisu uploada piše „beginning was cut off“) i suru 56
  (isto trajanje kao 55, možda je postavljen pogrešan fajl).
- Atcovi je student koji uči kod učitelja, nije poznati kari. Kvalitet glasa procijenite sami
  na Commons stranici prije nego krenete s cijelim kanalom.

### Besplatan audio bez ugovora (CC0 / javno dobro): ostali izvori

Postoje snimci koje su autori sami dali u **javno dobro (CC0)** ili su označeni kao *Public
Domain*. CC0 znači: smijete ih koristiti i monetizovati bez dozvole, plaćanja i ugovora.
Tragovi koje vrijedi provjeriti:

| Izvor | Šta je | Na šta paziti |
|---|---|---|
| **Copyright Free Sadaqah** (copyright-free-sadaqah.github.io) | Vlastiti snimci pod CC0 1.0; izričito dozvoljena monetizacija na YouTubeu | Za sada samo 16 sura: 1 i 100–114 |
| **Wikimedia Commons** (pretraga „Recitation of the Holy Qur'an“) | Pojedinačne sure pod CC0 ili CC BY-SA 4.0 | CC BY-SA traži navođenje autora u opisu; obično samo kraće sure |
| **Internet Archive** (npr. kolekcija „Quran-MP3-Ghamdi“, označena Public Domain) | Kompletne zbirke | Oznaku je stavio onaj ko je **uploadovao**, ne nužno učač. Za poznate učače (Ghamdi) to je rizično |

Pravilo: CC0 ili Public Domain oznaka vrijedi samo ako ju je stavio **onaj ko je snimio**.
Ako je neko uploadovao tuđi snimak poznatog učača i označio ga kao „public domain“, to ne
vrijedi i Content ID može reagovati. Za svaki izvor sačuvajte screenshot stranice s licencom.

Takvi izvori obično nude **jedan fajl za cijelu suru**. Projekat to podržava:
`python -m src.render_video 18 --surah-audio folder/` (fajlovi `001.mp3` … `114.mp3`). Tekst
se sam sinhronizuje po pauzama između ajeta.

### Ostali legalni putevi

1. **Volonter ili student hifza** koji vam u e-mailu napiše: „Dajem pravo da ovaj snimak
   koristite na YouTubeu, uključujući monetizaciju.“ Nije potreban ugovor, dovoljna je ta
   pisana izjava. Rezultat je vlastiti, jedinstven glas.
2. **Pisana dozvola poznatog učača** ili njegovog zvaničnog kanala. Upišite je u
   `config.json` → `permissions.recitation`.
3. **Bez monetizacije, kao sadaka-džarija:** poznati učači uz navođenje imena. Ako stigne
   Content ID claim, ne osporavajte ga.

**Ne preporučujem AI („sintetičko“) učenje Kur'ana.** Većina učenjaka to smatra
neprihvatljivim, publika to oštro odbija, a YouTube traži oznaku sintetičkog sadržaja.

## 3. Prijevod

Na ekranu i u titlovima je samo **Pickthall (1930)**, koji je javno dobro. Ne koristite
Sahih International ni druge moderne prijevode bez dozvole. Ne pravite vlastiti prijevod
Kur'ana bez teološke provjere.

## 4. Pravila YouTubea koja vas direktno pogađaju

1. **YouTube Partner Program (monetizacija):** 1.000 pretplatnika i 4.000 sati javnog gledanja
   u zadnjih 12 mjeseci, **ili** 1.000 pretplatnika i 10 miliona pregleda Shortsa u 90 dana.
2. **Inauthentic content** (do jula 2025. se zvalo *repetitious content*): masovno proizvedeni,
   šablonski videi bez razlike među njima se ne monetizuju. Zato svaka sura ovdje ima svoju
   scenu, paletu, opis i uvodni kadar. Dodajte i nešto svoje: kratak uvod glasom (30–60 s) o
   temi sure. To je najjači dokaz „originalnog doprinosa“.
3. **Reused content:** tuđi audio uz statičnu sliku je klasičan razlog za odbijanje. Rješenje:
   vlastiti ili licencirani audio, plus prijevod, plus originalna grafika.
4. **Oznaka AI / sintetičkog sadržaja:** nije potrebna. Ilustracije su apstraktne, proceduralne
   i nerealistične (`containsSyntheticMedia = false`). Ako jednog dana dodate realističan AI
   video ili AI glas, morate ga označiti.
5. **Made for kids:** postavite na **Ne**. Inače nestaju komentari i personalizovane reklame.
6. **Kategorija:** Education (27).
7. **Opisi i tagovi:** bez lažnih tagova i bez naslova-mamaca. Tagovi su ograničeni na 500
   znakova (skripta to već poštuje).
8. **API upload:** videi koje uploadujete preko neverifikovanog Google API projekta ostaju
   privatni dok Google ne odobri *audit*. Dotad ih uploadujte ručno ili ih nakon uploada
   prebacite na Public.

## 5. Adab: vjerska osjetljivost (važno za publiku)

- **Bez muzike i instrumenata** ispod učenja. Projekat ih namjerno ne dodaje.
- **Bez ljudskih likova i lica**, kao što ste tražili. Krava (El-Bekare) i slon (El-Fil) su
  nacrtani kao **tehnički nacrt bez očiju i crta lica**, a ptice su apstraktni potezi. Dio
  publike i učenjaka ni to ne voli. Ako želite potpuno sigurnu varijantu, u `config.json`
  postavite `"no_animals": true` i krava i slon se zamijene simboličnim motivima.
- **Reklame usred učenja:** mid-roll koji prekine ajet ljude ljuti. Kad dobijete monetizaciju:
  1. kratke sure (< 8 min) ostavite bez mid-rolla;
  2. kod dugih sura reklame ručno postavite **samo na granice poglavlja** (`chapters.txt`);
  3. nikad ne stavljajte reklamu usred ajeta.
- Prije objave neka opise sura pregleda imam ili teolog. Opisi su kratki i neutralni, ali
  odobrenje stručne osobe vrijedi i za kredibilitet kanala.

## 6. Kontrolna lista prije monetizacije

- [ ] Audio: CC0 / javno dobro od samog autora snimka (screenshot licence sačuvan), **ili**
      pisana izjava ili dozvola učača
- [ ] `config.json` → `permissions.recitation` popunjen (automatski se upisuje u opis)
- [ ] Svaki video ima vlastiti uvod, opis i thumbnail (generisano)
- [ ] Made for kids = Ne, kategorija Education
- [ ] Mid-roll reklame samo na granicama poglavlja
- [ ] Opise sura pregledala stručna osoba
