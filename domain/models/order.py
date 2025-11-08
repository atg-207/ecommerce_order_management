from typing import List, Optional
import datetime
from domain.models.order_item import OrderItem
from domain.enums import OrderStatus

class Order:
    def __init__(
        self,
        order_id: int,
        customer_id: int,
        items: List[OrderItem],
        status: str,
        created_at: datetime.datetime,
        total_price: float,
        shipping_cost: float,
    ) -> None:
        self.order_id = order_id
        self.customer_id = customer_id
        self.items = items
        self.status = status  # giữ str để tương thích demo cũ
        self.created_at = created_at
        self.total_price = total_price
        self.shipping_cost = shipping_cost
        self.tracking_number: Optional[str] = None
        self.payment_method: Optional[str] = None
