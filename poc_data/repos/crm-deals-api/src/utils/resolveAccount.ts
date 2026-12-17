import { accountsDb } from "../data/accounts";

export function resolveAccountIdForCompany(company: string): string | undefined {
  const normalized = company.trim().toLowerCase();
  for (const account of accountsDb.values()) {
    const name = account.name.toLowerCase();
    if (normalized.includes(name) || name.includes(normalized.split(/\s+/)[0] ?? "")) {
      return account.id;
    }
  }
  return undefined;
}