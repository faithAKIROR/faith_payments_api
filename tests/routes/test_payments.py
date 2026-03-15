from unittest.mock import MagicMock
import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_payment_success(monkeypatch):
    mock_service = MagicMock()
    mock_service.create_payment.return_value = {"id":"pay_1","customerId":"cus_1","amount":1000,"currency":"usd","status":"pending"}
    monkeypatch.setattr("app.routes.payments.service", mock_service)

    response = client.post("/payments", json={"customerId":"cus_1","amount":1000,"currency":"usd"})
    assert response.status_code == 200 or response.status_code == 201
    assert response.json()["status"] == "pending"

def test_create_payment_missing_amount(monkeypatch):
    mock_service = MagicMock()
    monkeypatch.setattr("app.routes.payments.service", mock_service)
    response = client.post("/payments", json={"customerId":"cus_1","currency":"usd"})
    assert response.status_code == 400
    mock_service.create_payment.assert_not_called()

def test_create_payment_missing_currency(monkeypatch):
    mock_service = MagicMock()
    monkeypatch.setattr("app.routes.payments.service", mock_service)
    response = client.post("/payments", json={"customerId":"cus_1","amount":1000})
    assert response.status_code == 400
    mock_service.create_payment.assert_not_called()

def test_create_payment_missing_customer(monkeypatch):
    mock_service = MagicMock()
    monkeypatch.setattr("app.routes.payments.service", mock_service)
    response = client.post("/payments", json={"amount":1000,"currency":"usd"})
    assert response.status_code == 400
    mock_service.create_payment.assert_not_called()

def test_capture_payment_success(monkeypatch):
    mock_service = MagicMock()
    mock_service.capture.return_value = {"id":"pay_1","status":"succeeded"}
    monkeypatch.setattr("app.routes.payments.service", mock_service)
    response = client.post("/payments/pay_1/capture")
    assert response.status_code == 200
    assert response.json()["status"] == "succeeded"

def test_capture_payment_not_found(monkeypatch):
    mock_service = MagicMock()
    mock_service.capture.side_effect = ValueError("Payment not found")
    monkeypatch.setattr("app.routes.payments.service", mock_service)
    response = client.post("/payments/pay_99/capture")
    assert response.status_code == 404

def test_capture_payment_conflict(monkeypatch):
    mock_service = MagicMock()
    mock_service.capture.side_effect = ValueError("Cannot capture")
    monkeypatch.setattr("app.routes.payments.service", mock_service)
    response = client.post("/payments/pay_1/capture")
    assert response.status_code == 409

def test_fail_payment_success(monkeypatch):
    mock_service = MagicMock()
    mock_service.fail.return_value = {"id":"pay_1","status":"failed"}
    monkeypatch.setattr("app.routes.payments.service", mock_service)
    response = client.post("/payments/pay_1/fail")
    assert response.status_code == 200
    assert response.json()["status"] == "failed"

def test_fail_payment_not_found(monkeypatch):
    mock_service = MagicMock()
    mock_service.fail.side_effect = ValueError("Payment not found")
    monkeypatch.setattr("app.routes.payments.service", mock_service)
    response = client.post("/payments/pay_99/fail")
    assert response.status_code == 404

def test_fail_payment_conflict(monkeypatch):
    mock_service = MagicMock()
    mock_service.fail.side_effect = ValueError("Cannot fail")
    monkeypatch.setattr("app.routes.payments.service", mock_service)
    response = client.post("/payments/pay_1/fail")
    assert response.status_code == 409