def apply_membership_discount(tier: str, subtotal: float) -> float:
    if tier == "gold":
        return subtotal * 0.85
    elif tier == "silver":
        return subtotal * 0.93
    elif tier == "bronze":
        return subtotal * 0.97
    return subtotal