import type { Task } from "../types";

export const tasksDb = new Map<string, Task>([
  [
    "task_100",
    {
      id: "task_100",
      subject: "Follow up on Northwind security questionnaire",
      dueDate: "2025-12-20",
      relatedType: "lead",
      relatedId: "lead_7f3a9c",
      completed: false,
      assigneeId: "user_rep_12",
    },
  ],
  [
    "task_101",
    {
      id: "task_101",
      subject: "Send proposal deck to Contoso",
      dueDate: "2025-11-01",
      relatedType: "deal",
      relatedId: "deal_a1legacy01",
      completed: true,
      assigneeId: "user_rep_08",
    },
  ],
]);