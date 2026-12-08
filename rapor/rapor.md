# BONUS Modülü Birim Testi – Rapor

## 1. Amaç ve BONUS Modülünün Çalışması (Ceyda)

## 2. Çoklu Koşul Kapsama – Test 1–3 (Arzu)
Çoklu koşul kapsamada amaç, bir karardaki koşulların bütün doğru/yanlış kombinasyonlarını en az bir kez test etmektir. Karar kapsamada sadece kararın sonucunun doğru ve yanlış çıkması yeterliyken, burada her koşulun ayrı ayrı hangi değeri aldığına da bakılır. Bu yüzden karar kapsamadan daha güçlü bir yöntemdir.

BONUS modülündeki ilk karar şudur: `ESIZE <= 0` veya `DSIZE <= 0` ise ERRCODE = 1 döndürülür ve modülden çıkılır. Bu kararda iki koşul olduğu için dört kombinasyon vardır:

| Test | ESIZE <= 0 | DSIZE <= 0 | Beklenen sonuç |
|---|---|---|---|
| 1 | Doğru | Doğru | ERRCODE = 1, veri değişmez |
| 2 | Doğru | Yanlış | ERRCODE = 1, veri değişmez |
| 3 | Yanlış | Doğru | ERRCODE = 1, veri değişmez |
| 4 | Yanlış | Yanlış | Asıl işleme geçilir (Bölüm 3) |

Test 1, 2 ve 3'te modülün erken çıkması bekleniyor ama her birinde buna farklı bir koşul sebep oluyor. Bu sayede programcı koşullardan birini kontrol etmeyi unutmuşsa bu hata yakalanır. Örneğin sadece `employees` listesinin boş olup olmadığına bakan bir kod Test 3'te, sadece `departments` listesine bakan bir kod ise Test 2'de başarısız olur.

Testlerde sadece dönüş koduna bakmadık, verilerin değişmediğini de kontrol ettik. Bunun için `bonus()` çağrılmadan önce `snapshot()` ile listelerin derin kopyasını aldık. Çağrıdan sonra da `assert_unchanged()` ile maaşlar dahil hiçbir kaydın değişmediğini doğruladık. Test 3 burada özellikle önemli, çünkü departman listesi boşken çalışanların maaşlarının yanlışlıkla güncellenip güncellenmediğini kontrol ediyor.

Ayrıca diğer testlerde de kullanılan ortak yardımcı fonksiyonları bu bölümde yazdık. `assert_only_salaries_changed()`, maaş dışındaki alanların, liste uzunluklarının, kayıtların sırasının ve departman verilerinin aynı kaldığını kontrol eder. `assert_salaries()` ise maaşları `pytest.approx` ile karşılaştırır. Böylece ondalıklı sayılardaki küçük yuvarlama farkları yüzünden testler boşuna başarısız olmaz.

## 3. Çoklu Koşul Kapsama – Test 4 (Buse)

## 4. Sınır Değer Analizi – Test 5–6 (Pelin)

## 5. Hata Tahmini – Test 7 (Elif)

## 6. Sonuç ve Test Çıktısı (Elif)
