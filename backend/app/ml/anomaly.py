"""Unusual transaction detection with Isolation Forest.

Each expense is compared with its own category. A result is reported only
if the forest isolates it AND it is well above the category's usual amount,
which keeps false alarms low.
"""
from statistics import median

import numpy as np
from sklearn.ensemble import IsolationForest

from .recurring import find_recurring, normalise


def find_anomalies(expenses) -> list[dict]:
    recurring = {r["key"] for r in find_recurring(expenses)}
    groups: dict[str, list] = {}
    for t in expenses:
        if normalise(t.description) not in recurring:
            groups.setdefault(t.category, []).append(t)

    results = []
    for category, items in groups.items():
        if len(items) < 8:
            continue
        x = np.log([[t.amount] for t in items])
        flags = IsolationForest(contamination=0.1, random_state=42).fit_predict(x)
        typical = median(t.amount for t in items)
        for t, flag in zip(items, flags):
            if flag == -1 and t.amount > 2.5 * typical:
                results.append({
                    "id": t.id,
                    "date": t.date,
                    "description": t.description,
                    "amount": t.amount,
                    "category": category,
                    "reason": f"{t.amount / typical:.1f}x your usual {category} spend",
                })
    return sorted(results, key=lambda r: r["date"], reverse=True)
