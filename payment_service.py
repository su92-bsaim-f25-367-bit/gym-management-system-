from datetime import date
from utils.file_handler import FileHandler
from models.payment import Payment

class PaymentService:
    FILE = "payments.json"

    def add(self, member_id, amount, method):
        payments = FileHandler.load(self.FILE)
        payment_id = f"P{len(payments) + 1:04d}"
        payment = Payment(payment_id, member_id, amount, method, date.today().isoformat())
        payments.append(payment.to_dict())
        FileHandler.save(self.FILE, payments)
        return payment_id

    def all(self):
        return FileHandler.load(self.FILE)
