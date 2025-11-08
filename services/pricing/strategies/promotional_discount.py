import datetime
from domain.models.promotion import Promotion
from domain.models.order_item import OrderItem
from domain.models.product import Product

def apply_promo_discount(
    promo: Promotion | None,
    subtotal: float,
    items: list[OrderItem],
    product_lookup: dict[int, Product],
) -> float:
    if not promo:
        return subtotal
    if datetime.datetime.now() >= promo.valid_until:
        return subtotal
    if subtotal < promo.min_purchase:
        return subtotal

    applicable = any(
        promo.category == "all" or product_lookup[it.product_id].category == promo.category
        for it in items
    )
    if not applicable:
        return subtotal

    promo.used_count += 1
    return subtotal * (1 - promo.discount_percent / 100.0)
