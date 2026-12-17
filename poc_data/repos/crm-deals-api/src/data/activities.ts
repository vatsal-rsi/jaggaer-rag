import type { Activity, Note } from "../types";

export const activitiesDb = new Map<string, Activity>([
  [
    "act_501",
    {
      id: "act_501",
      leadId: "lead_7f3a9c",
      type: "MEETING",
      summary: "Discovery call — confirmed budget window Q1",
      occurredAt: "2025-12-05T15:00:00.000Z",
    },
  ],
]);

export const notesDb = new Map<string, Note>([
  [
    "note_801",
    {
      id: "note_801",
      leadId: "lead_7f3a9c",
      body: "Champion is Priya; legal review expected for Enterprise tier.",
      authorId: "user_rep_12",
      createdAt: "2025-12-06T09:30:00.000Z",
    },
  ],
]);