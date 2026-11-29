# Strategija kanala: jezik, učači, plan objave

## Jezik: šta je najpovoljnije za vas

**Preporuka: glavni naslov i opis na engleskom, bosanski kao lokalizacija i drugi prijevod na ekranu.**

Zašto:
- **Publika:** pretraga „Surah Al-Kahf“ na engleskom je višestruko veća od bilo kojeg
  balkanskog jezika. Englesku pretragu koriste muslimani iz cijelog svijeta, uključujući
  arapski govorno područje, Južnu Aziju i dijasporu.
- **Zarada:** reklame za gledaoce iz SAD-a, UK-a, Njemačke, Skandinavije i zemalja Zaljeva
  plaćaju znatno više (CPM) od reklama za gledaoce s Balkana.
- **Vaša prednost:** malo je kvalitetnih kanala s **bosanskim** prijevodom. Ta niša (BiH,
  Sandžak, Kosovo, dijaspora u DE/AT/CH/SE/US) vam daje lojalnu publiku od prvog dana.
- **YouTube lokalizacija:** skripta za svaki video upisuje naslov i opis na **bosanskom,
  njemačkom, turskom i arapskom**. Gledalac automatski vidi naslov na jeziku svog uređaja,
  pa dobijate više tržišta bez više kanala.
- **Titlovi (CC)** na 5 jezika: YouTube ih indeksira, a to pomaže pretrazi.

Na ekranu: **arapski + engleski (Pickthall) + bosanski (Korkut, uz dozvolu)**.
Titlovi: EN, BS, DE, TR, SQ.

## Učači

U `src/reciters.py` ih je 20, sa nazivima foldera na everyayah.com. Za izbor:

- **Najslušaniji** (za rast pretragom): Mishary Alafasy, Abdurrahman as-Sudais, Maher al-Muaiqly,
  Abdul Basit, Mahmoud al-Husary, Saad al-Ghamdi.
- **Najemotivniji** (za posebnu plejlistu): Muhammad Siddiq al-Minshawi (mujawwad), Abdul Basit
  (mujawwad), Yasser ad-Dossari, Nasser al-Qatami, Muhammad Ayyub, Ali Jaber, Hani ar-Rifai,
  Muhammad Jibreel.

Pravni uslovi za audio su u `PRAVA_I_PRAVILA.md`, tačka 2. Za monetizaciju je najbolji
**vlastiti hafiz**: jedinstven glas i nema Content ID problema.

## Plan objave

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

1. Complete Qur'an – svih 114 sura
2. Džuz Amme (78–114), kratke sure za učenje napamet
3. Petak – El-Kehf
4. Sure za noć – Mulk, Sedžda, Vakia, Ja-Sin
5. Zaštita – Fatiha, Bekare (Ajetul-kursija), Ihlas, Felek, Nas
6. Kazivanja o vjerovjesnicima
7. Najemotivnija učenja (ista sura, različiti učači)
