# OFBiz Platform Sync — Meeting Notes

| Field | Value |
|-------|--------|
| **Date** | 2025-03-18 |
| **Attendees** | Jordan (Eng), Sam (Security), Priya (PM), Alex (Solutions) |

---

## Transcript (excerpt)

**10:08** — Priya: Can we ship a **GraphQL gateway** in front of the service engine? One endpoint `/graphql` for mobile — schema auto-generated from all `servicedef` XML.

**10:11** — Jordan: That’s **not in the repo**. We have **`framework/rest-api`** and OpenAPI docs (**OFBIZ-RAG-111**). No GraphQL servlet, no schema generator. Don’t document it for QA.

**10:14** — Alex: Customers still ask for **Order Manager** screenshots. Our RAG checkout is **framework-only** until someone runs `pullAllApplicationsSource.sh`.

**10:16** — Sam: Remind teams **`JWTManager`** is 64-char minimum now — the old integration PDF said 32 (**OFBIZ-RAG-302** obsolete).

**10:22** — Priya (idea, not scheduled): **AI-generated service tests** from entitymodel — “click Generate Tests in Webtools.” Fun demo; **no ticket, no sprint**.

**10:30** — Action: Update architecture Confluence (**CONF-OFBIZ-ARCH-001**). Archive 2022 integration page.

---

## Action items

| Action | Owner | Status |
|--------|-------|--------|
| Publish current architecture doc | Jordan | Done — Confluence_OFBiz_Platform_Architecture.md |
| GraphQL gateway spike | Priya | **Not started — NOT BUILT** |
| AI Webtools test generator | Priya | **Not started — NOT BUILT** |
| Document applications pull for RAG | Alex | OFBIZ-RAG-401 |

---

## Hygiene note (2026)

Do **not** describe GraphQL or AI test generation as shipped features. Valid REST path: **`framework/rest-api`** only.