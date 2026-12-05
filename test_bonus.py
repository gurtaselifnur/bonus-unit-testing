import copy
import pytest
from bonus import bonus

# Kural: Herkes YALNIZCA kendi başlığının altına yazar (merge conflict olmasın diye).
# Her test kendi verisini kendi içinde tanımlar; dosya başında paylaşılan veri yok.


# ===== ORTAK YARDIMCI (Arzu) =====


# ===== ÇOKLU KOŞUL KAPSAMA: Test 1–3 (Arzu) =====


# ===== ÇOKLU KOŞUL KAPSAMA: Test 4 (Buse) =====


# ===== SINIR DEĞER ANALİZİ: Test 5–6 (Pelin) =====

def _degismedi_kontrol(once_emp, sonra_emp, once_dep, sonra_dep): # ortak yardımcı eklendıgınde fonksiyon adı düzeltilecek
    """Maaş dışında hiçbir şeyin değişmediğini doğrular (geçici yardımcı)."""
    assert len(sonra_emp) == len(once_emp)
    for i in range(len(once_emp)):
        assert sonra_emp[i]["name"] == once_emp[i]["name"]
        assert sonra_emp[i]["code"] == once_emp[i]["code"]
        assert sonra_emp[i]["dept"] == once_emp[i]["dept"]
    assert sonra_dep == once_dep

def test_5_150000_esiginin_uc_tarafi(): # Test 5 - Sınır Değer Analizi 
    """Sınır değer analizi: 150000'in hemen altı, tam kendisi ve hemen üstü.
    D33 ve D36 satışta berabere; ikisi de işlenmeli. Beklenen kod 0."""
    employees = [
        {"name": "ALLY",  "code": "E", "dept": "D36", "salary": 149999.99},
        {"name": "BEST",  "code": "E", "dept": "D33", "salary": 150000.00},
        {"name": "CELTO", "code": "E", "dept": "D33", "salary": 150000.01},
    ]
    departments = [
        {"dept": "D33", "sales": 55400.01},
        {"dept": "D36", "sales": 55400.01},
    ]
    once_emp = copy.deepcopy(employees)
    once_dep = copy.deepcopy(departments)

    error_code = bonus(employees, departments)

    assert error_code == 0
    assert employees[0]["salary"] == pytest.approx(151999.99)  # ALLY  +2000 (<150k)
    assert employees[1]["salary"] == pytest.approx(151000.00)  # BEST  +1000 (tam sınır)
    assert employees[2]["salary"] == pytest.approx(151000.01)  # CELTO +1000 (>150k)
    _degismedi_kontrol(once_emp, employees, once_dep, departments)

def test_6_tek_calisan_tek_departman(): # Test 6 - Sınır Değer Analizi
    """Sınır değer analizi: liste boyutu 1 ve çıktı üst sınırı 299999.99.
    Beklenen kod 0."""
    employees = [
        {"name": "CHIEF", "code": "M", "dept": "D99", "salary": 298999.99},
    ]
    departments = [
        {"dept": "D99", "sales": 99000.00},
    ]
    # Fonksiyondan önce kopya alıyoruz, sonra maaş dışında bir şey değişmiş mi bakacağız
    once_emp = copy.deepcopy(employees)
    once_dep = copy.deepcopy(departments)

    error_code = bonus(employees, departments)

    # Max departmanların hepsinde çalışan var, bu yüzden hata kodu 0 olmalı
    # Float toplamında küçük yuvarlama farkı olabileceği için pytest.approx kullanıldı
    assert error_code == 0
    assert employees[0]["salary"] == pytest.approx(299999.99)  # yönetici → +1000

    _degismedi_kontrol(once_emp, employees, once_dep, departments)

# ===== HATA TAHMİNİ: Test 7 (Elif) =====
