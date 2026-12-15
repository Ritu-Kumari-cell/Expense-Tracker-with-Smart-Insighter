import csv
import io
from contextlib import asynccontextmanager
from datetime import date

from fastapi import Depends, FastAPI, HTTPException, Query, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from pydantic import ValidationError
from sqlalchemy import select
from sqlalchemy.orm import Session

from .database import Base, engine, get_db
from .ml import anomaly, categorizer, forecast, insights, recurring
from .models import Budget, Transaction
from .schemas import BudgetIn, CategoryUpdate, TransactionIn, TransactionOut


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(engine)
    yield


app = FastAPI(title="Smart Expense Tracker", lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)


def all_transactions(db: Session):
    return list(db.scalars(select(Transaction).order_by(Transaction.date.desc(), Transaction.id.desc())))


def build_model(db: Session):
    return categorizer.train([(t.description, t.category) for t in all_transactions(db)])


def to_row(data: TransactionIn, model) -> Transaction:
    values = data.model_dump()
    if not values["category"]:
        values["category"] = "Income" if data.type == "income" else categorizer.predict(model, data.description)
    return Transaction(**values)


@app.get("/categories")
def categories():
    return categorizer.CATEGORIES


@app.get("/transactions", response_model=list[TransactionOut])
def list_transactions(limit: int = Query(100, ge=1, le=1000), db: Session = Depends(get_db)):
    return all_transactions(db)[:limit]


@app.post("/transactions", response_model=TransactionOut, status_code=201)
def add_transaction(data: TransactionIn, db: Session = Depends(get_db)):
    row = to_row(data, build_model(db))
    db.add(row)
    db.commit()
    return row


@app.patch("/transactions/{tx_id}", response_model=TransactionOut)
def set_category(tx_id: int, data: CategoryUpdate, db: Session = Depends(get_db)):
    row = db.get(Transaction, tx_id)
    if not row:
        raise HTTPException(404, "Transaction not found")
    row.category = data.category
    db.commit()
    return row


@app.delete("/transactions/{tx_id}", status_code=204)
def delete_transaction(tx_id: int, db: Session = Depends(get_db)):
    row = db.get(Transaction, tx_id)
    if not row:
        raise HTTPException(404, "Transaction not found")
    db.delete(row)
    db.commit()


@app.post("/transactions/import")
def import_csv(file: UploadFile, db: Session = Depends(get_db)):
    """CSV columns: date (YYYY-MM-DD), description, amount, type (optional), category (optional)."""
    try:
        text = file.file.read().decode("utf-8-sig")
    except UnicodeDecodeError:
        raise HTTPException(400, "Save the file as a UTF-8 CSV.")
    model = build_model(db)
    rows = []
    for number, record in enumerate(csv.DictReader(io.StringIO(text)), start=2):
        clean = {k.strip().lower(): (v or "").strip() for k, v in record.items() if k}
        try:
            data = TransactionIn(
                date=clean.get("date"),
                description=clean.get("description"),
                amount=clean.get("amount", "").replace(",", ""),
                type=clean.get("type", "").lower() or "expense",
                category=clean.get("category") or None,
            )
        except ValidationError as error:
            field = error.errors()[0]["loc"][0]
            raise HTTPException(400, f"Line {number}: invalid {field}. Nothing was imported.")
        rows.append(to_row(data, model))
    db.add_all(rows)
    db.commit()
    return {"imported": len(rows)}


@app.put("/budgets")
def set_budget(data: BudgetIn, db: Session = Depends(get_db)):
    db.merge(Budget(category=data.category, limit=data.limit))
    db.commit()
    return data


@app.get("/dashboard")
def dashboard(today: date | None = None, db: Session = Depends(get_db)):
    today = today or date.today()
    rows = all_transactions(db)
    expenses = [t for t in rows if t.type == "expense" and t.date <= today]
    budgets = {b.category: b.limit for b in db.scalars(select(Budget))}

    daily: dict[str, float] = {}
    for t in expenses:
        daily[t.date.isoformat()] = round(daily.get(t.date.isoformat(), 0) + t.amount, 2)

    monthly: dict[str, float] = {}
    for t in expenses:
        key = forecast.month_key(t.date)
        monthly[key] = round(monthly.get(key, 0) + t.amount, 2)

    return {
        "today": today,
        "forecast": forecast.forecast(rows, budgets, today),
        "anomalies": anomaly.find_anomalies(expenses)[:8],
        "hikes": recurring.price_hikes(expenses),
        "tips": insights.savings_tips(expenses, today),
        "clusters": insights.spending_clusters(expenses),
        "daily": daily,
        "monthly": [{"month": k, "total": monthly[k]} for k in sorted(monthly)][-8:],
        "budgets": budgets,
    }
