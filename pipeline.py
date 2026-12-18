import json
from pathlib import Path
import chromadb
import networkx as nx
from google import genai
from google.genai import types
from dotenv import load_dotenv
import os

ROOT = Path(__file__).resolve().parent

# --- Configuration ---
GRAPH_FILE = Path("poc_data/graph.json")
REPOS_DIR = Path("poc_data/repos")
CHROMA_DIR = "poc_data/chroma_db"
COLLECTION_NAME = "crm_knowledge_base"

# gemini-3.5-flash / 3.6-flash free-tier daily quota is exhausted for this key.
ROUTER_MODEL = "gemini-3.5-flash-lite"
SYNTHESIS_MODEL = "gemini-3.5-flash-lite"
# ROUTER_MODEL = "gemini-3.1-flash-lite"
# SYNTHESIS_MODEL = "gemini-3.1-flash-lite"
EMBED_MODEL = "gemini-embedding-001"

load_dotenv(ROOT / ".env")
api_key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
if not api_key:
    raise SystemExit("Set GEMINI_API_KEY in .env (GOOGLE_API_KEY is also accepted).")
client = genai.Client(
    api_key=api_key,
    http_options=types.HttpOptions(timeout=180_000),
)

# Load Graph & ChromaDB once
G = nx.node_link_graph(json.loads(GRAPH_FILE.read_text(encoding="utf-8")))
chroma_client = chromadb.PersistentClient(path=CHROMA_DIR)
collection = chroma_client.get_collection(name=COLLECTION_NAME)

ROUTER_PROMPT = """
You are a Query Router for a multi-module CRM Software Intelligence system.
Given the user's request, identify the relevant sub-projects and produce an optimized search query.

Available sub_projects: ["Web_UI", "Leads_Deals", "Billing", "Email_Campaigns", "Cross_System"]

Return ONLY valid JSON:
{{
  "intent": "UI_FLOW | TEST_CASES | BOTH | CODE_EXPLANATION",
  "target_sub_projects": ["..."],
  "search_query": "Concise technical + business search query"
}}

USER QUERY:
{user_query}
"""

SYNTHESIS_PROMPT = """
You are a Principal QA Architect & Systems Analyst for a multi-module CRM platform.
Generate an accurate **UI Flow** and comprehensive **Test Cases** based strictly on the provided Live Code Context and Documentation/Jira Context.

STRICT GROUNDING & CONFLICT RULES:
1. **Code Wins Over Stale Docs:** If a Jira ticket or Confluence doc contradicts the Live Code Context, follow the Live Code Context and add a "Spec vs. Code Discrepancies" section citing both sources.
2. **Zero Hallucination:** Only include UI screens, buttons, fields, and API endpoints explicitly present in the provided context. If the requested feature does not exist in code (e.g., only mentioned in meeting notes or Won't Fix tickets), explicitly state that it is NOT implemented and do not invent a UI flow.
3. **Edge Cases from History:** Include negative/boundary test cases from both code validations and historical Bug tickets.
4. **Mandatory Citations:** Cite every flow step and test case with `[repo/file]` or `[Jira-ID / Doc Name]`.

OUTPUT FORMAT:
### 1. End-to-End UI & System Flow
- Provide a Mermaid `flowchart TD` diagram (UI -> User Actions -> API/Cross-Service Calls -> Final States).
- Provide a numbered step-by-step state transition breakdown with citations.

### 2. Spec vs. Code Discrepancies (if any)
- Bullet list of outdated Jira/Confluence rules overridden by live code.

### 3. Test Case Suite
Group into: **Happy Path**, **Validation & Negative Paths**, **Cross-System / Integration Edge Cases**, and **Historical Bug Regressions**.
For each test case include: `TC_ID`, `Title`, `Priority (P0/P1/P2)`, `Preconditions`, `Steps (Given/When/Then)`, `Expected UI & Backend Result`, and `Source_Citations`.

---
LIVE CODE CONTEXT (Graph-Verified + Source Files):
{code_context}

---
DOCS & JIRA CONTEXT (ChromaDB + Graph Neighbors):
{doc_context}

---
USER REQUEST:
{user_query}
"""


def route_query(user_query: str) -> dict:
    resp = client.models.generate_content(
        model=ROUTER_MODEL,
        contents=ROUTER_PROMPT.format(user_query=user_query),
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            temperature=0.0,
        ),
    )
    return json.loads(resp.text)


def embed_query(text: str) -> list[float]:
    resp = client.models.embed_content(
        model=EMBED_MODEL,
        contents=text,
        config=types.EmbedContentConfig(task_type="RETRIEVAL_QUERY"),
    )
    return resp.embeddings[0].values


def retrieve_and_expand(user_query: str, top_k: int = 8) -> dict:
    """Runs routed vector search + 2-hop NetworkX expansion + targeted raw file loading."""
    routing = route_query(user_query)
    q_vec = embed_query(routing["search_query"])

    # Scope by sub_project unless Cross_System or empty
    target_subs = routing.get("target_sub_projects", [])
    where_filter = None
    if target_subs and "Cross_System" not in target_subs:
        where_filter = {"sub_project": {"$in": target_subs + ["Cross_System"]}}

    results = collection.query(
        query_embeddings=[q_vec],
        n_results=top_k,
        where=where_filter,
    )

    seed_source_ids = []
    chroma_docs = []
    for doc_text, meta in zip(results["documents"][0], results["metadatas"][0]):
        sid = meta.get("source_id")
        if sid:
            seed_source_ids.append(sid)
        chroma_docs.append((sid, meta, doc_text))

    # 2-hop undirected traversal from Chroma seed nodes (skip broad SubProject hub nodes)
    visited = set()
    frontier = set(sid for sid in seed_source_ids if G.has_node(sid))
    for _ in range(2):
        next_frontier = set()
        for node in frontier:
            if node in visited:
                continue
            visited.add(node)
            if G.nodes[node].get("node_type") == "SubProject":
                continue
            neighbors = set(G.successors(node)) | set(G.predecessors(node))
            for nb in neighbors:
                if nb not in visited and G.nodes[nb].get("node_type") != "SubProject":
                    next_frontier.add(nb)
        frontier = next_frontier
    visited |= frontier

    # Separate assembled context into Live Code vs. Docs/Jira
    code_lines = []
    doc_lines = []
    loaded_files = set()

    # 1. Add Graph-expanded nodes & load targeted raw source files
    for node_id in sorted(visited):
        attrs = G.nodes[node_id]
        ntype = attrs.get("node_type", "")

        if attrs.get("source_type") == "code" or ntype in {"UI_Route", "API_Endpoint"}:
            edges_out = [
                f"--{G.edges[node_id, nb].get('relation')}--> {nb}"
                for nb in G.successors(node_id)
                if G.nodes[nb].get("node_type") != "SubProject"
            ]
            code_lines.append(f"[GRAPH NODE: {node_id} ({ntype})] Attrs: {attrs} | Outgoing: {edges_out}")

            # Load raw source file if available on disk
            repo, fpath = attrs.get("repo"), attrs.get("file_path")
            if repo and fpath and (repo, fpath) not in loaded_files:
                full_path = REPOS_DIR / repo / fpath
                if full_path.exists():
                    loaded_files.add((repo, fpath))
                    raw_code = full_path.read_text(encoding="utf-8", errors="ignore")
                    code_lines.append(f"\n=== RAW FILE: {repo}/{fpath} ===\n{raw_code}\n")

        elif attrs.get("source_type") == "jira_or_doc":
            stale_flag = " [POTENTIALLY STALE]" if attrs.get("is_potentially_stale") else ""
            doc_lines.append(
                f"[{node_id} | {ntype}{stale_flag}] {attrs.get('summary', '')}"
            )

    # 2. Append ChromaDB retrieved chunks for full detail
    for sid, meta, doc_text in chroma_docs:
        if meta.get("source_type") == "code":
            code_lines.append(f"[VECTOR HIT: {sid}]\n{doc_text}")
        else:
            stale_flag = " [POTENTIALLY STALE]" if meta.get("is_potentially_stale") else ""
            doc_lines.append(f"[VECTOR HIT: {sid}{stale_flag}]\n{doc_text}")

    return {
        "routing": routing,
        "seed_source_ids": seed_source_ids,
        "graph_nodes_visited": sorted(visited),
        "raw_files_loaded": [f"{r}/{f}" for r, f in sorted(loaded_files)],
        "code_context": "\n\n".join(code_lines) or "NOT_FOUND_IN_CODE",
        "doc_context": "\n\n".join(doc_lines) or "NO_RELEVANT_DOCS",
    }


def run_pipeline(user_query: str) -> dict:
    ctx = retrieve_and_expand(user_query)
    prompt = SYNTHESIS_PROMPT.format(
        code_context=ctx["code_context"],
        doc_context=ctx["doc_context"],
        user_query=user_query,
    )
    resp = client.models.generate_content(
        model=SYNTHESIS_MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(temperature=0.1),
    )
    ctx["answer"] = resp.text
    return ctx


if __name__ == "__main__":
    test_queries = [
        "Generate the end-to-end UI flow and test cases for Enterprise Lead-to-Deal Conversion with Auto-Invoice.",
        "What invoice status is set when an Enterprise deal over $50,000 is converted with Auto-Invoice enabled?",
        "Generate the UI flow and test cases for AI Lead Scoring.",
    ]

    for i, q in enumerate(test_queries, start=1):
        print("=" * 80)
        print(f"TEST QUERY {i}: {q}")
        result = run_pipeline(q)
        print(f"Routing: {result['routing']}")
        print(f"Raw Code Files Loaded: {result['raw_files_loaded']}")
        print("-" * 80)
        print(result["answer"])