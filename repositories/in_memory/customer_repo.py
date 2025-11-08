from typing import Dict, Optional, Iterable
from domain.models.customer import Customer
from repositories.interfaces.customer_repository import CustomerRepository

class InMemoryCustomerRepository(CustomerRepository):
    def __init__(self) -> None:
        self._data: Dict[int, Customer] = {}

    def get(self, customer_id: int) -> Optional[Customer]:
        return self._data.get(customer_id)

    def list_all(self) -> Iterable[Customer]:
        return self._data.values()

    def save(self, customer: Customer) -> None:
        self._data[customer.customer_id] = customer
