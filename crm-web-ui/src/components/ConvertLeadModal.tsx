import { FormEvent, useMemo, useState } from "react";

import type { ConvertLeadResult } from "../api/leads";
import { convertLead } from "../api/leads";
import type { LeadSummary } from "../api/leads";
import {
  validateConvertLeadForm,
  type ConvertLeadFormValues,
} from "../validation/convertLead";

interface Props {
  lead: LeadSummary;
  onClose: () => void;
  onConverted: (result: ConvertLeadResult) => void;
}

const initialValues: ConvertLeadFormValues = {
  dealValue: "",
  currency: "USD",
  accountTier: "SMB",
  autoInvoice: true,
  taxId: "",
};

export function ConvertLeadModal({ lead, onClose, onConverted }: Props) {
  const [values, setValues] = useState<ConvertLeadFormValues>(initialValues);
  const [submitted, setSubmitted] = useState(false);
  const [apiError, setApiError] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);

  const fieldErrors = useMemo(() => validateConvertLeadForm(values), [values]);
  const hasErrors = Object.keys(fieldErrors).length > 0;

  function update<K extends keyof ConvertLeadFormValues>(
    key: K,
    value: ConvertLeadFormValues[K],
  ) {
    setValues((prev) => ({ ...prev, [key]: value }));
    setApiError(null);
  }

  async function handleSubmit(e: FormEvent) {
    e.preventDefault();
    setSubmitted(true);
    if (hasErrors) return;

    setLoading(true);
    try {
      const result = await convertLead(lead.id, {
        dealValue: Number(values.dealValue),
        currency: values.currency.toUpperCase(),
        accountTier: values.accountTier,
        autoInvoice: values.autoInvoice,
        taxId: values.taxId.trim() || undefined,
      });
      onConverted(result);
    } catch (err) {
      setApiError(err instanceof Error ? err.message : "Unexpected error");
    } finally {
      setLoading(false);
    }
  }

  function showError(field: keyof ConvertLeadFormValues): string | undefined {
    if (!submitted) return undefined;
    return fieldErrors[field];
  }

  return (
  <div className="card" role="dialog" aria-labelledby="convert-lead-title">
    <h2 id="convert-lead-title">Convert lead to deal</h2>
    <p>
      <strong>{lead.name}</strong> · {lead.company} · status: {lead.status}
    </p>

    {apiError && <div className="banner error">{apiError}</div>}

    <form onSubmit={handleSubmit} noValidate>
      <div className="field">
        <label htmlFor="dealValue">Deal value</label>
        <input
          id="dealValue"
          type="number"
          min={0}
          step="0.01"
          value={values.dealValue}
          onChange={(e) => update("dealValue", e.target.value)}
        />
        {showError("dealValue") && (
          <span className="field-error">{showError("dealValue")}</span>
        )}
      </div>

      <div className="field">
        <label htmlFor="currency">Currency</label>
        <select
          id="currency"
          value={values.currency}
          onChange={(e) => update("currency", e.target.value)}
        >
          <option value="USD">USD</option>
          <option value="EUR">EUR</option>
          <option value="GBP">GBP</option>
        </select>
        {showError("currency") && (
          <span className="field-error">{showError("currency")}</span>
        )}
      </div>

      <div className="field">
        <label htmlFor="accountTier">Account tier</label>
        <select
          id="accountTier"
          value={values.accountTier}
          onChange={(e) =>
            update("accountTier", e.target.value as ConvertLeadFormValues["accountTier"])
          }
        >
          <option value="SMB">SMB</option>
          <option value="Enterprise">Enterprise</option>
        </select>
      </div>

      {values.accountTier === "Enterprise" && (
        <div className="field">
          <label htmlFor="taxId">Tax ID</label>
          <input
            id="taxId"
            type="text"
            autoComplete="off"
            value={values.taxId}
            onChange={(e) => update("taxId", e.target.value)}
          />
          {showError("taxId") && (
            <span className="field-error">{showError("taxId")}</span>
          )}
        </div>
      )}

      <div className="field">
        <label>
          <input
            type="checkbox"
            checked={values.autoInvoice}
            onChange={(e) => update("autoInvoice", e.target.checked)}
          />{" "}
          Auto-invoice on conversion
        </label>
      </div>

      <div className="actions">
        <button type="button" className="secondary" onClick={onClose}>
          Cancel
        </button>
        <button type="submit" className="primary" disabled={loading}>
          {loading ? "Converting…" : "Convert to deal"}
        </button>
      </div>
    </form>
  </div>
  );
}