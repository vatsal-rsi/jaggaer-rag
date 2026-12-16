export type LeadStatus = "NEW" | "CONTACTED" | "QUALIFIED" | "CONVERTED" | "DISQUALIFIED";

export type AccountTier = "SMB" | "Enterprise";

export type DealStage =
  | "QUALIFICATION"
  | "PROPOSAL"
  | "NEGOTIATION"
  | "CLOSED_WON"
  | "CLOSED_LOST";

export interface Lead {
  id: string;
  name: string;
  company: string;
  email: string;
  status: LeadStatus;
  ownerId: string;
  source: string;
  createdAt: string;
}

export interface Deal {
  id: string;
  leadId: string;
  accountId?: string;
  name: string;
  dealValue: number;
  currency: string;
  accountTier: AccountTier;
  autoInvoice: boolean;
  stage: DealStage;
  createdAt: string;
}

export interface Account {
  id: string;
  name: string;
  tier: AccountTier;
  industry: string;
  annualRevenue: number;
  ownerId: string;
}

export interface Contact {
  id: string;
  accountId: string;
  firstName: string;
  lastName: string;
  email: string;
  title: string;
}

export interface Task {
  id: string;
  subject: string;
  dueDate: string;
  relatedType: "lead" | "deal" | "account";
  relatedId: string;
  completed: boolean;
  assigneeId: string;
}

export interface Activity {
  id: string;
  leadId: string;
  type: "CALL" | "EMAIL" | "MEETING" | "NOTE";
  summary: string;
  occurredAt: string;
}

export interface Note {
  id: string;
  leadId: string;
  body: string;
  authorId: string;
  createdAt: string;
}

export interface ConvertLeadBody {
  dealValue: number;
  currency: string;
  accountTier: AccountTier;
  autoInvoice: boolean;
  taxId?: string;
}

export interface ConvertLeadResponse {
  leadId: string;
  leadStatus: LeadStatus;
  deal: Deal;
  invoice?: {
    invoiceId: string;
    status: string;
    amount: number;
    currency: string;
  };
}