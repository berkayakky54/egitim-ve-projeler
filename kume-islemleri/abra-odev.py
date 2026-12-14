import json
import time

dosya_adi = input("Dosya adini girin: ")

with open(dosya_adi, "r") as dosya:
    veriler = json.load(dosya)

kume_a = set(veriler["liste_a"])
kume_b = set(veriler["liste_b"])

basla = time.time()
birlesim = kume_a.union(kume_b)
birlesim_sure = time.time() - basla

basla = time.time()
kesisim = kume_a.intersection(kume_b)
kesisim_sure = time.time() - basla

basla = time.time()
fark_ab = kume_a.difference(kume_b)
fark_ab_sure = time.time() - basla

basla = time.time()
fark_ba = kume_b.difference(kume_a)
fark_ba_sure = time.time() - basla

sonuclar = {
    "birlesim": {"sonuc": list(birlesim), "sure": birlesim_sure},
    "kesisim": {"sonuc": list(kesisim), "sure": kesisim_sure},
    "fark_a_b": {"sonuc": list(fark_ab), "sure": fark_ab_sure},
    "fark_b_a": {"sonuc": list(fark_ba), "sure": fark_ba_sure}
}

with open("sonuclar.json", "w") as dosya:
    json.dump(sonuclar, dosya, indent=4)

print("Sonuçlar sonuclar.json dosyasina kaydedildi.")