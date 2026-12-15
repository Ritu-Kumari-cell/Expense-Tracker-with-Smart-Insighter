from datetime import date

from sqlalchemy import Date, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column

from .database import Base


class Transaction(Base):
    __tablename__ = "transactions"

    id: Mapped[int] = mapped_column(primary_key=True)
    date: Mapped[date] = mapped_column(Date, index=True)
    description: Mapped[str] = mapped_column(String(200))
    amount: Mapped[float] = mapped_column(Numeric(12, 2, asdecimal=False))
    type: Mapped[str] = mapped_column(String(10), default="expense")  # expense | income
    category: Mapped[str] = mapped_column(String(40))


class Budget(Base):
    __tablename__ = "budgets"

    category: Mapped[str] = mapped_column(String(40), primary_key=True)
    limit: Mapped[float] = mapped_column("monthly_limit", Numeric(12, 2, asdecimal=False))
