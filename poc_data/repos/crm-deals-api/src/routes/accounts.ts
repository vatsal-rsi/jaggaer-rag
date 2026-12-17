import { Router } from "express";
import { v4 as uuidv4 } from "uuid";
import { z } from "zod";

import { accountsDb } from "../data/accounts";
import { contactsDb } from "../data/contacts";
import type { Account } from "../types";

export const accountsRouter = Router();

accountsRouter.get("/", (req, res) => {
  const tier = req.query.tier as string | undefined;
  let items = [...accountsDb.values()];
  if (tier) {
    items = items.filter((a) => a.tier.toLowerCase() === tier.toLowerCase());
  }
  res.json({ items, total: items.length });
});

accountsRouter.post("/", (req, res) => {
  const schema = z.object({
    name: z.string().min(1),
    tier: z.enum(["SMB", "Enterprise"]),
    industry: z.string().min(1),
    annualRevenue: z.number().nonnegative(),
    ownerId: z.string().default("user_rep_12"),
  });
  const parsed = schema.safeParse(req.body);
  if (!parsed.success) {
    res.status(400).json({ error: "VALIDATION_ERROR", details: parsed.error.flatten() });
    return;
  }
  const account: Account = {
    id: `acct_${uuidv4().replace(/-/g, "").slice(0, 8)}`,
    ...parsed.data,
  };
  accountsDb.set(account.id, account);
  res.status(201).json(account);
});

accountsRouter.get("/:id", (req, res) => {
  const account = accountsDb.get(String(req.params.id));
  if (!account) {
    res.status(404).json({ error: "ACCOUNT_NOT_FOUND" });
    return;
  }
  const contacts = [...contactsDb.values()].filter((c) => c.accountId === account.id);
  res.json({ account, contacts });
});