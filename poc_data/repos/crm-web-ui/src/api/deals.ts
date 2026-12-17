import { apiGet, apiPatch } from "./client";

export interface Deal {
  id: string;
  name: string;
  leadId: string;
  dealValue: number;
  currency: string;
  accountTier: string;
  stage: string;
}

export function fetchDeals(stage?: string) {
  const q = stage ? `?stage=${encodeURIComponent(stage)}` : "";
  return apiGet<{ items: Deal[]; total: number }>(`/api/v2/deals${q}`);
}

export function fetchDeal(id: string) {
  return apiGet<{ deal: Deal; lead: { name: string; company: string } | null }>(
    `/api/v2/deals/${encodeURIComponent(id)}`,
  );
}

export function updateDealStage(id: string, stage: string) {
  return apiPatch<Deal>(`/api/v2/deals/${encodeURIComponent(id)}/stage`, { stage });
}