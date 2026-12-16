# API catalog (synthetic CRM POC)

## crm-deals-api (port 8081) — 25 routes

| Method | Path | Jira ref | Description |
|--------|------|----------|-------------|
| GET | `/health` | — | Service health |
| GET | `/api/v2/leads` | CRM-420 | List leads (optional `?status=`) |
| POST | `/api/v2/leads` | CRM-421 | Create lead |
| GET | `/api/v2/leads/:id` | CRM-104 | Get lead |
| PATCH | `/api/v2/leads/:id` | CRM-422 | Update lead status/owner |
| GET | `/api/v2/leads/:id/activities` | CRM-423 | Activity timeline |
| POST | `/api/v2/leads/:id/notes` | CRM-424 | Add note |
| POST | `/api/v2/leads/:id/convert` | CRM-215 | Convert to deal + optional invoice |
| GET | `/api/v2/deals` | CRM-430 | List deals (`?stage=`) |
| GET | `/api/v2/deals/:id` | CRM-431 | Deal + related lead |
| PATCH | `/api/v2/deals/:id/stage` | CRM-432 | Move pipeline stage |
| GET | `/api/v2/accounts` | CRM-440 | List accounts |
| POST | `/api/v2/accounts` | CRM-441 | Create account |
| GET | `/api/v2/accounts/:id` | CRM-442 | Account + contacts |
| GET | `/api/v2/contacts` | CRM-450 | List contacts |
| GET | `/api/v2/contacts/:id` | CRM-451 | Contact detail |
| GET | `/api/v2/tasks` | CRM-460 | List tasks |
| POST | `/api/v2/tasks` | CRM-461 | Create task |
| PATCH | `/api/v2/tasks/:id/complete` | CRM-462 | Complete task |
| GET | `/api/v2/pipeline/summary` | CRM-441 | Pipeline aggregates |
| GET | `/api/v2/reports/conversion-metrics` | CRM-452 | Conversion KPIs |
| GET | `/api/v2/users/me` | CRM-409 | Current user stub |
| GET | `/api/v2/invoices` | CRM-501 | BFF: list invoices |
| GET | `/api/v2/invoices/:id` | CRM-502 | BFF: get invoice |
| POST | `/api/v2/invoices/:id/approve` | CRM-503 | BFF: finance approve |
| POST | `/api/v2/webhooks/test` | CRM-518 | Webhook smoke test |

## crm-billing-service (port 8082) — 13 routes

| Method | Path | Jira ref | Description |
|--------|------|----------|-------------|
| GET | `/health` | — | Service health |
| GET | `/internal/v1/invoices` | BILL-090 | List invoices |
| POST | `/internal/v1/invoices/draft` | BILL-088 | Create draft (finance gate) |
| GET | `/internal/v1/invoices/:id` | BILL-071 | Get invoice |
| POST | `/internal/v1/invoices/:id/finalize` | BILL-091 | Finalize draft |
| POST | `/internal/v1/invoices/:id/approve` | BILL-102 | Release from finance queue |
| POST | `/internal/v1/payments/intent` | BILL-103 | Payment intent |
| GET | `/internal/v1/payments/:id` | BILL-104 | Payment status |
| GET | `/internal/v1/subscriptions` | BILL-110 | List subscriptions |
| POST | `/internal/v1/subscriptions` | BILL-111 | Create subscription |
| POST | `/internal/v1/credit-notes` | BILL-112 | Issue credit note |
| GET | `/internal/v1/tax-rates` | BILL-113 | Tax table |
| GET | `/internal/v1/usage/:account_id` | BILL-115 | Metered usage stub |