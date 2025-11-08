class Product:
    def __init__(
        self,
        product_id: int,
        name: str,
        price: float,
        quantity_available: int,
        category: str,
        weight: float,
        supplier_id: int,
    ) -> None:
        self.product_id = product_id
        self.name = name
        self.price = price
        self.quantity_available = quantity_available
        self.category = category
        self.weight = weight
        self.supplier_id = supplier_id
        self.discount_eligible = True
