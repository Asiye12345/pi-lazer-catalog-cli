import argparse
import json
from pathlib import Path
from src.validator import ConsumableItem, validate_catalog


LANG_LABELS = {
    "tr": "Türkçe",
    "en": "English",
    "de": "Deutsch",
    "ru": "Русский",
    "ar": "العربية",
}


def format_item_output(item: ConsumableItem, lang: str) -> str:
    if lang == "tr":
        return (
            f"- [{item.sku}] {item.name_tr} | "
            f"Çap: {item.diameter_mm} mm | Kalınlık: {item.thickness_mm} mm | Stok: {item.stock_qty} adet"
        )
    if lang == "en":
        return (
            f"- [{item.sku}] {item.name_en} | "
            f"Diameter: {item.diameter_mm} mm | Thickness: {item.thickness_mm} mm | Stock: {item.stock_qty} pcs"
        )
    # Diğer diller için demo taslak çıktısı
    label = LANG_LABELS.get(lang, lang.upper())
    return (
        f"- [{item.sku}] ({label}) {item.name_en} | "
        f"Ø {item.diameter_mm} mm | H {item.thickness_mm} mm | Qty: {item.stock_qty}"
    )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Pi Lazer Ürün Kataloğu Denetleyici ve Çok Dilli Çıktı CLI"
    )
    parser.add_argument(
        "--file",
        default="data/sample_catalog.json",
        help="Katalog JSON dosyasının yolu (varsayılan: data/sample_catalog.json)",
    )
    parser.add_argument(
        "--lang",
        default="tr",
        choices=["tr", "en", "de", "ru", "ar"],
        help="Çıktı dili: tr, en, de, ru, ar",
    )
    args = parser.parse_args()

    catalog_path = Path(args.file)
    if not catalog_path.exists():
        print(f"Hata: Dosya bulunamadı -> {catalog_path}")
        return

    with catalog_path.open("r", encoding="utf-8") as f:
        raw_data = json.load(f)

    valid_items, errors = validate_catalog(raw_data)

    print(f"\n=== GEÇERLİ ÜRÜNLER ({args.lang.upper()}) ===")
    for item in valid_items:
        print(format_item_output(item, args.lang))

    print(f"\n=== HATALI / EKSİK KAYITLAR ({len(errors)}) ===")
    for err in errors:
        print(err)


if __name__ == "__main__":
    main()