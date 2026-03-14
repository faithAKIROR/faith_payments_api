from fastapi import APIRouter,HTTPException
from app.services.payment_service import PaymentService
from app.repos.fake_payment_repo import FakePaymentRepository

router=APIRouter()

repo=FakePaymentRepository()
service=PaymentService(repo)

@router.post("/payments",status_code=201)
def create_payment(body:dict):

    try:
        return service.create_payment(
        body["customerId"],
        body["amount"],
        body["currency"]
        )

    except Exception as e:
        raise HTTPException(status_code=400,detail=str(e))

@router.get("/payments/{id}")
def get_payment(id:str):

    p=repo.find_payment_by_id(id)

    if not p:
        raise HTTPException(status_code=404,detail="Payment not found")

    return p