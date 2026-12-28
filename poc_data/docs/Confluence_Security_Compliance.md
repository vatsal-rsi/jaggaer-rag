# Security — JWT, CSRF, MFA, Encryption

| Page ID | CONF-OFBIZ-SEC-015 | **Jira** | OFBIZ-RAG-110–112, OFBIZ-RAG-152–158 |

## Documentation bundle

`framework/security/src/docs/asciidoc/security.adoc` plus includes:

| Include | Topic |
|---------|--------|
| sy-password-and-JWT.adoc | JWT & passwords (**64-char key**, OFBIZ-12724) |
| sy-CSRF-defense.adoc | CSRF (**OFBIZ-RAG-158**) |
| sy-MFA.adoc | MFA |
| sy-impersonation.adoc | Impersonation |
| sy-entity-field-encryption.adoc | Field encryption |

## Code anchors

- `JWTManager.java` — HMAC512 key length
- `CsrfUtil.java` — **OFBIZ-11229** / **OFBIZ-11354** TODOs

## Stale reference

Do not use 32-character JWT minimum from **OFBIZ-RAG-302** or **Confluence_Integration_Guide_OLD.md**.