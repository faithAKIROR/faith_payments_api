from app.utils.validators import *

def test_validate_amount_valid():
    assert validate_amount(100)

def test_validate_amount_invalid():
    assert validate_amount(0) == False

def test_validate_currency():
    assert validate_currency("usd")

def test_validate_email():
    assert validate_email("faith@example.com")

def test_generate_id():
    assert generate_id("pay").startswith("pay_")