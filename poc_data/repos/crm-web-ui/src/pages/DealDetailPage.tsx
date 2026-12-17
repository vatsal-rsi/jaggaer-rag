import { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";

import { fetchDeal, updateDealStage } from "../api/deals";

export function DealDetailPage() {
  const { id } = useParams<{ id: string }>();
  const [stage, setStage] = useState("");
  const [name, setName] = useState("");
  const [value, setValue] = useState("");
  const [message, setMessage] = useState<string | null>(null);

  useEffect(() => {
    if (!id) return;
    fetchDeal(id).then((r) => {
      setStage(r.deal.stage);
      setName(r.deal.name);
      setValue(`${r.deal.currency} ${r.deal.dealValue.toLocaleString()}`);
    });
  }, [id]);

  if (!id) return <p>Missing deal</p>;

  async function advance() {
    if (!id) return;
    const next = stage === "PROPOSAL" ? "NEGOTIATION" : "CLOSED_WON";
    const updated = await updateDealStage(id, next);
    setStage(updated.stage);
    setMessage(`Stage updated to ${updated.stage}`);
  }

  return (
    <div>
      <p>
        <Link to="/deals">← Pipeline</Link>
      </p>
      <h1>{name || "Loading…"}</h1>
      <p className="muted">{value}</p>
      {message && <div className="banner success">{message}</div>}
      <div className="card section">
        <p>
          Current stage: <strong>{stage}</strong>
        </p>
        <button type="button" className="primary" onClick={advance}>
          Advance stage
        </button>
      </div>
    </div>
  );
}