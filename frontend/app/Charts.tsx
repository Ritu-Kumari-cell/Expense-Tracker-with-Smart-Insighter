"use client";
import { Bar, BarChart, CartesianGrid, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";
import { rupees } from "../lib/api";

export function SpendBars({ data, x }: { data: object[]; x: string }) {
  return (
    <ResponsiveContainer width="100%" height={240}>
      <BarChart data={data}>
        <CartesianGrid strokeDasharray="3 3" vertical={false} />
        <XAxis dataKey={x} fontSize={11} />
        <YAxis fontSize={11} width={55} />
        <Tooltip formatter={(value) => rupees(Number(value))} />
        <Bar dataKey="total" fill="#6366f1" radius={[4, 4, 0, 0]} />
      </BarChart>
    </ResponsiveContainer>
  );
}

const iso = (d: Date) => d.toISOString().slice(0, 10);

export function Heatmap({ daily, today }: { daily: Record<string, number>; today: string }) {
  const end = new Date(today + "T00:00:00Z");
  const start = new Date(end);
  start.setUTCDate(start.getUTCDate() - 25 * 7 - start.getUTCDay()); // start on a Sunday
  const days: string[] = [];
  for (const d = new Date(start); d <= end; d.setUTCDate(d.getUTCDate() + 1)) days.push(iso(d));
  // Scale by the 90th percentile so rent day does not wash everything out.
  const values = days.map((d) => daily[d] || 0).filter(Boolean).sort((a, b) => a - b);
  const top = values[Math.floor(values.length * 0.9)] || 1;
  return (
    <div className="scroll">
      <div className="heatmap">
        {days.map((day) => {
          const value = daily[day] || 0;
          const shade = value ? 0.2 + 0.8 * Math.min(1, value / top) : 0;
          return (
            <i key={day} title={`${day}: ${rupees(value)}`}
              style={{ background: value ? `rgba(79,70,229,${shade})` : "#eceef8" }} />
          );
        })}
      </div>
    </div>
  );
}
