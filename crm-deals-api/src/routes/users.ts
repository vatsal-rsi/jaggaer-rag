import { Router } from "express";

export const usersRouter = Router();

/** CRM-409 — stub session user for UI header */
usersRouter.get("/me", (_req, res) => {
  res.json({
    id: "user_rep_12",
    displayName: "Alex Morgan",
    role: "ACCOUNT_EXECUTIVE",
    team: "Commercial West",
    email: "alex.morgan@crm.example",
  });
});