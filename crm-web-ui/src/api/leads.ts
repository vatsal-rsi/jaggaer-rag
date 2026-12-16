export type AccountTier = "SMB" | "Enterprise";

export interface ConvertLeadPayload {
  dealValue: number;
  currency: string;
  accountTier: AccountTier;
  autoInvoice: boolean;
  taxId?: string;
}

export interface ConvertLeadResult {
  leadId: string;
  leadStatus: string;
  deal: {
    id: string;
    dealValue: number;
    currency: string;
    accountTier: AccountTier;
  };
  invoice?: {
    invoiceId: string;
    status: string;
  };
}

export async function convertLead(
  leadId: string,
  payload: ConvertLeadPayload,
): Promise<ConvertLeadResult> {
  const res = await fetch(`/api/v2/leads/${encodeURIComponent(leadId)}/convert`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });

  const data = await res.json().catch(() => ({}));
  if (!res.ok) {
    const message =
      typeof data.message === "string"
        ? data.message
        : `Conversion failed (${res.status})`;
    throw new Error(message);
  }
  return data as ConvertLeadResult;
}

export interface LeadSummary {
  id: string;
  name: string;
  company: string;
  email?: string;
  status: string;
}

export async function fetchLead(leadId: string): Promise<LeadSummary> {
  const res = await fetch(`/api/v2/leads/${encodeURIComponent(leadId)}`);
  if (!res.ok) {
    throw new Error("Lead not found");
  }
  return (await res.json()) as LeadSummary;
}

export interface LeadListItem extends LeadSummary {
  email: string;
  source: string;
  createdAt: string;
}

export async function fetchLeads(status?: string) {
  const q = status ? `?status=${encodeURIComponent(status)}` : "";
  const res = await fetch(`/api/v2/leads${q}`);
  if (!res.ok) throw new Error("Failed to load leads");
  return (await res.json()) as { items: LeadListItem[]; total: number };
}

export async function fetchLeadActivities(leadId: string) {
  const res = await fetch(`/api/v2/leads/${encodeURIComponent(leadId)}/activities`);
  if (!res.ok) throw new Error("Failed to load activities");
  return (await res.json()) as {
    items: { id: string; type: string; summary: string; occurredAt: string }[];
  };
}