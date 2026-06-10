import json
import re
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from common import AUDITS_DIR, WORKFLOWS_DIR, ensure_project_dirs, run_cli

CRITICAL_FIELDS = [
    "wa_id",
    "phone_number_id",
    "conversation_case_id",
    "service_code",
    "source_table",
    "source_id",
    "id_order",
    "id_customer",
    "invoice_number",
    "recipient_phone",
    "allowed_to_send",
    "blocked",
]


def build_field_patterns(fields: list[str]) -> dict[str, re.Pattern[str]]:
    patterns = {}
    for field in fields:
        patterns[field] = re.compile(
            rf"(?<![A-Za-z0-9_]){re.escape(field)}(?![A-Za-z0-9_])",
            flags=re.IGNORECASE,
        )
    return patterns


FIELD_PATTERNS = build_field_patterns(CRITICAL_FIELDS)


def find_field_hits(value: Any, current_path: str = "$") -> dict[str, list[str]]:
    hits: dict[str, list[str]] = defaultdict(list)

    if isinstance(value, dict):
        for key, item in value.items():
            key_path = f"{current_path}.{key}"
            for field, pattern in FIELD_PATTERNS.items():
                if pattern.search(str(key)):
                    hits[field].append(key_path)
            nested_hits = find_field_hits(item, key_path)
            for field, paths in nested_hits.items():
                hits[field].extend(paths)
        return hits

    if isinstance(value, list):
        for index, item in enumerate(value):
            nested_hits = find_field_hits(item, f"{current_path}[{index}]")
            for field, paths in nested_hits.items():
                hits[field].extend(paths)
        return hits

    if isinstance(value, str):
        for field, pattern in FIELD_PATTERNS.items():
            if pattern.search(value):
                hits[field].append(current_path)

    return hits


def load_workflow_files() -> list[Path]:
    return sorted(
        path
        for path in WORKFLOWS_DIR.glob("*.json")
        if path.is_file() and path.name != "index.json"
    )


def collect_field_usage() -> dict[str, list[dict[str, Any]]]:
    field_usage: dict[str, list[dict[str, Any]]] = {field: [] for field in CRITICAL_FIELDS}

    for workflow_path in load_workflow_files():
        with workflow_path.open("r", encoding="utf-8-sig") as handle:
            workflow = json.load(handle)

        workflow_id = workflow.get("id", "unknown")
        workflow_name = workflow.get("name", workflow_path.stem)

        workflow_level_payload = {
            key: value for key, value in workflow.items() if key != "nodes"
        }
        workflow_level_hits = find_field_hits(workflow_level_payload)
        for field, paths in workflow_level_hits.items():
            field_usage[field].append(
                {
                    "workflow_id": workflow_id,
                    "workflow_name": workflow_name,
                    "node_name": "workflow-level",
                    "node_type": "-",
                    "paths": sorted(set(paths)),
                }
            )

        for node in workflow.get("nodes", []):
            if not isinstance(node, dict):
                continue

            node_name = node.get("name", "unnamed-node")
            node_type = node.get("type", "unknown-type")
            node_hits = find_field_hits(node)

            for field, paths in node_hits.items():
                field_usage[field].append(
                    {
                        "workflow_id": workflow_id,
                        "workflow_name": workflow_name,
                        "node_name": node_name,
                        "node_type": node_type,
                        "paths": sorted(set(paths)),
                    }
                )

    return field_usage


def render_report(field_usage: dict[str, list[dict[str, Any]]]) -> str:
    generated_at = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    lines = [
        "# Field Usage Report",
        "",
        f"Generated: {generated_at}",
        "",
        "| Field | Matches | Workflows | Nodes |",
        "| --- | ---: | ---: | ---: |",
    ]

    for field in CRITICAL_FIELDS:
        entries = field_usage[field]
        workflow_count = len({entry["workflow_id"] for entry in entries})
        node_count = len({(entry["workflow_id"], entry["node_name"]) for entry in entries})
        lines.append(f"| `{field}` | {len(entries)} | {workflow_count} | {node_count} |")

    for field in CRITICAL_FIELDS:
        lines.extend(["", f"## `{field}`", ""])
        entries = field_usage[field]
        if not entries:
            lines.append("No references found.")
            continue

        lines.extend(
            [
                "| Workflow ID | Workflow Name | Node | Type | Paths |",
                "| --- | --- | --- | --- | --- |",
            ]
        )
        for entry in entries:
            paths = "<br>".join(f"`{path}`" for path in entry["paths"])
            lines.append(
                "| {workflow_id} | {workflow_name} | {node_name} | {node_type} | {paths} |".format(
                    workflow_id=entry["workflow_id"],
                    workflow_name=str(entry["workflow_name"]).replace("|", "\\|"),
                    node_name=str(entry["node_name"]).replace("|", "\\|"),
                    node_type=str(entry["node_type"]).replace("|", "\\|"),
                    paths=paths,
                )
            )

    return "\n".join(lines) + "\n"


def generate_field_usage_report() -> Path:
    ensure_project_dirs()
    field_usage = collect_field_usage()
    report_path = AUDITS_DIR / "field_usage_report.md"
    report_path.write_text(render_report(field_usage), encoding="utf-8", newline="\n")
    return report_path


def main() -> int:
    report_path = generate_field_usage_report()
    print(f"Field usage report saved to: {report_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_cli(main))
