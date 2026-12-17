# Lead-to-Deal Conversion & Automated Invoice Trigger — System Architecture

| Field | Value |
|-------|--------|
| **Space** | CRM Platform |
| **Page ID** | CONF-CRM-ARCH-014 |
| **Owner** | Platform Engineering (Commercial West) |
| **Last reviewed** | 2026-01-15 |
| **Status** | Current |
| **Related Jira** | CRM-215, CRM-530, CRM-501, BILL-088, CRM-601 |

---

## 1. Purpose

This page describes the **production path** for converting a **QUALIFIED** sales lead into a deal, and optionally drafting an invoice through the internal billing service. It supersedes the retired v1 flow documented in [CRM-401](https://jira.example/browse/CRM-401) (removed Q4 2025).

**In scope:** `crm-web-ui`, `crm-deals-api`, `crm-billing-service`  
**Out of scope:** `Email_Campaigns` (see Epic **CRM-803** — separate marketing stack)

---

## 2. Active Jira epics & stories (2025–2026)

| Epic / anchor | Repo | What it covers |
|---------------|------|----------------|
| **CRM-530** — CRM app shell and entity pages | `crm-web-ui` | Navigation, dashboard, leads/deals/accounts/tasks/**invoices** UI (`/invoices` finance queue — CRM-525) |
| **CRM-215** — v2 lead convert API | `crm-deals-api` | `POST /api/v2/leads/{id}/convert`, status gates, Enterprise validation |
| **CRM-501** — Invoice BFF | `crm-deals-api` | Browser-facing `GET/POST /api/v2/invoices/*` proxies to billing |
| **BILL-088** / **CRM-601** | `crm-billing-service` | Draft invoice + **Enterprise > $50,000** → `PENDING_FINANCE_APPROVAL` (policy effective 2026-01-01) |

Supporting Done work: **CRM-312** (convert modal), **CRM-198** (409 on double convert), **CRM-187** (`billingClient`).

---

## 3. High-level component diagram

```mermaid
flowchart LR
  subgraph Browser
    UI[crm-web-ui :5173]
  end

  subgraph DMZ_or_Edge
    DEALS[crm-deals-api :8081]
  end

  subgraph Internal_Network
    BILL[crm-billing-service :8082]
  end

  UI -->|"/api/* proxied in dev"| DEALS
  UI -->|"POST /api/v2/leads/{id}/convert"| DEALS
  DEALS -->|"POST /internal/v1/invoices/draft if autoInvoice"| BILL
  DEALS -->|"BFF: list/approve invoices"| BILL
```

**Trust boundary:** The browser **must not** call `crm-billing-service` directly. Finance actions use the deals-api BFF (**CRM-501**, **CRM-503**).

---

## 4. Primary user journey (happy path)

1. **AE** opens **`/leads/{id}/convert`** in `crm-web-ui` (**CRM-312**).
2. UI validates:
   - **Enterprise:** `dealValue >= 10_000` and **Tax ID** required (mirrors API).
   - Currencies: USD, EUR, GBP.
3. UI sends **`POST /api/v2/leads/{id}/convert`** with `{ dealValue, currency, accountTier, autoInvoice, taxId? }`.
4. **crm-deals-api** (`leadConversionController`):
   - 404 if lead missing.
   - **409** if status is `CONVERTED` or `DISQUALIFIED` (**CRM-198**).
   - **422** if not `QUALIFIED`.
   - Creates **Deal** (stage `PROPOSAL`), marks lead `CONVERTED`, persists to in-memory deal store (**CRM-326**).
5. If `autoInvoice === true`, deals-api calls **`POST /internal/v1/invoices/draft`** via `billingClient` (**CRM-187**).
6. **crm-billing-service** sets invoice status:
   - Default: **`DRAFT`**
   - **Enterprise** and **dealValue > 50_000**: **`PENDING_FINANCE_APPROVAL`** (**BILL-088**, policy **CRM-601**)
7. Response **201** includes `deal` and optional `invoice` summary to UI.
8. Finance user opens **`/invoices`**, lists via **`GET /api/v2/invoices`**, approves with **`POST /api/v2/invoices/{id}/approve`** → billing **`POST /internal/v1/invoices/{id}/approve`** → status returns to **`DRAFT`**.

---

## 5. Key API surface (reference)

| Step | Method | Path | Service |
|------|--------|------|---------|
| Convert | POST | `/api/v2/leads/{id}/convert` | deals-api |
| List invoices (UI) | GET | `/api/v2/invoices` | deals-api → billing |
| Approve (UI) | POST | `/api/v2/invoices/{id}/approve` | deals-api → billing |
| Draft (internal) | POST | `/internal/v1/invoices/draft` | billing-service |

Full catalog: repo `API_CATALOG.md`.

---

## 6. Error & edge-case handling (architecture notes)

| Scenario | HTTP | Ticket |
|----------|------|--------|
| Double convert click / already converted | 409 | CRM-198, CRM-317 |
| Enterprise missing Tax ID | 422 | CRM-318 |
| Billing down during convert | 502 `DOWNSTREAM_FAILURE` | CRM-320 |
| Finalize while pending finance approval | 409 (billing) | BILL-091 |

**Known gap (POC):** If billing fails after deal creation, deal may exist without invoice (**CRM-321**) — manual finance reconciliation; retry queue not implemented.

---

## 7. Local development topology

| Service | Port | Notes |
|---------|------|--------|
| crm-web-ui | 5173 | Vite proxies `/api` → 8081 (**CRM-287**) |
| crm-deals-api | 8081 | `BILLING_SERVICE_URL=http://localhost:8082` |
| crm-billing-service | 8082 | Internal only |

Seed lead for QA: **`lead_7f3a9c`** (**CRM-104**) — `QUALIFIED`.

---

## 8. Deprecated / do not use

- **`POST /api/v1/leads/convert`** — removed (**CRM-401**, **CRM-715** cancelled).
- **$25,000** enterprise finance threshold — replaced by **$50,000** (**CRM-601**); old memo was **BILL-040**.

---

## 9. Change log

| Date | Author | Change |
|------|--------|--------|
| 2026-01-15 | A. Morgan | Documented $50k policy (**CRM-601**), invoice BFF + `/invoices` UI |
| 2025-12-11 | Eng | Added CRM-530 shell routes |
| 2025-10-22 | Eng | Initial v2 architecture (**CRM-215**) |