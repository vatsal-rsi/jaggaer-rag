import type { Contact } from "../types";

export const contactsDb = new Map<string, Contact>([
  [
    "con_001",
    {
      id: "con_001",
      accountId: "acct_northwind",
      firstName: "Priya",
      lastName: "Sharma",
      email: "priya@northwind.example",
      title: "VP Procurement",
    },
  ],
  [
    "con_002",
    {
      id: "con_002",
      accountId: "acct_contoso",
      firstName: "Marcus",
      lastName: "Chen",
      email: "marcus@contoso.example",
      title: "CTO",
    },
  ],
  [
    "con_003",
    {
      id: "con_003",
      accountId: "acct_fabrikam",
      firstName: "Elena",
      lastName: "Rossi",
      email: "elena@fabrikam.example",
      title: "Director of Ops",
    },
  ],
]);