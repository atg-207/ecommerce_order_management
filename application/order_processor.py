import datetime
from typing import Dict, List
from domain.models.product import Product
from domain.models.customer import Customer
from domain.models.order_item import OrderItem
from domain.models.order import Order
from domain.models.promotion import Promotion
from domain.value_objects.types import PaymentInfo
from repositories.interfaces.product_repository import ProductRepository
from repositories.interfaces.customer_repository import CustomerRepository
from repositories.interfaces.order_repository import OrderRepository
from repositories.interfaces.promotion_repository import PromotionRepository
from services.pricing.pricing_service import PricingService
from services.payment_service import PaymentService
from services.shipping_service import ShippingService
from services.inventory_service import InventoryService
from services.order_service import OrderService


class OrderProcessor:
    def __init__(
        self,
        product_repo: ProductRepository,
        customer_repo: CustomerRepository,
        order_repo: OrderRepository,
        promo_repo: PromotionRepository,
        pricing: PricingService,
        payment: PaymentService,
        shipping: ShippingService,
        inventory: InventoryService,
        order_service: OrderService,
    ) -> None:
        self.products = product_repo
        self.customers = customer_repo
        self.orders = order_repo
        self.promos = promo_repo
        self.pricing = pricing
        self.payment = payment
        self.shipping = shipping
        self.inventory = inventory
        self.order_service = order_service

    def place_order(
        self,
        customer_id: int,
        order_items: List[OrderItem],
        payment_info: PaymentInfo,
        promo_code: str | None = None,
        shipping_method: str = "standard",
    ) -> Order | None:
        customer = self.customers.get(customer_id)
        if not customer:
            print("Customer not found")
            return None
        if customer.membership_tier == "suspended":
            print("Customer account is suspended")
            return None

        prod_lookup: Dict[int, Product] = {}
        for it in order_items:
            p = self.products.get(it.product_id)
            if not p:
                print(f"Product {it.product_id} not found")
                return None
            if p.quantity_available < it.quantity:
                print(f"Not enough stock for {p.name}")
                return None
            prod_lookup[it.product_id] = p

        subtotal = 0.0
        total_weight = 0.0
        for it in order_items:
            p = prod_lookup[it.product_id]
            subtotal += it.quantity * it.unit_price
            total_weight += p.weight * it.quantity

        membership_rate = self.pricing.membership_rate(customer.membership_tier)
        subtotal_after_membership = subtotal * (1 - membership_rate)

        promo = self.promos.get_by_code(promo_code) if promo_code else None
        promo_rate = self.pricing.promo_rate(promo, subtotal, order_items, prod_lookup)
        subtotal_after_promo = subtotal_after_membership * (1 - promo_rate)

        total_items = sum(it.quantity for it in order_items)
        bulk_rate = self.pricing.bulk_rate(total_items)
        subtotal_after_bulk = subtotal_after_promo * (1 - bulk_rate)

        loyalty_discount = self.pricing.loyalty_discount(
            customer.loyalty_points, subtotal_after_bulk
        )
        if loyalty_discount > 0:
            customer.loyalty_points -= int(loyalty_discount * 100)
        subtotal_after_loyalty = subtotal_after_bulk - loyalty_discount

        shipping_cost = self.shipping.compute_cost(
            shipping_method,
            total_weight,
            subtotal_after_loyalty,
            customer.membership_tier,
        )

        tax_rate = 0.08
        if getattr(customer, "address", None):
            if "CA" in customer.address:
                tax_rate = 0.0725
            elif "NY" in customer.address:
                tax_rate = 0.04
            elif "TX" in customer.address:
                tax_rate = 0.0625

        tax = subtotal_after_loyalty * tax_rate
        total = subtotal_after_loyalty + shipping_cost + tax

        if not self.payment.validate(total, payment_info):
            return None

        for it in order_items:
            self.inventory.deduct(prod_lookup, it.product_id, it.quantity, "order")

        order = self.order_service.create(
            customer=customer,
            items=order_items,
            total=total,
            shipping_cost=shipping_cost,
            payment_method=payment_info.get("type"),
        )

        customer.loyalty_points += int(subtotal)

        for it in order_items:
            p = prod_lookup[it.product_id]
            if p.quantity_available < 5:
                pass

        return order
