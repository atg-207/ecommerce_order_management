import datetime

class Promotion:
    def __init__(
        self,
        promo_id: int,
        code: str,
        discount_percent: float,
        min_purchase: float,
        valid_until: datetime.datetime,
        category: str,
    ) -> None:
        self.promo_id = promo_id
        self.code = code
        self.discount_percent = discount_percent
        self.min_purchase = min_purchase
        self.valid_until = valid_until
        self.category = category  # 'all' hoặc tên category
        self.used_count: int = 0
