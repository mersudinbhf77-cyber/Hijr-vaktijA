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
| Bosanski **Besim Korkut** | Uz navođenje izvora, nekomercijalno | **Ne** bez pisane dozvole. Korkut je umro 1975, pa je prijevod zaštićen do kraja 2045. |
| Bosanski **Mlivo, Karić, Mehanović** | Nekomercijalno, uz dozvolu | **Ne** bez pisane dozvole |
| Turski Diyanet, njemački Bubenheim i drugi | Nekomercijalno | **Ne** bez pisane dozvole |
| **Učenje učača** (Alafasy, Minshawi, Abdul Basit…) | Rizično | **Ne** bez pisane dozvole |

**Zaključak:** jedini element koji vam stvarno blokira monetizaciju je **audio**, a nakon
njega **bosanski prijevod**. Sve ostalo u ovom projektu je već „čisto“.

## 2. Audio (učenje): najveći rizik

- Snimci pripadaju učačima ili izdavačima. Kur'an nije zaštićen, ali **snimak** (izvedba i
  fonogram) jeste.
- everyayah.com i slični servisi daju snimke za ličnu i nekomercijalnu upotrebu.
- Mnogi učači i njihove izdavačke kuće prijavljuju svoje snimke u **Content ID**. Posljedice:
  - zahtjev (*claim*): prihod od reklama ide nosiocu prava, a ne vama;
  - kod ponavljanja mogu doći opomene (*copyright strike*), a 3 opomene znače gašenje kanala.
- Kanal koji je pun tuđeg audija YouTube često odbije za YPP zbog **reused content** pravila
  (vidi tačku 4).

**Tri legalna puta, od najboljeg:**

1. **Angažujte hafiza** (lokalnog ili preko interneta) i potpišite kratak ugovor kojim vam
   prenosi pravo na komercijalnu upotrebu snimka. Vaš kanal tada ima **jedinstven glas**, što
   je i za algoritam i za monetizaciju najbolje. Snimke spremite kao `001001.mp3`, `001002.mp3`
   itd. i pokrenite `python -m src.render_video 1 --own-audio folder/`.
2. **Tražite pisanu dozvolu** od učača ili njegovog zvaničnog kanala. Neki to odobravaju uz
   uslov da navedete ime i ne mijenjate snimak. Dozvolu (e-mail ili PDF) sačuvajte i upišite je
   u `config.json` → `permissions.recitation`. Ta rečenica se onda automatski pojavljuje u opisu.
3. **Bez monetizacije, kao sadaka-džarija:** možete koristiti poznate učače uz navođenje
   imena. Ako stigne Content ID claim, ne osporavajte ga: video ostaje online, a prihod ide
   nosiocu prava.

## 3. Prijevodi

- Za monetizovan kanal od prvog dana: ekran **arapski + Pickthall (EN)**.
- **Bosanski Korkut:** pišite izdavaču ili nasljednicima (izdanja su objavljivali Orijentalni
  institut, El-Kalem i drugi; provjerite impresum izdanja koje koristite) i tražite dozvolu za
  prikaz prijevoda u YouTube videima s monetizacijom. Dok dozvolu ne dobijete:
  `"display_translations": ["en.pickthall"]` i bosanski samo u titlovima, za nemonetizovane videe.
- Ne pravite vlastiti prijevod Kur'ana bez stručne (teološke) provjere.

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

- [ ] Audio: vlastiti hafiz s ugovorom **ili** pisana dozvola učača (sačuvana)
- [ ] Prijevod na ekranu: Pickthall **ili** pisana dozvola za Korkuta (sačuvana)
- [ ] `config.json` → `permissions` popunjen (to se automatski upisuje u opis)
- [ ] Svaki video ima vlastiti uvod, opis i thumbnail (generisano)
- [ ] Made for kids = Ne, kategorija Education
- [ ] Mid-roll reklame samo na granicama poglavlja
- [ ] Opise sura pregledala stručna osoba
