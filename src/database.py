import json
from pathlib import Path
from threading import Lock

# Path to the JSON file
DATA_FILE = Path(__file__).parent / "expenses.json"

# Lock to prevent multiple writes at the same time
file_lock = Lock()


def load_expenses():
    """
    Load all expenses from the JSON file.
    If the file doesn't exist or is empty,
    return an empty list.
    """

    if not DATA_FILE.exists():
        return []

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, FileNotFoundError):
        return []


def save_expenses(expenses):
    """
    Save all expenses to the JSON file safely.
    """

    with file_lock:
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(expenses, file, indent=4)


def add_expense(expense):
    """
    Add a new expense.
    """

    expenses = load_expenses()
    expenses.append(expense)
    save_expenses(expenses)


def delete_expense(expense_id):
    """
    Delete an expense by ID.
    Returns True if deleted,
    False if not found.
    """

    expenses = load_expenses()

    updated = [expense for expense in expenses if expense["id"] != expense_id]

    if len(updated) == len(expenses):
        return False

    save_expenses(updated)
    return True