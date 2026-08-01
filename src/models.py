from datetime import date
from typing import Optional
from uuid import uuid4

from pydantic import BaseModel, Field, field_validator


class Expense(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid4()))
    title: str = Field(..., min_length=1, max_length=100)
    amount: float = Field(..., gt=0)
    category: str = Field(..., min_length=1, max_length=50)
    date: date

    @field_validator("title", "category")
    @classmethod
    def remove_extra_spaces(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("Field cannot be empty.")
        return value


class ExpenseSummary(BaseModel):
    total_expenses: float
    by_category: dict[str, float]