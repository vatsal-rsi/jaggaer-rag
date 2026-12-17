import { Router } from "express";
import { v4 as uuidv4 } from "uuid";
import { z } from "zod";

import { tasksDb } from "../data/tasks";
import type { Task } from "../types";

export const tasksRouter = Router();

tasksRouter.get("/", (req, res) => {
  const assigneeId = req.query.assigneeId as string | undefined;
  const completed = req.query.completed as string | undefined;
  let items = [...tasksDb.values()];
  if (assigneeId) items = items.filter((t) => t.assigneeId === assigneeId);
  if (completed === "true") items = items.filter((t) => t.completed);
  if (completed === "false") items = items.filter((t) => !t.completed);
  res.json({ items, total: items.length });
});

tasksRouter.post("/", (req, res) => {
  const schema = z.object({
    subject: z.string().min(1),
    dueDate: z.string().min(1),
    relatedType: z.enum(["lead", "deal", "account"]),
    relatedId: z.string().min(1),
    assigneeId: z.string().default("user_rep_12"),
  });
  const parsed = schema.safeParse(req.body);
  if (!parsed.success) {
    res.status(400).json({ error: "VALIDATION_ERROR", details: parsed.error.flatten() });
    return;
  }
  const task: Task = {
    id: `task_${uuidv4().replace(/-/g, "").slice(0, 6)}`,
    ...parsed.data,
    completed: false,
  };
  tasksDb.set(task.id, task);
  res.status(201).json(task);
});

tasksRouter.patch("/:id/complete", (req, res) => {
  const task = tasksDb.get(String(req.params.id));
  if (!task) {
    res.status(404).json({ error: "TASK_NOT_FOUND" });
    return;
  }
  task.completed = true;
  tasksDb.set(task.id, task);
  res.json(task);
});