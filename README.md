# Expense Tracker with Smart Insighter

A full-stack expense tracker that turns raw transactions into useful insights. It categorizes expenses automatically, predicts your month-end balance, flags unusual spending and shows everything on a visual dashboard.


---

## Features

- **AI categorization:** NLP (TF-IDF + Logistic Regression) tags "Swiggy order" as Food. It learns from your corrections.
- **Predictive alerts:** forecasts month-end spending and balance, and warns when a budget is about to be crossed.
- **Anomaly detection:** Isolation Forest flags unusually large transactions. Subscription price hikes are detected too.
- **Visual analytics:** category and monthly charts, plus a daily spending heatmap.
- **Smart insights:** savings tips and K-Means grouping of light, normal and heavy spending days.
- **Everyday tools:** add, edit and delete transactions, import a CSV, set budgets, and get pop-up confirmations.

## Tech Stack

| Layer | Technology |
|---|---|
| Frontend | Next.js, React, TypeScript, Recharts |
| Backend | FastAPI, SQLAlchemy, Pydantic |
| Machine learning | Python, scikit-learn, NumPy |
| Database | SQLite (default), PostgreSQL (supported) |
| Testing | pytest |

## Project Structure

```
backend/
  app/
    main.py            API routes
    models.py          Database tables
    schemas.py         Request validation
    database.py        Database connection
    ml/
      categorizer.py   Expense categorization
      forecast.py      Month-end forecast and budget alerts
      anomaly.py       Unusual transactions
      recurring.py     Subscriptions and price hikes
      insights.py      Savings tips and K-Means clusters
  tests/               Automated tests
  data/sample.csv      Sample data
  seed.py              Loads sample data
frontend/
  app/                 Dashboard page, charts, styles
  lib/api.ts           API helper
```

## Getting Started

**Requirements:** Python 3.11+, Node.js 20.9+ (LTS), Git

**1. Clone**
```bash
git clone https://github.com/Ritu-Kumari-cell/Expense-Tracker-with-Smart-Insighter.git
cd Expense-Tracker-with-Smart-Insighter
```

**2. Backend** (terminal 1)
```bash
cd backend
python -m venv venv
venv\Scripts\activate          # Mac/Linux: source venv/bin/activate
pip install -r requirements.txt
python seed.py                 # sample data, first time only
fastapi dev app/main.py
```
API: http://127.0.0.1:8000 | Docs: http://127.0.0.1:8000/docs

**3. Frontend** (terminal 2)
```bash
cd frontend
npm install
npm run dev
```

**4. Open** http://localhost:3000 and keep both terminals running.

**Using PostgreSQL (optional):** create a database named `expenses`, copy `backend/.env.example` to `backend/.env`, uncomment `DATABASE_URL` with your password, then run `python seed.py`.

## Usage

1. Add transactions with the form, or import a CSV.
2. Leave the category on **Auto (AI)**. Fix it from the table if it is wrong, and the model learns from it.
3. Set monthly budgets for categories such as Food, Shopping and Transport.
4. Check the dashboard for forecast, alerts, unusual transactions and savings tips.

**CSV format:** columns `date` (YYYY-MM-DD), `description`, `amount`, and optionally `type` (`expense` or `income`) and `category`. See `backend/data/sample.csv`.

## How the Smart Features Work

| Feature | Method | File |
|---|---|---|
| Categorization | TF-IDF on character n-grams + Logistic Regression | `ml/categorizer.py` |
| Month-end forecast | Spent so far + daily average x days left + unpaid recurring bills | `ml/forecast.py` |
| Next-month trend | Linear Regression on monthly totals | `ml/forecast.py` |
| Unusual transactions | Isolation Forest per category | `ml/anomaly.py` |
| Subscription hikes | Monthly pattern detection and price comparison | `ml/recurring.py` |
| Spending day groups | K-Means clustering | `ml/insights.py` |

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET, POST | `/transactions` | List or add transactions |
| PATCH, DELETE | `/transactions/{id}` | Change category or delete |
| POST | `/transactions/import` | Import a CSV file |
| PUT | `/budgets` | Set a monthly budget |
| GET | `/dashboard` | Forecast, alerts, anomalies, chart data |
| GET | `/categories` | List of categories |

## Testing

```bash
cd backend
pytest
```

Covers categorization, forecast and alerts, anomaly and price-hike detection, CSV import validation, and edit/delete.

## Limitations

- Single user with no login. Do not host it online with real financial data.
- The categorizer is trained on a small keyword list. Its accuracy on real bank statements has not been measured.
- The sample data is generated, so forecasts on it only demonstrate the method.
- The dashboard refreshes after each action instead of updating live.

## Future Work

- [ ] User login and separate accounts
- [ ] Measure categorization accuracy on real statements
- [ ] Bank statement PDF import
- [ ] Multiple currencies
- [ ] Email alerts
- [ ] Deployment

## Author

**Ritu Kumari** - [@Ritu-Kumari-cell](https://github.com/Ritu-Kumari-cell)
