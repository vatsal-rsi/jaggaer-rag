import { Router } from "express";

export const webhooksRouter = Router();

/** CRM-518 — integration smoke test (logs payload only) */
webhooksRouter.post("/test", (req, res) => {
  const event = req.body?.event ?? "UNKNOWN";
  console.log("[webhook-test]", event, JSON.stringify(req.body));
  res.status(202).json({
    accepted: true,
    event,
    receivedAt: new Date().toISOString(),
  });
});