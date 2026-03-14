from fastapi.testclient import TestClient
from app.main import app

client=TestClient(app)

def test_create_customer():

    r=client.post("/customers",json={
    "name":"Faith",
    "email":"faith@example.com"
    })

    assert r.status_code==201

def test_get_customer_missing():

    r=client.get("/customers/x")

    assert r.status_code==404