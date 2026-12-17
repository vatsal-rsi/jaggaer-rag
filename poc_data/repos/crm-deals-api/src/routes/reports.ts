import { Router } from "express";

import { getConversionMetrics } from "../services/reportingService";

export const reportsRouter = Router();

reportsRouter.get("/conversion-metrics", (_req, res) => {
  res.json(getConversionMetrics());
});