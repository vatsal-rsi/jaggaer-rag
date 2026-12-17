import { useEffect, useState } from "react";

import { approveInvoice, fetchInvoices, type Invoice } from "../api/invoices";
import { DataTable } from "../components/DataTable";

type InvoiceRow = Invoice & { id: string };

export function InvoicesPage() {
  const [rows, setRows] = useState<InvoiceRow[]>([]);
  const [error, setError] = useState<string | null>(null);

  function reload() {
    fetchInvoices()
      .then((r) => setRows(r.items.map((i) => ({ ...i, id: i.invoiceId }))))
      .catch(() => setError("Billing service unreachable — start crm-billing-service"));
  }

  useEffect(() => {
    reload();
  }, []);

  async function onApprove(id: string) {
    await approveInvoice(id);
    reload();
  }

  return (
    <div>
      <h1>Invoices</h1>
      <p className="muted">
        Enterprise deals over $50k appear as <code>PENDING_FINANCE_APPROVAL</code> (BILL-088).
      </p>
      {error && <div className="banner error">{error}</div>}
      <DataTable
        rows={rows}
        emptyMessage="No invoices yet — convert a lead with auto-invoice enabled"
        columns={[
          { key: "id", header: "Invoice", render: (i) => i.invoiceId },
          { key: "deal", header: "Deal", render: (i) => i.dealId },
          {
            key: "amount",
            header: "Amount",
            render: (i) => `${i.currency} ${i.amount.toLocaleString()}`,
          },
          { key: "status", header: "Status", render: (i) => i.status },
          {
            key: "act",
            header: "",
            render: (i) =>
              i.status === "PENDING_FINANCE_APPROVAL" ? (
                <button type="button" className="primary" onClick={() => onApprove(i.invoiceId)}>
                  Approve
                </button>
              ) : null,
          },
        ]}
      />
    </div>
  );
}