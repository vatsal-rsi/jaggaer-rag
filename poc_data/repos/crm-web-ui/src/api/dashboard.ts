import { apiGet } from "./client";

export function fetchCurrentUser() {
  return apiGet<{ displayName: string; role: string; team: string }>("/api/v2/users/me");
}

export function fetchPipelineSummary() {
  return apiGet<{
    byStage: Record<string, { count: number; totalValue: number }>;
  }>("/api/v2/pipeline/summary");
}

export function fetchConversionMetrics() {
  return apiGet<{
    leadCount: number;
    conversionRate: number;
    closedWonValue: number;
  }>("/api/v2/reports/conversion-metrics");
}