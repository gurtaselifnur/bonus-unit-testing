# BONUS Modülü – Birim Testi

Yazılım Test ve Doğrulama dersi ödevi. Myers, Badgett ve Sandler'ın *The Art of Software Testing* (3. baskı) kitabındaki PL/I BONUS modülünün Python uyarlaması ve pytest ile 7 test durumu.

## Çalıştırma

    pip install -r requirements.txt
    python3 bonus.py           # örnek main çalışır
    pytest -v                  # 7 test çalışır
    python3 hata_kontrol.py    # testlerin bilerek konan hataları yakaladığını gösterir

## Görev Dağılımı

| Kişi | Kod / Test | Rapor bölümü | Gözden geçirdiği |
|---|---|---|---|
| Elif | Test 7, depo yönetimi, entegrasyon, teslim | Hata Tahmini, Sonuç, raporun birleştirilmesi | Pelin |
| Arzu | Ortak yardımcı, Test 1–3 | Çoklu Koşul Kapsama (Test 1–3) | Ceyda |
| Buse | Test 4, `main()` | Çoklu Koşul Kapsama (Test 4) | Arzu |
| Pelin | Test 5–6 | Sınır Değer Analizi | Buse |
| Ceyda | `bonus()` fonksiyonu | Modülün çalışması | Elif |

## Çalışma Kuralları

- Kimse doğrudan `main`'e push etmez; herkes kendi dalında çalışır (`isim/konu`).
- Her değişiklik Pull Request ile gelir ve gözden geçiren kişi onaylamadan birleştirilmez.
- `test_bonus.py` ve `rapor.md` içinde herkes yalnızca kendi başlığının altına yazar.
