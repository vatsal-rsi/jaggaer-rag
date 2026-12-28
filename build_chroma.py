import argparse
import json
import os
import re
import time
from pathlib import Path

import chromadb
from dotenv import load_dotenv
from google import genai
from google.genai import types

ROOT = Path(__file__).resolve().parent

# --- Configuration ---
CLEANED_DOCS_FILE = Path("poc_data/hygiene/kept.json")
CODE_INDEX_FILE = Path("poc_data/code_index.json")
CHROMA_DIR = "poc_data/chroma_db"
COLLECTION_NAME = "ofbiz_knowledge_base"
EMBED_MODEL = "gemini-embedding-001"
DEFAULT_BATCH_SIZE = int(os.environ.get("EMBED_BATCH_SIZE", "16"))
MIN_REQUEST_INTERVAL_SECONDS = float(os.environ.get("EMBED_REQUEST_INTERVAL_SECONDS", "1.0"))
MAX_QUOTA_WAIT_SECONDS = float(os.environ.get("EMBED_MAX_QUOTA_WAIT_SECONDS", "180"))
_next_request_at = 0.0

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


def retry_delay_seconds(exc: Exception, attempt: int) -> float:
    message = str(exc)
    match = re.search(
        r"retry in ([0-9]+(?:\.[0-9]+)?)([smh])",
        message,
        re.IGNORECASE,
    )
    if not match:
        match = re.search(
            r"retryDelay['\"]?\s*:\s*'([0-9]+(?:\.[0-9]+)?)([smh])",
            message,
            re.IGNORECASE,
        )
    if not match:
        return float(4 * attempt)
    value = float(match.group(1))
    multiplier = {"s": 1, "m": 60, "h": 3600}[match.group(2).lower()]
    return value * multiplier + 1


def wait_for_request_slot() -> None:
    global _next_request_at
    delay = _next_request_at - time.monotonic()
    if delay > 0:
        time.sleep(delay)
    _next_request_at = time.monotonic() + MIN_REQUEST_INTERVAL_SECONDS


def embed_texts(texts: list[str], max_retries: int = 3) -> list[list[float]]:
    """Embeds a batch while respecting API rate-limit retry guidance."""
    for attempt in range(1, max_retries + 1):
        try:
            wait_for_request_slot()
            resp = client.models.embed_content(
                model=EMBED_MODEL,
                contents=texts,
                config=types.EmbedContentConfig(task_type="RETRIEVAL_DOCUMENT"),
            )
            vectors = [embedding.values for embedding in resp.embeddings]
            if len(vectors) != len(texts):
                raise RuntimeError(
                    f"Embedding API returned {len(vectors)} vectors for {len(texts)} texts"
                )
            return vectors
        except Exception as e:
            if attempt == max_retries:
                raise
            wait = retry_delay_seconds(e, attempt)
            if wait > MAX_QUOTA_WAIT_SECONDS:
                raise RuntimeError(
                    f"Embedding quota will not recover within "
                    f"{MAX_QUOTA_WAIT_SECONDS:.0f}s; update the API key or retry later. "
                    f"Provider error: {e}"
                ) from e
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


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Embed hygiene and code records into a resumable Chroma collection."
    )
    parser.add_argument(
        "--batch-size",
        type=int,
        default=DEFAULT_BATCH_SIZE,
        help=f"Texts per embedding request (default: {DEFAULT_BATCH_SIZE}).",
    )
    parser.add_argument(
        "--reset",
        action="store_true",
        help="Delete the existing collection and rebuild every vector.",
    )
    return parser.parse_args()


def main():
    args = parse_args()
    if args.batch_size < 1:
        raise SystemExit("--batch-size must be at least 1")

    docs = json.loads(CLEANED_DOCS_FILE.read_text(encoding="utf-8"))
    code_repos = json.loads(CODE_INDEX_FILE.read_text(encoding="utf-8"))

    all_records = build_doc_records(docs) + build_code_records(code_repos)
    print(f"[INFO] Preparing to embed {len(all_records)} total records into ChromaDB...")
    expected_ids = [record[0] for record in all_records]
    if len(expected_ids) != len(set(expected_ids)):
        raise SystemExit("Generated record IDs are not unique")

    chroma_client = chromadb.PersistentClient(path=CHROMA_DIR)
    if args.reset:
        try:
            chroma_client.delete_collection(name=COLLECTION_NAME)
        except Exception:
            pass
    collection = chroma_client.get_or_create_collection(name=COLLECTION_NAME)

    stored = collection.get(include=["documents", "metadatas"])
    existing = {
        rec_id: (document, metadata)
        for rec_id, document, metadata in zip(
            stored["ids"],
            stored["documents"],
            stored["metadatas"],
        )
    }
    expected_id_set = set(expected_ids)
    stale_ids = set(existing) - expected_id_set
    if stale_ids:
        print(
            f"[WARN] Collection contains {len(stale_ids)} records not present in "
            "the current inputs; they are left untouched."
        )

    pending = [
        record
        for record in all_records
        if existing.get(record[0]) != (record[1], record[2])
    ]
    current = len(all_records) - len(pending)
    print(
        f"[INFO] Resuming with {current} current records and "
        f"{len(pending)} records pending."
    )

    for offset in range(0, len(pending), args.batch_size):
        batch = pending[offset:offset + args.batch_size]
        vectors = embed_texts([text for _, text, _ in batch])
        collection.upsert(
            ids=[rec_id for rec_id, _, _ in batch],
            embeddings=vectors,
            documents=[text for _, text, _ in batch],
            metadatas=[metadata for _, _, metadata in batch],
        )
        completed = current + offset + len(batch)
        print(
            f"  [{completed}/{len(all_records)}] Embedded batch of {len(batch)}: "
            f"{batch[0][0]} ... {batch[-1][0]}"
        )

    final_ids = set(collection.get()["ids"])
    missing = expected_id_set - final_ids
    if missing:
        raise RuntimeError(f"Chroma collection is missing {len(missing)} expected records")
    print(
        f"\n[DONE] ChromaDB ready at '{CHROMA_DIR}' with "
        f"{len(expected_id_set)} current-input vectors "
        f"({collection.count()} total stored)."
    )


if __name__ == "__main__":
    main()