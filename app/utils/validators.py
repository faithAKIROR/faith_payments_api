import string
import random

def validate_amount(amount):
    return isinstance(amount, int) and amount >= 1

def validate_currency(currency):
    return isinstance(currency, str) and len(currency) == 3

def validate_email(email):
    if not isinstance(email, str) or "@" not in email:
        return False
    user_part, domain_part = email.rsplit("@", 1)
    return len(user_part) > 0 and "." in domain_part

def generate_id(prefix):
    suffix = ''.join(random.choices(string.ascii_lowercase + string.digits, k=6))
    return f"{prefix}_{suffix}"