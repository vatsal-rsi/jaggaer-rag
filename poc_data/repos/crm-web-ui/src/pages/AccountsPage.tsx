import { useEffect, useState } from "react";
import { Link } from "react-router-dom";

import { fetchAccounts, type Account } from "../api/accounts";
import { DataTable } from "../components/DataTable";

export function AccountsPage() {
  const [rows, setRows] = useState<Account[]>([]);

  useEffect(() => {
    fetchAccounts().then((r) => setRows(r.items));
  }, []);

  return (
    <div>
      <h1>Accounts</h1>
      <DataTable
        rows={rows}
        columns={[
          {
            key: "name",
            header: "Account",
            render: (a) => <Link to={`/accounts/${a.id}`}>{a.name}</Link>,
          },
          { key: "tier", header: "Tier", render: (a) => a.tier },
          { key: "industry", header: "Industry", render: (a) => a.industry },
          {
            key: "arr",
            header: "Annual revenue",
            render: (a) => `$${a.annualRevenue.toLocaleString()}`,
          },
        ]}
      />
    </div>
  );
}