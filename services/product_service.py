from domain.models.product import Product
from repositories.interfaces.product_repository import ProductRepository

class ProductService:
    def __init__(self, product_repo: ProductRepository) -> None:
        self.products = product_repo

    def add_product(
        self,
        product_id: int,
        name: str,
        price: float,
        quantity: int,
        category: str,
        weight: float,
        supplier_id: int,
    ) -> None:
        self.products.save(Product(product_id, name, price, quantity, category, weight, supplier_id))

    def get_product(self, product_id: int) -> Product | None:
        return self.products.get(product_id)

    def get_all(self) -> list[Product]:
        return list(self.products.list_all())
