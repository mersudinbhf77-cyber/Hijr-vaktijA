@echo off
chcp 65001 >nul
REM Preuzima svih 114 sura (Atcovi, Wikimedia Commons, CC0 / CC BY-SA 4.0) u folder "sure"
REM Pokretanje: dvoklik na ovaj fajl. Potreban Windows 10 ili noviji (curl je ugrađen).
if not exist sure mkdir sure
cd sure
if not exist 001.mp3 (
  echo [1/114] Al-Fatihah
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 001.mp3 "https://upload.wikimedia.org/wikipedia/commons/5/5f/Chapter_1%%2C_Al-Fatiha_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 002.mp3 (
  echo [2/114] Al-Baqarah
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 002.mp3 "https://upload.wikimedia.org/wikipedia/commons/4/4f/Chapter_2%%2C_Al-Baqarah_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 003.mp3 (
  echo [3/114] Ali 'Imran
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 003.mp3 "https://upload.wikimedia.org/wikipedia/commons/transcoded/3/39/Chapter_3%%2C_Al_Imran_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.wav/Chapter_3%%2C_Al_Imran_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.wav.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 004.mp3 (
  echo [4/114] An-Nisa
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 004.mp3 "https://upload.wikimedia.org/wikipedia/commons/4/4b/Chapter_4%%2C_An-Nisa_%%28Murattal%%29_v2_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 005.mp3 (
  echo [5/114] Al-Ma'idah
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 005.mp3 "https://upload.wikimedia.org/wikipedia/commons/9/9e/Chapter_5%%2C_Al-Ma%%27idah_%%28Murattal%%29_v2_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 006.mp3 (
  echo [6/114] Al-An'am
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 006.mp3 "https://upload.wikimedia.org/wikipedia/commons/d/da/Chapter_6%%2C_Al-An%%27am_%%28Murattal%%29_v2_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 007.mp3 (
  echo [7/114] Al-A'raf
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 007.mp3 "https://upload.wikimedia.org/wikipedia/commons/a/ab/Chapter_7%%2C_Al-A%%27raf_%%28Murattal%%29_v2_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 008.mp3 (
  echo [8/114] Al-Anfal
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 008.mp3 "https://upload.wikimedia.org/wikipedia/commons/4/44/Chapter_8%%2C_Al-Anfal_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 009.mp3 (
  echo [9/114] At-Tawbah
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 009.mp3 "https://upload.wikimedia.org/wikipedia/commons/transcoded/7/77/Chapter_9%%2C_At-Tawbah_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.wav/Chapter_9%%2C_At-Tawbah_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.wav.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 010.mp3 (
  echo [10/114] Yunus
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 010.mp3 "https://upload.wikimedia.org/wikipedia/commons/5/50/Chapter_10%%2C_Yunus_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 011.mp3 (
  echo [11/114] Hud
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 011.mp3 "https://upload.wikimedia.org/wikipedia/commons/8/8a/Chapter_11%%2C_Hud_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 012.mp3 (
  echo [12/114] Yusuf
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 012.mp3 "https://upload.wikimedia.org/wikipedia/commons/a/a3/Chapter_12%%2C_Yusuf_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 013.mp3 (
  echo [13/114] Ar-Ra'd
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 013.mp3 "https://upload.wikimedia.org/wikipedia/commons/7/73/Chapter_13%%2C_Ar-Ra%%27d_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 014.mp3 (
  echo [14/114] Ibrahim
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 014.mp3 "https://upload.wikimedia.org/wikipedia/commons/a/a6/Chapter_14%%2C_Ibrahim_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 015.mp3 (
  echo [15/114] Al-Hijr
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 015.mp3 "https://upload.wikimedia.org/wikipedia/commons/4/42/Chapter_15%%2C_Al-Hijr_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 016.mp3 (
  echo [16/114] An-Nahl
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 016.mp3 "https://upload.wikimedia.org/wikipedia/commons/8/8b/Chapter_16%%2C_An-Nahl_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 017.mp3 (
  echo [17/114] Al-Isra
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 017.mp3 "https://upload.wikimedia.org/wikipedia/commons/5/52/Chapter_17%%2C_Al-Isra_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 018.mp3 (
  echo [18/114] Al-Kahf
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 018.mp3 "https://upload.wikimedia.org/wikipedia/commons/2/2d/Chapter_18%%2C_Al-Kahf_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 019.mp3 (
  echo [19/114] Maryam
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 019.mp3 "https://upload.wikimedia.org/wikipedia/commons/3/3a/Chapter_19%%2C_Maryam_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 020.mp3 (
  echo [20/114] Taha
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 020.mp3 "https://upload.wikimedia.org/wikipedia/commons/7/76/Chapter_20%%2C_Ta-Ha_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 021.mp3 (
  echo [21/114] Al-Anbya
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 021.mp3 "https://upload.wikimedia.org/wikipedia/commons/c/c4/Chapter_21%%2C_Al-Anbiya_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 022.mp3 (
  echo [22/114] Al-Hajj
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 022.mp3 "https://upload.wikimedia.org/wikipedia/commons/f/fd/Chapter_22%%2C_Al-Hajj_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 023.mp3 (
  echo [23/114] Al-Mu'minun
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 023.mp3 "https://upload.wikimedia.org/wikipedia/commons/e/ef/Chapter_23%%2C_Al-Mu%%CA%%BCminun_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 024.mp3 (
  echo [24/114] An-Nur
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 024.mp3 "https://upload.wikimedia.org/wikipedia/commons/f/f0/Chapter_24%%2C_An-Nur_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 025.mp3 (
  echo [25/114] Al-Furqan
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 025.mp3 "https://upload.wikimedia.org/wikipedia/commons/4/4d/Chapter_25%%2C_Al-Furqan_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 026.mp3 (
  echo [26/114] Ash-Shu'ara
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 026.mp3 "https://upload.wikimedia.org/wikipedia/commons/0/05/Chapter_26%%2C_Ash-Shu%%27ara_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 027.mp3 (
  echo [27/114] An-Naml
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 027.mp3 "https://upload.wikimedia.org/wikipedia/commons/b/ba/Chapter_27%%2C_An-Naml_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 028.mp3 (
  echo [28/114] Al-Qasas
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 028.mp3 "https://upload.wikimedia.org/wikipedia/commons/c/ca/Chapter_28%%2C_Al-Qasas_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 029.mp3 (
  echo [29/114] Al-'Ankabut
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 029.mp3 "https://upload.wikimedia.org/wikipedia/commons/d/d2/Chapter_29%%2C_Al-Ankabut_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 030.mp3 (
  echo [30/114] Ar-Rum
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 030.mp3 "https://upload.wikimedia.org/wikipedia/commons/a/ad/Chapter_30%%2C_Ar-Rum_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 031.mp3 (
  echo [31/114] Luqman
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 031.mp3 "https://upload.wikimedia.org/wikipedia/commons/2/28/Chapter_31%%2C_Luqman_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 032.mp3 (
  echo [32/114] As-Sajdah
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 032.mp3 "https://upload.wikimedia.org/wikipedia/commons/e/ec/Chapter_32%%2C_As-Sajdah_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 033.mp3 (
  echo [33/114] Al-Ahzab
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 033.mp3 "https://upload.wikimedia.org/wikipedia/commons/2/2b/Chapter_33%%2C_Al-Ahzab_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 034.mp3 (
  echo [34/114] Saba
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 034.mp3 "https://upload.wikimedia.org/wikipedia/commons/0/00/Chapter_34%%2C_Saba_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 035.mp3 (
  echo [35/114] Fatir
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 035.mp3 "https://upload.wikimedia.org/wikipedia/commons/9/9b/Chapter_35%%2C_Fatir_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 036.mp3 (
  echo [36/114] Ya-Sin
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 036.mp3 "https://upload.wikimedia.org/wikipedia/commons/5/5b/Chapter_36%%2C_Ya-Sin_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 037.mp3 (
  echo [37/114] As-Saffat
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 037.mp3 "https://upload.wikimedia.org/wikipedia/commons/f/f2/Chapter_37%%2C_As-Saaffat_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 038.mp3 (
  echo [38/114] Sad
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 038.mp3 "https://upload.wikimedia.org/wikipedia/commons/a/a8/Chapter_38%%2C_Sad_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 039.mp3 (
  echo [39/114] Az-Zumar
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 039.mp3 "https://upload.wikimedia.org/wikipedia/commons/2/22/Chapter_39%%2C_Az-Zumar_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 040.mp3 (
  echo [40/114] Ghafir
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 040.mp3 "https://upload.wikimedia.org/wikipedia/commons/a/a8/Chapter_40%%2C_Ghafir_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 041.mp3 (
  echo [41/114] Fussilat
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 041.mp3 "https://upload.wikimedia.org/wikipedia/commons/f/f1/Chapter_41%%2C_Fussilat_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 042.mp3 (
  echo [42/114] Ash-Shuraa
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 042.mp3 "https://upload.wikimedia.org/wikipedia/commons/7/70/Chapter_42%%2C_Ash-Shura_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 043.mp3 (
  echo [43/114] Az-Zukhruf
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 043.mp3 "https://upload.wikimedia.org/wikipedia/commons/6/64/Chapter_43%%2C_Az-Zukhruf_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 044.mp3 (
  echo [44/114] Ad-Dukhan
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 044.mp3 "https://upload.wikimedia.org/wikipedia/commons/f/fd/Chapter_44%%2C_Ad-Dukhan_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 045.mp3 (
  echo [45/114] Al-Jathiyah
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 045.mp3 "https://upload.wikimedia.org/wikipedia/commons/b/b4/Chapter_45%%2C_Al-Jathiya_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 046.mp3 (
  echo [46/114] Al-Ahqaf
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 046.mp3 "https://upload.wikimedia.org/wikipedia/commons/a/a6/Chapter_46%%2C_Al-Ahqaf_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 047.mp3 (
  echo [47/114] Muhammad
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 047.mp3 "https://upload.wikimedia.org/wikipedia/commons/d/df/Chapter_47%%2C_Muhammad_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 048.mp3 (
  echo [48/114] Al-Fath
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 048.mp3 "https://upload.wikimedia.org/wikipedia/commons/5/54/Chapter_48%%2C_Al-Fath_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 049.mp3 (
  echo [49/114] Al-Hujurat
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 049.mp3 "https://upload.wikimedia.org/wikipedia/commons/a/aa/Chapter_49%%2C_Al-Hujurat_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 050.mp3 (
  echo [50/114] Qaf
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 050.mp3 "https://upload.wikimedia.org/wikipedia/commons/c/cd/Chapter_50%%2C_Qaf_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 051.mp3 (
  echo [51/114] Adh-Dhariyat
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 051.mp3 "https://upload.wikimedia.org/wikipedia/commons/7/77/Chapter_51%%2C_Adh-Dhariyat_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 052.mp3 (
  echo [52/114] At-Tur
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 052.mp3 "https://upload.wikimedia.org/wikipedia/commons/c/c4/Chapter_52%%2C_At-Tur_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 053.mp3 (
  echo [53/114] An-Najm
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 053.mp3 "https://upload.wikimedia.org/wikipedia/commons/c/ca/Chapter_53%%2C_An-Najm_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 054.mp3 (
  echo [54/114] Al-Qamar
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 054.mp3 "https://upload.wikimedia.org/wikipedia/commons/2/2d/Chapter_54%%2C_Al-Qamar_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 055.mp3 (
  echo [55/114] Ar-Rahman
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 055.mp3 "https://upload.wikimedia.org/wikipedia/commons/d/d9/Chapter_55%%2C_Ar-Rahman_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 056.mp3 (
  echo [56/114] Al-Waqi'ah
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 056.mp3 "https://upload.wikimedia.org/wikipedia/commons/8/86/Chapter_56%%2C_Al-Waqi%%27a_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 057.mp3 (
  echo [57/114] Al-Hadid
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 057.mp3 "https://upload.wikimedia.org/wikipedia/commons/5/57/Chapter_57%%2C_Al-Hadid_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 058.mp3 (
  echo [58/114] Al-Mujadila
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 058.mp3 "https://upload.wikimedia.org/wikipedia/commons/2/29/Chapter_58%%2C_Al-Mujadila_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 059.mp3 (
  echo [59/114] Al-Hashr
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 059.mp3 "https://upload.wikimedia.org/wikipedia/commons/e/ed/Chapter_59%%2C_Al-Hashr_%%28Murattal%%29_v2_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 060.mp3 (
  echo [60/114] Al-Mumtahanah
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 060.mp3 "https://upload.wikimedia.org/wikipedia/commons/0/0b/Chapter_60%%2C_Al-Mumtahanah_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 061.mp3 (
  echo [61/114] As-Saf
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 061.mp3 "https://upload.wikimedia.org/wikipedia/commons/1/11/Chapter_61%%2C_As-Saff_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 062.mp3 (
  echo [62/114] Al-Jumu'ah
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 062.mp3 "https://upload.wikimedia.org/wikipedia/commons/f/f6/Chapter_62%%2C_Al-Jumu%%27ah_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 063.mp3 (
  echo [63/114] Al-Munafiqun
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 063.mp3 "https://upload.wikimedia.org/wikipedia/commons/3/36/Chapter_63%%2C_Al-Munafiqun_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 064.mp3 (
  echo [64/114] At-Taghabun
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 064.mp3 "https://upload.wikimedia.org/wikipedia/commons/4/49/Chapter_64%%2C_At-Taghabun_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 065.mp3 (
  echo [65/114] At-Talaq
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 065.mp3 "https://upload.wikimedia.org/wikipedia/commons/c/c9/Chapter_65%%2C_At-Talaq_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 066.mp3 (
  echo [66/114] At-Tahrim
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 066.mp3 "https://upload.wikimedia.org/wikipedia/commons/e/e5/Chapter_66%%2C_At-Tahrim_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 067.mp3 (
  echo [67/114] Al-Mulk
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 067.mp3 "https://upload.wikimedia.org/wikipedia/commons/6/6e/Chapter_67%%2C_Al-Mulk_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 068.mp3 (
  echo [68/114] Al-Qalam
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 068.mp3 "https://upload.wikimedia.org/wikipedia/commons/8/8b/Chapter_68%%2C_Al-Qalam_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 069.mp3 (
  echo [69/114] Al-Haqqah
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 069.mp3 "https://upload.wikimedia.org/wikipedia/commons/6/6a/Chapter_69%%2C_Al-Haqqa_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 070.mp3 (
  echo [70/114] Al-Ma'arij
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 070.mp3 "https://upload.wikimedia.org/wikipedia/commons/e/e3/Chapter_70%%2C_Al-Maarij_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 071.mp3 (
  echo [71/114] Nuh
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 071.mp3 "https://upload.wikimedia.org/wikipedia/commons/transcoded/e/ef/Chapter_71%%2C_Nuh_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.wav/Chapter_71%%2C_Nuh_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.wav.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 072.mp3 (
  echo [72/114] Al-Jinn
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 072.mp3 "https://upload.wikimedia.org/wikipedia/commons/transcoded/9/9a/Chapter_72%%2C_Al-Jinn_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.wav/Chapter_72%%2C_Al-Jinn_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.wav.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 073.mp3 (
  echo [73/114] Al-Muzzammil
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 073.mp3 "https://upload.wikimedia.org/wikipedia/commons/5/5a/Chapter_73%%2C_Al-Muzzammil_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 074.mp3 (
  echo [74/114] Al-Muddaththir
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 074.mp3 "https://upload.wikimedia.org/wikipedia/commons/7/7e/Chapter_74%%2C_Al-Muddaththir_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 075.mp3 (
  echo [75/114] Al-Qiyamah
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 075.mp3 "https://upload.wikimedia.org/wikipedia/commons/2/21/Chapter_75%%2C_Al-Qiyama_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 076.mp3 (
  echo [76/114] Al-Insan
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 076.mp3 "https://upload.wikimedia.org/wikipedia/commons/5/5d/Chapter_76%%2C_Al-Insan_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 077.mp3 (
  echo [77/114] Al-Mursalat
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 077.mp3 "https://upload.wikimedia.org/wikipedia/commons/6/63/Chapter_77%%2C_Al-Mursalat_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 078.mp3 (
  echo [78/114] An-Naba
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 078.mp3 "https://upload.wikimedia.org/wikipedia/commons/3/38/Chapter_78%%2C_An-Naba_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 079.mp3 (
  echo [79/114] An-Nazi'at
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 079.mp3 "https://upload.wikimedia.org/wikipedia/commons/0/07/Chapter_79%%2C_An-Nazi%%27at_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 080.mp3 (
  echo [80/114] 'Abasa
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 080.mp3 "https://upload.wikimedia.org/wikipedia/commons/0/00/Chapter_80%%2C_Abasa_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 081.mp3 (
  echo [81/114] At-Takwir
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 081.mp3 "https://upload.wikimedia.org/wikipedia/commons/6/63/Chapter_81%%2C_At-Takwir_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 082.mp3 (
  echo [82/114] Al-Infitar
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 082.mp3 "https://upload.wikimedia.org/wikipedia/commons/8/8b/Chapter_82%%2C_Al-Infitar_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 083.mp3 (
  echo [83/114] Al-Mutaffifin
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 083.mp3 "https://upload.wikimedia.org/wikipedia/commons/7/70/Chapter_83%%2C_Al-Mutaffifin_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 084.mp3 (
  echo [84/114] Al-Inshiqaq
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 084.mp3 "https://upload.wikimedia.org/wikipedia/commons/7/71/Chapter_84%%2C_Al-Inshiqaq_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 085.mp3 (
  echo [85/114] Al-Buruj
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 085.mp3 "https://upload.wikimedia.org/wikipedia/commons/b/b8/Chapter_85%%2C_Al-Burooj_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 086.mp3 (
  echo [86/114] At-Tariq
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 086.mp3 "https://upload.wikimedia.org/wikipedia/commons/d/df/Chapter_86%%2C_At-Tariq_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 087.mp3 (
  echo [87/114] Al-A'la
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 087.mp3 "https://upload.wikimedia.org/wikipedia/commons/6/6b/Chapter_87%%2C_Al-Ala_%%28Murattal%%29_v2_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 088.mp3 (
  echo [88/114] Al-Ghashiyah
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 088.mp3 "https://upload.wikimedia.org/wikipedia/commons/5/52/Chapter_88%%2C_Al-Ghashiyah_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 089.mp3 (
  echo [89/114] Al-Fajr
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 089.mp3 "https://upload.wikimedia.org/wikipedia/commons/3/36/Chapter_89._Al-Fajr_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 090.mp3 (
  echo [90/114] Al-Balad
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 090.mp3 "https://upload.wikimedia.org/wikipedia/commons/0/0f/Chapter_90%%2C_Al-Balad_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 091.mp3 (
  echo [91/114] Ash-Shams
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 091.mp3 "https://upload.wikimedia.org/wikipedia/commons/b/b6/Chapter_91%%2C_Ash-Shams_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 092.mp3 (
  echo [92/114] Al-Layl
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 092.mp3 "https://upload.wikimedia.org/wikipedia/commons/f/f4/Chapter_92%%2C_Al-Layl_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 093.mp3 (
  echo [93/114] Ad-Duhaa
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 093.mp3 "https://upload.wikimedia.org/wikipedia/commons/f/f5/Chapter_93%%2C_Ad-Dhuha_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 094.mp3 (
  echo [94/114] Ash-Sharh
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 094.mp3 "https://upload.wikimedia.org/wikipedia/commons/9/96/Chapter_94%%2C_Ash-Sharh_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 095.mp3 (
  echo [95/114] At-Tin
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 095.mp3 "https://upload.wikimedia.org/wikipedia/commons/4/43/Chapter_95%%2C_At-Tin_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 096.mp3 (
  echo [96/114] Al-'Alaq
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 096.mp3 "https://upload.wikimedia.org/wikipedia/commons/9/91/Chapter_96%%2C_Al-Alaq_%%28Murattal%%29_v2_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 097.mp3 (
  echo [97/114] Al-Qadr
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 097.mp3 "https://upload.wikimedia.org/wikipedia/commons/a/a7/Chapter_97%%2C_Al-Qadr_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 098.mp3 (
  echo [98/114] Al-Bayyinah
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 098.mp3 "https://upload.wikimedia.org/wikipedia/commons/8/8e/Chapter_98%%2C_Al-Bayyina_%%28Murattal%%29_v2-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 099.mp3 (
  echo [99/114] Az-Zalzalah
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 099.mp3 "https://upload.wikimedia.org/wikipedia/commons/a/a7/Chapter_99%%2C_Al-Zalzalah_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 100.mp3 (
  echo [100/114] Al-'Adiyat
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 100.mp3 "https://upload.wikimedia.org/wikipedia/commons/b/b8/Chapter_100%%2C_Al-Adiyat_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 101.mp3 (
  echo [101/114] Al-Qari'ah
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 101.mp3 "https://upload.wikimedia.org/wikipedia/commons/8/8e/Chapter_101%%2C_Al-Qaria_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 102.mp3 (
  echo [102/114] At-Takathur
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 102.mp3 "https://upload.wikimedia.org/wikipedia/commons/0/06/Chapter_102%%2C_At-Takathur_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 103.mp3 (
  echo [103/114] Al-'Asr
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 103.mp3 "https://upload.wikimedia.org/wikipedia/commons/1/19/Chapter_103%%2C_Al-Asr_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 104.mp3 (
  echo [104/114] Al-Humazah
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 104.mp3 "https://upload.wikimedia.org/wikipedia/commons/b/bd/Chapter_104%%2C_Al-Humazah_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 105.mp3 (
  echo [105/114] Al-Fil
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 105.mp3 "https://upload.wikimedia.org/wikipedia/commons/d/dc/Chapter_105%%2C_Al-Fil_%%28Murattal%%29_v2_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 106.mp3 (
  echo [106/114] Quraysh
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 106.mp3 "https://upload.wikimedia.org/wikipedia/commons/1/1e/Chapter_106%%2C_Quraysh_%%28Murattal%%29_v2_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 107.mp3 (
  echo [107/114] Al-Ma'un
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 107.mp3 "https://upload.wikimedia.org/wikipedia/commons/3/32/Chapter_107%%2C_Al-Ma%%27un_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 108.mp3 (
  echo [108/114] Al-Kawthar
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 108.mp3 "https://upload.wikimedia.org/wikipedia/commons/9/91/Chapter_108%%2C_Al-Kawthar_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 109.mp3 (
  echo [109/114] Al-Kafirun
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 109.mp3 "https://upload.wikimedia.org/wikipedia/commons/0/0e/Chapter_109%%2C_Al-Kafirun_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 110.mp3 (
  echo [110/114] An-Nasr
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 110.mp3 "https://upload.wikimedia.org/wikipedia/commons/c/cd/Chapter_110%%2C_An-Nasr_%%28Murattal%%29_v2_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 111.mp3 (
  echo [111/114] Al-Masad
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 111.mp3 "https://upload.wikimedia.org/wikipedia/commons/c/cf/Chapter_111%%2C_Al-Masad_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 112.mp3 (
  echo [112/114] Al-Ikhlas
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 112.mp3 "https://upload.wikimedia.org/wikipedia/commons/2/20/Chapter_112%%2C_Al-Ikhlas_%%28Murattal%%29_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 113.mp3 (
  echo [113/114] Al-Falaq
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 113.mp3 "https://upload.wikimedia.org/wikipedia/commons/a/ac/Chapter_113%%2C_Al-Falaq_%%28Murattal%%29_v2_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
if not exist 114.mp3 (
  echo [114/114] An-Nas
  curl -L --fail --retry 6 --retry-delay 30 -A "QuranVideoBuilder/1.0 (educational project)" -o 114.mp3 "https://upload.wikimedia.org/wikipedia/commons/8/82/Chapter_114%%2C_Al-Nas_%%28Murattal%%29_v2_-_Recitation_of_the_Holy_Qur%%27an.mp3"
  timeout /t 3 /nobreak >nul
)
echo.
echo GOTOVO! Svih 114 sura je u folderu "sure".
echo Ako je neka sura preskocena zbog greske, samo ponovo pokrenite ovaj fajl.
pause
