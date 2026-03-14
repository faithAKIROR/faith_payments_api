from fastapi import APIRouter,HTTPException
from app.services.payment_service import PaymentService
from app.repos.fake_payment_repo import FakePaymentRepository

router=APIRouter()

repo=FakePaymentRepository()
service=PaymentService(repo)

@router.post("/refunds",status_code=201)
def refund(body:dict):

    try:
        return service.refund(body["paymentId"],body["amount"])

    except Exception as e:
        raise HTTPException(status_code=400,detail=str(e))