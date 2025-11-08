from domain.value_objects.types import PaymentInfo

class PaymentService:
    def validate(self, total: float, payment: PaymentInfo) -> bool:
        if not payment.get("valid"):
            print("Payment failed - invalid payment info")
            return False

        if payment.get("type") == "credit_card":
            if len(payment.get("card_number", "")) < 16:
                print("Invalid card number")
                return False
        elif payment.get("type") == "paypal":
            if not payment.get("email"):
                print("PayPal email required")
                return False

        if payment.get("amount", 0.0) < total:
            print("Insufficient payment amount")
            return False

        return True
