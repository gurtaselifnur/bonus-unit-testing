from bonus import bonus

# Kural: Herkes YALNIZCA kendi başlığının altına yazar (merge conflict olmasın diye).
# Her test kendi verisini kendi içinde tanımlar; dosya başında paylaşılan veri yok.


# ===== ORTAK YARDIMCI (Arzu) =====


# ===== ÇOKLU KOŞUL KAPSAMA: Test 1–3 (Arzu) =====


# ===== ÇOKLU KOŞUL KAPSAMA: Test 4 (Buse) =====


# ===== SINIR DEĞER ANALİZİ: Test 5–6 (Pelin) =====


# ===== HATA TAHMİNİ: Test 7 (Elif) =====

# Senaryo: en yüksek satışlı iki departman var (D66 ve D67, 20000.00).
# D66 listede önce geliyor ve hiç çalışanı yok. Akla gelen hata: bonus()
# ilk eşleşmeyen departmanda hemen dönerse D67'deki DOLE hiç işlenmez.


def test_7_calisansiz_departman_once_gelince_isleme_devam_eder():
    employees = [
        {"name": "DOLE", "code": "E", "dept": "D67", "salary": 10000.00},
        {"name": "FORD", "code": "E", "dept": "D22", "salary": 33333.33},
    ]
    departments = [
        {"dept": "D66", "sales": 20000.00},
        {"dept": "D67", "sales": 20000.00},
    ]
    before = snapshot(employees, departments)

    error_code = bonus(employees, departments)

    assert error_code == 2
    # DOLE: yönetici değil ve 150000.00 altında -> +2000.00
    # FORD: D22 en yüksek satışlı değil -> değişmez
    assert_salaries(employees, [12000.00, 33333.33])
    assert_only_salaries_changed(before, employees, departments)