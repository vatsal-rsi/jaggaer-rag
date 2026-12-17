import { useEffect, useState } from "react";
import { Link } from "react-router-dom";

import {
  fetchConversionMetrics,
  fetchCurrentUser,
  fetchPipelineSummary,
} from "../api/dashboard";
import { fetchTasks } from "../api/tasks";

export function DashboardPage() {
  const [user, setUser] = useState<string>("");
  const [metrics, setMetrics] = useState<{ leadCount: number; conversionRate: number; closedWonValue: number } | null>(null);
  const [openTasks, setOpenTasks] = useState(0);
  const [pipelineTotal, setPipelineTotal] = useState(0);

  useEffect(() => {
    fetchCurrentUser().then((u) => setUser(`${u.displayName} · ${u.team}`));
    fetchConversionMetrics().then(setMetrics);
    fetchTasks(true).then((t) => setOpenTasks(t.total));
    fetchPipelineSummary().then((p) => {
      const total = Object.values(p.byStage).reduce((s, x) => s + x.totalValue, 0);
      setPipelineTotal(total);
    });
  }, []);

  return (
    <div>
      <h1>Dashboard</h1>
      <p className="muted">{user || "Loading session…"}</p>

      <div className="kpi-grid">
        <div className="card kpi">
          <span className="kpi-label">Leads in CRM</span>
          <strong className="kpi-value">{metrics?.leadCount ?? "—"}</strong>
        </div>
        <div className="card kpi">
          <span className="kpi-label">Conversion rate</span>
          <strong className="kpi-value">
            {metrics ? `${(metrics.conversionRate * 100).toFixed(1)}%` : "—"}
          </strong>
        </div>
        <div className="card kpi">
          <span className="kpi-label">Pipeline value</span>
          <strong className="kpi-value">${pipelineTotal.toLocaleString()}</strong>
        </div>
        <div className="card kpi">
          <span className="kpi-label">Open tasks</span>
          <strong className="kpi-value">{openTasks}</strong>
        </div>
      </div>

      <section className="card section">
        <h2>Quick actions</h2>
        <ul className="link-list">
          <li>
            <Link to="/leads/lead_7f3a9c">Review qualified lead — Northwind</Link>
          </li>
          <li>
            <Link to="/leads/lead_7f3a9c/convert">Convert Northwind lead</Link>
          </li>
          <li>
            <Link to="/deals">View deal pipeline</Link>
          </li>
          <li>
            <Link to="/invoices">Finance invoice queue</Link>
          </li>
        </ul>
      </section>
    </div>
  );
}