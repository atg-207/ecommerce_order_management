class NotificationService:
    def send_email(self, to: str, subject: str, message: str) -> None:
        print(f"Email to {to}: {subject} - {message}")

    def send_sms(self, phone: str, message: str) -> None:
        print(f"SMS to {phone}: {message}")
