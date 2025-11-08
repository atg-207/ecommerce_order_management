def apply_loyalty_discount(loyalty_points: int, subtotal_after: float) -> tuple[float, int]:
    if loyalty_points < 100:
        return subtotal_after, loyalty_points
    discount = min(subtotal_after * 0.1, loyalty_points * 0.01)
    new_points = loyalty_points - int(discount * 100)
    return subtotal_after - discount, new_points
