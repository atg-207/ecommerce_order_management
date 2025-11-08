from typing import Dict, Optional, Iterable
from domain.models.supplier import Supplier
from repositories.interfaces.supplier_repository import SupplierRepository

class InMemorySupplierRepository(SupplierRepository):
    def __init__(self) -> None:
        self._data: Dict[int, Supplier] = {}

    def get(self, supplier_id: int) -> Optional[Supplier]:
        return self._data.get(supplier_id)

    def list_all(self) -> Iterable[Supplier]:
        return self._data.values()

    def save(self, supplier: Supplier) -> None:
        self._data[supplier.supplier_id] = supplier
