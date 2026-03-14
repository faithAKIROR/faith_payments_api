from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_create_refund():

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

    client.post(f"/payments/{payment['id']}/capture")

    response = client.post(
        "/refunds",
        json={
            "paymentId": payment["id"],
            "amount": 50
        }
    )

    assert response.status_code == 201


def test_refund_without_capture():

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

    response = client.post(
        "/refunds",
        json={
            "paymentId": payment["id"],
            "amount": 50
        }
    )

    assert response.status_code == 400


def test_refund_payment_not_found():

    response = client.post(
        "/refunds",
        json={
            "paymentId": "unknown",
            "amount": 50
        }
    )

    assert response.status_code == 400