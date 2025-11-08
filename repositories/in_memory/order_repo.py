from typing import Dict, Optional, Iterable
from domain.models.order import Order
from repositories.interfaces.order_repository import OrderRepository

class InMemoryOrderRepository(OrderRepository):
    def __init__(self) -> None:
        self._data: Dict[int, Order] = {}
        self._next_id: int = 1

    def get(self, order_id: int) -> Optional[Order]:
        return self._data.get(order_id)

    def list_all(self) -> Iterable[Order]:
        return self._data.values()

    def save(self, order: Order) -> None:
        self._data[order.order_id] = order

    def next_id(self) -> int:
        nid = self._next_id
        self._next_id += 1
        return nid
