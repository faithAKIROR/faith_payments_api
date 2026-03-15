from fastapi import APIRouter, HTTPException
from app.services.payment_service import PaymentService

router = APIRouter()
service = PaymentService(repo=None)  

@router.post("/refunds")
def create_refund(refund: dict):
    payment_id = refund.get("paymentId")
    amount = refund.get("amount")

    if payment_id is None or amount is None:
        raise HTTPException(status_code=400, detail="Missing refund fields")

    try:
        return service.refund(payment_id, amount)
    except ValueError as e:
        msg = str(e)
        if "exceeds" in msg:
            raise HTTPException(status_code=422, detail=msg)
        elif "Cannot refund" in msg:
            raise HTTPException(status_code=409, detail=msg)
        elif "Payment not found" in msg:
            raise HTTPException(status_code=404, detail=msg)
        raise HTTPException(status_code=400, detail=msg)

@router.get("/refunds/{refund_id}")
def get_refund(refund_id: str):
    refunds = service.repo.refunds
    r = refunds.get(refund_id)
    if not r:
        raise HTTPException(status_code=404, detail="Refund not found")
    return r