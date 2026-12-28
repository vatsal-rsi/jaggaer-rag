import argparse
import json
import os
import re
import time
from datetime import datetime
from pathlib import Path
from typing import Optional

from google import genai
from google.genai import types
from dotenv import load_dotenv

from pipeline import run_pipeline

ROOT = Path(__file__).resolve().parent

load_dotenv(ROOT / ".env")
api_key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
if not api_key:
    raise SystemExit("Set GEMINI_API_KEY in .env (GOOGLE_API_KEY is also accepted).")
client = genai.Client(
    api_key=api_key,
    http_options=types.HttpOptions(timeout=180_000),
)
MAX_RETRIES = 6

# --- Configuration ---
GOLDEN_EVAL_FILE = ROOT / "poc_data" / "golden_eval.json"
EVAL_RUNS_DIR = ROOT / "poc_data" / "eval_runs"
JUDGE_MODEL = "gemini-3.5-flash-lite"

JUDGE_PROMPT = """
You are an impartial QA & RAG Evaluation Judge.
Score the RAG answer strictly against the Golden Ground Truth.

Use the expected sources, routes/endpoints, business rules, and excluded stale facts in
the golden record. Do not award credit for plausible claims that are not supported by
the supplied ground truth.

Scoring Rules:
- `route_and_code_faithfulness` (1-5): 5 = all stated files, routes, fields,
  handlers, and services are supported; 1 = major hallucinations.
- `conflict_resolution_pass` (boolean): true if the system followed live code over stale docs (or if no conflict applies -> true); false if it included stale/overridden rules as current truth.
- `requirement_coverage_score` (1-5): 5 = covers all expected routes/endpoints,
  business rules, and source locations from the Golden Ground Truth.
- `verdict`: "PASS" if faithfulness >= 4, coverage >= 4, and conflict_resolution_pass is true; otherwise "FAIL".

Return ONLY valid JSON:
{{
  "route_and_code_faithfulness": 5,
  "conflict_resolution_pass": true,
  "requirement_coverage_score": 5,
  "hallucinated_items": [],
  "missed_requirements": [],
  "brief_reason": "1-sentence explanation of the verdict",
  "verdict": "PASS"
}}

USER QUERY:
{query}

GOLDEN GROUND TRUTH:
{golden_item}

AI SYSTEM OUTPUT:
{system_output}
"""


def retry_delay_seconds(exc: Exception, attempt: int) -> float:
    message = str(exc)
    if re.search(r"per day|PerDay|retry in \d+h", message, re.IGNORECASE):
        raise RuntimeError(f"Daily quota exhausted; not retrying: {exc}") from exc
    match = re.search(r"retry in ([0-9]+(?:\.[0-9]+)?)s", message, re.IGNORECASE)
    if match:
        return min(float(match.group(1)) + 1.0, 90.0)
    if "503" in message or "UNAVAILABLE" in message:
        return float(min(20 * attempt, 90))
    return float(min(5 * attempt, 30))


def call_with_retry(label: str, fn, max_retries: int = MAX_RETRIES):
    last_error: Optional[Exception] = None
    for attempt in range(1, max_retries + 1):
        try:
            return fn()
        except Exception as exc:
            last_error = exc
            if attempt == max_retries:
                break
            wait = retry_delay_seconds(exc, attempt)
            print(f"    [RETRY {attempt}/{max_retries}] {label} error: {exc}. Waiting {wait:.0f}s...")
            time.sleep(wait)
    raise RuntimeError(f"{label} failed after {max_retries} attempts: {last_error}")


def judge_output(query: str, golden_item: dict, system_output: str) -> dict:
    """Runs LLM-as-a-Judge with structured JSON output and basic retry."""
    prompt = JUDGE_PROMPT.format(
        query=query,
        golden_item=json.dumps(golden_item, indent=2),
        system_output=system_output,
    )

    def once() -> dict:
        resp = client.models.generate_content(
            model=JUDGE_MODEL,
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                temperature=0.0,
            ),
        )
        if not resp.text:
            raise ValueError("Judge returned an empty response")
        return json.loads(resp.text)

    return call_with_retry("Judge", once)


def run_with_retry(query: str, top_k: int) -> dict:
    """Wraps run_pipeline with retry for API rate limits and 503s."""
    return call_with_retry("Pipeline", lambda: run_pipeline(query, top_k=top_k))


def write_json(path: Path, payload) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    temporary.replace(path)


def load_list(path: Path) -> list:
    if not path.exists():
        return []
    payload = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(payload, dict) and isinstance(payload.get("results"), list):
        return payload["results"]
    if not isinstance(payload, list):
        raise SystemExit(f"{path} must be a JSON array")
    return payload


def validate_golden_cases(cases: list[dict]) -> None:
    if not isinstance(cases, list) or not cases:
        raise SystemExit(f"{GOLDEN_EVAL_FILE} must be a non-empty JSON array")

    required = {
        "eval_id",
        "query",
        "expected_sub_projects",
        "expected_retrieval_ids_any",
        "expected_graph_nodes",
        "expected_loaded_files",
        "must_include_answer_terms",
        "must_exclude_answer_terms",
    }
    seen_ids = set()
    for index, item in enumerate(cases, start=1):
        missing = sorted(required - set(item))
        if missing:
            raise SystemExit(f"Golden case {index} is missing fields: {', '.join(missing)}")
        eval_id = item["eval_id"]
        if eval_id in seen_ids:
            raise SystemExit(f"Duplicate golden eval_id: {eval_id}")
        seen_ids.add(eval_id)
        for field in required - {"eval_id", "query"}:
            if not isinstance(item[field], list):
                raise SystemExit(f"{eval_id}.{field} must be a JSON array")


def deterministic_checks(item: dict, output: dict) -> dict:
    """Checks retrieval facts directly instead of relying only on an LLM judge."""
    checks = {}

    def record(name: str, passed: bool, expected, actual) -> None:
        checks[name] = {
            "passed": bool(passed),
            "expected": expected,
            "actual": actual,
        }

    expected_sub_projects = item["expected_sub_projects"]
    actual_sub_projects = (output.get("routing") or {}).get("target_sub_projects", [])
    record(
        "routing",
        set(expected_sub_projects).issubset(actual_sub_projects),
        expected_sub_projects,
        actual_sub_projects,
    )

    expected_retrieval = item["expected_retrieval_ids_any"]
    if expected_retrieval:
        actual_seeds = output.get("seed_source_ids") or []
        record(
            "retrieval",
            any(source_id in actual_seeds for source_id in expected_retrieval),
            {"any_of": expected_retrieval},
            actual_seeds,
        )

    expected_nodes = item["expected_graph_nodes"]
    if expected_nodes:
        actual_nodes = output.get("graph_nodes_visited") or []
        record(
            "graph",
            set(expected_nodes).issubset(actual_nodes),
            expected_nodes,
            actual_nodes,
        )

    expected_files = item["expected_loaded_files"]
    if expected_files:
        actual_files = output.get("raw_files_loaded") or []
        record(
            "sources",
            set(expected_files).issubset(actual_files),
            expected_files,
            actual_files,
        )

    answer = output.get("answer") or ""
    answer_folded = answer.casefold()
    required_terms = item["must_include_answer_terms"]
    if required_terms:
        missing_terms = [term for term in required_terms if term.casefold() not in answer_folded]
        record("answer_includes", not missing_terms, required_terms, {"missing": missing_terms})

    excluded_terms = item["must_exclude_answer_terms"]
    if excluded_terms:
        present_terms = [term for term in excluded_terms if term.casefold() in answer_folded]
        record("answer_excludes", not present_terms, excluded_terms, {"present": present_terms})

    return {
        "passed": all(check["passed"] for check in checks.values()),
        "checks": checks,
    }


def result_entry(item: dict, output: dict, score: dict) -> dict:
    """Combines deterministic checks with a new or previously saved judge score."""
    deterministic = deterministic_checks(item, output)
    llm_verdict = score.get("llm_verdict", score.get("verdict", "FAIL"))
    final_verdict = "PASS" if deterministic["passed"] and llm_verdict == "PASS" else "FAIL"
    failed_checks = [
        name
        for name, check in deterministic["checks"].items()
        if not check["passed"]
    ]
    brief_reason = score.get("brief_reason", "")
    if failed_checks:
        brief_reason = (
            f"Deterministic checks failed: {', '.join(failed_checks)}. "
            f"{brief_reason}"
        ).strip()
    elif brief_reason.startswith("Deterministic checks failed:"):
        brief_reason = brief_reason.split(". ", 1)[-1]

    judge_fields = {
        key: score.get(key)
        for key in (
            "route_and_code_faithfulness",
            "conflict_resolution_pass",
            "requirement_coverage_score",
            "hallucinated_items",
            "missed_requirements",
        )
    }
    return {
        "eval_id": item["eval_id"],
        "query": item["query"],
        "latency_sec": output.get("latency_sec", 0),
        "raw_files_loaded": output.get("raw_files_loaded") or [],
        "deterministic": deterministic,
        "llm_verdict": llm_verdict,
        **judge_fields,
        "brief_reason": brief_reason,
        "verdict": final_verdict,
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run the golden RAG evaluation.")
    parser.add_argument(
        "--resume",
        type=Path,
        help="Existing eval run directory to continue. Saved pipeline answers are reused.",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=0,
        help="Evaluate only the first N golden cases (0 means all cases).",
    )
    parser.add_argument(
        "--top-k",
        type=int,
        default=5,
        help="Number of Chroma results used for each query (default: 5).",
    )
    return parser.parse_args()


def main():
    args = parse_args()
    if not GOLDEN_EVAL_FILE.exists():
        raise FileNotFoundError(f"Golden eval file not found: {GOLDEN_EVAL_FILE.resolve()}")

    golden_cases = json.loads(GOLDEN_EVAL_FILE.read_text(encoding="utf-8"))
    validate_golden_cases(golden_cases)
    if args.limit < 0:
        raise SystemExit("--limit must be zero or greater")
    if args.top_k < 1:
        raise SystemExit("--top-k must be at least 1")
    if args.limit:
        golden_cases = golden_cases[:args.limit]
    if args.resume:
        run_dir = args.resume
        if not run_dir.is_dir():
            raise SystemExit(f"Resume directory not found: {run_dir}")
        run_id = run_dir.name
    else:
        run_id = datetime.now().strftime("%Y%m%d_%H%M%S")
        run_dir = EVAL_RUNS_DIR / run_id
        run_dir.mkdir(parents=True, exist_ok=True)

    outputs_file = run_dir / "pipeline_outputs.json"
    report_file = run_dir / "eval_report.json"

    pipeline_outputs = load_list(outputs_file)
    eval_results = load_list(report_file)
    outputs_by_id = {row["eval_id"]: row for row in pipeline_outputs}
    results_by_id = {row["eval_id"]: row for row in eval_results}

    print(
        f"[INFO] Evaluation run '{run_id}' on {len(golden_cases)} test cases "
        f"({len(outputs_by_id)} answers saved, {len(results_by_id)} scored)...\n"
    )

    def ordered(rows_by_id: dict) -> list:
        return [rows_by_id[item["eval_id"]] for item in golden_cases if item["eval_id"] in rows_by_id]

    for idx, item in enumerate(golden_cases, start=1):
        eval_id = item.get("eval_id", f"EVAL-{idx:03d}")
        query = item["query"]
        print(f"[{idx}/{len(golden_cases)}] {eval_id}: {query[:80]}...")

        stored_output = outputs_by_id.get(eval_id)
        if stored_output and stored_output.get("answer"):
            print("    [SKIP] Reusing saved pipeline answer")
            latency = stored_output.get("latency_sec", 0)
        else:
            t0 = time.time()
            pipe_res = run_with_retry(query, args.top_k)
            latency = round(time.time() - t0, 2)
            stored_output = {
                "eval_id": eval_id,
                "query": query,
                "latency_sec": latency,
                "routing": pipe_res.get("routing"),
                "seed_source_ids": pipe_res.get("seed_source_ids"),
                "graph_nodes_visited": pipe_res.get("graph_nodes_visited"),
                "raw_files_loaded": pipe_res.get("raw_files_loaded"),
                "context_characters": pipe_res.get("context_characters"),
                "answer": pipe_res.get("answer", ""),
            }
            outputs_by_id[eval_id] = stored_output
            write_json(outputs_file, ordered(outputs_by_id))

        if eval_id in results_by_id and results_by_id[eval_id].get("verdict"):
            score = result_entry(item, stored_output, results_by_id[eval_id])
            results_by_id[eval_id] = score
            write_json(report_file, {"summary": None, "results": ordered(results_by_id)})
            print(
                f"    -> {score['verdict']} | Faithfulness: {score['route_and_code_faithfulness']}/5 "
                f"| Coverage: {score['requirement_coverage_score']}/5 "
                f"| Conflict OK: {score['conflict_resolution_pass']} (saved)"
            )
            continue

        score = judge_output(query, item, stored_output["answer"])
        result = result_entry(item, stored_output, score)
        results_by_id[eval_id] = result
        eval_results = ordered(results_by_id)
        write_json(report_file, {"summary": None, "results": eval_results})

        print(
            f"    -> {result['verdict']} | Deterministic: {result['deterministic']['passed']} "
            f"| Faithfulness: {score['route_and_code_faithfulness']}/5 "
            f"| Coverage: {score['requirement_coverage_score']}/5 "
            f"| Conflict OK: {score['conflict_resolution_pass']} ({latency}s)"
        )

    # 3. Compute Aggregate Scorecard
    eval_results = ordered(results_by_id)
    total = len(eval_results)
    if total != len(golden_cases):
        raise SystemExit(f"Incomplete run: scored {total}/{len(golden_cases)} cases")
    passed = sum(1 for r in eval_results if r.get("verdict") == "PASS")
    conflict_passes = sum(1 for r in eval_results if r.get("conflict_resolution_pass"))
    avg_faith = round(sum(r.get("route_and_code_faithfulness", 0) for r in eval_results) / total, 2)
    avg_cov = round(sum(r.get("requirement_coverage_score", 0) for r in eval_results) / total, 2)
    avg_latency = round(sum(r.get("latency_sec", 0) for r in eval_results) / total, 2)
    failed_cases = [r for r in eval_results if r.get("verdict") != "PASS"]
    deterministic_passes = sum(
        1 for result in eval_results if result.get("deterministic", {}).get("passed")
    )

    check_rates = {}
    check_names = sorted({
        name
        for result in eval_results
        for name in result.get("deterministic", {}).get("checks", {})
    })
    for name in check_names:
        applicable = [
            result["deterministic"]["checks"][name]
            for result in eval_results
            if name in result.get("deterministic", {}).get("checks", {})
        ]
        check_rates[f"{name}_accuracy_pct"] = round(
            sum(1 for check in applicable if check["passed"]) / len(applicable) * 100,
            1,
        )

    summary = {
        "run_id": run_id,
        "total_cases": total,
        "passed": passed,
        "failed": len(failed_cases),
        "pass_rate_pct": round((passed / total) * 100, 1),
        "conflict_resolution_rate_pct": round((conflict_passes / total) * 100, 1),
        "avg_faithfulness": avg_faith,
        "avg_requirement_coverage": avg_cov,
        "avg_latency_sec": avg_latency,
        "deterministic_pass_rate_pct": round((deterministic_passes / total) * 100, 1),
        **check_rates,
    }

    full_report = {"summary": summary, "results": eval_results}
    report_file.write_text(json.dumps(full_report, indent=2), encoding="utf-8")

    # Print Console Scorecard
    print("\n" + "=" * 70)
    print(f"EVALUATION SCORECARD (Run: {run_id})")
    print("=" * 70)
    print(f"  Pass Rate:                {summary['pass_rate_pct']}% ({passed}/{total})")
    print(f"  Conflict Resolution Rate: {summary['conflict_resolution_rate_pct']}%")
    print(f"  Avg Code Faithfulness:    {avg_faith} / 5.0")
    print(f"  Avg Requirement Coverage: {avg_cov} / 5.0")
    print(f"  Deterministic Pass Rate:  {summary['deterministic_pass_rate_pct']}%")
    for name, rate in check_rates.items():
        print(f"  {name.replace('_', ' ').title():<32}{rate}%")
    print(f"  Avg Latency per Query:    {avg_latency}s")
    print("-" * 70)
    if failed_cases:
        print(f"FAILED CASES ({len(failed_cases)}):")
        for fc in failed_cases:
            print(f"  - {fc['eval_id']}: {fc.get('brief_reason', 'No reason')}")
            if fc.get("hallucinated_items"):
                print(f"      Hallucinated: {fc['hallucinated_items']}")
            if fc.get("missed_requirements"):
                print(f"      Missed:       {fc['missed_requirements']}")
    else:
        print("All test cases passed!")
    print("=" * 70)
    print(f"[SAVED] Pipeline outputs: {outputs_file}")
    print(f"[SAVED] Eval report:      {report_file}")


if __name__ == "__main__":
    main()