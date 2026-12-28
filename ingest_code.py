#!/usr/bin/env python3
"""Build a deterministic OFBiz code index from controllers and services.

OFBiz describes most web and service surfaces in structured XML. Parsing those
files locally is more complete and reliable than sending a truncated sample to
an LLM, and it avoids API quota failures.
"""

import argparse
import json
import os
import re
import subprocess
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPOS_DIR = ROOT / "poc_data" / "repos"
OUTPUT_FILE = ROOT / "poc_data" / "code_index.json"
DEFAULT_MAX_ROUTES = int(os.environ.get("CODE_INDEX_MAX_ROUTES_PER_REPO", "600"))
DEFAULT_MAX_SERVICES = int(os.environ.get("CODE_INDEX_MAX_SERVICES_PER_REPO", "600"))
MAX_JIRA_REFS = int(os.environ.get("CODE_INDEX_MAX_JIRA_REFS_PER_REPO", "200"))

SUB_PROJECTS = {
    "ofbiz-framework": "Framework",
    "ofbiz-applications": "Applications",
    "ofbiz-plugins": "Plugins",
    "ofbiz-site": "Cross_Component",
    "ofbiz-tools": "Cross_Component",
    "ofbiz": "Cross_Component",
}
REPO_DESCRIPTIONS = {
    "ofbiz-framework": "Current Apache OFBiz framework source, including the entity engine, service engine, web controller, security, widgets, REST support, and themes.",
    "ofbiz-applications": "Current Apache OFBiz business applications for accounting, content, human resources, manufacturing, marketing, orders, parties, products, security extensions, and work efforts.",
    "ofbiz-plugins": "Optional Apache OFBiz plugins for asset maintenance, ecommerce, examples, project management, search, caching, secrets, and developer workflows.",
    "ofbiz-site": "Apache OFBiz public website content, project documentation pages, templates, and static frontend assets.",
    "ofbiz-tools": "Apache OFBiz release, verification, startup, documentation, and operational tooling.",
    "ofbiz": "Historical pre-split Apache OFBiz source containing framework, applications, themes, and the former plugin layout.",
}

COMMENT_RE = re.compile(r"<!--.*?-->", re.DOTALL)
ATTR_RE = re.compile(r'([A-Za-z_][A-Za-z0-9_.:-]*)\s*=\s*"([^"]*)"')
REQUEST_MAP_RE = re.compile(r"<request-map\b(?P<attrs>[^>]*)>(?P<body>.*?)</request-map\s*>", re.DOTALL)
SERVICE_RE = re.compile(r"<service\b(?P<attrs>[^>]*)>(?P<body>.*?)</service\s*>", re.DOTALL)
SELF_CLOSING_SERVICE_RE = re.compile(r"<service\b(?P<attrs>[^>]*)/>", re.DOTALL)
ECA_RE = re.compile(r"<eca\b(?P<attrs>[^>]*)>(?P<body>.*?)</eca\s*>", re.DOTALL)
EVENT_RE = re.compile(r"<event\b(?P<attrs>[^>]*)/?>", re.DOTALL)
RESPONSE_RE = re.compile(r"<response\b(?P<attrs>[^>]*)/?>", re.DOTALL)
ATTRIBUTE_RE = re.compile(r"<attribute\b(?P<attrs>[^>]*)/?>", re.DOTALL)
DESCRIPTION_RE = re.compile(r"<description\b[^>]*>(.*?)</description\s*>", re.DOTALL)
IMPLEMENTS_RE = re.compile(r"<implements\b(?P<attrs>[^>]*)/?>", re.DOTALL)
PERMISSION_SERVICE_RE = re.compile(r"<permission-service\b(?P<attrs>[^>]*)/?>", re.DOTALL)
CHECK_PERMISSION_RE = re.compile(r"<check-permission\b(?P<attrs>[^>]*)/?>", re.DOTALL)
ACTION_RE = re.compile(r"<action\b(?P<attrs>[^>]*)/?>", re.DOTALL)
JIRA_RE = re.compile(r"\b(?:OFBIZ|INFRA)-\d+\b")


def attributes(raw):
    return {name: value for name, value in ATTR_RE.findall(raw)}


def clean_text(raw):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", raw)).strip()


def read_text(path):
    return COMMENT_RE.sub("", path.read_text(encoding="utf-8", errors="replace"))


def relative_path(repo_path, path):
    return path.relative_to(repo_path).as_posix()


def service_files(repo_path):
    return sorted(
        path for path in repo_path.rglob("*.xml")
        if ".git" not in path.parts
        and "/servicedef/" in f"/{relative_path(repo_path, path)}"
    )


def service_inputs(body):
    fields = []
    for match in ATTRIBUTE_RE.finditer(body):
        attrs = attributes(match.group("attrs"))
        name = attrs.get("name")
        if name and attrs.get("mode", "IN").upper() in {"IN", "INOUT"} and name not in fields:
            fields.append(name)
    return fields[:30]


def service_rules(attrs, body):
    rules = []
    description = DESCRIPTION_RE.search(body)
    if description:
        value = clean_text(description.group(1))
        if value:
            rules.append(value[:400])
    if attrs.get("auth", "").lower() == "true":
        rules.append("Authentication required")
    if attrs.get("export", "").lower() == "true":
        rules.append("Exported service")
    if attrs.get("require-new-transaction", "").lower() == "true":
        rules.append("Runs in a new transaction")
    if attrs.get("use-transaction", "").lower() == "false":
        rules.append("Runs without a transaction")
    for match in PERMISSION_SERVICE_RE.finditer(body):
        name = attributes(match.group("attrs")).get("service-name")
        if name:
            rules.append(f"Permission service: {name}")
    for match in CHECK_PERMISSION_RE.finditer(body):
        permission = attributes(match.group("attrs"))
        if permission.get("permission"):
            rules.append(f"Required permission: {permission['permission']}{permission.get('action', '')}")
    engine = attrs.get("engine")
    if engine:
        rules.append(f"Service engine: {engine}")
    return list(dict.fromkeys(rules))[:8]


def service_downstream(body):
    calls = []
    for match in IMPLEMENTS_RE.finditer(body):
        name = attributes(match.group("attrs")).get("service")
        if name:
            calls.append(f"SERVICE {name}")
    for match in PERMISSION_SERVICE_RE.finditer(body):
        name = attributes(match.group("attrs")).get("service-name")
        if name:
            calls.append(f"SERVICE {name}")
    return list(dict.fromkeys(calls))


def extract_services(repo_path):
    by_file = defaultdict(list)
    inputs = {}
    seen_names = set()
    files = service_files(repo_path)
    for path in files:
        rel = relative_path(repo_path, path)
        text = read_text(path)
        matches = list(SERVICE_RE.finditer(text)) + list(SELF_CLOSING_SERVICE_RE.finditer(text))
        for match in matches:
            attrs = attributes(match.group("attrs"))
            name = attrs.get("name")
            if not name or name in seen_names:
                continue
            seen_names.add(name)
            body = match.groupdict().get("body") or ""
            inputs[name] = service_inputs(body)
            location = attrs.get("location", "")
            invoke = attrs.get("invoke") or name
            handler = f"{location}#{invoke}" if location else invoke
            by_file[rel].append({
                "method": "SERVICE",
                "path": name,
                "handler_name": handler,
                "file_path": rel,
                "business_rules": service_rules(attrs, body),
                "downstream_calls": service_downstream(body),
                "status_codes": [],
            })

    eca_calls = defaultdict(list)
    for path in files:
        for match in ECA_RE.finditer(read_text(path)):
            source = attributes(match.group("attrs")).get("service")
            if not source:
                continue
            for action in ACTION_RE.finditer(match.group("body")):
                target = attributes(action.group("attrs")).get("service")
                if target:
                    eca_calls[source].append(f"SERVICE {target}")
    for records in by_file.values():
        for record in records:
            record["downstream_calls"] = list(dict.fromkeys(
                record["downstream_calls"] + eca_calls.get(record["path"], [])
            ))[:20]
    return dict(by_file), inputs


def controller_files(repo_path):
    return sorted(
        path for path in repo_path.rglob("controller.xml")
        if ".git" not in path.parts and path.parent.name == "WEB-INF"
    )


def controller_name(path):
    parts = path.parts
    positions = [index for index, part in enumerate(parts) if part == "webapp"]
    if positions and positions[-1] + 1 < len(parts):
        candidate = parts[positions[-1] + 1]
        if candidate == "WEB-INF" and positions[-1] > 0:
            return parts[positions[-1] - 1]
        return candidate
    return path.parent.parent.name or "webapp"


def extract_routes(repo_path, input_fields):
    by_file = defaultdict(list)
    seen_paths = set()
    for path in controller_files(repo_path):
        rel = relative_path(repo_path, path)
        webapp = controller_name(path)
        for match in REQUEST_MAP_RE.finditer(read_text(path)):
            attrs = attributes(match.group("attrs"))
            uri = attrs.get("uri")
            if not uri:
                continue
            full_path = f"/{webapp}/control/{uri.lstrip('/')}"
            if full_path in seen_paths:
                continue
            seen_paths.add(full_path)
            body = match.group("body")
            calls, fields = [], []
            for event in EVENT_RE.finditer(body):
                event_attrs = attributes(event.group("attrs"))
                event_type = event_attrs.get("type", "").lower()
                invoke = event_attrs.get("invoke")
                if event_type == "service" and invoke:
                    calls.append(f"SERVICE {invoke}")
                    for field in input_fields.get(invoke, []):
                        if field not in fields:
                            fields.append(field)
                elif event_type == "java" and invoke:
                    calls.append(f"JAVA {event_attrs.get('path', '')}#{invoke}")
            validations = []
            security_match = re.search(r"<security\b([^>]*)/?>", body, re.DOTALL)
            if security_match:
                security = attributes(security_match.group(1))
                if security.get("auth", "").lower() == "true":
                    validations.append("Authentication required")
                if security.get("https", "").lower() == "true":
                    validations.append("HTTPS required")
            component = webapp
            for response in RESPONSE_RE.finditer(body):
                response_attrs = attributes(response.group("attrs"))
                if response_attrs.get("name") == "success" and response_attrs.get("value"):
                    component = response_attrs["value"]
                    break
            by_file[rel].append({
                "route_path": full_path,
                "component_name": component,
                "file_path": rel,
                "form_fields": fields[:30],
                "client_validations": validations,
                "calls_api": list(dict.fromkeys(calls))[:20],
            })
    return dict(by_file)


def extract_static_site_routes(repo_path):
    by_file = {}
    for path in sorted(repo_path.glob("*.html")):
        rel = relative_path(repo_path, path)
        by_file[rel] = [{
            "route_path": "/" if path.name == "index.html" else f"/{path.name}",
            "component_name": path.stem.replace("-", " ").title(),
            "file_path": rel,
            "form_fields": [],
            "client_validations": [],
            "calls_api": [],
        }]
    return by_file


def balanced_records(by_file, limit):
    files, records, offset = sorted(by_file), [], 0
    while len(records) < limit:
        added = False
        for file_path in files:
            if offset < len(by_file[file_path]):
                records.append(by_file[file_path][offset])
                added = True
                if len(records) == limit:
                    break
        if not added:
            break
        offset += 1
    return records


def prioritize_called_services(by_file, routes, limit):
    all_records = [record for path in sorted(by_file) for record in by_file[path]]
    by_name = {record["path"]: record for record in all_records}
    called = []
    for route in routes:
        for call in route.get("calls_api", []):
            if call.startswith("SERVICE ") and call[8:] not in called:
                called.append(call[8:])
    selected = [by_name[name] for name in called if name in by_name][:limit]
    selected_names = {record["path"] for record in selected}
    for record in balanced_records(by_file, limit):
        if record["path"] not in selected_names:
            selected.append(record)
            selected_names.add(record["path"])
            if len(selected) == limit:
                break
    return selected


def referenced_jira_ids(repo_path):
    try:
        result = subprocess.run(
            ["git", "-C", str(repo_path), "log", "-500", "--format=%s%n%b"],
            check=True, capture_output=True, text=True, errors="replace",
        )
    except (OSError, subprocess.CalledProcessError):
        return []
    refs = []
    for issue_id in JIRA_RE.findall(result.stdout):
        if issue_id not in refs:
            refs.append(issue_id)
        if len(refs) == MAX_JIRA_REFS:
            break
    return refs


def build_repo_index(repo_path, max_routes, max_services):
    service_groups, inputs = extract_services(repo_path)
    route_groups = (
        extract_static_site_routes(repo_path)
        if repo_path.name == "ofbiz-site"
        else extract_routes(repo_path, inputs)
    )
    routes = balanced_records(route_groups, max_routes)
    services = prioritize_called_services(service_groups, routes, max_services)
    summary = (
        f"{REPO_DESCRIPTIONS.get(repo_path.name, 'Checked-out OFBiz source.')} "
        f"This index captures {len(routes)} UI or controller routes and "
        f"{len(services)} service definitions directly from tracked repository files."
    )
    return {
        "repo_name": repo_path.name,
        "sub_project": SUB_PROJECTS.get(repo_path.name, "Cross_Component"),
        "summary": summary,
        "ui_routes": routes,
        "api_endpoints": services,
        "referenced_jira_ids": referenced_jira_ids(repo_path),
    }


def load_results():
    if not OUTPUT_FILE.exists():
        return []
    payload = json.loads(OUTPUT_FILE.read_text(encoding="utf-8"))
    if not isinstance(payload, list):
        raise SystemExit(f"{OUTPUT_FILE} must be a JSON array")
    return payload


def save_results(results):
    rows = sorted(results, key=lambda row: row["repo_name"])
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    temporary = OUTPUT_FILE.with_suffix(OUTPUT_FILE.suffix + ".tmp")
    temporary.write_text(json.dumps(rows, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temporary.replace(OUTPUT_FILE)


def parse_args():
    parser = argparse.ArgumentParser(description="Build a source-grounded OFBiz controller and service index.")
    parser.add_argument("--repo", action="append", default=[], help="Only rebuild this repository; repeat as needed.")
    parser.add_argument("--max-routes", type=int, default=DEFAULT_MAX_ROUTES)
    parser.add_argument("--max-services", type=int, default=DEFAULT_MAX_SERVICES)
    return parser.parse_args()


def main():
    args = parse_args()
    if args.max_routes < 0 or args.max_services < 0:
        raise SystemExit("Route and service limits must be zero or greater.")
    repo_dirs = sorted(path for path in REPOS_DIR.iterdir() if path.is_dir() and (path / ".git").exists())
    available = {path.name: path for path in repo_dirs}
    requested = args.repo or sorted(available)
    missing = sorted(set(requested) - set(available))
    if missing:
        raise SystemExit(f"Unknown repositories: {', '.join(missing)}")
    results = {row["repo_name"]: row for row in load_results() if row.get("repo_name") not in requested}
    for repo_name in requested:
        print(f"[INFO] Parsing {repo_name} controllers and services...")
        result = build_repo_index(available[repo_name], args.max_routes, args.max_services)
        results[repo_name] = result
        print(f"  [OK] {len(result['ui_routes'])} routes, {len(result['api_endpoints'])} services, {len(result['referenced_jira_ids'])} issue references.")
    save_results(results.values())
    print(f"[DONE] Saved {len(results)} repositories to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
