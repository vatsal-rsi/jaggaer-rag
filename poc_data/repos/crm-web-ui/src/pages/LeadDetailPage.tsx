import { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";

import { fetchLead, fetchLeadActivities } from "../api/leads";

export function LeadDetailPage() {
  const { id } = useParams<{ id: string }>();
  const [lead, setLead] = useState<Awaited<ReturnType<typeof fetchLead>> | null>(null);
  const [activities, setActivities] = useState<
    { id: string; type: string; summary: string; occurredAt: string }[]
  >([]);

  useEffect(() => {
    if (!id) return;
    fetchLead(id).then(setLead);
    fetchLeadActivities(id).then((r) => setActivities(r.items));
  }, [id]);

  if (!id) return <p>Missing lead</p>;
  if (!lead) return <p className="muted">Loading…</p>;

  return (
    <div>
      <p>
        <Link to="/leads">← Leads</Link>
      </p>
      <h1>{lead.name}</h1>
      <p className="muted">
        {lead.company} · {lead.status}
      </p>

      <div className="card section">
        <p>
          <strong>Email:</strong> {lead.email ?? "—"}
        </p>
        {lead.status === "QUALIFIED" && (
          <Link className="button-link" to={`/leads/${id}/convert`}>
            Convert to deal →
          </Link>
        )}
      </div>

      <h2>Activity timeline</h2>
      <ul className="timeline">
        {activities.map((a) => (
          <li key={a.id}>
            <span className="badge">{a.type}</span> {a.summary}
            <span className="muted"> · {new Date(a.occurredAt).toLocaleString()}</span>
          </li>
        ))}
        {activities.length === 0 && <li className="muted">No activities logged</li>}
      </ul>
    </div>
  );
}