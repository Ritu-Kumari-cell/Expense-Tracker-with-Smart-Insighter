import os
from datetime import date

os.environ["DATABASE_URL"] = os.environ.get("TEST_DATABASE_URL", "sqlite:///./test.db")

import pytest
from fastapi.testclient import TestClient

from app.database import Base, SessionLocal, engine
from app.main import app
from app.models import Transaction
from seed import generate

TODAY = date(2026, 6, 15)


@pytest.fixture
def client():
    Base.metadata.drop_all(engine)
    with TestClient(app) as test_client:
        yield test_client
    Base.metadata.drop_all(engine)


@pytest.mark.parametrize("text,category", [
    ("Swiggy order #4521", "Food"),
    ("UBER TRIP", "Transport"),
    ("Netflix.com", "Subscriptions"),
    ("qqqq xxxx", "Other"),
])
def test_categorization(client, text, category):
    response = client.post("/transactions", json={"date": "2026-06-01", "description": text, "amount": 100})
    assert response.json()["category"] == category


def test_dashboard(client):
    with SessionLocal() as db:
        db.add_all(Transaction(**row) for row in generate(TODAY))
        db.commit()
    client.put("/budgets", json={"category": "Shopping", "limit": 5000})
    data = client.get(f"/dashboard?today={TODAY}").json()
    assert data["forecast"]["predicted_spend"] >= data["forecast"]["spent"]
    assert any("Shopping" in a for a in data["forecast"]["alerts"])
    assert any(a["amount"] == 18999 for a in data["anomalies"])
    assert [h["description"] for h in data["hikes"]] == ["Netflix subscription"]
    assert len(data["clusters"]) == 3


def test_empty_dashboard(client):
    assert client.get("/dashboard").status_code == 200


def test_bad_csv_imports_nothing(client):
    body = "date,description,amount\n2026-06-01,Uber,100\nbad,Uber,100\n"
    response = client.post("/transactions/import", files={"file": ("a.csv", body)})
    assert response.status_code == 400
    assert client.get("/transactions").json() == []


def test_edit_and_delete(client):
    tx = client.post("/transactions", json={"date": "2026-06-01", "description": "x", "amount": 5}).json()
    assert client.patch(f"/transactions/{tx['id']}", json={"category": "Food"}).json()["category"] == "Food"
    assert client.delete(f"/transactions/{tx['id']}").status_code == 204
