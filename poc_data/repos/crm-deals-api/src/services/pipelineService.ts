import { dealsDb } from "../data/deals";
import type { DealStage } from "../types";

const STAGES: DealStage[] = [
  "QUALIFICATION",
  "PROPOSAL",
  "NEGOTIATION",
  "CLOSED_WON",
  "CLOSED_LOST",
];

/** CRM-441 — aggregate open pipeline by stage */
export function getPipelineSummary() {
  const byStage: Record<DealStage, { count: number; totalValue: number }> = {
    QUALIFICATION: { count: 0, totalValue: 0 },
    PROPOSAL: { count: 0, totalValue: 0 },
    NEGOTIATION: { count: 0, totalValue: 0 },
    CLOSED_WON: { count: 0, totalValue: 0 },
    CLOSED_LOST: { count: 0, totalValue: 0 },
  };

  for (const deal of dealsDb.values()) {
    const bucket = byStage[deal.stage];
    bucket.count += 1;
    bucket.totalValue += deal.dealValue;
  }

  return { stages: STAGES, byStage };
}