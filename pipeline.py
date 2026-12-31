import json
import os
import re
from pathlib import Path
from typing import Optional

import chromadb
import networkx as nx
from google import genai
from google.genai import types
from dotenv import load_dotenv

from ollama_embeddings import OLLAMA_EMBED_MODEL, embed_texts

ROOT = Path(__file__).resolve().parent
load_dotenv(ROOT / ".env")

# --- Configuration ---
GRAPH_FILE = ROOT / "poc_data" / "graph.json"
REPOS_DIR = ROOT / "poc_data" / "repos"
CHROMA_DIR = str(ROOT / "poc_data" / "chroma_db")
COLLECTION_NAME = "ofbiz_knowledge_base"
DEFAULT_TOP_K = int(os.environ.get("RAG_TOP_K", "5"))
GRAPH_HOPS = int(os.environ.get("RAG_GRAPH_HOPS", "1"))
MAX_GRAPH_NODES = int(os.environ.get("RAG_MAX_GRAPH_NODES", "40"))
MAX_RAW_FILES = int(os.environ.get("RAG_MAX_RAW_FILES", "6"))
MAX_RAW_CHARS_PER_FILE = int(os.environ.get("RAG_MAX_RAW_CHARS_PER_FILE", "12000"))
MAX_TOTAL_RAW_CHARS = int(os.environ.get("RAG_MAX_TOTAL_RAW_CHARS", "60000"))
TRAVERSABLE_RELATIONS = {"CALLS", "REFERENCES", "IMPLEMENTS", "DEFINES"}
HUB_NODE_TYPES = {"Feature", "Repository", "SubProject"}

SUB_PROJECT_HINTS = {
    "Framework": (
        "entity engine",
        "framework/",
        "rest api",
        "rest-api",
        "webtools",
    ),
    "Applications": (
        "order manager",
        "ordermgr",
        "accounting",
        "manufacturing",
        "workeffort",
    ),
    "Plugins": (
        "ecommerce",
        "project manager",
        "projectmgr",
        "assetmaint",
        "example plugin",
    ),
    "Cross_Component": (
        "static ofbiz website",
        "ofbiz website page",
        "ofbiz-site",
        "ofbiz-tools",
    ),
}

ROUTER_MODEL = "gemini-3.5-flash-lite"
SYNTHESIS_MODEL = "gemini-3.5-flash-lite"
EMBED_MODEL = OLLAMA_EMBED_MODEL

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
collection_metadata = collection.metadata or {}
if (
    collection_metadata.get("embedding_provider") != "ollama"
    or collection_metadata.get("embedding_model") != EMBED_MODEL
):
    raise SystemExit(
        f"Chroma collection '{COLLECTION_NAME}' was embedded with a different or "
        f"unknown embedding model (metadata: {collection_metadata}), so local Ollama "
        f"'{EMBED_MODEL}' query vectors cannot be compared against it. Rebuild with "
        "`python build_chroma.py --reset`."
    )

ROUTER_PROMPT = """
You are a Query Router for an Apache OFBiz Software Intelligence system covering several repositories.
Given the user's request, identify the relevant sub-projects and produce an optimized search query.

Available sub_projects: ["Framework", "Applications", "Themes", "Plugins", "Cross_Component"]

Return ONLY valid JSON:
{{
  "intent": "UI_FLOW | TEST_CASES | BOTH | CODE_EXPLANATION | ARCHITECTURE",
  "target_sub_projects": ["..."],
  "search_query": "Concise technical search query (entity, service, screen, controller, application name)"
}}

USER QUERY:
{user_query}
"""

SYNTHESIS_PROMPT = """
You are a Principal Engineer & QA Architect for Apache OFBiz.
Answer the user request using strictly the provided Live Code Context and Documentation/Jira Context.

STRICT GROUNDING & CONFLICT RULES:
1. **Code Wins Over Stale Docs:** If documentation contradicts the Live Code Context, follow the code and note discrepancies.
2. **Zero Hallucination:** Only include screens, services, entities, controller request-maps, and files explicitly present in context. If a feature is not in the sampled code, say so and do not invent paths.
3. **Monorepo awareness:** Distinguish framework/ (engine) vs applications/ (business components) vs themes/.
4. **Mandatory Citations:** Cite with `[ofbiz-framework/relative/path]` or `[Doc Name]`.

When the user asks for UI flows and test cases, use this format:
### 1. End-to-End Flow
- Mermaid `flowchart TD` where applicable (screen -> event/service -> entity).
- Numbered steps with citations.

### 2. Spec vs. Code Discrepancies (if any)

### 3. Test Case Suite (when requested)
Group: Happy Path, Validation & Negative, Integration. Include TC_ID, Priority, Preconditions, Given/When/Then, Expected Result, Source_Citations.

For architecture or code-explanation questions, use clear sections instead of forcing test cases.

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
    routing = json.loads(resp.text)
    target_sub_projects = routing.get("target_sub_projects", [])
    query_folded = user_query.casefold()
    for sub_project, hints in SUB_PROJECT_HINTS.items():
        if any(hint in query_folded for hint in hints) and sub_project not in target_sub_projects:
            target_sub_projects.append(sub_project)
    routing["target_sub_projects"] = target_sub_projects

    optimized = str(routing.get("search_query") or "").strip()
    routing["search_query"] = (
        f"{user_query}\nTechnical search terms: {optimized}" if optimized else user_query
    )
    return routing


def embed_query(text: str) -> list[float]:
    return embed_texts([text])[0]


def related_nodes(node_id: str) -> list[str]:
    """Returns evidence-bearing neighbors without traversing broad containment hubs."""
    neighbors = []
    for neighbor in G.successors(node_id):
        relation = G.edges[node_id, neighbor].get("relation")
        if relation in TRAVERSABLE_RELATIONS:
            neighbors.append(neighbor)
    for neighbor in G.predecessors(node_id):
        relation = G.edges[neighbor, node_id].get("relation")
        if relation in TRAVERSABLE_RELATIONS:
            neighbors.append(neighbor)
    return sorted(set(neighbors))


def xml_element_excerpt(text: str, tag: str, attribute: str, value: str) -> Optional[str]:
    opening = re.search(
        rf"<{tag}\b(?=[^>]*\b{attribute}=[\"']{re.escape(value)}[\"'])[^>]*>",
        text,
        re.IGNORECASE,
    )
    if not opening:
        return None
    if opening.group(0).rstrip().endswith("/>"):
        return opening.group(0)
    closing = re.search(rf"</{tag}\s*>", text[opening.end():], re.IGNORECASE)
    if not closing:
        return opening.group(0)
    end = opening.end() + closing.end()
    return text[opening.start():end]


def source_excerpt(node_id: str, attrs: dict, text: str) -> str:
    """Extracts the route/service XML element instead of sending an entire source file."""
    node_type = attrs.get("node_type")
    excerpt = None
    if node_type == "UI_Route":
        route_path = node_id.split("::", 2)[-1]
        marker = "/control/"
        if marker in route_path:
            excerpt = xml_element_excerpt(text, "request-map", "uri", route_path.split(marker, 1)[1])
    elif node_type == "API_Endpoint" and node_id.startswith("SERVICE "):
        excerpt = xml_element_excerpt(text, "service", "name", node_id.removeprefix("SERVICE "))

    if excerpt is None:
        excerpt = text[:MAX_RAW_CHARS_PER_FILE]
    return excerpt[:MAX_RAW_CHARS_PER_FILE]


def expand_graph(seed_source_ids: list[str]) -> list[str]:
    """Expands only semantic relations and never fans out through repository hubs."""
    seeds = [source_id for source_id in seed_source_ids if G.has_node(source_id)]
    visited = set(seeds)
    frontier = seeds

    for _ in range(GRAPH_HOPS):
        next_frontier = []
        for node_id in frontier:
            if G.nodes[node_id].get("node_type") in HUB_NODE_TYPES:
                continue
            for neighbor in related_nodes(node_id):
                if neighbor in visited:
                    continue
                visited.add(neighbor)
                next_frontier.append(neighbor)
                if len(visited) >= MAX_GRAPH_NODES:
                    return sorted(visited)
        frontier = next_frontier
        if not frontier:
            break
    return sorted(visited)


def retrieve_and_expand(user_query: str, top_k: int = DEFAULT_TOP_K) -> dict:
    """Runs routed vector search, bounded graph expansion, and targeted source loading."""
    routing = route_query(user_query)
    q_vec = embed_query(routing["search_query"])

    # Scope by sub-project unless the router requests cross-component retrieval.
    target_subs = routing.get("target_sub_projects", [])
    where_filter = None
    if target_subs and "Cross_Component" not in target_subs:
        where_filter = {"sub_project": {"$in": target_subs + ["Cross_Component"]}}

    results = collection.query(
        query_embeddings=[q_vec],
        n_results=top_k,
        where=where_filter,
    )

    seed_source_ids = []
    chroma_docs = []
    for doc_text, meta in zip(results["documents"][0], results["metadatas"][0]):
        sid = meta.get("source_id")
        if sid and sid not in seed_source_ids:
            seed_source_ids.append(sid)
        chroma_docs.append((sid, meta, doc_text))

    visited = expand_graph(seed_source_ids)

    # Separate assembled context into Live Code vs. Docs/Jira
    code_lines = []
    doc_lines = []
    loaded_files = set()

    # Prefer source files belonging to vector seeds, then direct graph neighbors.
    ordered_nodes = list(dict.fromkeys(seed_source_ids + visited))
    total_raw_chars = 0
    for node_id in ordered_nodes:
        if not G.has_node(node_id):
            continue
        attrs = G.nodes[node_id]
        ntype = attrs.get("node_type", "")

        if attrs.get("source_type") == "code" or ntype in {"UI_Route", "API_Endpoint"}:
            edges_out = [
                f"--{G.edges[node_id, nb].get('relation')}--> {nb}"
                for nb in G.successors(node_id)
                if G.nodes[nb].get("node_type") != "SubProject"
            ]
            code_lines.append(f"[GRAPH NODE: {node_id} ({ntype})] Attrs: {attrs} | Outgoing: {edges_out}")

            # Load only the relevant XML element (or a bounded static-file excerpt).
            repo, fpath = attrs.get("repo"), attrs.get("file_path")
            can_load = (
                repo
                and fpath
                and (repo, fpath) not in loaded_files
                and len(loaded_files) < MAX_RAW_FILES
                and total_raw_chars < MAX_TOTAL_RAW_CHARS
            )
            if can_load:
                full_path = REPOS_DIR / repo / fpath
                if full_path.exists():
                    loaded_files.add((repo, fpath))
                    raw_code = full_path.read_text(encoding="utf-8", errors="ignore")
                    excerpt = source_excerpt(node_id, attrs, raw_code)
                    remaining = MAX_TOTAL_RAW_CHARS - total_raw_chars
                    excerpt = excerpt[:remaining]
                    total_raw_chars += len(excerpt)
                    code_lines.append(
                        f"\n=== SOURCE EXCERPT: {repo}/{fpath} ===\n{excerpt}\n"
                    )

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
        "context_characters": {
            "code": sum(len(line) for line in code_lines),
            "docs": sum(len(line) for line in doc_lines),
            "raw_source": total_raw_chars,
        },
    }


def run_pipeline(user_query: str, top_k: int = DEFAULT_TOP_K) -> dict:
    ctx = retrieve_and_expand(user_query, top_k=top_k)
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
        "Explain how the OFBiz entity engine is organized under framework/entity.",
        "Where are order management services defined in applications/order?",
        "What REST API documentation exists under framework/rest-api?",
    ]

    for i, q in enumerate(test_queries, start=1):
        print("=" * 80)
        print(f"TEST QUERY {i}: {q}")
        result = run_pipeline(q)
        print(f"Routing: {result['routing']}")
        print(f"Raw Code Files Loaded: {result['raw_files_loaded']}")
        print("-" * 80)
        print(result["answer"])