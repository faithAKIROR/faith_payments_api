from unittest.mock import MagicMock
import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_refund_success(monkeypatch):
    mock_service = MagicMock()
    mock_service.refund.return_value = {"id":"ref_1","paymentId":"pay_1","amount":1000,"status":"succeeded"}
    monkeypatch.setattr("app.routes.refunds.service", mock_service)
    response = client.post("/refunds", json={"paymentId":"pay_1","amount":1000})
    assert response.status_code == 200 or response.status_code == 201
    assert response.json()["status"] == "succeeded"

def test_create_refund_missing_paymentId(monkeypatch):
    mock_service = MagicMock()
    monkeypatch.setattr("app.routes.refunds.service", mock_service)
    response = client.post("/refunds", json={"amount":1000})
    assert response.status_code == 400
    mock_service.refund.assert_not_called()

def test_create_refund_missing_amount(monkeypatch):
    mock_service = MagicMock()
    monkeypatch.setattr("app.routes.refunds.service", mock_service)
    response = client.post("/refunds", json={"paymentId":"pay_1"})
    assert response.status_code == 400
    mock_service.refund.assert_not_called()

def test_create_refund_over_refund(monkeypatch):
    mock_service = MagicMock()
    mock_service.refund.side_effect = ValueError("Refund exceeds payment amount")
    monkeypatch.setattr("app.routes.refunds.service", mock_service)
    response = client.post("/refunds", json={"paymentId":"pay_1","amount":1001})
    assert response.status_code == 422

def test_create_refund_payment_not_found(monkeypatch):
    mock_service = MagicMock()
    mock_service.refund.side_effect = ValueError("Payment not found")
    monkeypatch.setattr("app.routes.refunds.service", mock_service)
    response = client.post("/refunds", json={"paymentId":"pay_99","amount":1000})
    assert response.status_code == 404