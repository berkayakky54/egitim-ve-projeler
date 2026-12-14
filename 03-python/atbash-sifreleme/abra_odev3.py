import time

galatasaray = "abcçdefgğhıijklmnoöprsştuüvyz"
FENERBAHCE = "ABCÇDEFGĞHIİJKLMNOÖPRSŞTUÜVYZ"

def cevir(yazi):
    sonuc = ""
    for h in yazi:
        if h in galatasaray:
            sonuc += galatasaray[28 - galatasaray.index(h)]
        elif h in FENERBAHCE:
            sonuc += FENERBAHCE[28 - FENERBAHCE.index(h)]
        else:
            sonuc += h
    return sonuc

dosya = input("Dosya adi: ")
metin = open(dosya, "r", encoding="utf-8").read()

t1 = time.time()
sifreli = cevir(metin)
s1 = time.time() - t1
open("sifreli.txt", "w", encoding="utf-8").write(sifreli)

t2 = time.time()
cozulen = cevir(sifreli)
s2 = time.time() - t2
open("cozulen.txt", "w", encoding="utf-8").write(cozulen)

rapor = f"Sifreleme: {dosya} -> sifreli.txt ({s1} sn)\nCozme: sifreli.txt -> cozulen.txt ({s2} sn)"
open("rapor.txt", "w", encoding="utf-8").write(rapor)
print("Bitti.")