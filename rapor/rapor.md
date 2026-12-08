# BONUS Modülü Birim Testi – Rapor

## 1. Amaç ve BONUS Modülünün Çalışması (Ceyda)

## 2. Çoklu Koşul Kapsama – Test 1–3 (Arzu)

## 3. Çoklu Koşul Kapsama – Test 4 (Buse)

Test 4, ilk karardaki dördüncü kombinasyonu (ESIZE > 0, DSIZE > 0) sınar ve modülün asıl işleme kısmındaki kararları kapsar. Bu kısımda iki karar vardır: çalışanın departmanı en yüksek satışlı mı, ve artış miktarı ne olacak (maaş ≥ 150000.00 **veya** code = "M").

Artış kararındaki iki koşulun kombinasyonları farklı çalışanlarla tek testte sınanır:

| Çalışan | Yönetici mi | Maaş ≥ 150000.00 | Beklenen artış |
|---|---|---|---|
| JONES | Evet | Evet | +1000.00 |
| WARNS | Evet | Hayır | +1000.00 |
| TOY | Hayır | Evet | +1000.00 |
| LORIN | Hayır | Hayır | +2000.00 |

Ayrıca SMITH, en yüksek satışlı olmayan D32'de çalıştığı için maaşının değişmediği doğrulanır. D42, D95 ve D44 satışta berabere (10000.00) olduğundan beraberlik durumu da sınanır. D44'te hiç çalışan bulunmadığı için beklenen dönüş kodu 2'dir; daha önce yapılan maaş güncellemelerinin korunduğu da kontrol edilir. Çalışansız departmanın listede önce geldiği durum Test 7'de ayrıca sınanmıştır. Departman verileri ve maaş dışındaki alanların değişmediği `assert_only_salaries_changed()` ile doğrulanır.

## 4. Sınır Değer Analizi – Test 5–6 (Pelin)

## 5. Hata Tahmini – Test 7 (Elif)

## 6. Sonuç ve Test Çıktısı (Elif)
