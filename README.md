# Jaggaer RAG — Synthetic multi-repo CRM

Three independent repositories model **Lead-to-Deal Conversion & Automated Invoice Trigger** for RAG evaluation.

| Repository | Stack | Port |
|------------|-------|------|
| [crm-web-ui](./poc_data/repos/crm-web-ui) | React + TypeScript (Vite) | 5173 |
| [crm-deals-api](./poc_data/repos/crm-deals-api) | Node.js + Express | 8081 |
| [crm-billing-service](./poc_data/repos/crm-billing-service) | Python + FastAPI | 8082 |

## Quick start (all services)

Terminal 1 — billing:

```bash
cd poc_data/repos/crm-billing-service
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8082
```

Terminal 2 — deals API:

```bash
cd poc_data/repos/crm-deals-api
npm install && npm run dev
```

Terminal 3 — UI:

```bash
cd poc_data/repos/crm-web-ui
npm install && npm run dev
```

Open http://localhost:5173/leads/lead_7f3a9c/convert

## Hidden business rule (RAG trap)

Documented only in code (`crm-billing-service`): **Enterprise** deals with **deal value > 50,000** get invoice status `PENDING_FINANCE_APPROVAL` instead of `DRAFT`.

## Folder trees

See [REPOSITORY_TREES.md](./REPOSITORY_TREES.md).

## API & UI surface

Corpus lives under [poc_data/](./poc_data):

```
poc_data/
├── repos/
│   ├── crm-web-ui/
│   ├── crm-deals-api/
│   └── crm-billing-service/
├── jira_tickets.json
├── docs/
└── golden_eval.json
```

- **98 synthetic Jira tickets** for RAG noise/supersession tests — [poc_data/jira_tickets.json](./poc_data/jira_tickets.json)
- **Internal docs (Confluence/GDrive style)** — [poc_data/docs/](./poc_data/docs/) (architecture, stale billing policy, QA standards, noisy meeting notes)
- **Golden eval dataset (30 queries)** — [poc_data/golden_eval.json](./poc_data/golden_eval.json)
- **38 HTTP endpoints** across deals + billing — see [API_CATALOG.md](./API_CATALOG.md)
- **11 UI routes** including dashboard, leads, deals pipeline, accounts, contacts, tasks, invoices, settings