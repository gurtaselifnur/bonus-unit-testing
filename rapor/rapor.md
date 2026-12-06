# BONUS Modülü Birim Testi – Rapor

## 1. Amaç ve BONUS Modülünün Çalışması (Ceyda)

## 2. Çoklu Koşul Kapsama – Test 1–3 (Arzu)
Çoklu koşul kapsama (multicondition coverage), her karar ifadesindeki koşulların tüm doğru/yanlış kombinasyonlarının en az bir testte sınanmasını ister. Yalnızca kararın sonucunu (doğru/yanlış) değil, kararı oluşturan her koşulun hangi değerle katkı yaptığını da kontrol ettiği için karar kapsamadan daha güçlüdür.

BONUS modülünün ilk kararı, `ESIZE <= 0` veya `DSIZE <= 0` ise ERRCODE = 1 döndürüp işlemi sonlandırmaktır. Bu iki koşulun dört kombinasyonu vardır:

| Test | ESIZE = 0 | DSIZE = 0 | Beklenen sonuç |
|---|---|---|---|
| 1 | Doğru | Doğru | ERRCODE = 1, veri değişmez |
| 2 | Doğru | Yanlış | ERRCODE = 1, veri değişmez |
| 3 | Yanlış | Doğru | ERRCODE = 1, veri değişmez |
| 4 | Yanlış | Yanlış | Asıl işleme geçilir (Bölüm 3) |

Test 1–3, kararın "erken çıkış" dalını üç farklı yoldan tetikler. Böylece koşullardan yalnızca birinin kontrol edildiği (ör. sadece `employees` boşluğuna bakılan) bir uygulama Test 2 veya Test 3'te yakalanır.

Her testte yalnızca dönüş kodu değil, verilerin değişmediği de doğrulanır. Bunun için çağrıdan önce `snapshot()` ile listelerin derin kopyası alınır, çağrıdan sonra `assert_unchanged()` maaşlar dahil tüm kayıtların aynı kaldığını kontrol eder. Özellikle Test 3, departman listesi boşken çalışan maaşlarının yanlışlıkla güncellenmediğini sınar.

Diğer testler için ortak yardımcılar da bu bölümde yazıldı: `assert_only_salaries_changed()` maaş dışındaki alanların, liste uzunluklarının, kayıt sırasının ve departman verilerinin değişmediğini; `assert_salaries()` ise maaşları `pytest.approx` ile kayan nokta yuvarlama farklarına toleranslı biçimde karşılaştırır.

## 3. Çoklu Koşul Kapsama – Test 4 (Buse)

## 4. Sınır Değer Analizi – Test 5–6 (Pelin)

## 5. Hata Tahmini – Test 7 (Elif)

## 6. Sonuç ve Test Çıktısı (Elif)
