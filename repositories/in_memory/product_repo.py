from typing import Dict, Optional, Iterable
from domain.models.product import Product
from repositories.interfaces.product_repository import ProductRepository

class InMemoryProductRepository(ProductRepository):
    def __init__(self) -> None:
        self._data: Dict[int, Product] = {}

    def get(self, product_id: int) -> Optional[Product]:
        return self._data.get(product_id)

    def list_all(self) -> Iterable[Product]:
        return self._data.values()

    def save(self, product: Product) -> None:
        self._data[product.product_id] = product

    def delete(self, product_id: int) -> None:
        self._data.pop(product_id, None)
