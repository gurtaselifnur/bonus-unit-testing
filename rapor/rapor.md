# BONUS Modülü Birim Testi – Rapor

## 1. Amaç ve BONUS Modülünün Çalışması (Ceyda)

BONUS modülü, en yüksek satışlı departman veya departmanlardaki çalışanların maaşını artırır. `bonus(employees, departments)` fonksiyonu çalışan (`name`, `code`, `dept`, `salary`) ve departman (`dept`, `sales`) listelerini alır ve maaşları yerinde günceller. Maaşı 150000.00 ve üzerinde olan veya yönetici olan (`code = "M"`) çalışanlara 1000.00, diğerlerine 2000.00 eklenir.

Fonksiyon üç koddan birini döndürür: 0 işlemin hatasız tamamlandığını, 1 listelerden en az birinin boş olduğunu (veri değişmez), 2 ise en yüksek satışlı departmanlardan en az birinde çalışan bulunmadığını gösterir. 2 durumunda diğer departmanlar işlenmeye devam eder.

## 2. Çoklu Koşul Kapsama – Test 1–3 (Arzu)

Çoklu koşul kapsama, bir karardaki koşulların bütün doğru/yanlış kombinasyonlarının en az bir kez sınanmasını ister; yalnızca kararın sonucuna bakan karar kapsamadan bu yüzden daha güçlüdür. Modülün ilk kararı, `ESIZE <= 0` veya `DSIZE <= 0` ise ERRCODE = 1 döndürmektir:

| Test | ESIZE <= 0 | DSIZE <= 0 | Beklenen sonuç |
|---|---|---|---|
| 1 | Doğru | Doğru | ERRCODE = 1, veri değişmez |
| 2 | Doğru | Yanlış | ERRCODE = 1, veri değişmez |
| 3 | Yanlış | Doğru | ERRCODE = 1, veri değişmez |
| 4 | Yanlış | Yanlış | Asıl işleme geçilir (Bölüm 3) |

Test 1–3'te erken çıkış beklenir ama her birini farklı bir koşul tetikler. Böylece koşullardan birini kontrol etmeyi unutan bir kod Test 2 veya Test 3'te yakalanır. Testlerde dönüş kodunun yanında verilerin değişmediği de `snapshot()` ve `assert_unchanged()` ile doğrulanır. Diğer testlerin kullandığı ortak yardımcılar da bu bölümde yazılmıştır: `assert_only_salaries_changed()` maaş dışındaki verilerin aynı kaldığını, `assert_salaries()` ise maaşları `pytest.approx` ile yuvarlama farklarına toleranslı biçimde kontrol eder.

## 3. Çoklu Koşul Kapsama – Test 4 (Buse)

Test 4, ilk kararın dördüncü kombinasyonunu (iki liste de dolu) ve asıl işleme kısmındaki artış kararını (maaş ≥ 150000.00 **veya** code = "M") sınar. Artış kararındaki iki koşulun dört kombinasyonu farklı çalışanlarla tek testte denenir:

| Çalışan | Yönetici mi | Maaş ≥ 150000.00 | Beklenen artış |
|---|---|---|---|
| JONES | Evet | Evet | +1000.00 |
| WARNS | Evet | Hayır | +1000.00 |
| TOY | Hayır | Evet | +1000.00 |
| LORIN | Hayır | Hayır | +2000.00 |

Ayrıca en yüksek satışlı olmayan D32'deki SMITH'in maaşının değişmediği ve satışta berabere olan D42, D95 ve D44'ün hepsinin işlendiği kontrol edilir. D44'te çalışan olmadığı için beklenen kod 2'dir; diğer departmanlardaki güncellemelerin korunduğu da doğrulanır.

## 4. Sınır Değer Analizi – Test 5–6 (Pelin)

Sınır değer analizi, hataların en çok girdi aralıklarının kenarlarında ortaya çıktığı varsayımına dayanır; bu yüzden her sınırın hemen altı, tam kendisi ve hemen üstü denenir.

**Test 5**, 150000.00 eşiğini yönetici olmayan üç çalışanla dener: ALLY (149999.99) +2000, BEST (150000.00) +1000, CELTO (150000.01) +1000 alır. BEST'in +1000 alması karşılaştırmanın `>` değil `>=` olduğunu doğrular. Satışta berabere olan D33 ve D36'nın ikisinin de işlendiği kontrol edilir; beklenen kod 0'dır.

**Test 6**, listelerin boş olmadığı en küçük durumu (1 çalışan, 1 departman) dener. Yönetici CHIEF 298999.99'dan 299999.99'a, yani ödevdeki maaş üst sınırına çıkar; beklenen kod 0'dır. Boyutun 0 olduğu alt sınır Test 1–3'te kapsanmıştır.

## 5. Hata Tahmini – Test 7 (Elif)

Hata tahmini, programcının yanılma olasılığının yüksek olduğu yeri deneyime dayanarak tahmin edip tam o durumu hedefleyen bir test yazmaktır. BONUS modülünde şüpheli nokta ERRCODE = 2 durumudur: programcı çalışansız bir departman bulunca hemen 2 döndürüp çıkabilir, oysa ödevdeki ERRCODE tanımına göre diğer departmanlar işlenmeye devam etmelidir.

Test 7'de D66 ve D67 eşit en yüksek satışa (20000.00) sahiptir ve çalışansız D66 listede önce gelir. Doğru uygulama kodu 2 yapar ama D67'ye devam eder: DOLE 10000.00'dan 12000.00'a çıkar, departmanı listede olmayan FORD'un maaşı değişmez. Hatalı sürüm de 2 döndürdüğü için yalnızca dönüş koduna bakan bir test bu hatayı kaçırırdı; Test 7 maaşları da kontrol ettiği için yakalar.

## 6. Sonuç ve Test Çıktısı (Elif)

Yedi test `pytest -v` ile çalıştırılmış ve hepsi geçmiştir:

```
test_bonus.py::test_1_iki_liste_de_bos PASSED
test_bonus.py::test_2_calisan_listesi_bos PASSED
test_bonus.py::test_3_departman_listesi_bos PASSED
test_bonus.py::test_4_tum_kosul_kombinasyonlari PASSED
test_bonus.py::test_5_150000_esiginin_uc_tarafi PASSED
test_bonus.py::test_6_tek_calisan_tek_departman PASSED
test_bonus.py::test_7_calisansiz_departman_once_gelince_isleme_devam_eder PASSED
7 passed
```

Testlerin hatalı kodu da yakaladığını göstermek için `hata_kontrol.py` betiği `bonus()` içine sırayla yedi küçük hata koymuş ve her seferinde testleri yeniden çalıştırmıştır:

| Bilerek yapılan hata | Başarısız olan testler |
|---|---|
| Yalnızca `employees` boşluğu kontrol ediliyor | 3 |
| Yalnızca `departments` boşluğu kontrol ediliyor | 2 |
| `salary >= 150000.00` yerine `salary > 150000.00` | 5 |
| Artış koşulunda `or` yerine `and` | 4, 5 |
| Hata kodu 2 hiç verilmiyor | 4, 7 |
| Yalnızca ilk en yüksek satışlı departman işleniyor | 4, 5, 7 |
| İlk çalışansız departmanda hemen 2 döndürülüyor | 7 |

Hataların hepsi en az bir test tarafından yakalanmıştır. Son hatayı ise yalnızca Test 7 yakalar: Test 4'teki çalışansız departman (D44) listenin sonunda olduğu için erken dönüş sonucu değiştirmez. Bu, sistematik tekniklerin yanında hata tahmininin de neden gerekli olduğunu göstermektedir.