from typing import List
from domain.enums import MembershipTier

class Customer:
    def __init__(
        self,
        customer_id: int,
        name: str,
        email: str,
        membership_tier: str,
        phone: str,
        address: str,
        loyalty_points: int = 0,
    ) -> None:
        # membership_tier giữ string để tương thích dữ liệu cũ
        self.customer_id = customer_id
        self.name = name
        self.email = email
        self.membership_tier = membership_tier
        self.phone = phone
        self.address = address
        self.loyalty_points = loyalty_points
        self.order_history: List[int] = []
