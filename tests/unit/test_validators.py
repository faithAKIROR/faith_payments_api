from app.utils.validators import validate_amount, validate_currency, validate_email, generate_id

def test_validate_amount():
    assert validate_amount(100) is True
    assert validate_amount(1) is True
    assert validate_amount(0) is False
    assert validate_amount(-1) is False
    assert validate_amount(9.99) is False
    assert validate_amount(None) is False
    assert validate_amount("100") is False

def test_validate_currency():
    assert validate_currency("usd") is True
    assert validate_currency("us") is False
    assert validate_currency("usdd") is False
    assert validate_currency("") is False

def test_validate_email():
    assert validate_email("alice@example.com") is True
    assert validate_email("aliceexample.com") is False
    assert validate_email("") is False

def test_generate_id():
    id1 = generate_id("pay")
    id2 = generate_id("pay")
    assert id1.startswith("pay_")
    assert id2.startswith("pay_")
    assert id1 != id2