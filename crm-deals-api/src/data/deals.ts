import type { Deal } from "../types";

export const dealsDb = new Map<string, Deal>([
  [
    "deal_a1legacy01",
    {
      id: "deal_a1legacy01",
      leadId: "lead_b2e881",
      accountId: "acct_contoso",
      name: "Contoso Labs — Platform renewal",
      dealValue: 42000,
      currency: "USD",
      accountTier: "Enterprise",
      autoInvoice: true,
      stage: "CLOSED_WON",
      createdAt: "2025-10-20T10:00:00.000Z",
    },
  ],
]);