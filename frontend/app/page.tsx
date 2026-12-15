"use client";
import { FormEvent, useCallback, useEffect, useState } from "react";
import { api, Dashboard, json, rupees, Transaction } from "../lib/api";
import { Heatmap, SpendBars } from "./Charts";

export default function Home() {
  const [data, setData] = useState<Dashboard | null>(null);
  const [rows, setRows] = useState<Transaction[]>([]);
  const [categories, setCategories] = useState<string[]>([]);
  const [message, setMessage] = useState("");
  const [toast, setToast] = useState<{ text: string; ok: boolean; id: number } | null>(null);
  const [busy, setBusy] = useState(false);

  useEffect(() => {
    if (!toast) return;
    const timer = setTimeout(() => setToast(null), 3000);
    return () => clearTimeout(timer);
  }, [toast]);

  const load = useCallback(async () => {
    const [dashboard, transactions, list] = await Promise.all([
      api<Dashboard>("/dashboard"),
      api<Transaction[]>("/transactions?limit=50"),
      api<string[]>("/categories"),
    ]);
    setData(dashboard);
    setRows(transactions);
    setCategories(list);
  }, []);

  useEffect(() => {
    load().catch(() => setMessage("Cannot reach the backend. Is it running on port 8000?"));
  }, [load]);

  async function run(action: () => Promise<string>) {
    setBusy(true);
    try {
      const text = await action();
      await load();
      setToast({ text, ok: true, id: Date.now() });
    } catch (error) {
      setToast({ text: (error as Error).message, ok: false, id: Date.now() });
    } finally {
      setBusy(false);
    }
  }

  function addTransaction(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const form = event.currentTarget;
    const values = Object.fromEntries(new FormData(form));
    run(async () => {
      const saved = await api<Transaction>("/transactions", json("POST", {
        ...values, amount: Number(values.amount), category: values.category || null,
      }));
      form.reset();
      return `Added! Saved under ${saved.category}.`;
    });
  }

  function importCsv(file: File) {
    const body = new FormData();
    body.append("file", file);
    run(async () => {
      const result = await api<{ imported: number }>("/transactions/import", { method: "POST", body });
      return `Imported ${result.imported} transactions.`;
    });
  }

  function saveBudget(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const values = Object.fromEntries(new FormData(event.currentTarget));
    run(async () => {
      await api("/budgets", json("PUT", { category: values.category, limit: Number(values.limit) }));
      return `Budget saved for ${values.category}.`;
    });
  }

  if (!data) return <main><p>{message || "Loading..."}</p></main>;
  const f = data.forecast;
  const options = categories.map((c) => <option key={c}>{c}</option>);

  return (
    <main>
      <header className="hero">
        <h1>💰 Smart Expense Tracker</h1>
        <p>Know where your money goes, before the month ends.</p>
      </header>
      {toast && (
        <div key={toast.id} role="status" className={toast.ok ? "toast" : "toast error"}>
          {toast.ok ? "✅" : "⚠️"} {toast.text}
        </div>
      )}

      <div className="grid stats">
        <div className="card stat">Spent this month<b>{rupees(f.spent)}</b></div>
        <div className="card stat">Predicted month total<b>{rupees(f.predicted_spend)}</b></div>
        <div className="card stat">Predicted month-end balance
          <b className={(f.predicted_balance ?? 0) < 0 ? "bad" : ""}>
            {f.predicted_balance === null ? "Add income" : rupees(f.predicted_balance)}
          </b>
        </div>
        <div className="card stat">Next month trend<b>{f.trend_next_month === null ? "Need more data" : rupees(f.trend_next_month)}</b></div>
      </div>

      <div className="grid">
        <section className="card">
          <h2>🔔 Alerts</h2>
          <ul>
            {f.alerts.map((a) => <li key={a} className="bad">{a}</li>)}
            {data.hikes.map((h) => (
              <li key={h.description}>{h.description} went up from {rupees(h.previous_amount)} to {rupees(h.amount)}.</li>
            ))}
            {!f.alerts.length && !data.hikes.length && <li>No alerts right now.</li>}
          </ul>
        </section>
        <section className="card">
          <h2>🔍 Unusual transactions</h2>
          <ul>
            {data.anomalies.map((a) => (
              <li key={a.id}>{a.date}: {a.description}, {rupees(a.amount)} <span className="muted">({a.reason})</span></li>
            ))}
            {!data.anomalies.length && <li>Nothing unusual found.</li>}
          </ul>
        </section>
      </div>

      <div className="grid">
        <section className="card">
          <h2>📊 This month by category</h2>
          <SpendBars x="category" data={Object.entries(f.by_category).map(([category, total]) => ({ category, total }))} />
        </section>
        <section className="card">
          <h2>📈 Monthly spending</h2>
          <SpendBars x="month" data={data.monthly} />
        </section>
      </div>

      <section className="card">
        <h2>🗓 Daily spending, last 6 months</h2>
        <Heatmap daily={data.daily} today={data.today} />
      </section>

      <div className="grid">
        <section className="card">
          <h2>💡 Savings tips</h2>
          <ul>{data.tips.map((t) => <li key={t}>{t}</li>)}</ul>
        </section>
        <section className="card">
          <h2>🧩 Your spending days (K-Means)</h2>
          <ul>
            {data.clusters.map((c) => <li key={c.name}>{c.name}: {c.days} days, average {rupees(c.average)}</li>)}
            {!data.clusters.length && <li>Need more data.</li>}
          </ul>
        </section>
      </div>

      <section className="card">
        <h2>➕ Add a transaction</h2>
        <form onSubmit={addTransaction}>
          <input type="date" name="date" defaultValue={data.today} required />
          <input name="description" placeholder="e.g. Swiggy order" maxLength={200} required />
          <input type="number" name="amount" placeholder="Amount" min="0.01" step="0.01" required />
          <select name="type"><option value="expense">Expense</option><option value="income">Income</option></select>
          <select name="category"><option value="">Auto (AI)</option>{options}</select>
          <button disabled={busy}>{busy ? "Please wait..." : "+ Add"}</button>
        </form>
        <p className="muted">
          Or import a CSV:{" "}
          <input type="file" accept=".csv" onChange={(e) => {
            const file = e.target.files?.[0];
            if (file) importCsv(file);
            e.target.value = "";
          }} />
        </p>
      </section>

      <section className="card">
        <h2>🎯 Monthly budgets</h2>
        <form onSubmit={saveBudget}>
          <select name="category">{options}</select>
          <input type="number" name="limit" placeholder="Limit" min="1" required />
          <button disabled={busy}>Save budget</button>
        </form>
        <p className="muted">{Object.entries(data.budgets).map(([c, l]) => `${c}: ${rupees(l)}`).join(" · ")}</p>
      </section>

      <section className="card scroll">
        <h2>🧾 Recent transactions</h2>
        <table>
          <thead><tr><th>Date</th><th>Description</th><th>Amount</th><th>Category</th><th></th></tr></thead>
          <tbody>
            {rows.map((t) => (
              <tr key={t.id}>
                <td>{t.date}</td>
                <td>{t.description}</td>
                <td>{t.type === "income" ? "+" : ""}{rupees(t.amount)}</td>
                <td>
                  <select value={t.category} aria-label="Category" onChange={(e) => run(async () => {
                    await api(`/transactions/${t.id}`, json("PATCH", { category: e.target.value }));
                    return "Category updated. The AI will learn from it.";
                  })}>
                    {t.type === "income" && <option>Income</option>}
                    {options}
                  </select>
                </td>
                <td><button className="link" disabled={busy} onClick={() => window.confirm(`Delete "${t.description}"?`) && run(async () => {
                  await api(`/transactions/${t.id}`, { method: "DELETE" });
                  return "Transaction deleted.";
                })}>Delete</button></td>
              </tr>
            ))}
          </tbody>
        </table>
      </section>
    </main>
  );
}
