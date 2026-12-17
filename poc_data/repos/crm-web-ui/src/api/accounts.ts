import { apiGet } from "./client";

export interface Account {
  id: string;
  name: string;
  tier: string;
  industry: string;
  annualRevenue: number;
}

export function fetchAccounts() {
  return apiGet<{ items: Account[]; total: number }>("/api/v2/accounts");
}

export function fetchAccount(id: string) {
  return apiGet<{
    account: Account;
    contacts: { id: string; firstName: string; lastName: string; title: string }[];
  }>(`/api/v2/accounts/${encodeURIComponent(id)}`);
}