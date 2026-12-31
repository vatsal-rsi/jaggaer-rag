# Jaggaer RAG — Apache OFBiz POC

RAG evaluation corpus centered on **Apache OFBiz** across the six checked-out repositories under `poc_data/repos/`.

| Repository | Path | Description |
|------------|------|-------------|
| **ofbiz-framework** | [poc_data/repos/ofbiz-framework](./poc_data/repos/ofbiz-framework) | Current framework, themes, build, and platform services |
| **ofbiz-applications** | [poc_data/repos/ofbiz-applications](./poc_data/repos/ofbiz-applications) | Current business application components |
| **ofbiz-plugins** | [poc_data/repos/ofbiz-plugins](./poc_data/repos/ofbiz-plugins) | Optional plugins and examples |
| **ofbiz-site** | [poc_data/repos/ofbiz-site](./poc_data/repos/ofbiz-site) | Public website content and templates |
| **ofbiz-tools** | [poc_data/repos/ofbiz-tools](./poc_data/repos/ofbiz-tools) | Release and operational tooling |
| **ofbiz** | [poc_data/repos/ofbiz](./poc_data/repos/ofbiz) | Legacy pre-split repository snapshot |

## Corpus layout

```
poc_data/
├── repos/                    # six OFBiz source repositories
├── docs/                     # Confluence/GDrive-style markdown (100 pages)
├── jira_tickets.json         # source-grounded OFBiz Jira corpus (500 tickets)
├── code_index.json           # output of ingest_code.py
├── hygiene/kept.json         # output of ingest.py (doc hygiene)
├── graph.json                # output of build_graph.py
├── chroma_db/                # output of build_chroma.py
└── golden_eval.json          # golden eval queries
```

CRM sample repos (`crm-web-ui`, `crm-deals-api`, `crm-billing-service`) and CRM-specific docs/tickets have been **removed** from this workspace.

## Pipeline (run in order)

Requires `GEMINI_API_KEY` in `.env` (see `.env.example`) for document
classification, query routing, and answer synthesis. Embeddings are generated
locally with [Ollama](https://ollama.com) instead of Gemini — start it and pull
the model first:

```bash
ollama serve
ollama pull qwen3-embedding:4b
```

```bash
pip install -r requirements.txt

# 1) Parse OFBiz controller/service XML → structured code index (local)
python ingest_code.py

# 2) Classify docs + Jira → poc_data/hygiene/kept.json
python ingest.py

# 3) Knowledge graph
python build_graph.py

# 4) Vector store (new collection: ofbiz_knowledge_base)
# WARNING: if the collection was built with Gemini embeddings, a one-time
# --reset is required because Ollama vectors have different dimensions.
python build_chroma.py --reset

# 5) Ask questions / run golden eval
python pipeline.py
python evaluate.py --limit 2
```

### OFBiz code indexing

`ingest_code.py` parses OFBiz controller and service-definition XML locally, so
code indexing does not consume Gemini quota. It balances results across source
files and defaults to 600 routes and 600 services per repository. Adjust
`CODE_INDEX_MAX_ROUTES_PER_REPO` and `CODE_INDEX_MAX_SERVICES_PER_REPO`, or pass
`--max-routes` and `--max-services`, to change the index size.

## Golden evaluation

The source-grounded cases in
[poc_data/golden_eval.json](./poc_data/golden_eval.json) test routing, Chroma
retrieval, graph traversal, loaded source files, required answer terms, and
LLM-judged faithfulness/coverage. Run the full set with `python evaluate.py`,
or use `--limit N` and `--top-k N` for a smaller diagnostic run. Evaluation
reports are saved under `poc_data/eval_runs/<timestamp>/`.