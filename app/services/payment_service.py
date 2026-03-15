from fastapi import APIRouter, HTTPException
from app.services.payment_service import PaymentService

router = APIRouter()
service = PaymentService(repo=None)  

@router.post("/customers")
def create_customer(customer: dict):
    name = customer.get("name")
    email = customer.get("email")
    if not name or not email:
        raise HTTPException(status_code=400, detail="Missing name or email")
    try:
        return service.create_customer(name, email)
    except ValueError as e:
        detail = str(e)
        status = 409 if "exists" in detail else 400
        raise HTTPException(status_code=status, detail=detail)

@router.get("/customers/{customer_id}")
def get_customer(customer_id: str):
    c = service.get_customer(customer_id)
    if not c:
        raise HTTPException(status_code=404, detail="Customer not found")
    return c

@router.get("/customers/{customer_id}/payments")
def get_customer_payments(customer_id: str):
    if not service.get_customer(customer_id):
        raise HTTPException(status_code=404, detail="Customer not found")
    return service.get_payments_for_customer(customer_id)