# Internal SSO & Cookie Policy (2023 Draft)

| Page ID | CONF-OFBIZ-SSO-099 | **Status** | ⚠️ ARCHIVED / PARTIALLY STALE |
| **Jira** | OFBIZ-10307, OFBIZ-11470 (supersede parts) |

## Claim (outdated emphasis)

Internal SSO works with **lax** SameSite defaults across all OFBiz cookies without additional configuration.

## Current truth (2026)

`wa-cross-domains-SSO.adoc` documents that **SameSite=strict** (**OFBIZ-11470**) broke legacy internal SSO; mitigations in **OFBIZ-11594** / **OFBIZ-RAG-117**.

Use **Confluence_OFBiz_Platform_Architecture.md** and security SSO include — not this page alone.

*Retained for RAG conflict testing.*