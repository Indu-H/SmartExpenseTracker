import os
import sys
from fastapi.testclient import TestClient

# Add project root to Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.main import app
from src.database import save_expenses

client = TestClient(app)


def setup_function():
    """Reset the JSON database before each test."""
    save_expenses([])


def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["message"] == "Welcome to Smart Expense Tracker API!"


def test_add_expense():
    response = client.post(
        "/expenses",
        json={
            "title": "Lunch",
            "amount": 250,
            "category": "Food",
            "date": "2026-07-31"
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert data["title"] == "Lunch"
    assert data["amount"] == 250
    assert data["category"] == "Food"
    assert "id" in data


def test_get_expenses():
    client.post(
        "/expenses",
        json={
            "title": "Lunch",
            "amount": 250,
            "category": "Food",
            "date": "2026-07-31"
        },
    )

    response = client.get("/expenses")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_filter_by_category():
    client.post(
        "/expenses",
        json={
            "title": "Lunch",
            "amount": 250,
            "category": "Food",
            "date": "2026-07-31"
        },
    )

    client.post(
        "/expenses",
        json={
            "title": "Movie",
            "amount": 500,
            "category": "Entertainment",
            "date": "2026-07-31"
        },
    )

    response = client.get("/expenses?category=Food")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["category"] == "Food"


def test_summary():
    client.post(
        "/expenses",
        json={
            "title": "Lunch",
            "amount": 250,
            "category": "Food",
            "date": "2026-07-31"
        },
    )

    client.post(
        "/expenses",
        json={
            "title": "Movie",
            "amount": 500,
            "category": "Entertainment",
            "date": "2026-07-31"
        },
    )

    response = client.get("/expenses/summary")

    assert response.status_code == 200

    summary = response.json()

    assert summary["total_expenses"] == 750
    assert summary["by_category"]["Food"] == 250
    assert summary["by_category"]["Entertainment"] == 500


def test_delete_expense():
    response = client.post(
        "/expenses",
        json={
            "title": "Lunch",
            "amount": 250,
            "category": "Food",
            "date": "2026-07-31"
        },
    )

    expense_id = response.json()["id"]

    delete_response = client.delete(f"/expenses/{expense_id}")

    assert delete_response.status_code == 200


def test_delete_non_existing_expense():
    response = client.delete("/expenses/invalid-id")

    assert response.status_code == 404