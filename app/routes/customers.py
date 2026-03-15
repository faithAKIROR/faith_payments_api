from fastapi import APIRouter, HTTPException, Depends
from app.services.payment_service import PaymentService
from app.repos.fake_payment_repo import FakePaymentRepository

router = APIRouter()

repo = FakePaymentRepository()
service = PaymentService(repo)

@router.post("/customers", status_code=201)
def create_customer(data: dict):

    try:
        return service.create_customer(
            data.get("name"),
            data.get("email")
        )
    except ValueError as e:
        if "exists" in str(e):
            raise HTTPException(status_code=409, detail=str(e))
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/customers/{id}")
def get_customer(id: str):

    customer = service.get_customer(id)

    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")

    return customer


@router.get("/customers/{id}/payments")
def get_customer_payments(id: str):

    if not service.get_customer(id):
        raise HTTPException(status_code=404, detail="Customer not found")

    return service.get_payments_for_customer(id)