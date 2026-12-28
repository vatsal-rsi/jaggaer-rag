# Security Incident Playbook — OFBiz Operations

| Document | SEC-PLAY-002 |
| **Jira** | OFBIZ-12304, OFBIZ-RAG-162 |

## Data exfil via Webtools URL load

**Symptom:** Operator pastes external HTTP URL into datafile import.

**Response:** Expected failure per **OFBIZ-12304**; if bypass property set, audit `security.datafile.loadurls.enable`.

## Weak JWT signing key

**Symptom:** Auth tokens accepted with short secret.

**Response:** Enforce 64+ character key in `JWTManager` (**OFBIZ-12724**).

## Reporting

Follow `SECURITY.md` ASF process (**OFBIZ-RAG-162**).