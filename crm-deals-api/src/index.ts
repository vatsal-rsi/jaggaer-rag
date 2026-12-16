import cors from "cors";
import express from "express";

import { accountsRouter } from "./routes/accounts";
import { contactsRouter } from "./routes/contacts";
import { dealsRouter } from "./routes/deals";
import { invoicesRouter } from "./routes/invoices";
import { leadsRouter } from "./routes/leads";
import { pipelineRouter } from "./routes/pipeline";
import { reportsRouter } from "./routes/reports";
import { tasksRouter } from "./routes/tasks";
import { usersRouter } from "./routes/users";
import { webhooksRouter } from "./routes/webhooks";

const app = express();
const port = Number(process.env.PORT ?? 8081);

app.use(cors());
app.use(express.json());

app.get("/health", (_req, res) => {
  res.json({ status: "ok", service: "crm-deals-api", version: "2.2.0" });
});

app.use("/api/v2/leads", leadsRouter);
app.use("/api/v2/deals", dealsRouter);
app.use("/api/v2/accounts", accountsRouter);
app.use("/api/v2/contacts", contactsRouter);
app.use("/api/v2/tasks", tasksRouter);
app.use("/api/v2/pipeline", pipelineRouter);
app.use("/api/v2/reports", reportsRouter);
app.use("/api/v2/users", usersRouter);
app.use("/api/v2/invoices", invoicesRouter);
app.use("/api/v2/webhooks", webhooksRouter);

app.use(
  (
    err: Error,
    _req: express.Request,
    res: express.Response,
    _next: express.NextFunction,
  ) => {
    console.error(err);
    res.status(502).json({
      error: "DOWNSTREAM_FAILURE",
      message: err.message,
    });
  },
);

app.listen(port, () => {
  console.log(`crm-deals-api listening on http://localhost:${port}`);
});