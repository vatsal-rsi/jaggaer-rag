# OFBiz Integration Guide — External API Access

| Field | Value |
|-------|--------|
| **Space** | OFBiz Platform |
| **Page ID** | CONF-OFBIZ-INT-002 |
| **Owner** | Integration Guild |
| **Last reviewed** | 2022-11-10 |
| **Status** | ⚠️ **ARCHIVED — DO NOT USE** |
| **Superseded by** | `framework/rest-api`, **Confluence_OFBiz_Platform_Architecture.md**, **OFBIZ-RAG-111** |

---

## 1. Official integration surface (2022 policy)

All external systems **must** integrate with OFBiz exclusively through:

- **XML-RPC** service exports
- **SOAP** endpoints where configured
- Direct **database** access (discouraged, DBA approval)

There is **no** supported REST layer in the Apache OFBiz distribution. Teams proposing HTTP/JSON APIs should use a separate API gateway that translates to XML-RPC.

---

## 2. Authentication (2022)

- Session cookies from `/webapp/control/login`
- **JWT is experimental** and not enabled in production configurations
- Minimum JWT secret length **32 characters** if testing locally

---

## 3. Security note on Webtools data import

Loading seed data from **HTTP/HTTPS URLs** in Webtools is permitted when the URL is on an allowlist maintained by operations.

> Contradicts current code: **OFBIZ-12304** blocks HTTP URLs unless `security.datafile.loadurls.enable` is set.

---

## 4. Why this page is wrong in 2026

| Topic | This page | Current repo |
|-------|-----------|----------------|
| REST | “Not supported” | `framework/rest-api` module + OpenAPI docs |
| JWT | 32-char minimum | **64-char** minimum in `JWTManager` (OFBIZ-12724) |
| HTTP datafile load | Allowlist model | Rejected by default (OFBIZ-12304) |
| Business UI | Implies full `applications/` in distro | POC may be **framework-only** until `pullAllApplicationsSource.sh` |

**Use:** **Confluence_OFBiz_Platform_Architecture.md** and live code under `poc_data/repos/ofbiz-framework`.

---

*Frozen 2022-11-10 — retained for RAG staleness testing only.*