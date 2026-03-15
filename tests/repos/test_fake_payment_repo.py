import pytest
from app.repos.fake_payment_repo import FakePaymentRepo

@pytest.fixture
def repo():
    r = FakePaymentRepo()
    yield r
    r.clear()

def test_save_and_find_customer(repo):
    customer = {"id":"cus_1","name":"Alice","email":"alice@example.com"}
    repo.save_customer(customer)
    assert repo.find_customer_by_id("cus_1") == customer
    assert repo.find_customer_by_email("alice@example.com") == customer
    assert repo.find_customer_by_id("unknown") is None

def test_save_and_find_payment(repo):
    payment = {"id":"pay_1","customerId":"cus_1","amount":1000,"status":"pending"}
    repo.save_payment(payment)
    assert repo.find_payment_by_id("pay_1") == payment
    assert repo.find_payments_by_customer("cus_1") == [payment]

def test_save_and_find_refund(repo):
    refund = {"id":"ref_1","paymentId":"pay_1","amount":1000,"status":"succeeded"}
    repo.save_refund(refund)
    assert repo.find_refunds_by_payment("pay_1") == [refund]

def test_clear(repo):
    repo.save_customer({"id":"cus_1","name":"A","email":"a@a.com"})
    repo.clear()
    assert repo.customers == {}
    assert repo.payments == {}
    assert repo.refunds == {}