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

Hata tahmini (error guessing), sistematik bir teknikten çok test edenin deneyimine dayanır: programcının nerede yanılma olasılığının yüksek olduğu tahmin edilir ve tam o durumu hedefleyen bir test yazılır.

BONUS modülünde şüpheli nokta, ERRCODE = 2 durumunun ele alınışıdır. Programcı, en yüksek satışlı bir departmanda çalışan bulamayınca hemen 2 döndürüp çıkmaya eğilimli olabilir. Bu durumda listede o departmandan sonra gelen diğer en yüksek satışlı departmanlar hiç işlenmez; oysa ödevdeki ERRCODE tanımına göre işleme devam edilmeli ve yapılan güncellemeler korunmalıdır.

Test 7 bu tahmini sınayacak şekilde kurulmuştur. D66 ve D67 eşit en yüksek satışa (20000.00) sahiptir ve çalışanı olmayan D66 listede önce gelir. Doğru bir uygulama D66'da hata kodunu 2 yapar ama D67'ye devam eder; D67'deki DOLE yönetici olmadığı ve maaşı 150000.00'ın altında olduğu için 10000.00'dan 12000.00'a çıkar. D22'deki FORD'un departmanı departman listesinde yer almadığından maaşı değişmez.

Test; dönüş kodunun 2 olduğunu, DOLE'un yeni maaşını, FORD'un maaşının korunduğunu ve maaş dışındaki hiçbir verinin değişmediğini doğrular. İlk hatada dönen bir `bonus()` sürümüyle denendiğinde test, DOLE'un maaşı 10000.00'da kaldığı için başarısız olmuştur. Yalnızca dönüş koduna bakan bir test bu hatayı kaçırırdı, çünkü hatalı sürüm de 2 döndürür.

## 6. Sonuç ve Test Çıktısı (Elif)

Ödevde istenen yedi test durumu `test_bonus.py` dosyasında pytest ile yazılmış ve `bonus()` fonksiyonu üzerinde çalıştırılmıştır. Testlerin tamamı başarılıdır:

```
$ pytest -v
platform darwin -- Python 3.14.0, pytest-9.2.0, pluggy-1.7.0
collected 7 items

test_bonus.py::test_1_iki_liste_de_bos PASSED                                   [ 14%]
test_bonus.py::test_2_calisan_listesi_bos PASSED                                [ 28%]
test_bonus.py::test_3_departman_listesi_bos PASSED                              [ 42%]
test_bonus.py::test_4_tum_kosul_kombinasyonlari PASSED                          [ 57%]
test_bonus.py::test_5_150000_esiginin_uc_tarafi PASSED                          [ 71%]
test_bonus.py::test_6_tek_calisan_tek_departman PASSED                          [ 85%]
test_bonus.py::test_7_calisansiz_departman_once_gelince_isleme_devam_eder PASSED [100%]

================================ 7 passed in 0.02s ================================
```

Aynı testler, depodaki GitHub Actions iş akışı sayesinde her push ve pull request'te otomatik olarak da çalıştırılmıştır.

| Test | Teknik | Sınanan durum | Beklenen kod |
|---|---|---|---|
| 1 | Çoklu koşul kapsama | İki liste de boş | 1 |
| 2 | Çoklu koşul kapsama | Yalnızca çalışan listesi boş | 1 |
| 3 | Çoklu koşul kapsama | Yalnızca departman listesi boş | 1 |
| 4 | Çoklu koşul kapsama | Artış kararının dört kombinasyonu, en yüksek satışlı olmayan departman, beraberlik, çalışansız departman | 2 |
| 5 | Sınır değer analizi | 150000.00 eşiğinin altı, kendisi ve üstü | 0 |
| 6 | Sınır değer analizi | Tek çalışan / tek departman, 299999.99 üst sınırı | 0 |
| 7 | Hata tahmini | Çalışansız departman listede önce geldiğinde işleme devam edilmesi | 2 |

Testlerin yalnızca doğru kodu geçirmekle kalmayıp hatalı kodu da yakaladığını göstermek için `bonus()` fonksiyonunda bilerek küçük hatalar yapılmış ve test takımı her biri için yeniden çalıştırılmıştır. Bu işlem `hata_kontrol.py` betiğiyle otomatik yapılmıştır; betik her hatayı sırayla `bonus.py`'ye uygular, testleri çalıştırır ve sonunda dosyayı orijinal hâline döndürür:

| Bilerek yapılan hata | Başarısız olan testler |
|---|---|
| Yalnızca `employees` boşluğu kontrol ediliyor | 3 |
| Yalnızca `departments` boşluğu kontrol ediliyor | 2 |
| `salary >= 150000.00` yerine `salary > 150000.00` | 5 |
| Artış koşulunda `or` yerine `and` | 4, 5 |
| Hata kodu 2 hiç verilmiyor | 4, 7 |
| Yalnızca ilk en yüksek satışlı departman işleniyor | 4, 5, 7 |
| İlk çalışansız departmanda hemen 2 döndürülüyor | 7 |

Yedi hatalı sürümün hepsi en az bir test tarafından yakalanmıştır. Son satır özellikle dikkat çekicidir: bu hatayı yalnızca Test 7 yakalar. Test 4'te de çalışansız bir departman (D44) vardır, ancak listenin sonunda olduğu için erken dönüş sonucu değiştirmez. Bu durum, sistematik tekniklerin yanında hata tahmininin de neden gerekli olduğunu göstermektedir.

Sonuç olarak çoklu koşul kapsama, modülün iki kararındaki koşul kombinasyonlarını; sınır değer analizi, 150000.00 eşiğini ve liste ile maaş sınırlarını; hata tahmini ise ERRCODE = 2 durumunda işleme devam edilmesini sınamıştır. Her testte dönüş kodunun yanında maaşlar ve maaş dışındaki verilerin değişmediği de doğrulandığından, yalnızca dönüş koduna bakan bir test takımının kaçıracağı hatalar da yakalanmıştır.
