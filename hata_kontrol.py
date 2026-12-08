"""bonus() içine bilerek hata koyup testlerin bunu yakalayıp yakalamadığını kontrol eder.

Repo klasöründe (bonus.py ve test_bonus.py'nin olduğu yerde) çalıştırın:
    python3 hata_kontrol.py

bonus.py her denemeden sonra (hata çıksa bile) orijinal hâline geri döner.
"""
import subprocess
import sys

HATALAR = {
    "Yalnızca employees boşluğu kontrol ediliyor":
        ("if not employees or not departments:", "if not employees:"),
    "Yalnızca departments boşluğu kontrol ediliyor":
        ("if not employees or not departments:", "if not departments:"),
    "salary >= 150000.00 yerine salary > 150000.00":
        ('employee["salary"] >= 150000.00', 'employee["salary"] > 150000.00'),
    "Artış koşulunda or yerine and":
        (">= 150000.00 or employee", ">= 150000.00 and employee"),
    "Hata kodu 2 hiç verilmiyor":
        ("            error_code = 2", "            pass"),
    "Yalnızca ilk en yüksek satışlı departman işleniyor":
        ("            error_code = 2\n", "            error_code = 2\n        break\n"),
    "İlk çalışansız departmanda hemen 2 döndürülüyor":
        ("            error_code = 2", "            return 2"),
}


def testleri_calistir():
    sonuc = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"],
        capture_output=True, text=True,
    )
    kalanlar = []
    for satir in sonuc.stdout.splitlines():
        if satir.startswith("FAILED") or satir.startswith("ERROR"):
            if "::" in satir:
                ad = satir.split("::")[1].split(" ")[0]   # test_7_... gibi
                kalanlar.append(ad.split("_")[1])          # "7"
            else:
                # Dosya hiç yüklenemedi (ör. bozuk girinti): tüm testler düşmüş sayılır
                kalanlar.append("tümü (dosya yüklenemedi)")
    return sonuc.returncode, kalanlar


def main():
    with open("bonus.py", encoding="utf-8") as f:
        orijinal = f.read()

    kod, kalanlar = testleri_calistir()
    print("Orijinal bonus():", "tüm testler geçti" if kod == 0 else f"BAŞARISIZ: {kalanlar}")
    print()

    try:
        for ad, (eski, yeni) in HATALAR.items():
            if eski not in orijinal:
                print(f"{ad}: ATLANDI (bonus.py'de beklenen satır bulunamadı)")
                continue
            with open("bonus.py", "w", encoding="utf-8") as f:
                f.write(orijinal.replace(eski, yeni, 1))
            _, kalanlar = testleri_calistir()
            durum = "başarısız olan testler: " + ", ".join(kalanlar) if kalanlar else "YAKALANMADI"
            print(f"{ad}: {durum}")
    finally:
        with open("bonus.py", "w", encoding="utf-8") as f:
            f.write(orijinal)
        print()
        print("bonus.py orijinal hâline döndürüldü.")


if __name__ == "__main__":
    main()