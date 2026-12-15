import datetime as dt
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class TransactionIn(BaseModel):
    date: dt.date
    description: str = Field(min_length=1, max_length=200)
    amount: float = Field(gt=0, lt=1e9)
    type: Literal["expense", "income"] = "expense"
    category: str | None = Field(default=None, max_length=40)  # blank = let the AI decide


class TransactionOut(TransactionIn):
    model_config = ConfigDict(from_attributes=True)
    id: int
    category: str


class CategoryUpdate(BaseModel):
    category: str = Field(min_length=1, max_length=40)


class BudgetIn(BaseModel):
    category: str = Field(min_length=1, max_length=40)
    limit: float = Field(gt=0)
