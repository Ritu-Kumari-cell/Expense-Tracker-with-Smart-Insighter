"""Month-end forecast and overspending alerts.

Spend for the rest of the month =
  recurring payments not yet made (rent, subscriptions...)
  + days left x average daily variable spend.
The daily average blends this month with the previous three months and
leans on this month more as it goes on. A linear regression over past
monthly totals gives the longer-term trend.
"""
import calendar
from datetime import date

import numpy as np
from sklearn.linear_model import LinearRegression

from .recurring import find_recurring, normalise


def month_key(d: date) -> str:
    return f"{d.year}-{d.month:02d}"


def forecast(transactions, budgets: dict[str, float], today: date) -> dict:
    current = month_key(today)
    days_in_month = calendar.monthrange(today.year, today.month)[1]
    days_left = days_in_month - today.day

    expenses = [t for t in transactions if t.type == "expense" and t.date <= today]
    this_month = [t for t in expenses if month_key(t.date) == current]
    income = sum(t.amount for t in transactions
                 if t.type == "income" and month_key(t.date) == current and t.date <= today)
    spent = sum(t.amount for t in this_month)

    recurring = find_recurring(expenses)
    recurring_keys = {r["key"] for r in recurring}
    paid = {normalise(t.description) for t in this_month}
    upcoming = [r for r in recurring
                if r["key"] not in paid and (today - r["last_date"]).days <= 45]

    past_months = sorted({month_key(t.date) for t in expenses} - {current})[-3:]
    variable = [t for t in expenses if normalise(t.description) not in recurring_keys]
    now_rate = sum(t.amount for t in variable if month_key(t.date) == current) / today.day
    if past_months:
        past_days = sum(calendar.monthrange(int(m[:4]), int(m[5:]))[1] for m in past_months)
        past_rate = sum(t.amount for t in variable if month_key(t.date) in past_months) / past_days
        weight = today.day / days_in_month
        rate = weight * now_rate + (1 - weight) * past_rate
    else:
        rate = now_rate

    predicted = spent + rate * days_left + sum(r["amount"] for r in upcoming)

    by_category: dict[str, float] = {}
    for t in this_month:
        by_category[t.category] = by_category.get(t.category, 0) + t.amount

    alerts = []
    if income and predicted > income:
        alerts.append(f"At this pace you will overspend your income by ₹{predicted - income:,.0f}.")
    for category, limit in budgets.items():
        used = by_category.get(category, 0)
        cat_rate = sum(t.amount for t in variable
                       if t.category == category and month_key(t.date) == current) / today.day
        due = sum(r["amount"] for r in upcoming if r["category"] == category)
        expected = used + cat_rate * days_left + due
        if used > limit:
            alerts.append(f"{category} is over budget: ₹{used:,.0f} of ₹{limit:,.0f}.")
        elif expected > limit:
            alerts.append(f"{category} is likely to reach ₹{expected:,.0f}, above its ₹{limit:,.0f} budget.")

    return {
        "month": current,
        "income": round(income, 2),
        "spent": round(spent, 2),
        "predicted_spend": round(predicted, 2),
        "predicted_balance": round(income - predicted, 2) if income else None,
        "trend_next_month": trend(expenses, current),
        "by_category": {k: round(v, 2) for k, v in by_category.items()},
        "alerts": alerts,
    }


def trend(expenses, current: str):
    totals: dict[str, float] = {}
    for t in expenses:
        key = month_key(t.date)
        if key != current:
            totals[key] = totals.get(key, 0) + t.amount
    if len(totals) < 3:
        return None
    y = [totals[k] for k in sorted(totals)][-6:]
    x = np.arange(len(y)).reshape(-1, 1)
    # +1 skips the unfinished current month
    return round(max(0.0, float(LinearRegression().fit(x, y).predict([[len(y) + 1]])[0])), 2)
