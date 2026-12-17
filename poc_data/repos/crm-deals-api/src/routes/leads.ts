import { Router } from "express";
import { v4 as uuidv4 } from "uuid";
import { z } from "zod";

import { convertLead } from "../controllers/leadConversionController";
import { activitiesDb, notesDb } from "../data/activities";
import { leadsDb } from "../data/leads";
import type { Activity, Lead, Note } from "../types";

export const leadsRouter = Router();

leadsRouter.get("/", (req, res) => {
  const status = req.query.status as string | undefined;
  let items = [...leadsDb.values()];
  if (status) {
    items = items.filter((l) => l.status === status.toUpperCase());
  }
  items.sort((a, b) => b.createdAt.localeCompare(a.createdAt));
  res.json({ items, total: items.length });
});

leadsRouter.post("/", (req, res) => {
  const schema = z.object({
    name: z.string().min(1),
    company: z.string().min(1),
    email: z.string().email(),
    source: z.string().default("MANUAL"),
    ownerId: z.string().default("user_rep_12"),
  });
  const parsed = schema.safeParse(req.body);
  if (!parsed.success) {
    res.status(400).json({ error: "VALIDATION_ERROR", details: parsed.error.flatten() });
    return;
  }
  const id = `lead_${uuidv4().replace(/-/g, "").slice(0, 6)}`;
  const lead: Lead = {
    id,
    ...parsed.data,
    status: "NEW",
    createdAt: new Date().toISOString(),
  };
  leadsDb.set(id, lead);
  res.status(201).json(lead);
});

leadsRouter.get("/:id", (req, res) => {
  const lead = leadsDb.get(String(req.params.id));
  if (!lead) {
    res.status(404).json({ error: "LEAD_NOT_FOUND" });
    return;
  }
  res.json(lead);
});

leadsRouter.patch("/:id", (req, res) => {
  const lead = leadsDb.get(String(req.params.id));
  if (!lead) {
    res.status(404).json({ error: "LEAD_NOT_FOUND" });
    return;
  }
  const schema = z.object({
    status: z.enum(["NEW", "CONTACTED", "QUALIFIED", "DISQUALIFIED"]).optional(),
    ownerId: z.string().optional(),
  });
  const parsed = schema.safeParse(req.body);
  if (!parsed.success) {
    res.status(400).json({ error: "VALIDATION_ERROR", details: parsed.error.flatten() });
    return;
  }
  if (lead.status === "CONVERTED") {
    res.status(409).json({ error: "LEAD_LOCKED", message: "Converted leads cannot be edited" });
    return;
  }
  Object.assign(lead, parsed.data);
  leadsDb.set(lead.id, lead);
  res.json(lead);
});

leadsRouter.get("/:id/activities", (req, res) => {
  const leadId = String(req.params.id);
  if (!leadsDb.has(leadId)) {
    res.status(404).json({ error: "LEAD_NOT_FOUND" });
    return;
  }
  const items = [...activitiesDb.values()].filter((a) => a.leadId === leadId);
  res.json({ items });
});

leadsRouter.post("/:id/notes", (req, res) => {
  const leadId = String(req.params.id);
  if (!leadsDb.has(leadId)) {
    res.status(404).json({ error: "LEAD_NOT_FOUND" });
    return;
  }
  const schema = z.object({
    body: z.string().min(1),
    authorId: z.string().default("user_rep_12"),
  });
  const parsed = schema.safeParse(req.body);
  if (!parsed.success) {
    res.status(400).json({ error: "VALIDATION_ERROR", details: parsed.error.flatten() });
    return;
  }
  const note: Note = {
    id: `note_${uuidv4().replace(/-/g, "").slice(0, 8)}`,
    leadId,
    body: parsed.data.body,
    authorId: parsed.data.authorId,
    createdAt: new Date().toISOString(),
  };
  notesDb.set(note.id, note);
  res.status(201).json(note);
});

leadsRouter.post("/:id/convert", convertLead);