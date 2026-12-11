# Senkronizasyon Mekanizmaları Projesi

Python `threading` modülü ile kilitli ve kilitsiz sayaç davranışlarını karşılaştırdım.

## Tutarlılık Test Tablosu
*8 Thread, 25.000 Artış (Beklenen: 200.000)*

| Test No | Beklenen | Kilitsiz | Kilitli | Süre (Kilitsiz / Kilitli) |
| :---: | :---: | :---: | :---: | :---: |
| **1** | 200.000 | 200.000 | 200.000 | 40 ms / 182 ms |
| **2** | 200.000 | 200.000 | 200.000 | 40 ms / 142 ms |
| **3** | 200.000 | 200.000 | 200.000 | 45 ms / 152 ms |
| **4** | 200.000 | 200.000 | 200.000 | 35 ms / 132 ms |
| **5** | 200.000 | 200.000 | 200.000 | 35 ms / 140 ms |

## Sonuç ve Değerlendirme

* **Karşılaştırma:** Python'daki GIL mekanizması nedeniyle kilitsiz testlerde de veri kaybı olmadı ve her iki yöntemde de **200.000** sonucuna ulaşıldı.
* **Sınırlılık:** Testler tek cihazda ve standart Python ortamında yapıldı.
* **Çıkarımlar:**
  1. Kilit (`Lock`) kullanımı veri tutarlılığını sağlar.
  2. Kilit mekanizması işlemleri beklettiği için çalışma süresini yaklaşık **3.5 - 4 kat** uzatır.
