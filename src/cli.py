import argparse
import json
from pathlib import Path
import pandas as pd
from src.validator import ConsumableItem, validate_catalog


TRANSLATIONS = {
    "tr": {
        "header": "GEÇERLİ ÜRÜNLER",
        "errors_header": "HATALI / EKSİK KAYITLAR",
        "diameter": "Çap",
        "thickness": "Kalınlık",
        "stock": "Stok",
        "unit": "adet",
    },
    "en": {
        "header": "VALID ITEMS",
        "errors_header": "INVALID / INCOMPLETE RECORDS",
        "diameter": "Diameter",
        "thickness": "Thickness",
        "stock": "Stock",
        "unit": "pcs",
    },
    "de": {
        "header": "GÜLTIGE ARTIKEL",
        "errors_header": "FEHLERHAFTE / UNVOLLSTÄNDIGE DATENSÄTZE",
        "diameter": "Durchmesser",
        "thickness": "Dicke",
        "stock": "Bestand",
        "unit": "Stk.",
    },
    "ru": {
        "header": "ВАЛИДНЫЕ ПОЗИЦИИ",
        "errors_header": "ОШИБОЧНЫЕ / НЕПОЛНЫЕ ЗАПИСИ",
        "diameter": "Диаметр",
        "thickness": "Толщина",
        "stock": "Остаток",
        "unit": "шт.",
    },
    "ar": {
        "header": "العناصر الصالحة",
        "errors_header": "السجلات غير الصالحة / الناقصة",
        "diameter": "القطر",
        "thickness": "السماكة",
        "stock": "المخزون",
        "unit": "قطعة",
    },
}


def load_catalog_items(file_path: Path) -> list[dict]:
    suffix = file_path.suffix.lower()
    if suffix == ".json":
        with file_path.open("r", encoding="utf-8") as f:
            return json.load(f)

    if suffix == ".xlsx":
        df = pd.read_excel(file_path)
        items: list[dict] = []
        for _, row in df.iterrows():
            stock_val = row.get("stockAmount")
            stock_int = None if pd.isna(stock_val) else int(stock_val)
            label_val = "" if pd.isna(row.get("label")) else str(row.get("label")).strip()
            sku_val = "" if pd.isna(row.get("stockCode")) else str(row.get("stockCode")).strip()
            diameter_val = None if pd.isna(row.get("variantValue1")) else row.get("variantValue1")

            items.append(
                {
                    "sku": sku_val,
                    "name_tr": label_val,
                    "name_en": label_val,
                    "diameter_mm": diameter_val,
                    "thickness_mm": 1.0,
                    "stock_qty": stock_int,
                }
            )
        return items

    raise ValueError(f"Desteklenmeyen dosya türü: {suffix}")


def get_localized_name(item: ConsumableItem, lang: str) -> str:
    if lang == "tr":
        return item.name_tr
    if lang == "de" and item.name_de:
        return item.name_de
    if lang == "ru" and item.name_ru:
        return item.name_ru
    if lang == "ar" and item.name_ar:
        return item.name_ar
    return item.name_en


def format_item_output(item: ConsumableItem, lang: str) -> str:
    t = TRANSLATIONS[lang]
    product_name = get_localized_name(item, lang)
    return (
        f"- [{item.sku}] {product_name} | "
        f"{t['diameter']}: {item.diameter_mm} mm | "
        f"{t['thickness']}: {item.thickness_mm} mm | "
        f"{t['stock']}: {item.stock_qty} {t['unit']}"
    )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Pi Lazer Ürün Kataloğu Denetleyici ve Çok Dilli Çıktı CLI"
    )
    parser.add_argument(
        "--file",
        default="data/sample_catalog.json",
        help="Katalog JSON veya XLSX dosyasının yolu",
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

    raw_data = load_catalog_items(catalog_path)
    valid_items, errors = validate_catalog(raw_data)
    t = TRANSLATIONS[args.lang]

    print(f"\n=== {t['header']} ({args.lang.upper()}) ===")
    for item in valid_items:
        print(format_item_output(item, args.lang))

    print(f"\n=== {t['errors_header']} ({len(errors)}) ===")
    for err in errors:
        print(err)


if __name__ == "__main__":
    main()