from domain.models.customer import Customer
from repositories.interfaces.customer_repository import CustomerRepository
from repositories.interfaces.order_repository import OrderRepository

class CustomerService:
    def __init__(self, customer_repo: CustomerRepository, order_repo: OrderRepository) -> None:
        self.customers = customer_repo
        self.orders = order_repo

    def get_customer_lifetime_value(self, customer_id: int) -> float:
        customer = self.customers.get(customer_id)
        if not customer:
            return 0.0

        total = 0.0
        for order in self.orders.list_all():
            if order.customer_id == customer_id and order.status != "cancelled":
                total += order.total_price
        return total

    def upgrade_membership(self, customer_id: int) -> bool:
        customer = self.customers.get(customer_id)
        if not customer:
            return False

        lifetime_value = self.get_customer_lifetime_value(customer_id)
        if lifetime_value >= 1000 and customer.membership_tier != "gold":
            customer.membership_tier = "gold"
            print(f"Customer {customer.name} upgraded to Gold!")
            return True
        elif lifetime_value >= 500 and customer.membership_tier == "standard":
            customer.membership_tier = "silver"
            print(f"Customer {customer.name} upgraded to Silver!")
            return True
        elif lifetime_value >= 200 and customer.membership_tier == "standard":
            customer.membership_tier = "bronze"
            print(f"Customer {customer.name} upgraded to Bronze!")
            return True
        return False
