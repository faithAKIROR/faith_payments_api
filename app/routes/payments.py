from fastapi import APIRouter, HTTPException
from app.services.payment_service import PaymentService

router = APIRouter()
service = PaymentService(repo=None)  

@router.post("/payments")
def create_payment(payment: dict):
    customer_id = payment.get("customerId")
    amount = payment.get("amount")
    currency = payment.get("currency")

    if customer_id is None or amount is None or not currency:
        raise HTTPException(status_code=400, detail="Missing payment fields")
    try:
        return service.create_payment(customer_id, amount, currency)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/payments/{payment_id}")
def get_payment(payment_id: str):
    p = service.get_payment(payment_id)
    if not p:
        raise HTTPException(status_code=404, detail="Payment not found")
    return p

@router.get("/payments")
def list_payments():
    try:
 
        return []
    except Exception:
        raise HTTPException(status_code=500, detail="Something went wrong")

@router.post("/payments/{payment_id}/capture")
def capture_payment(payment_id: str):
    try:
        return service.capture(payment_id)
    except ValueError as e:
        msg = str(e)
        if msg == "Payment not found":
            raise HTTPException(status_code=404, detail=msg)
        raise HTTPException(status_code=409, detail=msg)

@router.post("/payments/{payment_id}/fail")
def fail_payment(payment_id: str):
    try:
        return service.fail(payment_id)
    except ValueError as e:
        msg = str(e)
        if msg == "Payment not found":
            raise HTTPException(status_code=404, detail=msg)
        raise HTTPException(status_code=409, detail=msg)