import { Router } from "express";

import { getPipelineSummary } from "../services/pipelineService";

export const pipelineRouter = Router();

pipelineRouter.get("/summary", (_req, res) => {
  res.json(getPipelineSummary());
});