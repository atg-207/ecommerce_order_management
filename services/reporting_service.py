from repositories.interfaces.order_repository import OrderRepository
from repositories.interfaces.customer_repository import CustomerRepository
from repositories.interfaces.product_repository import ProductRepository
from domain.value_objects.types import SalesReport

class ReportingService:
    def __init__(
        self,
        orders: OrderRepository,
        customers: CustomerRepository,
        products: ProductRepository,
    ) -> None:
        self.orders = orders
        self.customers = customers
        self.products = products

    def generate_sales_report(self, start_date, end_date) -> SalesReport:
        report: SalesReport = {
            "total_sales": 0.0,
            "total_orders": 0,
            "cancelled_orders": 0,
            "products_sold": {},
            "revenue_by_category": {},
            "top_customers": [],
        }

        for order in self.orders.list_all():
            if start_date <= order.created_at <= end_date:
                if order.status != "cancelled":
                    report["total_sales"] += order.total_price
                    report["total_orders"] += 1
                    for it in order.items:
                        p = self.products.get(it.product_id)
                        if not p:
                            continue
                        report["products_sold"][p.product_id] = report["products_sold"].get(p.product_id, 0) + it.quantity
                        report["revenue_by_category"][p.category] = report["revenue_by_category"].get(p.category, 0.0) + (it.quantity * it.unit_price)
                else:
                    report["cancelled_orders"] += 1

        spending = {}
        for c in self.customers.list_all():
            total = sum(o.total_price for o in self.orders.list_all() if o.customer_id == c.customer_id)
            spending[c.customer_id] = total

        sorted_customers = sorted(spending.items(), key=lambda x: x[1], reverse=True)
        report["top_customers"] = sorted_customers[:10]
        return report
