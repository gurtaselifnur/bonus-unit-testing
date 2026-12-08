import copy

import pytest

from bonus import bonus

# Kural: Herkes YALNIZCA kendi başlığının altına yazar (merge conflict olmasın diye).
# Her test kendi verisini kendi içinde tanımlar; dosya başında paylaşılan veri yok.


# ===== ORTAK YARDIMCI (Arzu) =====


def snapshot(employees, departments):
    return copy.deepcopy(employees), copy.deepcopy(departments)


def assert_only_salaries_changed(before, employees, departments):
    emp_before, dept_before = before

    assert len(employees) == len(emp_before)
    assert len(departments) == len(dept_before)
    assert departments == dept_before

    for now, old in zip(employees, emp_before):
        assert set(now) == set(old)
        for key in old:
            if key != "salary":
                assert now[key] == old[key]


def assert_salaries(employees, expected):
    actual = [emp["salary"] for emp in employees]
    assert actual == pytest.approx(expected, abs=1e-6)


def assert_unchanged(before, employees, departments):
    emp_before, dept_before = before

    assert employees == emp_before
    assert departments == dept_before


# ===== ÇOKLU KOŞUL KAPSAMA: Test 1–3 (Arzu) =====


def test_1_iki_liste_de_bos():
    employees = []
    departments = []
    before = snapshot(employees, departments)

    error_code = bonus(employees, departments)

    assert error_code == 1
    assert_unchanged(before, employees, departments)


def test_2_calisan_listesi_bos():
    employees = []
    departments = [
        {"dept": "D42", "sales": 10000.00},
        {"dept": "D95", "sales": 8000.00},
    ]
    before = snapshot(employees, departments)

    error_code = bonus(employees, departments)

    assert error_code == 1
    assert_unchanged(before, employees, departments)


def test_3_departman_listesi_bos():
    employees = [
        {"name": "JONES", "code": "M", "dept": "D42", "salary": 210000.00},
        {"name": "LORIN", "code": "E", "dept": "D42", "salary": 100000.00},
    ]
    departments = []
    before = snapshot(employees, departments)

    error_code = bonus(employees, departments)

    assert error_code == 1
    assert_unchanged(before, employees, departments)


# ===== ÇOKLU KOŞUL KAPSAMA: Test 4 (Buse) =====
# ESIZE > 0 ve DSIZE > 0: asıl işleme geçilir. Tek testte şunlar birlikte sınanır:
# yönetici / yönetici değil, maaş >= 150000.00 / < 150000.00,
# en yüksek satışlı olmayan departman (D32) ve çalışanı olmayan en yüksek satışlı departman (D44).


def test_4_tum_kosul_kombinasyonlari():
    employees = [
        {"name": "JONES", "code": "M", "dept": "D42", "salary": 210000.00},
        {"name": "WARNS", "code": "M", "dept": "D95", "salary": 120000.00},
        {"name": "LORIN", "code": "E", "dept": "D42", "salary": 100000.00},
        {"name": "TOY", "code": "E", "dept": "D95", "salary": 160000.00},
        {"name": "SMITH", "code": "E", "dept": "D32", "salary": 140000.00},
    ]
    departments = [
        {"dept": "D42", "sales": 10000.00},
        {"dept": "D32", "sales": 8000.00},
        {"dept": "D95", "sales": 10000.00},
        {"dept": "D44", "sales": 10000.00},
    ]
    before = snapshot(employees, departments)

    error_code = bonus(employees, departments)

    # D44 en yüksek satışlı ama çalışanı yok -> 2
    assert error_code == 2
    assert_salaries(
        employees,
        [
            211000.00,  # JONES: yönetici -> +1000.00
            121000.00,  # WARNS: yönetici, 150000.00 altında -> +1000.00
            102000.00,  # LORIN: yönetici değil, 150000.00 altında -> +2000.00
            161000.00,  # TOY: yönetici değil, 150000.00 ve üstü -> +1000.00
            140000.00,  # SMITH: D32 en yüksek satışlı değil -> değişmez
        ],
    )
    assert_only_salaries_changed(before, employees, departments)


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
    # FORD: D22 departman listesinde yok -> değişmez
    assert_salaries(employees, [12000.00, 33333.33])
    assert_only_salaries_changed(before, employees, departments)
