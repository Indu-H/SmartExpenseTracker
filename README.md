# Smart Expense Tracker API

A simple REST API built with **FastAPI** that allows users to manage expenses using a local JSON file for data persistence.

## Features

- Add a new expense
- View all expenses
- Filter expenses by category
- Calculate total expenses
- Calculate expenses grouped by category
- Delete an expense by ID
- Automatic Swagger/OpenAPI documentation
- JSON file storage (no database required)
- Unit tests using pytest

---

## Project Structure

```
SmartExpenseTracker/
│
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── models.py
│   ├── database.py
│   └── expenses.json
│
├── tests/
│   └── test_main.py
│
├── README.md
├── AI_NOTES.md
├── requirements.txt
└── venv/
```

---

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd SmartExpenseTracker
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it (Windows PowerShell):

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Run the Server

```bash
uvicorn src.main:app --reload
```

Server:

```
http://127.0.0.1:8000
```

Swagger Documentation:

```
http://127.0.0.1:8000/docs
```

---

## Run Tests

```bash
pytest
```

Expected output:

```
7 passed
```

---

## API Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | / | Home |
| POST | /expenses | Add Expense |
| GET | /expenses | View All Expenses |
| GET | /expenses?category=Food | Filter by Category |
| GET | /expenses/summary | Expense Summary |
| DELETE | /expenses/{expense_id} | Delete Expense |
