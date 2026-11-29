# -*- coding: utf-8 -*-
"""
Učači i nazivi njihovih foldera na everyayah.com (audio po ajetu: {folder}/{SSS}{AAA}.mp3).

VAŽNO (prava): snimci pripadaju učačima / izdavačima. everyayah.com ih nudi za ličnu,
nekomercijalnu upotrebu. Za MONETIZOVAN kanal trebate pisanu dozvolu (vidi docs/PRAVA_I_PRAVILA.md).
Nazive foldera provjerite na https://everyayah.com/recitations_ayat.html prije prvog renderovanja.
"""

RECITERS = {
    # ključ: (puno ime, everyayah folder, stil, zašto je izabran)
    "alafasy":        ("Mishary Rashid Alafasy", "Alafasy_128kbps", "murattal", "najslušaniji učač na svijetu, čist i emotivan glas"),
    "abdulbasit_m":   ("Abdul Basit Abdus-Samad (mujawwad)", "Abdul_Basit_Mujawwad_128kbps", "mujawwad", "legenda; najemotivnije mujawwad učenje"),
    "abdulbasit":     ("Abdul Basit Abdus-Samad (murattal)", "Abdul_Basit_Murattal_192kbps", "murattal", "klasik, idealan za cijeli hatm"),
    "minshawi_m":     ("Muhammad Siddiq al-Minshawi (mujawwad)", "Minshawy_Mujawwad_192kbps", "mujawwad", "duboko skrušeno, 'plačni' ton"),
    "minshawi":       ("Muhammad Siddiq al-Minshawi (murattal)", "Minshawy_Murattal_128kbps", "murattal", "besprijekoran tedžvid"),
    "husary":         ("Mahmoud Khalil al-Husary", "Husary_128kbps", "murattal", "standard tedžvida, odličan za učenje"),
    "sudais":         ("Abdurrahman as-Sudais", "Abdurrahmaan_As-Sudais_192kbps", "murattal", "imam Mesdžidul-Harama"),
    "shuraim":        ("Saud ash-Shuraim", "Saood_ash-Shuraym_128kbps", "murattal", "imam Mesdžidul-Harama"),
    "maher":          ("Maher al-Muaiqly", "MaherAlMuaiqly128kbps", "murattal", "imam Mesdžidul-Harama, smiren glas"),
    "ghamdi":         ("Saad al-Ghamdi", "Ghamadi_40kbps", "murattal", "vrlo popularan, nježan ton"),
    "ajmy":           ("Ahmed ibn Ali al-Ajmy", "ahmed_ibn_ali_al_ajamy_128kbps", "murattal", "snažan, emotivan glas"),
    "qatami":         ("Nasser al-Qatami", "Nasser_Alqatami_128kbps", "murattal", "jedan od najemotivnijih modernih učača"),
    "dossari":        ("Yasser ad-Dossari", "Yasser_Ad-Dussary_128kbps", "murattal", "izuzetno emotivan, poznat po teravijama"),
    "ayyub":          ("Muhammad Ayyub", "Muhammad_Ayyoub_128kbps", "murattal", "imam Poslanikove džamije, mehko i dirljivo"),
    "jibreel":        ("Muhammad Jibreel", "Muhammad_Jibreel_128kbps", "murattal", "poznat po dirljivim dovama"),
    "shatri":         ("Abu Bakr ash-Shatri", "Abu_Bakr_Ash-Shaatree_128kbps", "murattal", "melodičan i miran"),
    "rifai":          ("Hani ar-Rifai", "Hani_Rifai_192kbps", "murattal", "vrlo emotivan, skrušen"),
    "ali_jaber":      ("Ali Jaber", "Ali_Jaber_64kbps", "murattal", "nezaboravan, nježan glas"),
    "qahtani":        ("Khalid al-Qahtani", "Khaalid_Abdullaah_al-Qahtaanee_192kbps", "murattal", "smirujuće učenje"),
    "fares":          ("Fares Abbad", "Fares_Abbad_64kbps", "murattal", "mehak i dubok glas"),
}

# Preporuka za listu "najemotivnijih" (playlist varijante)
MOST_EMOTIONAL = ["minshawi_m", "abdulbasit_m", "dossari", "qatami", "ayyub", "ali_jaber", "rifai", "jibreel"]
MOST_POPULAR = ["alafasy", "sudais", "maher", "abdulbasit", "husary", "ghamdi"]

EVERYAYAH = "https://everyayah.com/data/{folder}/{s:03d}{a:03d}.mp3"
