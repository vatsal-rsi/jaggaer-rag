#!/usr/bin/env python3
"""Hygiene pass over Jira tickets and internal docs.

Classifies each artifact with Prompt 2A on gemini-3.8-flash (JSON schema),
then drops Won't Fix, Duplicate, Cancelled, and low-relevance items.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Literal, Optional

from dotenv import load_dotenv
from google import genai
from google.genai import types
from pydantic import BaseModel, Field, ValidationError

ROOT = Path(__file__).resolve().parent
POC_DATA = ROOT / "poc_data"
JIRA_PATH = POC_DATA / "jira_tickets.json"
DOCS_DIR = POC_DATA / "docs"
DEFAULT_OUTPUT_DIR = POC_DATA / "hygiene"

# DEFAULT_MODEL = "gemini-3.8-flash"
DEFAULT_MODEL = "gemini-3.5-flash-lite"
LOW_RELEVANCE_MAX = 2
DROP_STATUSES = {"won't fix", "duplicate", "cancelled", "canceled"}
MAX_ATTEMPTS = 6
# Free tier allows 15 generate_content calls per minute for gemini-3.5-flash-lite.
MIN_REQUEST_INTERVAL_SECONDS = 4.5
_next_request_at = 0.0

PROMPT_2A = """You are a Data Hygiene & Taxonomy Classifier for an Apache OFBiz knowledge base.
Analyze the following raw artifact (Jira ticket, internal doc, or AsciiDoc excerpt) and return ONLY valid JSON matching the schema below.

Classification Rules:
- Set `ingest_decision` to "DROP" if the Jira status is `Won't Fix`, `Duplicate`, or `Cancelled`, OR if the document is pure meeting chatter with no implemented requirements.
- Set `is_potentially_stale` to true if it describes removed components or conflicts with the current ofbiz-framework tree.
- Assign `sub_project` strictly from: ["Framework", "Applications", "Themes", "Plugins", "Cross_Component", "Unknown"].
- Assign `relevance_score` from 1 (noise) to 5 (authoritative spec or critical bug edge case).

Output JSON Schema:
{
  "artifact_id": "string",
  "ingest_decision": "KEEP | DROP",
  "drop_reason": "string or null",
  "sub_project": "string",
  "feature_tags": ["string"],
  "artifact_type": "Feature_Spec | Bug_Edge_Case | Architecture | QA_Standard | Deprecated",
  "is_potentially_stale": boolean,
  "referenced_endpoints_or_prs": ["string"],
  "relevance_score": integer,
  "clean_summary": "2-sentence factual summary stripping greetings and fluff"
}

RAW ARTIFACT:
{{RAW_ARTIFACT_JSON}}
"""


class HygieneRecord(BaseModel):
    artifact_id: str
    ingest_decision: Literal["KEEP", "DROP"]
    drop_reason: Optional[str] = None
    sub_project: Literal[
        "Framework",
        "Applications",
        "Themes",
        "Plugins",
        "Cross_Component",
        "Unknown",
    ]
    feature_tags: List[str]
    artifact_type: Literal[
        "Feature_Spec",
        "Bug_Edge_Case",
        "Architecture",
        "QA_Standard",
        "Deprecated",
    ]
    is_potentially_stale: bool
    referenced_endpoints_or_prs: List[str]
    relevance_score: int = Field(ge=1, le=5)
    clean_summary: str


@dataclass(frozen=True)
class Artifact:
    artifact_id: str
    source_type: Literal["jira", "doc"]
    source_path: str
    payload: Dict[str, Any]
    jira_status: Optional[str] = None


def normalize_status(status: Optional[str]) -> str:
    if not status:
        return ""
    return status.replace("\u2019", "'").replace("`", "'").strip().casefold()


def load_artifacts() -> list[Artifact]:
    tickets = json.loads(JIRA_PATH.read_text(encoding="utf-8"))
    if not isinstance(tickets, list):
        raise SystemExit(f"{JIRA_PATH} must be a JSON array")

    artifacts: list[Artifact] = []
    for ticket in tickets:
        ticket_id = str(ticket.get("ticket_id") or "").strip()
        if not ticket_id:
            raise SystemExit("Jira ticket missing ticket_id")
        artifacts.append(
            Artifact(
                artifact_id=ticket_id,
                source_type="jira",
                source_path=str(JIRA_PATH.relative_to(ROOT)),
                payload=ticket,
                jira_status=ticket.get("status"),
            )
        )

    if not DOCS_DIR.is_dir():
        raise SystemExit(f"Missing docs directory: {DOCS_DIR}")

    for path in sorted(DOCS_DIR.glob("*.md")):
        artifacts.append(
            Artifact(
                artifact_id=path.stem,
                source_type="doc",
                source_path=str(path.relative_to(ROOT)),
                payload={
                    "artifact_id": path.stem,
                    "source_path": str(path.relative_to(ROOT)),
                    "content": path.read_text(encoding="utf-8"),
                },
            )
        )
    return artifacts


def apply_drop_rules(artifact: Artifact, record: HygieneRecord) -> HygieneRecord:
    """Force DROP for closed-out Jira statuses and low relevance scores."""
    status = normalize_status(artifact.jira_status)
    reasons: list[str] = []

    if status in DROP_STATUSES:
        reasons.append(f"Jira status is {artifact.jira_status}")
    if record.relevance_score <= LOW_RELEVANCE_MAX:
        reasons.append(
            f"low relevance_score {record.relevance_score} (threshold {LOW_RELEVANCE_MAX})"
        )
    if record.ingest_decision == "DROP" and record.drop_reason:
        reasons.append(record.drop_reason)
    elif record.ingest_decision == "DROP":
        reasons.append("classifier marked DROP")

    if not reasons:
        return record.model_copy(update={"artifact_id": artifact.artifact_id})

    deduped: list[str] = []
    for reason in reasons:
        if reason not in deduped:
            deduped.append(reason)

    return record.model_copy(
        update={
            "artifact_id": artifact.artifact_id,
            "ingest_decision": "DROP",
            "drop_reason": "; ".join(deduped),
        }
    )


def retry_delay_seconds(exc: Exception, attempt: int) -> float:
    message = str(exc)
    match = re.search(r"retry in ([0-9]+(?:\.[0-9]+)?)s", message, re.IGNORECASE)
    if match:
        return float(match.group(1)) + 1.0
    match = re.search(r"retryDelay['\"]?\s*[:=]\s*'?([0-9]+)s", message)
    if match:
        return float(match.group(1)) + 1.0
    return float(min(2 ** (attempt - 1), 16))


def is_retryable(exc: Exception) -> bool:
    status = getattr(exc, "code", None) or getattr(exc, "status_code", None)
    if status in {408, 429, 500, 502, 503, 504}:
        return True
    message = str(exc).lower()
    return any(token in message for token in ("429", "503", "unavailable", "timeout", "rate limit"))


def wait_for_request_slot(extra_seconds: float = 0) -> None:
    global _next_request_at
    _next_request_at = max(_next_request_at, time.monotonic() + extra_seconds)
    delay = _next_request_at - time.monotonic()
    if delay > 0:
        time.sleep(delay)
    _next_request_at = time.monotonic() + MIN_REQUEST_INTERVAL_SECONDS


def classify(client: genai.Client, artifact: Artifact, model: str) -> HygieneRecord:
    raw = json.dumps(artifact.payload, ensure_ascii=False, indent=2)
    prompt = PROMPT_2A.replace("{{RAW_ARTIFACT_JSON}}", raw)
    last_error: Optional[Exception] = None

    for attempt in range(1, MAX_ATTEMPTS + 1):
        try:
            wait_for_request_slot()
            response = client.models.generate_content(
                model=model,
                contents=prompt,
                config=types.GenerateContentConfig(
                    temperature=0,
                    response_mime_type="application/json",
                    response_schema=HygieneRecord,
                ),
            )
            parsed = response.parsed
            if isinstance(parsed, HygieneRecord):
                record = parsed
            elif isinstance(parsed, dict):
                record = HygieneRecord.model_validate(parsed)
            else:
                record = HygieneRecord.model_validate_json(response.text or "")
            return record.model_copy(update={"artifact_id": artifact.artifact_id})
        except (ValidationError, json.JSONDecodeError, ValueError) as exc:
            last_error = exc
        except Exception as exc:
            last_error = exc
            if not is_retryable(exc):
                break

        if attempt == MAX_ATTEMPTS:
            break
        delay = retry_delay_seconds(last_error or Exception("unknown"), attempt)
        print(
            f"  retry {attempt}/{MAX_ATTEMPTS} for {artifact.artifact_id} in {delay:.0f}s: {last_error}",
            file=sys.stderr,
        )
        wait_for_request_slot(delay)

    raise RuntimeError(f"Classification failed for {artifact.artifact_id}: {last_error}")


def to_output(artifact: Artifact, record: HygieneRecord) -> dict[str, Any]:
    body = record.model_dump()
    body["source_type"] = artifact.source_type
    body["source_path"] = artifact.source_path
    body["raw"] = artifact.payload
    return body


def write_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temporary.replace(path)


def load_rows(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, list):
        raise SystemExit(f"{path} must be a JSON array")
    return payload


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Classify and filter the OFBiz knowledge corpus docs and Jira.")
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=DEFAULT_OUTPUT_DIR,
        help="Directory for kept.json, dropped.json, and summary.json",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=0,
        help="Classify at most N artifacts in this run (0 means through the end)",
    )
    parser.add_argument(
        "--start",
        type=int,
        default=1,
        help="1-based corpus index to resume from (for resuming long ingest runs)",
    )
    return parser.parse_args()


def main() -> None:
    load_dotenv(ROOT / ".env")
    args = parse_args()

    api_key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
    if not api_key:
        raise SystemExit("Set GEMINI_API_KEY in .env (GOOGLE_API_KEY is also accepted).")

    if args.start < 1:
        raise SystemExit("--start must be 1 or greater")

    artifacts = load_artifacts()
    total = len(artifacts)
    if args.start > total:
        raise SystemExit(f"--start {args.start} is past the last artifact ({total})")

    output_dir = args.output_dir
    output_dir.mkdir(parents=True, exist_ok=True)
    kept_path = output_dir / "kept.json"
    dropped_path = output_dir / "dropped.json"
    kept_by_id = {row["artifact_id"]: row for row in load_rows(kept_path)}
    dropped_by_id = {row["artifact_id"]: row for row in load_rows(dropped_path)}
    done_ids = set(kept_by_id) | set(dropped_by_id)

    selected = list(enumerate(artifacts, start=1))
    selected = [(index, artifact) for index, artifact in selected if index >= args.start]
    if args.limit > 0:
        selected = selected[: args.limit]
    pending = [(index, artifact) for index, artifact in selected if artifact.artifact_id not in done_ids]

    model = os.environ.get("GEMINI_MODEL", DEFAULT_MODEL)
    client = genai.Client(api_key=api_key)

    def checkpoint() -> None:
        order = [artifact.artifact_id for artifact in artifacts]
        kept = [kept_by_id[artifact_id] for artifact_id in order if artifact_id in kept_by_id]
        dropped = [dropped_by_id[artifact_id] for artifact_id in order if artifact_id in dropped_by_id]
        write_json(kept_path, kept)
        write_json(dropped_path, dropped)
        write_json(
            output_dir / "summary.json",
            {
                "model": model,
                "low_relevance_max": LOW_RELEVANCE_MAX,
                "corpus_size": total,
                "classified": len(kept) + len(dropped),
                "kept": len(kept),
                "dropped": len(dropped),
            },
        )

    first = pending[0][1].artifact_id if pending else "none"
    print(
        f"Classifying {len(pending)} artifacts with {model} "
        f"(corpus {total}, start {args.start}, next {first}, already saved {len(done_ids)})"
    )
    for index, artifact in pending:
        record = apply_drop_rules(artifact, classify(client, artifact, model))
        row = to_output(artifact, record)
        if record.ingest_decision == "DROP":
            dropped_by_id[artifact.artifact_id] = row
            kept_by_id.pop(artifact.artifact_id, None)
            decision = f"DROP ({record.drop_reason})"
        else:
            kept_by_id[artifact.artifact_id] = row
            dropped_by_id.pop(artifact.artifact_id, None)
            decision = f"KEEP score={record.relevance_score} {record.sub_project}"
        checkpoint()
        print(f"[{index}/{total}] {artifact.artifact_id}: {decision}")

    checkpoint()
    print(f"Kept {len(kept_by_id)}, dropped {len(dropped_by_id)} -> {output_dir}")


if __name__ == "__main__":
    main()
