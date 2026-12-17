import { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";

import { fetchAccount } from "../api/accounts";

export function AccountDetailPage() {
  const { id } = useParams<{ id: string }>();
  const [accountName, setAccountName] = useState("");
  const [contacts, setContacts] = useState<
    { id: string; firstName: string; lastName: string; title: string }[]
  >([]);

  useEffect(() => {
    if (!id) return;
    fetchAccount(id).then((r) => {
      setAccountName(r.account.name);
      setContacts(r.contacts);
    });
  }, [id]);

  return (
    <div>
      <p>
        <Link to="/accounts">← Accounts</Link>
      </p>
      <h1>{accountName || "Loading…"}</h1>
      <h2>Contacts</h2>
      <ul>
        {contacts.map((c) => (
          <li key={c.id}>
            {c.firstName} {c.lastName} — {c.title}
          </li>
        ))}
      </ul>
    </div>
  );
}