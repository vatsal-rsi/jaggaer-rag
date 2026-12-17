import { apiGet } from "./client";

export function fetchContacts(accountId?: string) {
  const q = accountId ? `?accountId=${encodeURIComponent(accountId)}` : "";
  return apiGet<{
    items: { id: string; firstName: string; lastName: string; email: string; accountId: string }[];
    total: number;
  }>(`/api/v2/contacts${q}`);
}