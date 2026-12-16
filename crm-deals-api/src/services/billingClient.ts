import type { Deal, Lead } from "../types";

const BILLING_BASE =
  process.env.BILLING_SERVICE_URL?.replace(/\/$/, "") ?? "http://localhost:8082";

export interface DraftInvoiceResult {
  invoiceId: string;
  dealId: string;
  status: string;
  amount: number;
  currency: string;
}

export interface InvoiceRecord extends DraftInvoiceResult {}

async function billingFetch(path: string, init?: RequestInit): Promise<Response> {
  return fetch(`${BILLING_BASE}${path}`, init);
}

export async function requestDraftInvoice(
  lead: Lead,
  deal: Deal,
): Promise<DraftInvoiceResult> {
  const res = await billingFetch("/internal/v1/invoices/draft", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      dealId: deal.id,
      leadId: lead.id,
      dealValue: deal.dealValue,
      currency: deal.currency,
      accountTier: deal.accountTier,
      autoInvoice: deal.autoInvoice,
    }),
  });

  if (!res.ok) {
    const text = await res.text();
    throw new Error(`Billing service error ${res.status}: ${text}`);
  }

  return (await res.json()) as DraftInvoiceResult;
}

export async function listInvoices(): Promise<InvoiceRecord[]> {
  const res = await billingFetch("/internal/v1/invoices");
  if (!res.ok) throw new Error(`Billing list failed: ${res.status}`);
  return (await res.json()) as InvoiceRecord[];
}

export async function getInvoice(invoiceId: string): Promise<InvoiceRecord> {
  const res = await billingFetch(`/internal/v1/invoices/${encodeURIComponent(invoiceId)}`);
  if (!res.ok) throw new Error(`Billing get failed: ${res.status}`);
  return (await res.json()) as InvoiceRecord;
}

export async function approveInvoice(invoiceId: string): Promise<InvoiceRecord> {
  const res = await billingFetch(
    `/internal/v1/invoices/${encodeURIComponent(invoiceId)}/approve`,
    { method: "POST" },
  );
  if (!res.ok) throw new Error(`Billing approve failed: ${res.status}`);
  return (await res.json()) as InvoiceRecord;
}