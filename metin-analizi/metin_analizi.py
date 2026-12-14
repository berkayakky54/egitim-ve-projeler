import time

secim = input("1-Metin gir, 2-Dosya oku: ")
if secim == "1":
    metin = input("Metin: ")
else:
    metin = open(input("Dosya adi: "), "r").read()

# 1. Analiz
t1 = time.time()
kelimeler = metin.split()
kelime_sayisi = len(kelimeler)
cumle_sayisi = metin.count(".") + metin.count("!") + metin.count("?")

toplam_harf = 0
for k in kelimeler:
    toplam_harf = toplam_harf + len(k)

ortalama = round(toplam_harf / kelime_sayisi, 2)
en_sik = max(kelimeler, key=kelimeler.count)
analiz_sure = time.time() - t1

print("Kelime:", kelime_sayisi, "| En sik:", en_sik, "| Cumle:", cumle_sayisi, "| Ort:", ortalama)

# 2. Arama
aranan = input("Aranan kelime: ")
t2 = time.time()
bulunan = metin.count(aranan)
arama_sure = time.time() - t2
print("Bulunan:", bulunan)

# 3. Degistirme
degisen = 0
degis_sure = 0
if input("Degistirilsin mi? (e/h): ") == "e":
    yeni = input("Yeni kelime: ")
    t3 = time.time()
    metin = metin.replace(aranan, yeni)
    degis_sure = time.time() - t3
    degisen = bulunan
    open("guncel_metin.txt", "w").write(metin)

# 4. Rapor
rapor = (
    "Kelime Sayisi: " + str(kelime_sayisi) + "\n"
    "En Sik Kelime: " + en_sik + "\n"
    "Cumle Sayisi: " + str(cumle_sayisi) + "\n"
    "Ortalama Uzunluk: " + str(ortalama) + "\n"
    "Aranan: " + aranan + " | Eslesme: " + str(bulunan) + " | Degisen: " + str(degisen) + "\n"
    "Analiz Suresi: " + str(analiz_sure) + "\n"
    "Arama Suresi: " + str(arama_sure) + "\n"
    "Degistirme Suresi: " + str(degis_sure)
)

open("operation_report.txt", "w").write(rapor)
print("Rapor 'operation_report.txt' dosyasina kaydedildi.")
