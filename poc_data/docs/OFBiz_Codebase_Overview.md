# Apache OFBiz - POC corpus overview

Corpus root: **`poc_data/repos/`**.

## Repository layout

| Repository | Primary scope | Role in this corpus |
|---|---|---|
| `ofbiz-framework` | Framework, themes, build, platform services | Current source |
| `ofbiz-applications` | Business application components | Current source |
| `ofbiz-plugins` | Optional plugins and examples | Current source |
| `ofbiz-site` | Public website content and templates | Current source |
| `ofbiz-tools` | Release and operational tooling | Current source |
| `ofbiz` | Pre-split framework and applications | Historical reference |

When the same area exists in both `ofbiz` and a split repository, use the split repository as the current implementation source of truth.

## Jira and docs

| Asset | Count | Path |
|---|---:|---|
| Jira tickets | **500** | `poc_data/jira_tickets.json` |
| Internal pages | **100** | `poc_data/docs/*.md` |

The Jira corpus contains 100 curated seed tickets plus 400 source-derived work items backed by recent non-merge commits from all six repositories.

### Documentation inventory

| Page group | Count | Coverage |
|---|---:|---|
| Curated architecture, runbooks, QA, and operational pages | 20 | Cross-component guidance and known edge cases |
| Framework module source profiles | 15 | `ofbiz-framework/framework/*` |
| Framework theme source profiles | 7 | `ofbiz-framework/themes/*` |
| Application source profiles | 12 | `ofbiz-applications/*` |
| Plugin source profiles | 10 | `ofbiz-plugins/*` |
| Website source profiles | 12 | Selected `ofbiz-site/*.html` pages |
| Tooling source profiles | 8 | Release and operational assets in `ofbiz-tools` |
| Legacy source profiles | 16 | Historical modules in `ofbiz` |

Each generated source profile records its repository path, checked-out revision, file inventory, recent path-specific commits, ownership boundary, and related `OFBIZ-SRC-*` tickets.

## Pipeline

```bash
python ingest.py       # 500 Jira tickets + 100 markdown pages
python ingest_code.py
python build_graph.py
python build_chroma.py
```

`ingest.py` loads every `poc_data/docs/*.md` file as an artifact, including this overview.
