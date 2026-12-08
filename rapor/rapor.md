# BONUS Modülü Birim Testi – Rapor

## 1. Amaç ve BONUS Modülünün Çalışması (Ceyda)

## 2. Çoklu Koşul Kapsama – Test 1–3 (Arzu)

## 3. Çoklu Koşul Kapsama – Test 4 (Buse)

## 4. Sınır Değer Analizi – Test 5–6 (Pelin)

Sınır değer analizi, hataların en sık girdi aralıklarının kenarlarında ortaya çıktığı varsayımına dayanır. Bu nedenle her sınırın hemen altı, tam kendisi ve hemen üstü ayrı ayrı denenir. BONUS modülünde üç sınır öne çıkar: maaş artışını belirleyen 150000.00 eşiği, liste boyutlarının alt sınırı ve maaşın ulaşabileceği üst değer.

**Test 5 – 150000 eşiği.** Artış kuralı `salary >= 150000.00` koşuluna bağlıdır. Eşiğin üç tarafı, yönetici olmayan (`code = "E"`) üç çalışanla denenmiştir:

| Çalışan | Başlangıç | Beklenen | Artış | Sınırın neresi |
|---|---|---|---|---|
| ALLY | 149999.99 | 151999.99 | +2000 | hemen altı |
| BEST | 150000.00 | 151000.00 | +1000 | tam sınır |
| CELTO | 150000.01 | 151000.01 | +1000 | hemen üstü |

BEST'in +1000 alması, karşılaştırmanın `>` değil `>=` olduğunu doğrular; kod yanlışlıkla `>` ile yazılırsa BEST +2000 alır ve test başarısız olur. Ayrıca D33 ve D36 en yüksek satışta (55400.01) berabere olduğundan ve ALLY D36'da, BEST ile CELTO D33'te çalıştığından, beraberlik durumunda iki departmanın da işlendiği kontrol edilir. En yüksek satışlı iki departmanda da çalışan bulunduğu için beklenen hata kodu 0'dır.

**Test 6 – Boyut ve çıktı sınırı.** Listelerin boş olmadığı en küçük durum (1 çalışan, 1 departman) denenmiştir. Tek departman (D99) doğal olarak en yüksek satışlı departmandır. Yönetici CHIEF 298999.99 → 299999.99 olur (+1000); bu, ödevde belirtilen maaş üst sınırına tam ulaşan çıktıdır. Hata kodu 0 beklenir. Boyutun 0 olduğu alt sınır ise Test 1–3'te kapsanmıştır.

Her iki testte de Bölüm 2'de anlatılan ortak yardımcılar kullanılmıştır: `bonus()` çağrılmadan önce `snapshot()` ile verilerin kopyası alınmış, `assert_salaries()` ile maaşlar ondalık yuvarlama farklarını tolere edecek şekilde `pytest.approx` ile karşılaştırılmış, `assert_only_salaries_changed()` ile de maaş dışındaki hiçbir verinin değişmediği doğrulanmıştır.

## 5. Hata Tahmini – Test 7 (Elif)

## 6. Sonuç ve Test Çıktısı (Elif)
