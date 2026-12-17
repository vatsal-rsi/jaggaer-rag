import { useEffect, useState } from "react";
import { Link } from "react-router-dom";

import { fetchDeals, type Deal } from "../api/deals";
import { DataTable } from "../components/DataTable";

const STAGES = ["QUALIFICATION", "PROPOSAL", "NEGOTIATION", "CLOSED_WON", "CLOSED_LOST"];

export function DealsPipelinePage() {
  const [stage, setStage] = useState("");
  const [rows, setRows] = useState<Deal[]>([]);

  useEffect(() => {
    fetchDeals(stage || undefined).then((r) => setRows(r.items));
  }, [stage]);

  return (
    <div>
      <h1>Deal pipeline</h1>
      <div className="stage-chips">
        <button
          type="button"
          className={stage === "" ? "chip active" : "chip"}
          onClick={() => setStage("")}
        >
          All
        </button>
        {STAGES.map((s) => (
          <button
            key={s}
            type="button"
            className={stage === s ? "chip active" : "chip"}
            onClick={() => setStage(s)}
          >
            {s}
          </button>
        ))}
      </div>
      <DataTable
        rows={rows}
        columns={[
          {
            key: "name",
            header: "Deal",
            render: (d) => <Link to={`/deals/${d.id}`}>{d.name}</Link>,
          },
          {
            key: "value",
            header: "Value",
            render: (d) => `${d.currency} ${d.dealValue.toLocaleString()}`,
          },
          { key: "tier", header: "Tier", render: (d) => d.accountTier },
          { key: "stage", header: "Stage", render: (d) => d.stage },
        ]}
      />
    </div>
  );
}