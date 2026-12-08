"""BONUS modülü – The Art of Software Testing (3. baskı), Şekil 5.2'nin Python uyarlaması."""


def bonus(employees, departments):
    """En yüksek satışlı departman(lar)daki çalışanların maaşlarını yerinde günceller.

    Dönüş (ERRCODE):
        0 -> hata yok
        1 -> employees veya departments boş (veri değişmez)
        2 -> en yüksek satışlı departmanlardan en az birinde çalışan yok
    """
    raise NotImplementedError  # Ceyda dolduracak


def main():
    employees = [
        {
            "name": "John",
            "code": "E",
            "dept": "D42",
            "salary": 21000.00,
        },
        {
            "name": "Jane",
            "code": "E",
            "dept": "D42",
            "salary": 150000.00,
        },
    ]
    departments = [
        {"dept": "D42", "sales": 100000.00},
        {"dept": "D32", "sales": 80000.00},
    ]

    error_code = bonus(employees, departments)

    print("Updated Employees:", employees)
    print("Error Code:", error_code)
    


if __name__ == "__main__":
    main()
