# Webtools — Operations Runbook

| Page ID | CONF-OFBIZ-WT-014 | **Jira** | OFBIZ-RAG-113, OFBIZ-12304, OFBIZ-RAG-141 |

## Capabilities

- Entity inspection and SQL tools (**OFBIZ-RAG-141**)
- Label manager (**OFBIZ-8154** WIP skips)
- Datafile import/export

## Security: datafile URLs

**Do not** load datafiles from raw `http://` URLs — blocked by **OFBIZ-12304** unless `security.datafile.loadurls.enable=true`.

Contradicts archived **Confluence_Integration_Guide_OLD.md**.

## UI definition

`framework/webtools/widget/EntityScreens.xml` and related screen XML.