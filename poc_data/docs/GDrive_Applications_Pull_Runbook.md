# Runbook — Materialize `applications/` for Full OFBiz Tree

| Document | RUNBOOK-APP-001 |
| **Jira** | OFBIZ-RAG-177, OFBIZ-RAG-401, OFBIZ-RAG-180–189 |

## When needed

RAG POC or dev workspace has **only** `framework/` + `themes/` until applications are pulled.

## Steps

```bash
cd poc_data/repos/ofbiz-framework
./pullAllApplicationsSource.sh
```

Verify: `ls applications/order` (and party, product, …).

## After pull

- Re-run `ingest_code.py` with expanded `OFBIZ_SAMPLE_PREFIXES`
- Close or update **OFBIZ-RAG-401** / application indexing stories

## Warning

Do not answer order/party screen questions from hallucinated paths when `applications/` is absent (**OFBIZ-RAG-303**).