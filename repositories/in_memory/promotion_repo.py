from typing import Dict, Optional
from domain.models.promotion import Promotion
from repositories.interfaces.promotion_repository import PromotionRepository

class InMemoryPromotionRepository(PromotionRepository):
    def __init__(self) -> None:
        self._by_code: Dict[str, Promotion] = {}

    def get_by_code(self, code: str) -> Optional[Promotion]:
        return self._by_code.get(code)

    def save(self, promo: Promotion) -> None:
        self._by_code[promo.code] = promo
