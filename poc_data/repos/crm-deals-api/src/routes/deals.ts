import { Router } from "express";
import { z } from "zod";

import { dealsDb } from "../data/deals";
import { leadsDb } from "../data/leads";
import type { DealStage } from "../types";

export const dealsRouter = Router();

dealsRouter.get("/", (req, res) => {
  const stage = req.query.stage as string | undefined;
  let items = [...dealsDb.values()];
  if (stage) {
    items = items.filter((d) => d.stage === stage.toUpperCase());
  }
  res.json({ items, total: items.length });
});

dealsRouter.get("/:id", (req, res) => {
  const deal = dealsDb.get(String(req.params.id));
  if (!deal) {
    res.status(404).json({ error: "DEAL_NOT_FOUND" });
    return;
  }
  const lead = leadsDb.get(deal.leadId);
  res.json({ deal, lead: lead ?? null });
});

dealsRouter.patch("/:id/stage", (req, res) => {
  const deal = dealsDb.get(String(req.params.id));
  if (!deal) {
    res.status(404).json({ error: "DEAL_NOT_FOUND" });
    return;
  }
  const schema = z.object({
    stage: z.enum([
      "QUALIFICATION",
      "PROPOSAL",
      "NEGOTIATION",
      "CLOSED_WON",
      "CLOSED_LOST",
    ]),
  });
  const parsed = schema.safeParse(req.body);
  if (!parsed.success) {
    res.status(400).json({ error: "VALIDATION_ERROR", details: parsed.error.flatten() });
    return;
  }
  deal.stage = parsed.data.stage as DealStage;
  dealsDb.set(deal.id, deal);
  res.json(deal);
});