from bonus import bonus

# Kural: Herkes YALNIZCA kendi başlığının altına yazar (merge conflict olmasın diye).
# Her test kendi verisini kendi içinde tanımlar; dosya başında paylaşılan veri yok.


# ===== ORTAK YARDIMCI (Arzu) =====


# ===== ÇOKLU KOŞUL KAPSAMA: Test 1–3 (Arzu) =====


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


# ===== HATA TAHMİNİ: Test 7 (Elif) =====
