import datetime
import random
from typing import List
from domain.models.order_item import OrderItem
from domain.models.order import Order
from domain.models.customer import Customer
from repositories.interfaces.order_repository import OrderRepository

class OrderService:
    def __init__(self, order_repo: OrderRepository) -> None:
        self.orders = order_repo

    def create(
        self,
        customer: Customer,
        items: List[OrderItem],
        total: float,
        shipping_cost: float,
        payment_method: str | None,
    ) -> Order:
        order_id = self.orders.next_id()
        order = Order(
            order_id=order_id,
            customer_id=customer.customer_id,
            items=items,
            status="pending",
            created_at=datetime.datetime.now(),
            total_price=total,
            shipping_cost=shipping_cost,
        )
        order.payment_method = payment_method
        self.orders.save(order)
        customer.order_history.append(order_id)
        return order

    def update_status(self, order: Order, new_status: str) -> None:
        order.status = new_status
        if new_status == "shipped" and not order.tracking_number:
            order.tracking_number = f"TRACK{order.order_id}{random.randint(1000, 9999)}"
