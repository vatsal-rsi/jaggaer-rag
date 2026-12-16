import type { Lead } from "../types";

/** Seed data for local POC — CRM-104 sample fixtures */
export const leadsDb = new Map<string, Lead>([
  [
    "lead_7f3a9c",
    {
      id: "lead_7f3a9c",
      name: "Priya Sharma",
      company: "Northwind Traders",
      email: "priya@northwind.example",
      status: "QUALIFIED",
      ownerId: "user_rep_12",
      source: "WEBINAR",
      createdAt: "2025-11-02T09:00:00.000Z",
    },
  ],
  [
    "lead_b2e881",
    {
      id: "lead_b2e881",
      name: "Marcus Chen",
      company: "Contoso Labs",
      email: "marcus@contoso.example",
      status: "CONVERTED",
      ownerId: "user_rep_08",
      source: "REFERRAL",
      createdAt: "2025-10-18T14:20:00.000Z",
    },
  ],
  [
    "lead_91dd04",
    {
      id: "lead_91dd04",
      name: "Elena Rossi",
      company: "Fabrikam Inc",
      email: "elena@fabrikam.example",
      status: "DISQUALIFIED",
      ownerId: "user_rep_03",
      source: "PAID_SEARCH",
      createdAt: "2025-09-30T11:45:00.000Z",
    },
  ],
  [
    "lead_c4aa10",
    {
      id: "lead_c4aa10",
      name: "James Okonkwo",
      company: "Adventure Works",
      email: "james@adventure.example",
      status: "NEW",
      ownerId: "user_rep_12",
      source: "TRADE_SHOW",
      createdAt: "2025-12-01T08:15:00.000Z",
    },
  ],
  [
    "lead_d8f322",
    {
      id: "lead_d8f322",
      name: "Sofia Lindqvist",
      company: "Tailspin Toys",
      email: "sofia@tailspin.example",
      status: "CONTACTED",
      ownerId: "user_rep_08",
      source: "INBOUND",
      createdAt: "2025-12-10T16:30:00.000Z",
    },
  ],
]);