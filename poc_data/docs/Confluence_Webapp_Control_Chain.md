# Webapp Control Chain — Filters, Handlers, Login

| Page ID | CONF-OFBIZ-WEB-012 | **Jira** | OFBIZ-RAG-134–136, OFBIZ-RAG-201 |

## Request flow

1. `ControlFilter` — permissions (**OFBIZ-12602**, **OFBIZ-RAG-118**)
2. `RequestHandler` — maps `controller.xml` request-maps to events/services
3. `LoginWorker` — session / `userLogin` (**OFBIZ-RAG-135**)

## Serialization caveats

Nested non-serializable session values guarded per **OFBIZ-750**, **OFBIZ-11123** (**OFBIZ-RAG-201**).

## Configuration

Each webapp ships `WEB-INF/controller.xml` under its component (framework webapps + applications when pulled).