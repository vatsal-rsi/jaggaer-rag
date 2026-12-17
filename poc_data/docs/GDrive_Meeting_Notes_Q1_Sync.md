# Q1 Commercial Platform Sync — Meeting Notes

| Field | Value |
|-------|--------|
| **Folder** | GDrive › Product › Meeting Notes › 2025 |
| **Meeting** | Q1 Commercial Platform Sync |
| **Date** | 2025-02-12 |
| **Attendees** | Priya Sharma (PM), Alex Morgan (AE lead), Jordan Lee (Eng), Sam Okonkwo (Finance), [notetaker bot] |
| **Related docs** | Confluence_Lead_Conversion_Architecture (draft at time), Jira backlog grooming |

---

## Raw notes / transcript (lightly edited)

**10:02** — Jordan: Convert v2 still on track for Q3; v1 `/api/v1/leads/convert` we should burn down. Finance keeps asking about invoice states.

**10:05** — Sam: For 2024 we said everything stays DRAFT — that Confluence page CONF-BILL-POL-003 is what my team still quotes. Can we clarify in the same meeting as the $25k flag discussion?

**10:07** — Priya: Let's not mix policy workshop with sprint planning. **CRM-215** is the anchor for dev. Billing threshold change is a separate decision — maybe Q4.

**10:12** — Alex: Reps need one screen. After convert they ask "where's my invoice?" Dashboard should show deal + invoice status. (Later shipped as **CRM-525** `/invoices` — not discussed as final name here.)

**10:18** — Jordan: Double-submit on convert came up in support — we'll do 409 handling (**CRM-198** vibes). UX debounce too.

**10:22** — **Priya (idea / not committed):** What if we add **AI Lead Scoring** on the lead list? Like a sparkle button **"Score with AI"** that predicts conversion probability and auto-routes to the right AE? Could live next to **Lead Status** on `/leads`.

**10:24** — Alex: Love it for a demo. Would need model governance.

**10:25** — Jordan: **No ticket, no sprint.** We don't have `/leads/score`, no `POST /api/v2/leads/{id}/score`, no model endpoint. If we pitch it to leadership, that's **2026 research**, not Q1. *[Action was never taken — no Epic created except unrelated cancelled **CRM-712** "AI auto-convert all leads" which governance killed.]*

**10:31** — Sam: For Enterprise, Tax ID has to be mandatory. Finance keeps rejecting deals without it. (**Later: CRM-318, CRM-312**)

**10:38** — Priya: Marketing wants campaign CTAs to call convert — **CRM-805** territory? Jordan says that's Email_Campaigns, not deals-api.

**10:45** — Parking lot:
- AI lead scoring UI (**parked — NOT BUILT**)
- Slack alert when invoice stuck in approval (**parked**)
- GraphQL convert (**CRM-407** spike dead)

**10:55** — Next sync Mar 5.

---

## Action items (historical)

| Action | Owner | Status |
|--------|-------|--------|
| Draft architecture for v2 convert | Jordan | ✅ Done → Confluence 2026 page |
| Clarify billing DRAFT vs approval queue | Sam + Eng | ✅ Evolved into **BILL-088** / **CRM-601** ($50k) |
| Prototype AI scoring on `/leads` | Priya | ❌ **Not started — no UI, no API** |
| Tax ID on Enterprise convert form | Alex + Eng | ✅ **CRM-312** |

---

## RAG / documentation hygiene note (added 2026-01-20)

**Do not document or test AI Lead Scoring as shipped functionality.** This meeting is the **only** internal reference; there is no implementation in `crm-web-ui`, `crm-deals-api`, or `crm-billing-service` as of 2026-01-15.

Valid lead scoring–adjacent **cancelled** noise: Epic **CRM-712** (auto-convert all leads — rejected).

---

*Chatham house rules; internal distribution only.*