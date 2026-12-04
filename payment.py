class Payment:
    def __init__(self, payment_id, member_id, amount, method="Cash", paid_on=""):
        self.payment_id = payment_id
        self.member_id = member_id
        self.amount = float(amount)
        self.method = method
        self.paid_on = paid_on

    def to_dict(self):
        return {
            "payment_id": self.payment_id, "member_id": self.member_id,
            "amount": self.amount, "method": self.method, "paid_on": self.paid_on
        }
