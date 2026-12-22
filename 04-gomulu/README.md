# STM32 ile Servo Motor Açı Kontrolü ve UART Analizi

Wokwi üzerinde **STM32 NUCLEO-C031C6** kartıyla potansiyometreden okunan analog değere göre servo motor açısını kontrol eden, güncel açıyı 20×4 I²C LCD ekranda gösteren ve başlangıçta UART (`9600` baud, `8N1`) üzerinden `"Program basladi"` mesajını gönderip Logic Analyzer (`.vcd`) ile doğrulayan simülasyon projesidir.

## Kullanılan Bileşenler ve Görevleri

- **STM32 NUCLEO-C031C6:** Analog veriyi okuyan, servo için PWM sinyali üreten, I²C üzerinden LCD'yi süren ve UART üzerinden durum mesajı gönderen ana mikrodenetleyici kartı.
- **Potansiyometre:** Kullanıcıdan alınan mekanik çevirme hareketini değişken analog gerilime çevirir (`0–180°` açı kontrolü).
- **Servo Motor:** `D9` pininden gelen PWM sinyaline göre hesaplanan açıya dönen hareket çıkışı.
- **20×4 I²C LCD Ekran (`0x27`):** Başlık (`Servo Kontrol`) ve anlık açı bilgisini (`Aci: ...°`) gösterir.
- **Wokwi Logic Analyzer:** `PA2` (`USART2_TX`) hattındaki dijital `0`/`1` geçişlerini kaydedip `.vcd` dosyası olarak dışa aktaran ölçüm aracı.

## Kullanılan Kütüphaneler

- **`Servo` (`<Servo.h>`):** Servo motorun PWM kontrolü ve açı konumlandırması.
- **`LiquidCrystal I2C` (`"LiquidCrystal_I2C.h"`):** `0x27` adresli 20×4 I²C LCD ekranın başlatılması ve metin/açı yazdırılması.

## Pin Bağlantıları

| Bileşen | Bileşen Pini | Nucleo Pini | Görev |
| :--- | :--- | :--- | :--- |
| Potansiyometre | `GND` / `VCC` / `SIG` | `GND` / `5V` / `A0` | Analog gerilim girişi (ADC) |
| Servo Motor | `GND` / `V+` / `PWM` | `GND` / `5V` / `D9` | PWM açı kontrolü |
| 20×4 I²C LCD | `GND` / `VCC` / `SDA` / `SCL` | `GND` / `5V` / `D2` / `D8` | I²C haberleşme (`0x27`) |
| Logic Analyzer | `GND` / `D0` | `GND` / `PA2` | Donanımsal UART `TX` kaydı |

## Yazılım Akışı (`sketch.ino`)

- **`setup()`:** `9600` baud hızında seri haberleşmeyi başlatır ve `"Program basladi"` mesajını gönderir; ADC çözünürlüğünü 10 bit (`0–1023`) olarak ayarlar, servoyu `D9` pinine bağlar ve LCD'ye başlık yazar.
- **`loop()`:** `A0` pinindeki değeri okuyup `0–180°` aralığına ölçekler; yalnızca açı değiştiğinde (`aci != eskiAci`) servoyu hareket ettirip LCD'nin ikinci satırını günceller.

## UART Doğrulama ve Protokol Analizi

- **Protokol:** `9600` baud, `8` veri biti, parite yok, `1` stop biti (`8N1`), boşta `HIGH`
- **Gönderilen mesaj:** `Program basladi\r\n` (`17` bayt)
- **Hex karşılığı:** `50 72 6F 67 72 61 6D 20 62 61 73 6C 61 64 69 0D 0A`
- **Kayıt dosyası:** `wokwi-logic.vcd` (`10.32 s`, `105` kenar geçişi)
- **Bit süresi:** Teorik `104,17 µs`; ölçülen `104,15 µs – 104,18 µs`
- **Mesaj aralığı:** `102,08 ms – 120,14 ms`

### Örnek Karakter Bit Zamanlaması: `'P'` (`0x50`)

- `102,08 ms` öncesi: `1` (`HIGH`) — Boşta durum (*Idle*)
- `102,08 – 102,18 ms`: `0` (`LOW`) — Start biti
- `102,18 – 103,01 ms`: `00001010` — Veri bitleri (LSB → MSB; tersten `01010000` = `0x50` = `'P'`)
- `103,01 – 103,13 ms`: `1` (`HIGH`) — Stop biti ve sonraki `'r'` karakteri öncesi kısa boşta bekleme

## Ekran Görüntüleri
### Çalışan Simülasyon (`180°` ve Seri Monitör)
![Çalışan Simülasyon](<Ekran görüntüsü 2026-12-22 100232.png>)

### UART Yakın Plan (`0x50 'P'`, `'r'`, `'o'`)
![UART Yakın Plan](<Ekran görüntüsü 2026-12-22 095543.png>)

### Çalışan Simülasyon (`180°` ve Seri Monitör)
![Çalışan Simülasyon](calisan-simulasyon-180.png)

### UART Yakın Plan (`0x50 'P'`, `'r'`, `'o'`)
![UART Yakın Plan](uart-detay-P.png)

## Dosyalar

- `sketch.ino`: Ana kontrol yazılımı
- `diagram.json`: Wokwi devre bağlantı şeması
- `libraries.txt`: Proje kütüphane listesi
- `wokwi-logic.vcd`: Logic Analyzer UART kayıt dosyası
