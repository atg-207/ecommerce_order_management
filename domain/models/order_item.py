class OrderItem:
    def __init__(self, product_id: int, quantity: int, unit_price: float) -> None:
        self.product_id = product_id
        self.quantity = quantity
        self.unit_price = unit_price
        self.discount_applied: float = 0.0
