"""BONUS modülü – The Art of Software Testing (3. baskı), Şekil 5.2'nin Python uyarlaması."""


def bonus(employees, departments):
    """En yüksek satışlı departman(lar)daki çalışanların maaşlarını yerinde günceller.

    Dönüş (ERRCODE):
        0 -> hata yok
        1 -> employees veya departments boş (veri değişmez)
        2 -> en yüksek satışlı departmanlardan en az birinde çalışan yok
    """
    # Listelerden biri boşsa hiçbir şeyi değiştirmeden çık
    if not employees or not departments:
        return 1

    error_code = 0
    max_sales = max(department["sales"] for department in departments)

    for department in departments:
        # En yüksek satışı yapmayan departmanı atla
        if department["sales"] != max_sales:
            continue

        found = False
        for employee in employees:
            if employee["dept"] == department["dept"]:
                found = True
                if employee["salary"] >= 150000.00 or employee["code"] == "M":
                    increase = 1000.00
                else:
                    increase = 2000.00
                employee["salary"] = round(employee["salary"] + increase, 2)

        # Hata kodunu kaydet ama diğer departmanlara devam et
        if not found:
            error_code = 2

    return error_code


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
