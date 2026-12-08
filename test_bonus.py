from bonus import bonus

# Kural: Herkes YALNIZCA kendi başlığının altına yazar (merge conflict olmasın diye).
# Her test kendi verisini kendi içinde tanımlar; dosya başında paylaşılan veri yok.


# ===== ORTAK YARDIMCI (Arzu) =====


# ===== ÇOKLU KOŞUL KAPSAMA: Test 1–3 (Arzu) =====


# ===== ÇOKLU KOŞUL KAPSAMA: Test 4 (Buse) =====


# ===== SINIR DEĞER ANALİZİ: Test 5–6 (Pelin) =====

# Test 5 - Sınır Değer Analizi (Boundary Value Analysis)
# 150000.00 eşiğinin hemen altı, tam kendisi ve hemen üstü denenir.
def test_5_150000_esiginin_uc_tarafi():
    employees = [
        {"name": "ALLY",  "code": "E", "dept": "D36", "salary": 149999.99},
        {"name": "BEST",  "code": "E", "dept": "D33", "salary": 150000.00},
        {"name": "CELTO", "code": "E", "dept": "D33", "salary": 150000.01},
    ]
    # D33 ve D36 aynı satışa sahip, ikisi de en yüksek, ikisi de işlenmeli
    departments = [
        {"dept": "D33", "sales": 55400.01},
        {"dept": "D36", "sales": 55400.01},
    ]
    before = snapshot(employees, departments)

    error_code = bonus(employees, departments)

    assert error_code == 0
    # ALLY +2000 (<150k), BEST +1000 (tam sınır), CELTO +1000 (>150k)
    assert_salaries(employees, [151999.99, 151000.00, 151000.01])
    assert_only_salaries_changed(before, employees, departments)

# Test 6 - Sınır Değer Analizi
# En küçük dolu liste boyutu (1) ve maaşın üst sınırı (299999.99) denenir.
def test_6_tek_calisan_tek_departman():
    employees = [
        {"name": "CHIEF", "code": "M", "dept": "D99", "salary": 298999.99},
    ]
    departments = [
        {"dept": "D99", "sales": 99000.00},
    ]
    before = snapshot(employees, departments)

    error_code = bonus(employees, departments)

    assert error_code == 0
    # CHIEF yönetici (code = "M"), bu yüzden +1000
    assert_salaries(employees, [299999.99])
    assert_only_salaries_changed(before, employees, departments)

# ===== HATA TAHMİNİ: Test 7 (Elif) =====
