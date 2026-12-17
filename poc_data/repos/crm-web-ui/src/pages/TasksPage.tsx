import { useEffect, useState } from "react";

import { completeTask, fetchTasks, type Task } from "../api/tasks";
import { DataTable } from "../components/DataTable";

export function TasksPage() {
  const [rows, setRows] = useState<Task[]>([]);

  function reload() {
    fetchTasks(false).then((r) => setRows(r.items));
  }

  useEffect(() => {
    reload();
  }, []);

  async function markDone(id: string) {
    await completeTask(id);
    reload();
  }

  return (
    <div>
      <h1>Tasks</h1>
      <DataTable
        rows={rows}
        columns={[
          { key: "subject", header: "Subject", render: (t) => t.subject },
          { key: "due", header: "Due", render: (t) => t.dueDate },
          {
            key: "status",
            header: "Status",
            render: (t) => (t.completed ? "Done" : "Open"),
          },
          {
            key: "action",
            header: "",
            render: (t) =>
              t.completed ? null : (
                <button type="button" className="secondary" onClick={() => markDone(t.id)}>
                  Complete
                </button>
              ),
          },
        ]}
      />
    </div>
  );
}