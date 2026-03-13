class FakePaymentRepository:

    def __init__(self):
        self.customers={}
        self.payments={}
        self.refunds={}

    def save_customer(self,c):
        self.customers[c["id"]]=c
        return c

    def find_customer_by_id(self,id):
        return self.customers.get(id)

    def find_customer_by_email(self,email):
        for c in self.customers.values():
            if c["email"]==email:
                return c
        return None

    def save_payment(self,p):
        self.payments[p["id"]]=p
        return p

    def find_payment_by_id(self,id):
        return self.payments.get(id)

    def save_refund(self,r):
        self.refunds[r["id"]]=r
        return r

    def clear(self):
        self.customers.clear()
        self.payments.clear()
        self.refunds.clear()