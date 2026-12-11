import threading
import time

THREAD = 8
ARTIS = 25000
BEKLENEN = THREAD * ARTIS

# 1. Kilitsiz (Hatalı) Sayaç
sayac1 = 0
def kilitsiz_artir():
    global sayac1
    for _ in range(ARTIS):
        temp = sayac1
        sayac1 = temp + 1

# 2. Kilitli (Doğru) Sayaç
sayac2 = 0
kilit = threading.Lock()
def kilitli_artir():
    global sayac2
    for _ in range(ARTIS):
        with kilit:
            temp = sayac2
            sayac2 = temp + 1

# Thread'leri başlatıp süreyi ölçen fonksiyon
def test_et(fonksiyon):
    basla = time.perf_counter()
    isler = []
    for _ in range(THREAD):
        t = threading.Thread(target=fonksiyon)
        isler.append(t)
        t.start()
    for t in isler:
        t.join()
    return (time.perf_counter() - basla) * 1000

print("Test | Beklenen | Kilitsiz | Kilitli | Süre (ms)")
print("-" * 50)

for i in range(1, 6):
    sayac1 = 0
    sure1 = test_et(kilitsiz_artir)
    
    sayac2 = 0
    sure2 = test_et(kilitli_artir)
    
    print(f"{i:<4} | {BEKLENEN:<8} | {sayac1:<8} | {sayac2:<7} | {sure1:.0f} / {sure2:.0f}")
