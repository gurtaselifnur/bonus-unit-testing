# BONUS Modülü Birim Testi – Rapor

## 1. Amaç ve BONUS Modülünün Çalışması (Ceyda)
BONUS modülü, en yüksek satış tutarına sahip departman veya departmanlardaki çalışanların maaşını artırır. `bonus(employees, departments)` fonksiyonu iki liste alır: çalışan kayıtları (`name`, `code`, `dept`, `salary`) ve departman kayıtları (`dept`, `sales`).

Maaşı 150000.00 ve üzerinde olan veya yönetici olan (`code = "M"`) çalışanlara 1000.00, diğerlerine 2000.00 artış uygulanır. Maaşlar verilen liste üzerinde yerinde güncellenir; diğer veriler değiştirilmez.

Fonksiyon üç koddan birini döndürür: 0 işlemin hatasız tamamlandığını, 1 listelerden en az birinin boş olduğunu, 2 ise en yüksek satışlı departmanlardan en az birinde çalışan bulunmadığını gösterir. 2 durumunda diğer departmanlar işlenmeye devam eder.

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
