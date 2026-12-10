import re
from typing import Any, List, Optional
from pydantic import BaseModel, Field, field_validator


def parse_diameter_mm(value: Any) -> Any:
    if value is None:
        return None
    if isinstance(value, (int, float)):
        return float(value)
    text = str(value).strip().replace(",", ".")
    match = re.search(r"(\d+(?:\.\d+)?)", text)
    if match:
        return float(match.group(1))
    return text


class ConsumableItem(BaseModel):
    sku: str = Field(..., min_length=3, description="Stok kodu")
    name_tr: str = Field(..., min_length=2, description="Türkçe ürün adı")
    name_en: str = Field(..., min_length=2, description="İngilizce ürün adı")
    name_de: Optional[str] = Field(default=None, description="Almanca ürün adı")
    name_ru: Optional[str] = Field(default=None, description="Rusça ürün adı")
    name_ar: Optional[str] = Field(default=None, description="Arapça ürün adı")
    diameter_mm: float = Field(..., gt=0, description="Çap (mm) sıfırdan büyük olmalı")
    thickness_mm: float = Field(..., gt=0, description="Kalınlık/yükseklik (mm) sıfırdan büyük olmalı")
    stock_qty: int = Field(..., ge=0, description="Stok adedi negatif olamaz")

    @field_validator("diameter_mm", mode="before")
    @classmethod
    def clean_diameter(cls, v: Any) -> Any:
        return parse_diameter_mm(v)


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