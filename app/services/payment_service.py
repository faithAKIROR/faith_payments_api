from app.utils.validators import *

STATUS={
"PENDING":"pending",
"SUCCEEDED":"succeeded",
"FAILED":"failed"
}

class PaymentService:

    def __init__(self,repo):
        self.repo=repo

    def create_customer(self,name,email):

        if not validate_email(email):
            raise Exception("Invalid email")

        if self.repo.find_customer_by_email(email):
            raise Exception("Email exists")

        customer={
        "id":generate_id("cus"),
        "name":name,
        "email":email
        }

        return self.repo.save_customer(customer)

    def create_payment(self,customer_id,amount,currency):

        if not self.repo.find_customer_by_id(customer_id):
            raise Exception("Customer not found")

        if not validate_amount(amount):
            raise Exception("Invalid amount")

        payment={
        "id":generate_id("pay"),
        "customerId":customer_id,
        "amount":amount,
        "currency":currency,
        "status":STATUS["PENDING"]
        }

        return self.repo.save_payment(payment)

    def capture(self,id):

        p=self.repo.find_payment_by_id(id)

        if not p:
            raise Exception("Payment not found")

        p["status"]=STATUS["SUCCEEDED"]

        return self.repo.save_payment(p)

    def refund(self,id,amount):

        p=self.repo.find_payment_by_id(id)

        if not p:
            raise Exception("Payment not found")

        if p["status"]!=STATUS["SUCCEEDED"]:
            raise Exception("Cannot refund")

        refund={
        "id":generate_id("ref"),
        "paymentId":id,
          "amount":amount
        }

        return self.repo.save_refund(refund)