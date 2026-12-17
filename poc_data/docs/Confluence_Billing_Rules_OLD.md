# Billing Service — Auto-Invoice Draft Rules (Commercial Policy)

| Field | Value |
|-------|--------|
| **Space** | CRM Platform |
| **Page ID** | CONF-BILL-POL-003 |
| **Owner** | Finance Systems |
| **Last reviewed** | 2024-06-18 |
| **Status** | ⚠️ **ARCHIVED — DO NOT USE FOR IMPLEMENTATION** |
| **Superseded by** | CRM-601 (2026), BILL-088, `resolve_invoice_status()` in `crm-billing-service` |

> **Warning:** This page reflects **2024** policy. Engineering shipped different behavior in 2025–2026. If this page conflicts with code or **Confluence_Lead_Conversion_Architecture.md**, **trust code + CRM-601**.

---

## 1. Scope

Applies when **crm-deals-api** calls **`POST /internal/v1/invoices/draft`** after lead conversion with `autoInvoice: true` (see legacy integration note **CRM-403**).

---

## 2. Draft status rules (2024 policy)

### 2.1 Universal DRAFT rule

**All** automatically generated invoices MUST be created with status:

```text
DRAFT
```

There are **no** exceptions based on:

- Account tier (SMB vs Enterprise)
- Deal value
- Currency (USD / EUR / GBP)

Finance approval, if needed, happens **only** after manual review in the NetSuite export job — **not** in the CRM billing microservice.

### 2.2 Enterprise high-value deals

For Enterprise accounts, deals above **$25,000** USD (or FX equivalent) receive a **flag** on the invoice record (`requiresFinanceReview: true`) but status remains **`DRAFT`**.

> Jira: **BILL-040** (Done, 2024) — "Enterprise finance gate at dealValue > 25000"  
> Implementation note (2024): flag only; **do not** introduce a blocking status in CRM.

### 2.3 Auto-invoice default

Per **CRM-405** (2024 UX): web forms should default **Auto-invoice** to **unchecked** unless rep opts in.

---

## 3. API contract (2024)

| Endpoint | Expected behavior |
|----------|---------------------|
| `POST /internal/v1/invoices/draft` | Always returns `status: "DRAFT"` |
| `POST /api/v1/invoices/create` | Public create (deprecated — **CRM-404**) |

There is **no** `PENDING_FINANCE_APPROVAL` enum in the 2024 billing schema (**BILL-041**).

---

## 4. Sequence (2024)

```text
crm-web-ui  →  POST /api/v1/leads/convert  →  crm-deals-api
crm-deals-api  →  inline PDF email (CRM-403) OR draft stub
Status: always DRAFT
```

Modern v2 path: **`POST /api/v2/leads/{id}/convert`** — see architecture page (2026).

---

## 5. FAQ (2024)

**Q: Can an Enterprise $75k deal skip straight to FINALIZED?**  
A: No. Status stays DRAFT until billing ops finalizes in batch.

**Q: What if Tax ID is missing?**  
A: 2024 deals-api did not enforce Tax ID; 2025+ Enterprise rules are in **CRM-318** / **CRM-319**.

---

## 6. Why this page is stale

| Topic | This page (2024) | Current (2026) |
|-------|------------------|----------------|
| High-value Enterprise | Flag only, status DRAFT | `PENDING_FINANCE_APPROVAL` when > **$50,000** |
| Threshold | $25,000 | $50,000 (**CRM-601**) |
| Finance queue in CRM | No | Yes — `/invoices` + approve API (**CRM-525**, **BILL-102**) |
| Convert API | v1 | **v2** (**CRM-215**) |

**Action:** Archive bookmark; link new hires to **Confluence_Lead_Conversion_Architecture.md**.

---

*Document frozen 2024-06-18. No further updates planned on this page ID.*