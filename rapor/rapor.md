# BONUS Modülü Birim Testi – Rapor

## 1. Amaç ve BONUS Modülünün Çalışması (Ceyda)

## 2. Çoklu Koşul Kapsama – Test 1–3 (Arzu)

## 3. Çoklu Koşul Kapsama – Test 4 (Buse)

## 4. Sınır Değer Analizi – Test 5–6 (Pelin)

## 5. Hata Tahmini – Test 7 (Elif)

Hata tahmini (error guessing), sistematik bir teknikten çok test edenin deneyimine dayanır: programcının nerede yanılma olasılığının yüksek olduğu tahmin edilir ve tam o durumu hedefleyen bir test yazılır.

BONUS modülünde şüpheli nokta, ERRCODE = 2 durumunun ele alınışıdır. Programcı, en yüksek satışlı bir departmanda çalışan bulamayınca hemen 2 döndürüp çıkmaya eğilimli olabilir. Bu durumda listede o departmandan sonra gelen diğer en yüksek satışlı departmanlar hiç işlenmez; oysa tanıma göre işleme devam edilmeli ve yapılan güncellemeler korunmalıdır.

Test 7 bu tahmini sınayacak şekilde kurulmuştur. D66 ve D67 eşit en yüksek satışa (20000.00) sahiptir ve çalışanı olmayan D66 listede önce gelir. Doğru bir uygulama D66'da hata kodunu 2 yapar ama D67'ye devam eder; D67'deki DOLE yönetici olmadığı ve maaşı 150000.00'ın altında olduğu için 10000.00'dan 12000.00'a çıkar. D22'deki FORD en yüksek satışlı departmanda olmadığından değişmez.

Test; dönüş kodunun 2 olduğunu, DOLE'un yeni maaşını, FORD'un maaşının korunduğunu ve maaş dışındaki hiçbir verinin değişmediğini doğrular. İlk hatada dönen bir `bonus()` sürümüyle denendiğinde test, DOLE'un maaşı 10000.00'da kaldığı için başarısız olmuştur. Yalnızca dönüş koduna bakan bir test bu hatayı kaçırırdı, çünkü hatalı sürüm de 2 döndürür.

## 6. Sonuç ve Test Çıktısı (Elif)
