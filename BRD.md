<div align="right">

# Business Requirements Document (BRD)

---

*Expense Tracker with Smart Insighter*  
*December 2026*  
*Version 1.0*

</div>

---

**Organization:** MPOnline Internship Program – Advanced Software Engineering & Development Internship  
**Prepared By:** _Ritu Kumari_

---

## Table of Contents
1. [Document Revisions](#1-document-revisions)
2. [Introduction](#2-introduction)
   - 2.1 [Project Summary](#21-project-summary)
   - 2.2 [Project Scope](#22-project-scope)
   - 2.3 [System Perspective](#23-system-perspective)
3. [Business Process Overview](#3-business-process-overview)
   - 3.1 [Current Business Process (As-Is)](#31-current-business-process-as-is)
   - 3.2 [Proposed Business Process (To-Be)](#32-proposed-business-process-to-be)
4. [Business Requirements](#4-business-requirements)
   - 4.1 [Functional Requirements](#41-functional-requirements)
   - 4.2 [Non-Functional Requirements](#42-non-functional-requirements)
5. [Appendices](#5-appendices)

---

## 1. Document Revisions

| Date | Version Number | Document Changes |
|---|---|---|
| 12/12/2026 | 0.1 | Initial Draft |
| 12/12/2026 | 1.0 | First complete version |
| | | |
| | | |

---

## 2. Introduction

### 2.1 Project Summary

#### 2.1.1 Objectives

The project will design, develop and demonstrate a **predictive personal-finance tool**. It turns raw transaction data into useful insight. Instead of only recording expenses, the system automatically categorises them, forecasts the month-end balance, flags unusual spending, and shows the results on live dashboards.

| # | Objective | Success Measure |
|---|---|---|
| O1 | AI-based expense categorisation using NLP | ≥ 85% accuracy on a held-out test set of transaction descriptions |
| O2 | Predictive month-end balance forecast and overspending alerts | Forecast error (MAPE) ≤ 15% on test data; alert raised before a budget is crossed |
| O3 | Anomaly detection for unusual transactions and subscription price hikes | Injected test anomalies detected with recall ≥ 80% |
| O4 | Visual analytics with real-time dashboards and spending heatmaps | Dashboard loads in 3 seconds or less and updates after each new transaction |
| O5 | Secure full-stack system (React/Next.js, FastAPI, PostgreSQL) | All APIs documented in Swagger; user data isolated per account |

#### 2.1.2 Background

Most people track money in one of two ways: a notebook or spreadsheet that they stop updating after a few weeks, or a banking app that lists transactions but explains nothing. Existing expense apps depend on manual entry and manual category selection, and they report only what has already happened. Users find out they overspent only after the month ends, when it is too late to change anything.

This project goes one step further. By applying machine learning to transaction data, the system can sort expenses without user effort, predict where the month is heading, warn the user early, and point out transactions that look wrong, such as a duplicate charge or a subscription that quietly became more expensive.

##### 2.1.2.1 Business Drivers

- **User value:** Users want to understand their spending without spending hours on bookkeeping.
- **Automation:** Manual categorisation is the main reason people abandon expense trackers. Automating it improves retention.
- **Proactive guidance:** Forecasts and early alerts let users act before overspending happens, not after.
- **Financial protection:** Anomaly detection helps users catch fraud, duplicate charges and hidden subscription price increases.
- **Digital finance adoption:** Growing use of UPI and digital payments creates large amounts of transaction data that can be turned into insight.
- **Engineering value:** As an MPOnline Advanced Software Engineering & Development Internship project, it demonstrates the full software development lifecycle: requirements, database design, REST API development, frontend development, integration, testing and documentation. The machine-learning features add intelligence on top of a complete full-stack application.

### 2.2 Project Scope

This section defines the work included in the project timeline. Its purpose is to prevent scope creep.

#### 2.2.1 In Scope Functionality

- User registration and login using JWT authentication
- Adding transactions in three ways:
  - Manual entry
  - CSV upload of a bank or UPI statement
  - Editing and deleting existing transactions
- **AI categorisation:** automatic category prediction from the transaction description using NLP
  - Categories such as Food, Transport, Shopping, Bills, Rent, Entertainment, Health, Education, Travel and Other
  - User can correct a category, and the correction is saved for model retraining
- **Budgets:** monthly budget per category and overall
- **Predictive alerts:**
  - Forecast of the month-end balance and total spending
  - Overspending warnings when a category is on track to exceed its budget
- **Anomaly detection:**
  - Unusually large or out-of-pattern transactions
  - Possible duplicate charges
  - Recurring subscriptions whose amount has increased
- **Spending clustering:** grouping of spending behaviour to show patterns (for example, weekend spender or fixed-cost heavy)
- **Smart insights:** short, plain-language savings recommendations generated from the analysis
- **Visual analytics:** real-time dashboard with category breakdown, monthly trends and a spending heatmap
- FastAPI backend with Swagger (OpenAPI) documentation at `/docs`
- React/Next.js web frontend
- PostgreSQL database for users, transactions, budgets, alerts and insights
- Comparison of the selected ML models with at least one alternative approach for each task

#### 2.2.2 Out of Scope Functionality

- Direct connection to bank accounts or payment apps (no live bank API, Account Aggregator or UPI integration)
- Making payments, transfers or any money movement
- Investment, loan, tax-filing or credit-score features
- Multi-currency conversion (the system uses Indian Rupees, INR, only)
- Shared or family accounts, and business or invoice accounting
- Reading receipts by OCR
- Native mobile apps (Android / iOS)
- Production cloud deployment and large-scale load handling

### 2.3 System Perspective

#### 2.3.1 Assumptions

- Users will provide transaction data through manual entry or CSV upload.
- CSV statements follow a simple, documented column format (date, description, amount, type).
- Enough labelled transaction descriptions can be collected or generated to train the categorisation model (at least 1,500 labelled examples).
- At least 3 months of transaction history are available for a user before forecasts and anomaly detection are reliable.
- Model training can be done on a local machine or on Google Colab.
- Users access the system through a modern web browser (Chrome, Edge, Firefox).

#### 2.3.2 Constraints

- **Timeline:** Fixed internship duration. The plan in Appendix 5.7 assumes 5 weeks and should be adjusted to the program's official schedule.
- **Technology:** Frontend in React/Next.js, backend in FastAPI (Python), machine learning in Scikit-learn, database in PostgreSQL.
- **Legal / regulatory:** Financial records are sensitive personal data. The system must follow the spirit of the Digital Personal Data Protection (DPDP) Act, 2023. Real personal bank statements must not be committed to the repository.
- **Data:** Real labelled financial data is hard to obtain, so synthetic and public datasets must be used for training and demonstration.
- **Resources:** Limited computing power (CPU or a free cloud GPU) and a small team.

#### 2.3.3 Risks

| Risk | Impact | Mitigation |
|---|---|---|
| No access to real labelled transaction data | High | Generate realistic synthetic data; use public datasets; allow users to correct categories to improve the model |
| Transaction descriptions are messy (UPI references, abbreviations, mixed languages) | High | Text cleaning and normalisation; TF-IDF with character n-grams; "Other" fallback category |
| Forecasts are inaccurate with short history | Medium | Show forecast only after a minimum history; display a confidence range; use a simple, explainable baseline model |
| Too many false anomaly alerts annoy users | Medium | Tune thresholds; allow users to mark an alert as "normal" and learn from it |
| Sensitive financial data leaks | High | JWT authentication, per-user data isolation, hashed passwords, encrypted connections, no real data in GitHub |
| Integration of ML, API and dashboard takes longer than planned | High | Build core features first (transactions, categorisation, dashboard); add advanced insights after |

#### 2.3.4 Issues

- The source and licensing of any public dataset used for training must be confirmed before use.
- The final category list and the alert thresholds (overspend percentage, anomaly sensitivity) will be tuned after model evaluation.
- The minimum history needed for a reliable forecast will be decided after testing with sample data.

---

## 3. Business Process Overview

### 3.1 Current Business Process (As-Is)

Today, users track and review their spending manually or through basic apps.

1. The user records expenses in a notebook, spreadsheet or basic app, or downloads a bank statement.
2. The user chooses a category for each expense by hand.
3. The user adds up totals at the end of the month.
4. The user compares the totals with a budget, if they kept one.
5. The user finds out about overspending, duplicate charges or increased subscription fees only after the month has ended.

```mermaid
flowchart LR
    subgraph User
        A([Start]) --> B[Note expenses or download statement]
        B --> C[Pick category for each expense by hand]
        C --> D[Add up totals at month end]
        D --> E[Compare totals with budget]
        E --> F{Overspent?}
        F -- Yes --> G[Discover problem too late]
        F -- No --> H([End])
        G --> H
    end
```

### 3.2 Proposed Business Process (To-Be)

With the Smart Insighter, categorisation, forecasting and anomaly checks are automatic, and the user is warned early.

1. The user logs in to the system.
2. The user adds transactions manually or uploads a CSV statement.
3. The system validates the data and the NLP model assigns a category to each transaction.
4. The user reviews the categories and corrects any wrong ones.
5. The system updates the dashboard, heatmap and budget progress in real time.
6. The forecasting model predicts the month-end balance and checks each budget.
7. The anomaly model checks for unusual transactions, duplicate charges and subscription price hikes.
8. The system raises alerts and shows plain-language savings recommendations.
9. User corrections are saved and used to improve the model.

```mermaid
flowchart LR
    subgraph User
        A([Start]) --> B[Log in]
        B --> C[Add transaction or upload CSV]
        R[Review and correct categories]
        V[View dashboard, alerts and insights]
    end
    subgraph System
        D{Valid data?}
        D -- No --> E[Show error]
        D -- Yes --> F[NLP model assigns category]
        F --> G[Save to PostgreSQL]
        G --> H[Update dashboard and heatmap]
        H --> I[Forecast month-end balance]
        I --> J[Detect anomalies and subscription hikes]
        J --> K{Alert needed?}
        K -- Yes --> L[Create alert and recommendation]
        K -- No --> M[Update insights]
        L --> M
    end
    C --> D
    E --> C
    F --> R
    R --> G
    M --> V
```

---

## 4. Business Requirements

The requirements in this document are prioritized as follows:

| Value | Rating | Description |
|---|---|---|
| 1 | Critical | This requirement is critical to the success of the project. The project will not be possible without this requirement. |
| 2 | High | This requirement is high priority, but the project can be implemented at a bare minimum without this requirement. |
| 3 | Medium | This requirement is somewhat important, as it provides some value but the project can proceed without it. |
| 4 | Low | This is a low priority requirement, or a "nice to have" feature, if time and cost allow it. |
| 5 | Future | This requirement is out of scope for this project, and has been included here for a possible future release. |

### 4.1 Functional Requirements

Use case references are listed in [Appendix 5.1](#51-use-cases).

| Req# | Priority | Description | Rationale | Use Case Reference | Impacted Stakeholders |
|---|---|---|---|---|---|
| **User Authentication** | | | | | |
| FR-AU-001 | 1 | The system shall allow a new user to register with name, email and password. | Each user needs a private account for financial data | UC-01 | End users |
| FR-AU-002 | 1 | The system shall issue a JWT access token on successful login and reject protected requests without a valid token. | Secures all financial data | UC-01 | End users, Development team |
| FR-AU-003 | 1 | The system shall store passwords only in hashed form (bcrypt). | Protects user accounts | UC-01 | End users |
| FR-AU-004 | 1 | The system shall allow a user to access only their own data. | Prevents one user seeing another's finances | UC-01 | End users |
| **Transaction Management** | | | | | |
| FR-TR-001 | 1 | The system shall allow a user to add a transaction with date, description, amount and type (income / expense). | Core data entry | UC-02 | End users |
| FR-TR-002 | 1 | The system shall allow a user to edit and delete a transaction. | Users must be able to fix mistakes | UC-02 | End users |
| FR-TR-003 | 2 | The system shall allow a user to upload a CSV statement and import all valid rows. | Faster than typing each entry | UC-03 | End users |
| FR-TR-004 | 2 | The system shall validate CSV files and report invalid rows with the reason, without stopping the import of valid rows. | Messy files are common | UC-03 | End users |
| FR-TR-005 | 3 | The system shall let users search and filter transactions by date, category, amount and text. | Helps users find records | UC-02 | End users |
| FR-TR-006 | 3 | The system shall ignore duplicate rows when the same CSV is uploaded twice. | Avoids double counting | UC-03 | End users |
| **AI Categorisation (NLP)** | | | | | |
| FR-CA-001 | 1 | The system shall automatically assign a category to each new transaction from its description using an NLP model. | Core feature of the project | UC-04 | End users |
| FR-CA-002 | 2 | The system shall show the predicted category with a confidence score. | Users can judge how reliable the prediction is | UC-04 | End users |
| FR-CA-003 | 2 | The system shall assign "Uncategorised / Other" when model confidence is below a set threshold. | Avoids confident wrong labels | UC-04 | End users |
| FR-CA-004 | 2 | The system shall allow a user to change a category, and shall save the correction. | Corrections improve the model | UC-04 | End users, ML team |
| FR-CA-005 | 3 | The system shall support retraining the categorisation model using saved user corrections. | Model improves over time | UC-04 | ML team |
| **Budgets** | | | | | |
| FR-BU-001 | 2 | The system shall allow a user to set a monthly budget for each category and an overall monthly budget. | Required for overspending alerts | UC-05 | End users |
| FR-BU-002 | 2 | The system shall show budget progress (spent vs. limit) for the current month. | Users see their position at a glance | UC-05 | End users |
| **Predictive Alerts** | | | | | |
| FR-PR-001 | 1 | The system shall forecast the user's month-end spending and balance from the transaction history. | Core feature of the project | UC-06 | End users |
| FR-PR-002 | 1 | The system shall raise an overspending alert when a category or the overall spending is forecast to exceed its budget. | Lets users act before the month ends | UC-06 | End users |
| FR-PR-003 | 2 | The system shall show the forecast with a likely range, not a single number. | Honest about uncertainty | UC-06 | End users |
| FR-PR-004 | 2 | The system shall not show a forecast until the user has the minimum required history, and shall explain why. | Prevents misleading forecasts | UC-06 | End users |
| FR-PR-005 | 3 | The system shall allow a user to turn alerts on or off and choose the alert threshold. | Users control their notifications | UC-06 | End users |
| **Anomaly Detection** | | | | | |
| FR-AN-001 | 1 | The system shall flag transactions that are unusually large or unusual for their category compared with the user's history. | Core feature of the project | UC-07 | End users |
| FR-AN-002 | 2 | The system shall detect possible duplicate charges (same merchant and amount within a short time). | Common source of money loss | UC-07 | End users |
| FR-AN-003 | 2 | The system shall detect recurring subscriptions and flag an increase in the recurring amount. | Core feature of the project | UC-07 | End users |
| FR-AN-004 | 2 | The system shall show each anomaly with a short reason (for example, "3.2× your usual Food spend"). | Users must understand why it was flagged | UC-07 | End users |
| FR-AN-005 | 3 | The system shall allow a user to mark an anomaly as "normal" so similar cases are not flagged again. | Reduces false alarms | UC-07 | End users |
| **Smart Insights** | | | | | |
| FR-IN-001 | 2 | The system shall group the user's spending behaviour using clustering and describe the pattern in plain language. | Turns data into understanding | UC-08 | End users |
| FR-IN-002 | 2 | The system shall generate savings recommendations (for example, "Dining out is up 28% this month; reducing by ₹1,500 keeps you within budget"). | Core "smart insight" feature | UC-08 | End users |
| FR-IN-003 | 3 | The system shall compare the current month with the previous month and the user's average. | Shows trends | UC-08 | End users |
| **Visual Analytics** | | | | | |
| FR-VI-001 | 1 | The system shall show a dashboard with total income, total expense, balance and category breakdown. | Core feature of the project | UC-09 | End users |
| FR-VI-002 | 1 | The system shall show a spending heatmap (for example, day of week by category, or a calendar heatmap). | Core feature of the project | UC-09 | End users |
| FR-VI-003 | 2 | The system shall show monthly trend charts and the forecast line. | Helps users see direction | UC-09 | End users |
| FR-VI-004 | 2 | The dashboard shall update in real time after a transaction is added, edited or imported. | "Real-time" requirement | UC-09 | End users |
| FR-VI-005 | 3 | The system shall allow the user to choose the date range shown in the charts. | Flexible analysis | UC-09 | End users |
| **Backend APIs** | | | | | |
| FR-API-001 | 1 | The system shall provide REST APIs for authentication, transactions, categories, budgets, alerts, insights and analytics. | Connects frontend and backend | UC-10 | Development team |
| FR-API-002 | 1 | The system shall enable Swagger documentation at `/docs`. | Testing and documentation | UC-10 | Development team, Evaluators |
| FR-API-003 | 2 | The system shall provide a Health Check API (`GET /health`) that reports API, database and model status. | Monitoring | UC-10 | Development team |
| FR-API-004 | 2 | The system shall provide a Model Info API (`GET /model-info`) with model names, versions and evaluation metrics. | Transparency | UC-10 | Development team, Evaluators |
| **AI / ML Models** | | | | | |
| FR-ML-001 | 1 | The categorisation model shall reach at least 85% accuracy on a held-out test set. | Reliable automation | UC-04 | Evaluators, End users |
| FR-ML-002 | 2 | Each ML task (categorisation, forecasting, anomaly detection) shall be compared with at least one alternative approach, with results reported. | Justifies model selection | — | Evaluators |
| **Future Releases** | | | | | |
| FR-FU-001 | 5 | The system shall connect to bank accounts through the Account Aggregator framework. | Removes need for CSV upload | — | End users |
| FR-FU-002 | 5 | The system shall read receipts using OCR. | Captures cash expenses | — | End users |
| FR-FU-003 | 5 | The system shall provide a mobile application. | Wider access | — | End users |

### 4.2 Non-Functional Requirements

| ID | Requirement |
|---|---|
| NFR-001 | The system shall categorise a single transaction in under 1 second and a 500-row CSV import in under 15 seconds. |
| NFR-002 | The dashboard shall load in under 3 seconds for a user with up to 5,000 transactions. |
| NFR-003 | The system shall support at least 50 concurrent users in the demo environment without errors. |
| NFR-004 | ML models shall be loaded once at application startup and not on every request. |
| NFR-005 | All protected APIs shall reject requests without a valid JWT token (HTTP 401). |
| NFR-006 | Passwords shall be hashed with bcrypt; secret keys and database credentials shall be kept in environment variables and never committed to GitHub. |
| NFR-007 | All communication between frontend and backend shall use HTTPS in any deployed environment. |
| NFR-008 | Each user's data shall be isolated; queries shall always be filtered by the logged-in user. |
| NFR-009 | No real personal bank statements or financial records shall be stored in the GitHub repository. |
| NFR-010 | Users shall be able to export and permanently delete their own data. |
| NFR-011 | The frontend shall be responsive and usable on desktop and mobile browsers. |
| NFR-012 | The API shall return clear JSON error messages and shall not crash on invalid input. |
| NFR-013 | Forecasts and anomaly flags shall always show a short, human-readable explanation. |
| NFR-014 | Code shall be organised into `frontend/`, `backend/` and `ml/` folders, with a README containing setup steps. |
| NFR-015 | The system shall run on both Windows and Linux, with an optional Docker setup. |

---

## 5. Appendices

### 5.1 Use Cases

| ID | Use Case | Actor | Description |
|---|---|---|---|
| UC-01 | Register / Log in | End user | User creates an account and logs in to get a JWT token |
| UC-02 | Manage transactions | End user | User adds, edits, deletes, searches and filters transactions |
| UC-03 | Import CSV statement | End user | User uploads a bank or UPI statement and imports its rows |
| UC-04 | Categorise expenses | End user, System | System predicts a category; user reviews and corrects it |
| UC-05 | Set and track budgets | End user | User sets budgets and views progress |
| UC-06 | View forecast and alerts | End user, System | System forecasts month-end balance and raises overspending alerts |
| UC-07 | Review anomalies | End user, System | System flags unusual transactions, duplicates and subscription hikes; user confirms or dismisses |
| UC-08 | View smart insights | End user, System | System shows spending patterns and savings recommendations |
| UC-09 | Explore dashboard | End user | User views charts, heatmap and trends |
| UC-10 | Check system status | Developer, Evaluator | Health Check, Model Info and Swagger docs are used to test the system |

### 5.2 AI/ML Model Selection

The project has four intelligence tasks. Each uses a lightweight, explainable Scikit-learn approach and is compared with an alternative.

| Task | Selected Approach | Alternative(s) for Comparison | Why Selected |
|---|---|---|---|
| **Expense categorisation (NLP)** | TF-IDF (word and character n-grams) + Logistic Regression / Linear SVM | Multinomial Naive Bayes; fine-tuned DistilBERT (optional) | Fast, accurate on short text, handles messy descriptions, easy to retrain from user corrections |
| **Month-end forecast** | Run-rate + regression on cumulative daily spend, with a prediction range | ARIMA / Exponential smoothing; Prophet | Works with short history, simple to explain, gives a range |
| **Anomaly detection** | Isolation Forest + per-category z-score rules | Local Outlier Factor; fixed percentage threshold | Works without labelled anomalies; rules explain "why" |
| **Subscription hike detection** | Recurring-merchant detection (same merchant, regular interval) + amount-change check | Clustering by merchant and amount | Deterministic, explainable, low false alarms |
| **Spending behaviour grouping** | K-Means clustering on monthly category-spend features | DBSCAN; Gaussian Mixture | Simple, interpretable cluster profiles |

**Dataset plan:**
- At least 1,500 labelled transaction descriptions across the categories, created from synthetic generation and public datasets (for example, UPI-style descriptions such as "SWIGGY ORDER 4821", "UBER TRIP", "NETFLIX.COM").
- A synthetic 12-month transaction history for several sample users, with injected anomalies and subscription price hikes for testing.
- Split: 70% train, 15% validation, 15% test. For time-series forecasting, a time-based split is used.

**Evaluation metrics:**
- Categorisation: Accuracy, Precision, Recall, F1-Score, Confusion Matrix
- Forecast: MAE, RMSE, MAPE
- Anomaly detection: Precision, Recall, F1 on injected anomalies
- Clustering: Silhouette score
- All tasks: Prediction time (ms)

### 5.3 Database ER Diagram

```mermaid
erDiagram
    USERS ||--o{ TRANSACTIONS : records
    USERS ||--o{ BUDGETS : sets
    USERS ||--o{ ALERTS : receives
    USERS ||--o{ INSIGHTS : receives
    USERS ||--o{ SUBSCRIPTIONS : has
    CATEGORIES ||--o{ TRANSACTIONS : classifies
    CATEGORIES ||--o{ BUDGETS : limits
    TRANSACTIONS ||--o{ ALERTS : triggers
    SUBSCRIPTIONS ||--o{ TRANSACTIONS : includes

    USERS {
        int id PK
        string name
        string email
        string hashed_password
        datetime created_at
    }

    CATEGORIES {
        int id PK
        string name
        string icon
    }

    TRANSACTIONS {
        int id PK
        int user_id FK
        int category_id FK
        int subscription_id FK
        date txn_date
        string description
        string merchant
        decimal amount
        string txn_type
        float category_confidence
        boolean category_corrected
        datetime created_at
    }

    BUDGETS {
        int id PK
        int user_id FK
        int category_id FK
        string month
        decimal limit_amount
    }

    SUBSCRIPTIONS {
        int id PK
        int user_id FK
        string merchant
        decimal current_amount
        decimal previous_amount
        int interval_days
        date last_charged
    }

    ALERTS {
        int id PK
        int user_id FK
        int transaction_id FK
        string alert_type
        string message
        string status
        datetime created_at
    }

    INSIGHTS {
        int id PK
        int user_id FK
        string insight_type
        string message
        string month
        datetime created_at
    }
```

### 5.4 System Architecture

```mermaid
flowchart LR
    A[React / Next.js Frontend] -- "HTTPS + JWT" --> B[FastAPI Backend]
    B --> C[Data validation and cleaning]
    C --> D[NLP Categoriser]
    B --> E[Forecast Engine]
    B --> F[Anomaly Detector]
    B --> G[Clustering and Insight Engine]
    D --> H[(PostgreSQL)]
    E --> H
    F --> H
    G --> H
    B -- "JSON" --> A
```

### 5.5 API Summary

| Method | Endpoint | Description | Auth |
|---|---|---|---|
| POST | `/auth/register` | Create user account | No |
| POST | `/auth/login` | Return JWT access token | No |
| GET | `/transactions` | List and filter transactions | JWT |
| POST | `/transactions` | Add a transaction (auto-categorised) | JWT |
| PUT | `/transactions/{id}` | Edit a transaction or correct its category | JWT |
| DELETE | `/transactions/{id}` | Delete a transaction | JWT |
| POST | `/transactions/import` | Upload a CSV statement | JWT |
| POST | `/categorize` | Predict a category for a description | JWT |
| GET / POST | `/budgets` | View or set budgets | JWT |
| GET | `/forecast` | Month-end balance and spending forecast | JWT |
| GET | `/alerts` | List overspending and anomaly alerts | JWT |
| PATCH | `/alerts/{id}` | Dismiss or mark an alert as normal | JWT |
| GET | `/insights` | Smart insights and recommendations | JWT |
| GET | `/analytics/summary` | Totals and category breakdown | JWT |
| GET | `/analytics/heatmap` | Heatmap data | JWT |
| GET | `/health` | API, database and model status | No |
| GET | `/model-info` | Model details and metrics | No |

**Sample `/forecast` response:**
```json
{
  "month": "2026-12",
  "spent_so_far": 18450,
  "forecast_total_spend": 41200,
  "forecast_range": [37800, 44600],
  "forecast_month_end_balance": 8800,
  "budget": 40000,
  "alert": "Overspending likely: forecast is ₹1,200 above your budget",
  "model_version": "forecast-v1.0"
}
```

### 5.6 Technology Stack

| Layer | Tools |
|---|---|
| Frontend | React / Next.js, Axios, Tailwind CSS, Recharts or Chart.js (charts and heatmap) |
| Backend | FastAPI, Uvicorn, Pydantic, SQLAlchemy, Alembic |
| Machine Learning | Python, Scikit-learn, Pandas, NumPy, statsmodels (optional), joblib |
| NLP | TF-IDF, Logistic Regression / Linear SVM; spaCy or NLTK for text cleaning |
| Authentication | python-jose (JWT), passlib (bcrypt) |
| Database | PostgreSQL |
| Testing | Pytest, Postman, Swagger UI |
| DevOps | Git, GitHub, optional Docker |

### 5.7 Project Timeline (Proposed)

| Week | Focus Area | Deliverables |
|---|---|---|
| 1 | Requirement Analysis & Design | BRD, ER Diagram, API design, project setup, synthetic dataset creation |
| 2 | Backend & Database | FastAPI project, JWT auth, transaction CRUD, CSV import, PostgreSQL schema |
| 3 | Machine Learning | Categorisation model, forecast engine, anomaly detector, clustering, model comparison |
| 4 | Frontend & Integration | Dashboard, heatmap, alerts and insights screens, connected to the APIs |
| 5 | Testing & Documentation | Bug fixes, UI polish, evaluation report, final report, GitHub release, demo |

### 5.8 Glossary

| Term | Meaning |
|---|---|
| BRD | Business Requirements Document |
| NLP | Natural Language Processing, teaching a computer to work with text |
| TF-IDF | A way of turning text into numbers by weighting important words |
| Anomaly | A transaction that is unusual compared with the user's normal pattern |
| Isolation Forest | A machine-learning method that finds unusual data points without labelled examples |
| Clustering (K-Means) | Grouping similar data points together without labels |
| MAPE | Mean Absolute Percentage Error, a measure of forecast accuracy |
| Heatmap | A colour-coded grid that shows where spending is high or low |
| JWT | JSON Web Token, used to secure logged-in sessions |
| FastAPI | A modern Python framework for building APIs |
| Swagger / OpenAPI | Auto-generated, interactive API documentation |
| UPI | Unified Payments Interface, India's instant payment system |
| DPDP Act | Digital Personal Data Protection Act, 2023 (India) |
