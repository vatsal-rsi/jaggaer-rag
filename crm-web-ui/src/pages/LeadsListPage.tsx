import { useEffect, useState } from "react";
import { Link } from "react-router-dom";

import { fetchLeads, type LeadListItem } from "../api/leads";
import { DataTable } from "../components/DataTable";

export function LeadsListPage() {
  const [status, setStatus] = useState("");
  const [rows, setRows] = useState<LeadListItem[]>([]);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    fetchLeads(status || undefined)
      .then((r) => setRows(r.items))
      .catch(() => setError("Could not load leads"));
  }, [status]);

  return (
    <div>
      <h1>Leads</h1>
      <div className="toolbar">
        <label>
          Filter status{" "}
          <select value={status} onChange={(e) => setStatus(e.target.value)}>
            <option value="">All</option>
            <option value="NEW">NEW</option>
            <option value="CONTACTED">CONTACTED</option>
            <option value="QUALIFIED">QUALIFIED</option>
            <option value="CONVERTED">CONVERTED</option>
          </select>
        </label>
      </div>
      {error && <div className="banner error">{error}</div>}
      <DataTable
        rows={rows}
        columns={[
          {
            key: "name",
            header: "Name",
            render: (l) => <Link to={`/leads/${l.id}`}>{l.name}</Link>,
          },
          { key: "company", header: "Company", render: (l) => l.company },
          { key: "status", header: "Status", render: (l) => l.status },
          { key: "source", header: "Source", render: (l) => l.source },
        ]}
      />
    </div>
  );
}