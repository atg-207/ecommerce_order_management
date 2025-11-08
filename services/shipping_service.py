class ShippingService:
    def compute_cost(
        self,
        shipping_method: str,
        total_weight: float,
        subtotal_after_loyalty: float,
        membership_tier: str,
    ) -> float:
        if shipping_method == "express":
            cost = 25 + (total_weight * 0.5)
            if membership_tier == "gold":
                cost *= 0.5
            return cost
        elif shipping_method == "standard":
            if subtotal_after_loyalty < 50:
                return 5 + (total_weight * 0.2)
            return 0.0
        elif shipping_method == "overnight":
            return 50 + (total_weight * 1.0)
        return 0.0
