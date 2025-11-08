from repositories.interfaces.supplier_repository import SupplierRepository
from repositories.interfaces.product_repository import ProductRepository
from services.notification_service import NotificationService

class SupplierService:
    def __init__(self, suppliers: SupplierRepository, products: ProductRepository, notifier: NotificationService) -> None:
        self.suppliers = suppliers
        self.products = products
        self.notifier = notifier

    def notify_low_stock(self, product_id: int, supplier_id: int) -> None:
        product = self.products.get(product_id)
        supplier = self.suppliers.get(supplier_id)
        if product and supplier:
            self.notifier.send_email(
                supplier.email,
                "Low stock alert",
                f"Low stock alert for {product.name}",
            )
