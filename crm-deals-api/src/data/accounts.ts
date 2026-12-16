import type { Account } from "../types";

export const accountsDb = new Map<string, Account>([
  [
    "acct_contoso",
    {
      id: "acct_contoso",
      name: "Contoso Labs",
      tier: "Enterprise",
      industry: "Software",
      annualRevenue: 12_500_000,
      ownerId: "user_rep_08",
    },
  ],
  [
    "acct_northwind",
    {
      id: "acct_northwind",
      name: "Northwind Traders",
      tier: "SMB",
      industry: "Retail",
      annualRevenue: 2_100_000,
      ownerId: "user_rep_12",
    },
  ],
  [
    "acct_fabrikam",
    {
      id: "acct_fabrikam",
      name: "Fabrikam Inc",
      tier: "Enterprise",
      industry: "Manufacturing",
      annualRevenue: 48_000_000,
      ownerId: "user_rep_03",
    },
  ],
]);