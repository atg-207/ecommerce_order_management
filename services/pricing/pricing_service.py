import datetime
from typing import Sequence
from domain.models.order_item import OrderItem
from domain.models.product import Product
from domain.models.promotion import Promotion

class PricingService:
    def membership_rate(self, tier: str) -> float:
        if tier == "gold":
            return 0.15
        elif tier == "silver":
            return 0.07
        elif tier == "bronze":
            return 0.03
        return 0.0

    def promo_rate(
        self,
        promo: Promotion | None,
        subtotal: float,
        items: Sequence[OrderItem],
        product_lookup: dict[int, Product],
    ) -> float:
        if not promo:
            return 0.0
        if datetime.datetime.now() >= promo.valid_until:
            return 0.0
        if subtotal < promo.min_purchase:
            return 0.0

        applicable = False
        for it in items:
            p = product_lookup[it.product_id]
            if promo.category == "all" or p.category == promo.category:
                applicable = True
                break
        if not applicable:
            return 0.0

        promo.used_count += 1
        return promo.discount_percent / 100.0

    def bulk_rate(self, total_items: int) -> float:
        if total_items >= 10:
            return 0.05
        elif total_items >= 5:
            return 0.02
        return 0.0

    def loyalty_discount(self, loyalty_points: int, subtotal_after: float) -> float:
        if loyalty_points < 100:
            return 0.0
        return min(subtotal_after * 0.1, loyalty_points * 0.01)
