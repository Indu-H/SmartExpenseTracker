from collections import defaultdict

from fastapi import FastAPI, HTTPException

from src.database import (
    add_expense,
    delete_expense,
    load_expenses,
)
from src.models import Expense, ExpenseSummary

app = FastAPI(
    title="Smart Expense Tracker API",
    description="A simple expense tracking API built with FastAPI.",
    version="1.0.0",
)


@app.get("/")
def home():
    return {
        "message": "Welcome to Smart Expense Tracker API!",
        "docs": "/docs"
    }


@app.post("/expenses", response_model=Expense)
def create_expense(expense: Expense):
    """
    Add a new expense.
    """

    add_expense(expense.model_dump(mode="json"))
    return expense


@app.get("/expenses")
def get_expenses(category: str | None = None):
    """
    Get all expenses.

    Optional:
        /expenses?category=Food
    """

    expenses = load_expenses()

    if category:
        expenses = [
            expense
            for expense in expenses
            if expense["category"].lower() == category.lower()
        ]

    return expenses
@app.get("/expenses/summary", response_model=ExpenseSummary)
def get_summary():
    """
    Calculate total expenses and totals by category.
    """

    expenses = load_expenses()

    total = 0.0
    category_totals = defaultdict(float)

    for expense in expenses:
        amount = float(expense["amount"])
        total += amount
        category_totals[expense["category"]] += amount

    return ExpenseSummary(
        total_expenses=total,
        by_category=dict(category_totals)
    )


@app.delete("/expenses/{expense_id}")
def remove_expense(expense_id: str):
    """
    Delete an expense by its ID.
    """

    deleted = delete_expense(expense_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Expense not found."
        )

    return {
        "message": "Expense deleted successfully."
    }