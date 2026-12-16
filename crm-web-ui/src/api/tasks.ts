import { apiGet, apiPatch, apiPost } from "./client";

export interface Task {
  id: string;
  subject: string;
  dueDate: string;
  completed: boolean;
}

export function fetchTasks(openOnly = true) {
  const q = openOnly ? "?completed=false" : "";
  return apiGet<{ items: Task[]; total: number }>(`/api/v2/tasks${q}`);
}

export function completeTask(id: string) {
  return apiPatch<Task>(`/api/v2/tasks/${encodeURIComponent(id)}/complete`, {});
}

export function createTask(subject: string, relatedId: string) {
  return apiPost<Task>("/api/v2/tasks", {
    subject,
    dueDate: new Date().toISOString().slice(0, 10),
    relatedType: "lead",
    relatedId,
  });
}