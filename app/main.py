from fastapi import FastAPI
from app.routes import customers, payments, refunds
from app.repos.fake_payment_repo import FakePaymentRepo
from app.services.payment_service import PaymentService

repo = FakePaymentRepo()
service = PaymentService(repo=repo)


customers.service = service
payments.service = service
refunds.service = service

app = FastAPI()
app.include_router(customers.router)
app.include_router(payments.router)
app.include_router(refunds.router)