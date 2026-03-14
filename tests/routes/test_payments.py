from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_create_payment():

    customer = client.post(
        "/customers",
        json={
            "name": "Faith",
            "email": "faith@example.com"
        }
    ).json()

    response = client.post(
        "/payments",
        json={
            "customerId": customer["id"],
            "amount": 100,
            "currency": "usd"
        }
    )

    assert response.status_code == 201


def test_create_payment_invalid_customer():

    response = client.post(
        "/payments",
        json={
            "customerId": "unknown",
            "amount": 100,
            "currency": "usd"
        }
    )

    assert response.status_code == 400


def test_get_payment():

    customer = client.post(
        "/customers",
        json={
            "name": "Faith",
            "email": "faith@example.com"
        }
    ).json()

    payment = client.post(
        "/payments",
        json={
            "customerId": customer["id"],
            "amount": 100,
            "currency": "usd"
        }
    ).json()

    response = client.get(f"/payments/{payment['id']}")

    assert response.status_code == 200


def test_get_payment_not_found():

    response = client.get("/payments/unknown")

    assert response.status_code == 404