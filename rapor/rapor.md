# BONUS Modülü Birim Testi – Rapor

**Ders:** Yazılım Test ve Doğrulama
**Grup No:** 5
**Grup Üyeleri:** Elif Nur Gürtaş (240229042), Pelin Başıbüyük (230229032), Arzu Bingül (230229056), Busenaz Erdoğan (230229064), Ceyda Kırmızıbayrak (260229085)

## 1. BONUS Modülünün Çalışması

BONUS modülü, Myers, Badgett ve Sandler'ın *The Art of Software Testing* (3. baskı) kitabındaki Şekil 5.2'de verilen PL/I modülünün Python uyarlamasıdır. `bonus(employees, departments)` fonksiyonu çalışan (`name`, `code`, `dept`, `salary`) ve departman (`dept`, `sales`) listelerini alır. ESIZE ve DSIZE ayrı parametre değildir, `len(employees)` ve `len(departments)` ile elde edilir.

Fonksiyon önce listelerden biri boşsa veriye dokunmadan ERRCODE = 1 döndürür. Sonra en yüksek satış tutarını bulur ve satışı bu değere eşit olan **her** departmanın çalışanlarını işler: maaşı 150000.00 ve üzerinde olan veya yönetici olan (`code = "M"`) çalışanın maaşı 1000.00, diğerlerininki 2000.00 artırılır. Maaşlar yerinde güncellenir, başka hiçbir veri değişmez. En yüksek satışlı bir departmanda çalışan bulunamazsa ERRCODE = 2 olarak işaretlenir ama kalan departmanlar işlenmeye devam eder. Hata yoksa ERRCODE = 0 döner.

## 2. Testlerin Uygulanması

Yedi test `test_bonus.py` dosyasında pytest ile ayrı fonksiyonlar olarak yazılmıştır ve her biri kendi girdilerini tanımladığı için bağımsız çalışır. Her testte girdilerin kopyası alınır (`snapshot()`), `bonus()` çağrılır ve üç şey doğrulanır: dönüş kodu, değişmemesi gerekenler dahil her çalışanın son maaşı (`assert_salaries()`, `pytest.approx` ile) ve diğer verilerin değişmediği (Test 1–3'te `assert_unchanged()`, Test 4–7'de `assert_only_salaries_changed()`).

## 3. Çoklu Koşul Kapsama (Test 1–4)

Çoklu koşul kapsama, bir karardaki koşulların bütün doğru/yanlış kombinasyonlarının en az bir kez sınanmasını ister. Yalnızca kararın sonucuna bakan karar kapsamadan daha güçlüdür, çünkü bir koşulun hiç değerlendirilmediği hataları da ortaya çıkarır.

**İlk karar:** `ESIZE <= 0` veya `DSIZE <= 0` ise ERRCODE = 1.

| Test | ESIZE <= 0 | DSIZE <= 0 | Beklenen sonuç |
|---|---|---|---|
| 1 | Doğru | Doğru | ERRCODE = 1 |
| 2 | Doğru | Yanlış | ERRCODE = 1 |
| 3 | Yanlış | Doğru | ERRCODE = 1 |
| 4 | Yanlış | Yanlış | Asıl işleme geçilir |

Test 1–3'ü farklı koşullar tetikler, böylece koşullardan yalnızca birini kontrol eden kod Test 2 veya 3'te yakalanır.

**Artış kararı:** Maaş ≥ 150000.00 veya `code = "M"`. Test 4 dört kombinasyonu farklı çalışanlarla sınar:

| Çalışan | Yönetici mi | Maaş ≥ 150000.00 | Beklenen artış |
|---|---|---|---|
| JONES | Evet | Evet | +1000.00 |
| WARNS | Evet | Hayır | +1000.00 |
| TOY | Hayır | Evet | +1000.00 |
| LORIN | Hayır | Hayır | +2000.00 |

Test 4 ayrıca departman seçimindeki koşulları da kapsar: en yüksek satışlı olmayan D32'deki SMITH'in maaşı değişmez, satışta berabere olan D42, D95 ve D44'ün hepsi işlenir. D44'te çalışan olmadığı için "çalışan bulunamadı" dalı da çalışır ve beklenen kod 2'dir.

## 4. Sınır Değer Analizi (Test 5–6)

Sınır değer analizi, hataların en çok girdi aralıklarının kenarlarında çıktığı varsayımıyla her sınırın hemen altını, kendisini ve hemen üstünü dener.

**Test 5**, 150000.00 eşiğini yönetici olmayan üç çalışanla dener. ALLY (149999.99) +2000.00, BEST (150000.00) +1000.00, CELTO (150000.01) +1000.00 alır. BEST'in +1000.00 alması karşılaştırmanın `>` değil `>=` olduğunu doğrular. Berabere olan D33 ve D36'nın ikisi de işlenir.

**Test 6**, liste boyutlarının alt sınırına en yakın dolu durumu (1 çalışan, 1 departman) dener. Yönetici CHIEF'in maaşı 298999.99'dan 299999.99'a, yani ödevde kabul edilen maaş üst sınırına çıkar. Boyutun 0 olduğu sınır Test 1–3'te kapsanmıştır.

## 5. Hata Tahmini (Test 7)

Hata tahmini, programcının yanılma olasılığı yüksek bir yeri deneyimle tahmin edip o durumu hedefleyen bir test yazmaktır. Burada şüpheli nokta ERRCODE = 2 durumudur: programcı çalışansız bir departman bulunca hemen 2 döndürüp çıkabilir, oysa diğer uygun departmanların işlenmesine devam edilmelidir.

Test 7'de D66 ve D67 eşit en yüksek satışa (20000.00) sahiptir ve çalışansız D66 listede önce gelir. Doğru uygulama ERRCODE'u 2 yapar ama D67'ye devam eder: DOLE'un maaşı 10000.00'dan 12000.00'a çıkar, departmanı listede olmayan FORD'un maaşı değişmez. Hatalı sürüm de 2 döndürdüğü için bu hatayı yalnızca dönüş koduna bakan bir test kaçırır, maaşları da kontrol eden Test 7 ise yakalar.

## 6. Sonuç

Yedi test `pytest -v` ile çalıştırılmış ve hepsi geçmiştir. `hata_kontrol.py` betiği `bonus()` içine sırayla yedi küçük hata koyup testleri yeniden çalıştırmıştır:

| Bilerek yapılan hata | Başarısız olan testler |
|---|---|
| Yalnızca `employees` / yalnızca `departments` boşluğu kontrol ediliyor | 3 / 2 |
| `salary >= 150000.00` yerine `salary > 150000.00` | 5 |
| Artış koşulunda `or` yerine `and` | 4, 5 |
| Hata kodu 2 hiç verilmiyor | 4, 7 |
| Yalnızca ilk en yüksek satışlı departman işleniyor | 4, 5, 7 |
| İlk çalışansız departmanda hemen 2 döndürülüyor | 7 |

Hataların hepsi yakalanmıştır. Sonuncusunu yalnızca Test 7 yakalar, çünkü Test 4'teki çalışansız D44 listenin sonundadır.