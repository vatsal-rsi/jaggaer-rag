import { useEffect, useState } from "react";

import { fetchContacts } from "../api/contacts";
import { DataTable } from "../components/DataTable";

export function ContactsPage() {
  const [rows, setRows] = useState<
    { id: string; firstName: string; lastName: string; email: string; accountId: string }[]
  >([]);

  useEffect(() => {
    fetchContacts().then((r) => setRows(r.items));
  }, []);

  return (
    <div>
      <h1>Contacts</h1>
      <DataTable
        rows={rows}
        columns={[
          {
            key: "name",
            header: "Name",
            render: (c) => `${c.firstName} ${c.lastName}`,
          },
          { key: "email", header: "Email", render: (c) => c.email },
          { key: "account", header: "Account ID", render: (c) => c.accountId },
        ]}
      />
    </div>
  );
}