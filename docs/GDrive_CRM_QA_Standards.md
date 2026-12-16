# CRM Engineering — QA Test Case Standards

| Field | Value |
|-------|--------|
| **Folder** | GDrive › Engineering › Quality › CRM |
| **Document** | QA-STD-CRM-001 |
| **Version** | 3.2 |
| **Effective** | 2025-09-01 |
| **Owner** | QA Guild (Commercial Products) |
| **Applies to** | Leads_Deals, Billing, Web_UI sub-projects |

---

## 1. Purpose

Every CRM feature ticket in **Done** status must have linked test evidence in Zephyr (or markdown in repo for POC squads). These standards apply to cross-repo flows such as **lead convert → deal → auto-invoice** (**CRM-215**, **CRM-312**, **BILL-088**).

---

## 2. Required fields per test case

Each test case **must** include all of the following before sprint sign-off:

| Field | Required | Example |
|-------|----------|---------|
| **Test ID** | Yes | `TC-CRM-CONV-012` |
| **Title** | Yes | `Enterprise convert with auto-invoice triggers billing draft` |
| **Jira link** | Yes | `CRM-312`, `CRM-215` |
| **Priority** | Yes | P1 / P2 / P3 |
| **Component** | Yes | `crm-web-ui` \| `crm-deals-api` \| `crm-billing-service` |
| **Preconditions** | Yes | Billing on :8082; lead `lead_7f3a9c` QUALIFIED |
| **Test data** | Yes | Fixtures, JSON payloads, seed IDs |
| **Steps** | Yes | Numbered; one action per step |
| **Expected result** | Yes | Observable HTTP status, UI state, DB/memory record |
| **Postconditions / cleanup** | Yes | Reset seed or document irreversible convert |
| **Automation ID** | If automated | `e2e/convert-enterprise.spec.ts` |
| **Negative tags** | See §4 | `NEG-409`, `NEG-422`, `SEC-001` |

Test cases missing **Preconditions** or **Expected result** are rejected in QA review.

---

## 3. Gherkin format (mandatory for integration/E2E)

User-facing and multi-service scenarios **must** be written in Gherkin in addition to step tables:

```gherkin
Feature: Lead to deal conversion with auto-invoice
  Background:
    Given crm-billing-service is healthy on port 8082
    And lead "lead_7f3a9c" exists with status "QUALIFIED"

  @CRM-215 @P1
  Scenario: Successful Enterprise convert drafts invoice pending finance when over 50k
    Given I am on "/leads/lead_7f3a9c/convert"
    When I set deal value to 75000
    And I set account tier to "Enterprise"
    And I enter tax id "US-998877"
    And I enable auto-invoice
    And I submit the convert form
    Then the API returns 201
    And the invoice status is "PENDING_FINANCE_APPROVAL"
```

**Rules:**

- Use **Given / When / Then** — not free-form paragraphs.
- Tag with at least one Jira ID (`@CRM-215`).
- Background steps must not duplicate per-scenario preconditions unless scenario-specific.

---

## 4. Mandatory test categories

### 4.1 Negative functional tests (required for every API story)

At least **three** negative cases per new endpoint:

| Category | Example (convert flow) | Ticket ref |
|----------|----------------------|------------|
| Invalid input | Missing Tax ID for Enterprise | CRM-318 |
| State conflict | Convert already CONVERTED lead → 409 | CRM-198 |
| Downstream failure | Billing unavailable → 502 | CRM-320 |

### 4.2 Security tests (required per epic)

| SEC ID | Requirement |
|--------|-------------|
| **SEC-001** | Browser cannot call `/internal/v1/*` billing URLs directly (BFF only) |
| **SEC-002** | No sensitive billing errors leak stack traces to UI |
| **SEC-003** | Authorization placeholder documented (POC may stub `users/me`) |

### 4.3 Regression anchors

These flows must stay in the **smoke suite** each release:

1. QUALIFIED convert → deal created (**CRM-326**)
2. Enterprise min value 10_000 (**CRM-319**)
3. Finance approve from `/invoices` (**CRM-525**, **BILL-102**)

---

## 5. Cross-repo traceability matrix (example)

| Test ID | UI step | deals-api | billing | Jira |
|---------|---------|-----------|---------|------|
| TC-CRM-CONV-012 | Submit convert modal | POST `/api/v2/leads/{id}/convert` | POST `/internal/v1/invoices/draft` | CRM-312, CRM-215 |
| TC-CRM-INV-003 | Click Approve | POST `/api/v2/invoices/{id}/approve` | POST `.../approve` | CRM-525 |

---

## 6. Evidence & definition of done linkage

A Jira story is **not Done** unless:

1. Test cases exist with all required fields (§2).
2. Gherkin exists for P1/P2 integration paths (§3).
3. Negative + SEC tags present (§4).
4. PR link in Jira matches deployed repos (`crm-deals-api#142`, etc.).

---

## 7. Out of scope for CRM QA (do not file here)

- **Email_Campaigns** (Epic **CRM-803**) — use Marketing QA-STD-MKT-002.
- **AI Lead Scoring** — no production UI; see meeting notes only (not testable).

---

## 8. Revision history

| Version | Date | Notes |
|---------|------|-------|
| 3.2 | 2025-09-01 | Added mandatory Gherkin for cross-service flows |
| 3.1 | 2025-06-10 | SEC-001 BFF billing boundary |
| 3.0 | 2025-01-15 | Initial CRM 3-repo standards |