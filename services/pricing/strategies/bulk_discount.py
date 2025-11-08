def apply_bulk_discount(total_items: int, subtotal: float) -> float:
    if total_items >= 10:
        return subtotal * 0.95
    elif total_items >= 5:
        return subtotal * 0.98
    return subtotal
