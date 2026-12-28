# OFBiz Engineering — QA & Test Documentation Standards

| Field | Value |
|-------|--------|
| **Folder** | GDrive › Engineering › Quality › OFBiz |
| **Document** | QA-STD-OFBIZ-001 |
| **Version** | 1.1 |
| **Effective** | 2025-10-01 |
| **Applies to** | `ofbiz-framework` (framework, themes; applications when pulled) |

---

## 1. Required fields per test case

| Field | Required |
|-------|----------|
| Test ID | Yes — `TC-OFBIZ-ENT-001` |
| Title | Yes |
| Jira link | Yes — e.g. OFBIZ-RAG-113, OFBIZ-12304 |
| Component | Yes — `framework/entity`, `framework/security`, `themes/tomahawk` |
| Preconditions | Yes — e.g. Gradle build, admin login, property flags |
| Steps | Yes — numbered |
| Expected result | Yes — observable UI, service output, or exception |
| Gherkin | Yes for P1/P2 integration tests |
| Security tags | SEC-OFBIZ-001..003 when touching control/security |

---

## 2. Gherkin example (Webtools HTTP URL block)

```gherkin
Feature: Webtools datafile load security
  @OFBIZ-12304 @P1
  Scenario: HTTP URL rejected for datafile import
    Given I am logged into webtools as admin
    When I attempt to load a datafile from an http:// external URL
    Then the operation fails with message referencing OFBIZ-12304
    And no outbound fetch is performed without security.datafile.loadurls.enable
```

---

## 3. Mandatory security categories

| ID | Requirement |
|----|-------------|
| SEC-OFBIZ-001 | JWT signing key length enforcement (64+ chars) |
| SEC-OFBIZ-002 | CSRF token validation on mutating control requests |
| SEC-OFBIZ-003 | No unsecured HTTP URL loading in Webtools (OFBIZ-12304) |

---

## 4. Corpus-aware testing

Before writing tests against **order** or **party** screens:

1. Confirm `applications/` exists in the workspace (`ls applications/order`).
2. If missing, mark tests **Blocked** — reference **OFBIZ-RAG-401**, not invented XML paths.

---

## 5. Out of scope

- **GraphQL gateway for all services** — discussed in meeting notes only; **no implementation** (do not author GraphQL test suites).
- Archived **Confluence_Integration_Guide_OLD.md** — do not use as expected behavior for REST/JWT.