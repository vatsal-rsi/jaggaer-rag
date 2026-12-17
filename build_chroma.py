import json
import re
import time
from pathlib import Path
import chromadb
from google import genai
from google.genai import types
from dotenv import load_dotenv
import os

ROOT = Path(__file__).resolve().parent

# --- Configuration ---
CLEANED_DOCS_FILE = Path("poc_data/hygiene/kept.json")
CODE_INDEX_FILE = Path("poc_data/code_index.json")
CHROMA_DIR = "poc_data/chroma_db"
COLLECTION_NAME = "crm_knowledge_base"
EMBED_MODEL = "gemini-embedding-001"

load_dotenv(ROOT / ".env")
api_key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
if not api_key:
    raise SystemExit("Set GEMINI_API_KEY in .env (GOOGLE_API_KEY is also accepted).")
client = genai.Client(api_key=api_key)


def normalize_endpoint(raw: str) -> str:
    """Matches build_graph.py so API source_id aligns character-for-character with graph node IDs."""
    text = raw.strip()
    text = re.sub(r"\$\{[^}]+\}", "{param}", text)
    text = re.sub(r"\{[^}]+\}", "{param}", text)
    text = re.sub(r":[a-zA-Z0-9_]+", "{param}", text)
    return text.rstrip("/")


def embed_text(text: str, max_retries: int = 3) -> list[float]:
    """Generates a retrieval embedding with basic retry for API rate limits."""
    for attempt in range(1, max_retries + 1):
        try:
            resp = client.models.embed_content(
                model=EMBED_MODEL,
                contents=text,
                config=types.EmbedContentConfig(task_type="RETRIEVAL_DOCUMENT"),
            )
            return resp.embeddings[0].values
        except Exception as e:
            if attempt == max_retries:
                raise
            wait = 4 * attempt
            print(f"  [RETRY {attempt}/{max_retries}] Embedding error: {e}. Waiting {wait}s...")
            time.sleep(wait)


def build_doc_records(docs: list[dict]) -> list[tuple[str, str, dict]]:
    """Prepares (id, text, metadata) tuples for Jira tickets and Confluence/GDrive docs."""
    records = []
    for item in docs:
        if item.get("ingest_decision") == "DROP":
            continue

        artifact_id = item["artifact_id"]
        sub_project = item.get("sub_project", "Unknown")
        artifact_type = item.get("artifact_type", "Doc")
        features = ", ".join(item.get("feature_tags", []))
        refs = ", ".join(item.get("referenced_endpoints_or_prs", []))

        body = item.get("clean_summary", "")
        if item.get("raw_text"):
            body += f"\nDetails: {item['raw_text']}"

        text = (
            f"[{artifact_type} | {artifact_id} | Sub-Project: {sub_project}]\n"
            f"Summary: {body}\n"
            f"Features: {features}\n"
            f"Referenced Endpoints/PRs: {refs}"
        )
        metadata = {
            "source_id": artifact_id,  # Matches G.nodes[artifact_id]
            "source_type": "jira_or_doc",
            "artifact_type": artifact_type,
            "sub_project": sub_project,
            "is_potentially_stale": bool(item.get("is_potentially_stale", False)),
            "relevance_score": int(item.get("relevance_score", 3)),
        }
        records.append((f"doc::{artifact_id}", text, metadata))
    return records


def build_code_records(code_repos: list[dict]) -> list[tuple[str, str, dict]]:
    """Prepares (id, text, metadata) tuples for Repo summaries, UI routes, and API endpoints."""
    records = []
    for repo in code_repos:
        repo_name = repo["repo_name"]
        sub_project = repo.get("sub_project", "Cross_System")

        # 1. High-level Repo Summary
        repo_text = (
            f"[CODE REPO | {repo_name} | Sub-Project: {sub_project}]\n"
            f"Summary: {repo.get('summary', '')}\n"
            f"Referenced Jira IDs: {', '.join(repo.get('referenced_jira_ids', []))}"
        )
        records.append((
            f"code_repo::{repo_name}",
            repo_text,
            {
                "source_id": repo_name,  # Matches G.nodes[repo_name]
                "source_type": "code",
                "artifact_type": "Repository",
                "repo_name": repo_name,
                "file_path": "REPO_ROOT",
                "sub_project": sub_project,
                "is_potentially_stale": False,
            },
        ))

        # 2. UI Routes & Client Validations
        for route in repo.get("ui_routes", []):
            route_node_id = f"UI::{repo_name}::{route['route_path']}"
            text = (
                f"[CODE UI ROUTE | {repo_name} | File: {route['file_path']}]\n"
                f"Route: {route['route_path']} | Component: {route.get('component_name', '')}\n"
                f"Form Fields: {', '.join(route.get('form_fields', []))}\n"
                f"Client Validations: {'; '.join(route.get('client_validations', []))}\n"
                f"Calls APIs: {', '.join(route.get('calls_api', []))}"
            )
            records.append((
                f"code_ui::{route_node_id}",
                text,
                {
                    "source_id": route_node_id,  # Matches G.nodes[route_id]
                    "source_type": "code",
                    "artifact_type": "UI_Route",
                    "repo_name": repo_name,
                    "file_path": route["file_path"],
                    "sub_project": sub_project,
                    "is_potentially_stale": False,
                },
            ))

        # 3. Backend API Endpoints & Business Rules
        for ep in repo.get("api_endpoints", []):
            ep_node_id = normalize_endpoint(f"{ep['method'].upper()} {ep['path']}")
            text = (
                f"[CODE API ENDPOINT | {repo_name} | File: {ep['file_path']}]\n"
                f"Endpoint: {ep_node_id} | Handler: {ep.get('handler_name', '')}\n"
                f"Business Rules: {'; '.join(ep.get('business_rules', []))}\n"
                f"Status Codes: {ep.get('status_codes', [])}\n"
                f"Downstream Service Calls: {', '.join(ep.get('downstream_calls', []))}"
            )
            records.append((
                f"code_api::{repo_name}::{ep_node_id}",
                text,
                {
                    "source_id": ep_node_id,  # Matches G.nodes[ep_node]
                    "source_type": "code",
                    "artifact_type": "API_Endpoint",
                    "repo_name": repo_name,
                    "file_path": ep["file_path"],
                    "sub_project": sub_project,
                    "is_potentially_stale": False,
                },
            ))
    return records


def main():
    docs = json.loads(CLEANED_DOCS_FILE.read_text(encoding="utf-8"))
    code_repos = json.loads(CODE_INDEX_FILE.read_text(encoding="utf-8"))

    all_records = build_doc_records(docs) + build_code_records(code_repos)
    print(f"[INFO] Preparing to embed {len(all_records)} total records into ChromaDB...")

    chroma_client = chromadb.PersistentClient(path=CHROMA_DIR)
    try:
        chroma_client.delete_collection(name=COLLECTION_NAME)
    except Exception:
        pass
    collection = chroma_client.create_collection(name=COLLECTION_NAME)

    for idx, (rec_id, text, metadata) in enumerate(all_records, start=1):
        vector = embed_text(text)
        collection.upsert(
            ids=[rec_id],
            embeddings=[vector],
            documents=[text],
            metadatas=[metadata],
        )
        print(f"  [{idx}/{len(all_records)}] Embedded: {rec_id} -> source_id={metadata['source_id']}")

    print(f"\n[DONE] ChromaDB ready at '{CHROMA_DIR}' with {collection.count()} vectors.")


if __name__ == "__main__":
    main()