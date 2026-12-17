import json
import os
import re
import time
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types

# --- Configuration ---
ROOT = Path(__file__).resolve().parent
REPOS_DIR = ROOT / "poc_data" / "repos"
OUTPUT_FILE = ROOT / "poc_data" / "code_index.json"

IGNORE_DIRS = {".git", "node_modules", "__pycache__", "dist", "build", ".venv", "venv"}
ALLOWED_EXTS = {".ts", ".tsx", ".js", ".jsx", ".py", ".java", ".go", ".rb", ".json", ".yaml", ".yml"}
# gemini-3.8-flash left the previous run hung on a closed connection.
DEFAULT_MODEL = "gemini-3.5-flash-lite"
REQUEST_TIMEOUT_MS = 180_000

load_dotenv(ROOT / ".env")
api_key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
if not api_key:
    raise SystemExit("Set GEMINI_API_KEY in .env (GOOGLE_API_KEY is also accepted).")
model = os.environ.get("GEMINI_MODEL", DEFAULT_MODEL)
client = genai.Client(
    api_key=api_key,
    http_options=types.HttpOptions(timeout=REQUEST_TIMEOUT_MS),
)

CODE_EXTRACTION_PROMPT = """
You are a Senior Principal Engineer building a structured Code Knowledge Graph (Mini-DeepWiki) for a multi-repo CRM system.
Analyze ALL source files provided for the repository `{repo_name}` and return ONLY valid JSON matching the exact schema below.

Extraction Rules:
1. Extract every UI route/screen, form field, client-side validation, and API call it triggers.
2. Extract every backend API endpoint, HTTP method, request/response fields, status codes (e.g., 400, 409), conditional business rules, and downstream internal service calls.
3. Extract any Jira ticket IDs (e.g., CRM-104, BILL-088) mentioned in comments, PR notes, or docstrings.
4. Cite the exact relative `file_path` for every extracted item. Do not invent anything not present in the code.

Output JSON Schema:
{{
  "repo_name": "{repo_name}",
  "sub_project": "Web_UI | Leads_Deals | Billing | Email_Campaigns | Cross_System",
  "summary": "2-sentence architectural summary of this repository's role",
  "ui_routes": [
    {{
      "route_path": "/leads/:id/convert",
      "component_name": "ConvertLeadModal",
      "file_path": "src/components/ConvertLeadModal.tsx",
      "form_fields": ["dealValue", "accountTier"],
      "client_validations": ["Enterprise requires dealValue >= 10000 and taxId"],
      "calls_api": ["POST /api/v2/leads/{{id}}/convert"]
    }}
  ],
  "api_endpoints": [
    {{
      "method": "POST",
      "path": "/api/v2/leads/{{id}}/convert",
      "handler_name": "convert_lead",
      "file_path": "controllers/leadConversionController.ts",
      "business_rules": ["Lead must be QUALIFIED; returns 409 if CONVERTED or DISQUALIFIED"],
      "downstream_calls": ["POST /internal/v1/invoices/draft"],
      "status_codes": [200, 400, 409]
    }}
  ],
  "referenced_jira_ids": ["CRM-104", "BILL-088"]
}}

REPOSITORY FILES:
{repo_files_content}
"""


def read_repo_files(repo_path: Path) -> str:
    """Concatenates all relevant code files in a repo with clear file path headers."""
    chunks = []
    for path in sorted(repo_path.rglob("*")):
        if any(part in IGNORE_DIRS for part in path.parts):
            continue
        if path.is_file() and path.suffix in ALLOWED_EXTS:
            rel_path = path.relative_to(repo_path).as_posix()
            try:
                content = path.read_text(encoding="utf-8", errors="ignore")
                chunks.append(f"=== FILE: {rel_path} ===\n{content}\n")
            except Exception as e:
                print(f"  [WARN] Skipped {rel_path}: {e}")
    return "\n".join(chunks)


def retry_delay_seconds(exc: Exception, attempt: int) -> float:
    message = str(exc)
    match = re.search(r"retry in ([0-9]+(?:\.[0-9]+)?)s", message, re.IGNORECASE)
    if match:
        return float(match.group(1)) + 1.0
    return float(min(5 * attempt, 60))


def extract_repo_context(repo_name: str, repo_content: str, max_retries: int = 5) -> dict:
    """Calls Gemini with structured JSON output and basic rate-limit retry."""
    prompt = CODE_EXTRACTION_PROMPT.format(
        repo_name=repo_name,
        repo_files_content=repo_content,
    )
    last_error: Exception | None = None
    for attempt in range(1, max_retries + 1):
        try:
            resp = client.models.generate_content(
                model=model,
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    temperature=0.0,
                ),
            )
            if not resp.text:
                raise ValueError(f"Empty response for {repo_name}")
            return json.loads(resp.text)
        except Exception as e:
            last_error = e
            if attempt == max_retries:
                break
            wait = retry_delay_seconds(e, attempt)
            print(f"  [RETRY {attempt}/{max_retries}] Error for {repo_name}: {e}. Waiting {wait:.0f}s...")
            time.sleep(wait)
    raise RuntimeError(f"Extraction failed for {repo_name}: {last_error}")


def load_results() -> list[dict]:
    if not OUTPUT_FILE.exists():
        return []
    payload = json.loads(OUTPUT_FILE.read_text(encoding="utf-8"))
    if not isinstance(payload, list):
        raise SystemExit(f"{OUTPUT_FILE} must be a JSON array")
    return payload


def save_results(results: list[dict]) -> None:
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    temporary = OUTPUT_FILE.with_suffix(OUTPUT_FILE.suffix + ".tmp")
    temporary.write_text(json.dumps(results, indent=2), encoding="utf-8")
    temporary.replace(OUTPUT_FILE)


def main():
    if not REPOS_DIR.exists():
        raise FileNotFoundError(f"Repos directory not found: {REPOS_DIR.resolve()}")

    repo_dirs = [d for d in sorted(REPOS_DIR.iterdir()) if d.is_dir()]
    if not repo_dirs:
        raise ValueError(f"No repository subdirectories found inside {REPOS_DIR}")

    results = load_results()
    done = {row.get("repo_name") for row in results}
    print(f"[INFO] Model {model}. Already saved: {sorted(name for name in done if name) or 'none'}")
    for repo_dir in repo_dirs:
        repo_name = repo_dir.name
        if repo_name in done:
            print(f"[SKIP] {repo_name} already in {OUTPUT_FILE.name}")
            continue
        print(f"[INFO] Reading repo: {repo_name}...")
        repo_content = read_repo_files(repo_dir)
        if not repo_content.strip():
            print(f"  [WARN] No supported code files found in {repo_name}, skipping.")
            continue

        print(f"[INFO] Extracting code graph & rules for {repo_name}...")
        extracted = extract_repo_context(repo_name, repo_content)
        results.append(extracted)
        save_results(results)
        print(
            f"  [OK] {repo_name}: "
            f"{len(extracted.get('ui_routes', []))} UI routes, "
            f"{len(extracted.get('api_endpoints', []))} API endpoints, "
            f"{len(extracted.get('referenced_jira_ids', []))} Jira refs."
        )

    print(f"\n[DONE] Saved {len(results)} repos to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()