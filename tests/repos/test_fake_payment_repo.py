from app.repos.fake_payment_repo import FakePaymentRepository

def setup_function():
    global repo
    repo = FakePaymentRepository()

def test_save_customer():
    c = {"id":"cus_1","name":"Faith","email":"faith@example.com"}
    repo.save_customer(c)
    assert repo.find_customer_by_id("cus_1")==c

def test_find_customer_missing():
    assert repo.find_customer_by_id("x")==None

def test_save_payment():
    p={"id":"pay_1","customerId":"cus_1"}
    repo.save_payment(p)
    assert repo.find_payment_by_id("pay_1")==p

def test_save_payment():
    p={"id":"pay_1","customerId":"cus_1"}
    repo.save_payment(p)
    assert repo.find_payment_by_id("pay_1")==p

def test_clear():
    repo.save_customer({"id":"cus_1"})
    repo.clear()
    assert repo.find_customer_by_id("cus_1")==None