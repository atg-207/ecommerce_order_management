from typing import Any, Dict, List, TypedDict, Tuple, Literal

class SalesReport(TypedDict):
    total_sales: float
    total_orders: int
    cancelled_orders: int
    products_sold: Dict[int, int]
    revenue_by_category: Dict[str, float]
    top_customers: List[Tuple[int, float]]

class PaymentInfo(TypedDict, total=False):
    valid: bool
    type: Literal["credit_card", "paypal"]
    card_number: str
    email: str
    amount: float