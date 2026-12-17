import json
import re
from pathlib import Path
import networkx as nx

# --- Configuration ---
CLEANED_DOCS_FILE = Path("poc_data/hygiene/kept.json")
CODE_INDEX_FILE = Path("poc_data/code_index.json")
GRAPH_OUTPUT_FILE = Path("poc_data/graph.json")


def normalize_endpoint(raw: str) -> str:
    """Normalizes URL path params (e.g., :id, {lead_id}, ${id}) to {param} so cross-repo edges connect."""
    text = raw.strip()
    text = re.sub(r"\$\{[^}]+\}", "{param}", text)
    text = re.sub(r"\{[^}]+\}", "{param}", text)
    text = re.sub(r":[a-zA-Z0-9_]+", "{param}", text)
    return text.rstrip("/")


def add_docs_to_graph(G: nx.DiGraph, docs: list[dict]) -> None:
    """Adds Jira tickets, Confluence pages, and GDrive docs to the graph."""
    for item in docs:
        if item.get("ingest_decision") == "DROP":
            continue

        artifact_id = item["artifact_id"]
        sub_project = item.get("sub_project", "Unknown")

        G.add_node(
            artifact_id,
            node_type=item.get("artifact_type", "Doc"),
            source_type="jira_or_doc",
            sub_project=sub_project,
            is_potentially_stale=bool(item.get("is_potentially_stale", False)),
            relevance_score=int(item.get("relevance_score", 3)),
            summary=item.get("clean_summary", ""),
        )

        # Link to Sub-Project
        G.add_node(sub_project, node_type="SubProject")
        G.add_edge(artifact_id, sub_project, relation="BELONGS_TO")

        # Link to Feature Tags
        for tag in item.get("feature_tags", []):
            feature_node = f"FEATURE::{tag}"
            G.add_node(feature_node, node_type="Feature", label=tag)
            G.add_edge(artifact_id, feature_node, relation="DEFINES")

        # Link to Referenced Endpoints or PRs
        for ref in item.get("referenced_endpoints_or_prs", []):
            norm_ref = normalize_endpoint(ref)
            if not G.has_node(norm_ref):
                G.add_node(norm_ref, node_type="Referenced_Artifact")
            G.add_edge(artifact_id, norm_ref, relation="REFERENCES")


def add_code_to_graph(G: nx.DiGraph, code_repos: list[dict]) -> None:
    """Adds Repositories, UI Routes, API Endpoints, and cross-service call chains."""
    for repo in code_repos:
        repo_name = repo["repo_name"]
        sub_project = repo.get("sub_project", "Cross_System")

        # Repository Node
        G.add_node(
            repo_name,
            node_type="Repository",
            source_type="code",
            sub_project=sub_project,
            summary=repo.get("summary", ""),
        )
        G.add_node(sub_project, node_type="SubProject")
        G.add_edge(repo_name, sub_project, relation="BELONGS_TO")

        # Link Repo -> Jira Tickets mentioned in comments/PRs
        for jira_id in repo.get("referenced_jira_ids", []):
            if not G.has_node(jira_id):
                G.add_node(jira_id, node_type="Jira_Ref_Only")
            G.add_edge(repo_name, jira_id, relation="IMPLEMENTS")

        # UI Route Nodes & Outbound API Calls
        for route in repo.get("ui_routes", []):
            route_id = f"UI::{repo_name}::{route['route_path']}"
            G.add_node(
                route_id,
                node_type="UI_Route",
                source_type="code",
                repo=repo_name,
                file_path=route["file_path"],
                component=route.get("component_name", ""),
                form_fields=route.get("form_fields", []),
                client_validations=route.get("client_validations", []),
            )
            G.add_edge(repo_name, route_id, relation="CONTAINS")
            G.add_edge(route_id, sub_project, relation="BELONGS_TO")

            for api_call in route.get("calls_api", []):
                target_ep = normalize_endpoint(api_call)
                if not G.has_node(target_ep):
                    G.add_node(target_ep, node_type="API_Endpoint")
                G.add_edge(route_id, target_ep, relation="CALLS")

        # Backend API Endpoint Nodes & Downstream Service Calls
        for ep in repo.get("api_endpoints", []):
            ep_node = normalize_endpoint(f"{ep['method'].upper()} {ep['path']}")
            G.add_node(
                ep_node,
                node_type="API_Endpoint",
                source_type="code",
                repo=repo_name,
                file_path=ep["file_path"],
                handler=ep.get("handler_name", ""),
                business_rules=ep.get("business_rules", []),
                status_codes=ep.get("status_codes", []),
            )
            G.add_edge(repo_name, ep_node, relation="CONTAINS")
            G.add_edge(ep_node, sub_project, relation="BELONGS_TO")

            for downstream in ep.get("downstream_calls", []):
                target_ep = normalize_endpoint(downstream)
                if not G.has_node(target_ep):
                    G.add_node(target_ep, node_type="API_Endpoint")
                G.add_edge(ep_node, target_ep, relation="CALLS")


def main():
    docs = json.loads(CLEANED_DOCS_FILE.read_text(encoding="utf-8"))
    code_repos = json.loads(CODE_INDEX_FILE.read_text(encoding="utf-8"))

    G = nx.DiGraph()
    add_docs_to_graph(G, docs)
    add_code_to_graph(G, code_repos)

    # Persist Graph as JSON
    GRAPH_OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    graph_data = nx.node_link_data(G)
    GRAPH_OUTPUT_FILE.write_text(json.dumps(graph_data, indent=2), encoding="utf-8")

    # Quick sanity check printout
    call_edges = [(u, v) for u, v, d in G.edges(data=True) if d.get("relation") == "CALLS"]
    impl_edges = [(u, v) for u, v, d in G.edges(data=True) if d.get("relation") == "IMPLEMENTS"]

    print(f"[DONE] Knowledge Graph saved to {GRAPH_OUTPUT_FILE}")
    print(f"  - Total Nodes: {G.number_of_nodes()}")
    print(f"  - Total Edges: {G.number_of_edges()}")
    print(f"  - Cross-System CALLS chains ({len(call_edges)}):")
    for u, v in call_edges:
        print(f"      {u}  --CALLS-->  {v}")
    print(f"  - Code-to-Jira IMPLEMENTS links ({len(impl_edges)}):")
    for u, v in impl_edges[:10]:
        print(f"      {u}  --IMPLEMENTS-->  {v}")


if __name__ == "__main__":
    main()