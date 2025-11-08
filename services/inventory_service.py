import datetime
from typing import Dict, List
from domain.models.product import Product

class InventoryService:
    def __init__(self) -> None:
        self._logs: List[dict] = []

    def log_change(self, product_id: int, quantity_change: int, reason: str) -> None:
        self._logs.append(
            {
                "product_id": product_id,
                "quantity_change": quantity_change,
                "reason": reason,
                "timestamp": datetime.datetime.now(),
            }
        )

    def deduct(
        self, products: Dict[int, Product], product_id: int, quantity: int, reason: str
    ) -> None:
        p = products[product_id]
        p.quantity_available -= quantity
        self.log_change(product_id, -quantity, reason)

    def restock(
        self, products: Dict[int, Product], product_id: int, quantity: int, reason: str
    ) -> None:
        p = products[product_id]
        p.quantity_available += quantity
        self.log_change(product_id, quantity, reason)

    @property
    def logs(self) -> List[dict]:
        return self._logs
