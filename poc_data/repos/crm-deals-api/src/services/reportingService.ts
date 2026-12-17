import { leadsDb } from "../data/leads";
import { dealsDb } from "../data/deals";

/** CRM-452 — lightweight conversion metrics for exec dashboard */
export function getConversionMetrics() {
  const leads = [...leadsDb.values()];
  const converted = leads.filter((l) => l.status === "CONVERTED").length;
  const qualified = leads.filter((l) => l.status === "QUALIFIED").length;
  const total = leads.length;
  const wonDeals = [...dealsDb.values()].filter((d) => d.stage === "CLOSED_WON");

  return {
    period: "LAST_90_DAYS",
    leadCount: total,
    qualifiedCount: qualified,
    convertedLeadCount: converted,
    conversionRate: total === 0 ? 0 : Number((converted / total).toFixed(3)),
    closedWonDealCount: wonDeals.length,
    closedWonValue: wonDeals.reduce((sum, d) => sum + d.dealValue, 0),
  };
}