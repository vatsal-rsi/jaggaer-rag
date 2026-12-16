export function SettingsPage() {
  return (
    <div>
      <h1>Settings</h1>
      <div className="card section">
        <h2>Integration</h2>
        <p className="muted">
          Webhook test endpoint: <code>POST /api/v2/webhooks/test</code> (CRM-518)
        </p>
        <p className="muted">
          Deals API base: proxied via Vite to port 8081 in development.
        </p>
      </div>
    </div>
  );
}