import { Router } from "express";

import { approveInvoice, getInvoice, listInvoices } from "../services/billingClient";

/** CRM-501 — BFF over internal billing service */
export const invoicesRouter = Router();

invoicesRouter.get("/", async (_req, res, next) => {
  try {
    const items = await listInvoices();
    res.json({ items, total: items.length });
  } catch (e) {
    next(e);
  }
});

invoicesRouter.get("/:id", async (req, res, next) => {
  try {
    const invoice = await getInvoice(String(req.params.id));
    res.json(invoice);
  } catch (e) {
    next(e);
  }
});

invoicesRouter.post("/:id/approve", async (req, res, next) => {
  try {
    const invoice = await approveInvoice(String(req.params.id));
    res.json(invoice);
  } catch (e) {
    next(e);
  }
});