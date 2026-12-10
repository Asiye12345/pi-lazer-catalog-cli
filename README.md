# Pi Lazer Ürün Kataloğu Denetleyici ve Çok Dilli Çıktı CLI

Pi Lazer sarf malzeme katalog verilerini (diameter_mm, thickness_mm, stock_qty) doğrulayan ve tr, en, de, ru, ar dillerinde çıktı üreten Python komut satırı (CLI) aracı.

## Özellikler
- **JSON ve Excel (.xlsx) Desteği:** Örnek JSON katalogların yanı sıra gerçek İdeasoft ürün Excel tablolarını okur.
- **Veri Temizleme ve Doğrulama:** 0,8 mm, 2,00 mm gibi metin çap ifadelerini sayıya çevirir; geçersiz ölçüleri ve eksik/negatif stokları raporlar.
- **Çok Dilli Çıktı:** tr, en, de, ru ve ar dillerinde başlık ve etiketlerle rapor üretir.

## Kurulum
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

## Çalıştırma
python -m src.cli --file data/sample_catalog.json --lang tr
python -m src.cli --file "data/5. Hafta Çarşamba İdeasoft ürün çektirme çalışması 09.12.26 kopyası.xlsx" --lang de
