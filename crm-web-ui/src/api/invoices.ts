import { apiGet, apiPost } from "./client";

export interface Invoice {
  invoiceId: string;
  dealId: string;
  status: string;
  amount: number;
  currency: string;
}

export function fetchInvoices() {
  return apiGet<{ items: Invoice[]; total: number }>("/api/v2/invoices");
}

export function approveInvoice(id: string) {
  return apiPost<Invoice>(`/api/v2/invoices/${encodeURIComponent(id)}/approve`);
}