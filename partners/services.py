from __future__ import annotations

from decimal import Decimal, ROUND_HALF_UP


def calculate_required_material(
    product_quantity: int,
    ratio_product: Decimal,
    marriage_percent: Decimal,
) -> Decimal:
    if product_quantity < 0:
        raise ValueError("Количество продукции не может быть отрицательным.")

    if ratio_product < 0 or marriage_percent < 0:
        raise ValueError("Коэффициенты материала не могут быть отрицательными.")

    quantity = Decimal(product_quantity)
    reserve_ratio = Decimal("1") + (Decimal(marriage_percent) / Decimal("100"))
    result = quantity * Decimal(ratio_product) * reserve_ratio
    return result.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
