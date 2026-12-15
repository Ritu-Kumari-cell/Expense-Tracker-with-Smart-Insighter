"""Finds monthly recurring payments and price hikes."""
import re
from statistics import median


def normalise(description: str) -> str:
    return re.sub(r"[^a-z]+", " ", description.lower()).strip()


def find_recurring(expenses) -> list[dict]:
    groups: dict[str, list] = {}
    for t in expenses:
        key = normalise(t.description)
        if key:
            groups.setdefault(key, []).append(t)

    found = []
    for key, items in groups.items():
        items.sort(key=lambda t: t.date)
        if len(items) < 3:
            continue
        gaps = [(b.date - a.date).days for a, b in zip(items, items[1:])]
        typical = median(t.amount for t in items)
        steady = sum(abs(t.amount - typical) <= 0.35 * typical for t in items) / len(items)
        if 26 <= median(gaps) <= 35 and steady >= 0.8:
            found.append({
                "key": key,
                "description": items[-1].description,
                "category": items[-1].category,
                "amount": items[-1].amount,
                "previous_amount": items[-3].amount,  # keeps a hike visible for 2 months
                "last_date": items[-1].date,
            })
    return found


def price_hikes(expenses) -> list[dict]:
    return [r for r in find_recurring(expenses)
            if r["category"] == "Subscriptions" and r["amount"] > r["previous_amount"] * 1.05]
