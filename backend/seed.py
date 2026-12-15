"""Creates data/sample.csv (8 months ending today) and loads it into an empty database."""
import csv
import random
from datetime import date, timedelta
from pathlib import Path

from sqlalchemy import func, select

from app.database import Base, SessionLocal, engine
from app.models import Budget, Transaction


def generate(today: date):
    random.seed(7)
    rows = []

    def add(d, description, amount, category, kind="expense"):
        if d <= today:
            rows.append({"date": d, "description": description, "amount": amount,
                         "type": kind, "category": category})

    months = []
    year, month = today.year, today.month
    for _ in range(8):
        months.append((year, month))
        year, month = (year, month - 1) if month > 1 else (year - 1, 12)

    for index, (y, m) in enumerate(reversed(months)):
        add(date(y, m, 1), "Monthly salary", 65000, "Income", "income")
        add(date(y, m, 3), "House rent", 16000, "Rent")
        add(date(y, m, 5), "Netflix subscription", 649 if index >= 6 else 499, "Subscriptions")
        add(date(y, m, 8), "Spotify Premium", 139, "Subscriptions")
        add(date(y, m, 10), "Electricity bill", random.randint(900, 1600), "Bills")
        add(date(y, m, 12), "Airtel broadband", 999, "Bills")

    variable = [
        ("Food", ["Swiggy order", "Zomato dinner", "Cafe coffee", "Dominos pizza"], 120, 550, 0.55),
        ("Groceries", ["BigBasket groceries", "Blinkit order", "DMart shopping"], 200, 1400, 0.25),
        ("Transport", ["Uber ride", "Ola cab", "Metro recharge", "Petrol"], 60, 600, 0.45),
        ("Shopping", ["Amazon purchase", "Myntra clothes", "Flipkart order"], 400, 2500, 0.08),
        ("Entertainment", ["BookMyShow movie", "PVR tickets"], 250, 900, 0.07),
        ("Health", ["Apollo pharmacy", "Doctor visit"], 150, 900, 0.05),
    ]
    day = date(*months[-1], 1)
    while day <= today:
        for category, names, low, high, chance in variable:
            if random.random() < chance:
                add(day, random.choice(names), random.randint(low, high), category)
        day += timedelta(days=1)

    add(today - timedelta(days=4), "Amazon purchase", 18999, "Shopping")
    add(today - timedelta(days=9), "Zomato dinner", 3400, "Food")
    return sorted(rows, key=lambda r: r["date"])


if __name__ == "__main__":
    rows = generate(date.today())
    path = Path(__file__).parent / "data" / "sample.csv"
    path.parent.mkdir(exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["date", "description", "amount", "type", "category"])
        writer.writeheader()
        writer.writerows(rows)

    Base.metadata.create_all(engine)
    with SessionLocal() as db:
        if db.scalar(select(func.count()).select_from(Transaction)):
            print("Database already has data, so nothing was loaded.")
        else:
            db.add_all(Transaction(**r) for r in rows)
            for category, limit in {"Food": 6000, "Shopping": 5000, "Transport": 4000}.items():
                db.merge(Budget(category=category, limit=limit))
            db.commit()
            print(f"Loaded {len(rows)} sample transactions.")
