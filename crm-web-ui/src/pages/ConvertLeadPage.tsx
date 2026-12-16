import { useEffect, useState } from "react";
import { Link, useNavigate, useParams } from "react-router-dom";

import type { ConvertLeadResult } from "../api/leads";
import { fetchLead, type LeadSummary } from "../api/leads";
import { ConvertLeadModal } from "../components/ConvertLeadModal";

export function ConvertLeadPage() {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();
  const [lead, setLead] = useState<LeadSummary | null>(null);
  const [loadError, setLoadError] = useState<string | null>(null);
  const [result, setResult] = useState<ConvertLeadResult | null>(null);

  useEffect(() => {
    if (!id) return;
    fetchLead(id)
      .then(setLead)
      .catch(() => setLoadError("Unable to load lead"));
  }, [id]);

  if (!id) {
    return <p className="layout">Missing lead id.</p>;
  }

  return (
    <div>
      <p>
        <Link to={`/leads/${id}`}>← Back to lead</Link>
      </p>

      {loadError && <div className="banner error">{loadError}</div>}

      {result && (
        <div className="banner success">
          Deal <strong>{result.deal.id}</strong> created.
          {result.invoice && (
            <>
              {" "}
              Invoice <strong>{result.invoice.invoiceId}</strong> status:{" "}
              <strong>{result.invoice.status}</strong>.
            </>
          )}
        </div>
      )}

      {lead && !result && (
        <ConvertLeadModal
          lead={lead}
          onClose={() => navigate(`/leads/${id}`)}
          onConverted={setResult}
        />
      )}
    </div>
  );
}