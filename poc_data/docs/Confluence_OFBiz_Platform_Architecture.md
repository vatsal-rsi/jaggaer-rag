# Apache OFBiz Platform Architecture — Framework & Themes (POC Checkout)

| Field | Value |
|-------|--------|
| **Space** | OFBiz Platform |
| **Page ID** | CONF-OFBIZ-ARCH-001 |
| **Owner** | Platform Engineering |
| **Last reviewed** | 2026-01-20 |
| **Status** | Current (for `poc_data/repos/ofbiz-framework` in jaggaer-rag) |
| **Related Jira** | OFBIZ-RAG-101, OFBIZ-RAG-111, OFBIZ-RAG-116, OFBIZ-RAG-120 |

---

## 1. Scope of this corpus

The indexed monorepo checkout contains:

| Area | In repo? | Path |
|------|----------|------|
| **Framework core** | Yes | `framework/` |
| **Themes** | Yes | `themes/` (e.g. Tomahawk) |
| **Business applications** | Often **no** (until pull) | `applications/*` via `pullAllApplicationsSource.sh` |
| **Plugins** | Optional pull | `pullPluginSource.sh`, `setup-worktree-plugins.sh` |

RAG ingestion samples `framework/*` and selected docs per `ingest_code.py` — not the entire Gradle tree.

---

## 2. Active epics (synthetic program backlog)

| Epic | Focus | Evidence in repo |
|------|--------|------------------|
| **OFBIZ-RAG-101** | Entity engine + Webtools | `framework/entity`, `framework/webtools/widget/EntityScreens.xml` |
| **OFBIZ-RAG-111** | REST API module | `framework/rest-api/`, `rest-api.adoc` |
| **OFBIZ-RAG-112** | Security (CSRF, JWT, docs) | `framework/security/`, `framework/webapp/.../JWTManager.java` |
| **OFBIZ-RAG-116** | Tomahawk theme | `themes/tomahawk/` |
| **OFBIZ-RAG-120** | Container / DX | `Dockerfile`, `DOCKER.adoc`, `.devcontainer/` |

---

## 3. Layered architecture

```mermaid
flowchart TB
  subgraph UI
    T[themes/tomahawk FTL + CSS]
    W[framework/widget renderer]
  end

  subgraph Web
    WH[framework/webapp control chain]
    RH[RequestHandler / ControlFilter]
  end

  subgraph Engine
    SVC[framework/service engine]
    ENT[framework/entity delegator]
    SEC[framework/security]
  end

  subgraph Integration
    REST[framework/rest-api]
  end

  T --> WH
  W --> WH
  WH --> RH
  RH --> SVC
  SVC --> ENT
  RH --> SEC
  REST --> SVC
```

**Control path:** HTTP request → `ControlFilter` / `RequestHandler` → events or services → entity engine persistence.

**Docs:** `docs/asciidoc/developer-manual.adoc`, module-level `src/docs/asciidoc/*.adoc`.

---

## 4. Security anchors (code + Jira)

| Topic | Implementation / doc | Ticket |
|-------|----------------------|--------|
| JWT key length | `JWTManager` — 64+ char key for HMAC512 | OFBIZ-12724, OFBIZ-RAG-110 |
| Datafile HTTP URLs blocked | `WebToolsServices` | OFBIZ-12304, OFBIZ-RAG-113 |
| CSRF | `CsrfUtil`, `security.adoc` | OFBIZ-RAG-112 |
| SSO / SameSite cookies | `wa-cross-domains-SSO.adoc` | OFBIZ-11594, OFBIZ-RAG-117 |

---

## 5. REST API (current)

- Module: **`framework/rest-api`**
- Doc UI: `framework/rest-api/webapp/docs/` (Swagger UI, ReDoc)
- **Do not** cite “XML-RPC only” policies — superseded (**OFBIZ-RAG-301** archived).

---

## 6. Extending the checkout

```bash
# From repo root (when network/git remotes configured)
./pullAllApplicationsSource.sh   # materializes applications/
./pullPluginSource.sh <plugin> # optional
```

Until `applications/` exists, stories like **OFBIZ-RAG-401** remain **In Progress** — do not treat order/party screens as indexed without verifying the tree.

---

## 7. Change log

| Date | Change |
|------|--------|
| 2026-01-20 | Initial Confluence page for jaggaer-rag OFBiz POC |
| 2025-11-20 | OFBIZ-RAG-120 Docker/devcontainer epic marked Done |