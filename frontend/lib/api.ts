const API = process.env.NEXT_PUBLIC_API_URL || "http://127.0.0.1:8000";

export type Transaction = {
  id: number; date: string; description: string; amount: number;
  type: "expense" | "income"; category: string;
};

export type Dashboard = {
  today: string;
  forecast: {
    month: string; income: number; spent: number; predicted_spend: number;
    predicted_balance: number | null; trend_next_month: number | null;
    by_category: Record<string, number>; alerts: string[];
  };
  anomalies: { id: number; date: string; description: string; amount: number; reason: string }[];
  hikes: { description: string; amount: number; previous_amount: number }[];
  tips: string[];
  clusters: { name: string; days: number; average: number }[];
  daily: Record<string, number>;
  monthly: { month: string; total: number }[];
  budgets: Record<string, number>;
};

export async function api<T>(path: string, options?: RequestInit): Promise<T> {
  const response = await fetch(API + path, options);
  if (!response.ok) {
    const body = await response.json().catch(() => null);
    throw new Error(typeof body?.detail === "string" ? body.detail : "Request failed. Check your input.");
  }
  return (response.status === 204 ? undefined : await response.json()) as T;
}

export const json = (method: string, body: unknown): RequestInit => ({
  method,
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify(body),
});

export const rupees = (n: number) => "₹" + Math.round(n).toLocaleString("en-IN");
