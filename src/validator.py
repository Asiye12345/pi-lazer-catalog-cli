from typing import List
from pydantic import BaseModel, Field


class ConsumableItem(BaseModel):
    sku: str = Field(..., min_length=3, description="Stok kodu")
    name_tr: str = Field(..., min_length=2, description="Türkçe ürün adı")
    name_en: str = Field(..., min_length=2, description="İngilizce ürün adı")
    diameter_mm: float = Field(..., gt=0, description="Çap (mm) sıfırdan büyük olmalı")
    thickness_mm: float = Field(..., gt=0, description="Kalınlık/yükseklik (mm) sıfırdan büyük olmalı")
    stock_qty: int = Field(..., ge=0, description="Stok adedi negatif olamaz")


def validate_catalog(raw_items: List[dict]) -> tuple[List[ConsumableItem], List[str]]:
    valid_items: List[ConsumableItem] = []
    errors: List[str] = []

    for index, item in enumerate(raw_items, start=1):
        try:
            validated = ConsumableItem(**item)
            valid_items.append(validated)
        except Exception as exc:
            sku_label = item.get("sku", f"Kayıt #{index}")
            errors.append(f"[{sku_label}] Doğrulama hatası: {exc}")

    return valid_items, errors