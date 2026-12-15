"""Savings tips, plus K-Means clustering of spending days."""
from datetime import date

import numpy as np
from sklearn.cluster import KMeans

from .forecast import month_key

FLEXIBLE = ["Food", "Shopping", "Entertainment", "Transport", "Subscriptions"]


def spending_clusters(expenses) -> list[dict]:
    """Group days into light / normal / heavy by total spend and purchase count."""
    days: dict[date, list[float]] = {}
    for t in expenses:
        if t.category != "Rent":
            days.setdefault(t.date, []).append(t.amount)
    if len(days) < 10:
        return []
    x = np.array([[np.log(sum(v)), len(v)] for v in days.values()])
    scaled = (x - x.mean(axis=0)) / (x.std(axis=0) + 1e-9)
    labels = KMeans(n_clusters=3, n_init=10, random_state=42).fit_predict(scaled)
    totals = [sum(v) for v in days.values()]
    clusters = []
    for label in range(3):
        members = [s for s, l in zip(totals, labels) if l == label]
        if members:
            clusters.append({"days": len(members), "average": round(float(np.mean(members)), 2)})
    clusters.sort(key=lambda c: c["average"])
    names = ["Light days", "Normal days", "Heavy days"]
    return [{"name": n, **c} for n, c in zip(names, clusters)]


def savings_tips(expenses, today: date) -> list[str]:
    current = month_key(today)
    past = sorted({month_key(t.date) for t in expenses} - {current})[-3:]
    if not past:
        return ["Add at least one earlier month of data to get savings tips."]
    averages = {}
    for category in FLEXIBLE:
        total = sum(t.amount for t in expenses
                    if t.category == category and month_key(t.date) in past)
        averages[category] = total / len(past)
    top = sorted(averages.items(), key=lambda kv: kv[1], reverse=True)[:3]
    return [
        f"You average ₹{avg:,.0f} a month on {category}. Cutting 15% saves about ₹{avg * 0.15 * 12:,.0f} a year."
        for category, avg in top if avg > 0
    ]
