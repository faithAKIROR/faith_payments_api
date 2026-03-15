from unittest.mock import MagicMock
import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_customer_success(monkeypatch):
    mock_service = MagicMock()
    mock_service.create_customer.return_value = {"id":"cus_1","name":"Alice","email":"alice@example.com"}
    monkeypatch.setattr("app.routes.customers.service", mock_service)

    response = client.post("/customers", json={"name":"Alice","email":"alice@example.com"})
    assert response.status_code == 200 or response.status_code == 201
    assert response.json()["name"] == "Alice"

def test_create_customer_missing_name(monkeypatch):
    mock_service = MagicMock()
    monkeypatch.setattr("app.routes.customers.service", mock_service)
    response = client.post("/customers", json={"email":"alice@example.com"})
    assert response.status_code == 400
    mock_service.create_customer.assert_not_called()

def test_create_customer_missing_email(monkeypatch):
    mock_service = MagicMock()
    monkeypatch.setattr("app.routes.customers.service", mock_service)
    response = client.post("/customers", json={"name":"Alice"})
    assert response.status_code == 400
    mock_service.create_customer.assert_not_called()

def test_get_customer_not_found(monkeypatch):
    mock_service = MagicMock()
    mock_service.get_customer.return_value = None
    monkeypatch.setattr("app.routes.customers.service", mock_service)
    response = client.get("/customers/unknown")
    assert response.status_code == 404