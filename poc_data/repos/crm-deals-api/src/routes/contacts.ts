import { Router } from "express";

import { contactsDb } from "../data/contacts";

export const contactsRouter = Router();

contactsRouter.get("/", (req, res) => {
  const accountId = req.query.accountId as string | undefined;
  let items = [...contactsDb.values()];
  if (accountId) {
    items = items.filter((c) => c.accountId === accountId);
  }
  res.json({ items, total: items.length });
});

contactsRouter.get("/:id", (req, res) => {
  const contact = contactsDb.get(String(req.params.id));
  if (!contact) {
    res.status(404).json({ error: "CONTACT_NOT_FOUND" });
    return;
  }
  res.json(contact);
});