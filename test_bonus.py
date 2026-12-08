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


# ===== SINIR DEĞER ANALİZİ: Test 5–6 (Pelin) =====


# ===== HATA TAHMİNİ: Test 7 (Elif) =====