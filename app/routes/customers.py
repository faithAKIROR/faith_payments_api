from fastapi import APIRouter,HTTPException
from app.services.payment_service import PaymentService
from app.repos.fake_payment_repo import FakePaymentRepository

router=APIRouter()

repo=FakePaymentRepository()
service=PaymentService(repo)

@router.post("/customers",status_code=201)
def create_customer(body:dict):

    try:
        return service.create_customer(body["name"],body["email"])

    except Exception as e:
        raise HTTPException(status_code=400,detail=str(e))

@router.get("/customers/{id}")
def get_customer(id:str):

    c=repo.find_customer_by_id(id)

    if not c:
        raise HTTPException(status_code=404,detail="Customer not found")

    return c