from pathlib import Path

from common import AUDITS_DIR, run_cli
from fetch_recent_executions import fetch_recent_executions
from fetch_workflows import fetch_workflows
from audit_fields import generate_field_usage_report


def main() -> int:
    errors: list[str] = []
    workflows_count = 0
    executions_count = 0
    report_path: Path = AUDITS_DIR / "field_usage_report.md"

    try:
        workflows = fetch_workflows()
        workflows_count = len(workflows)
    except Exception as exc:
        errors.append(f"fetch_workflows: {exc}")

    try:
        executions_payload = fetch_recent_executions(limit=20)
        executions_count = len(executions_payload.get("data", []))
    except Exception as exc:
        errors.append(f"fetch_recent_executions: {exc}")

    try:
        report_path = generate_field_usage_report()
    except Exception as exc:
        errors.append(f"audit_fields: {exc}")

    print("run_full_snapshot summary")
    print(f"workflows_downloaded: {workflows_count}")
    print(f"executions_downloaded: {executions_count}")
    print(f"report_path: {report_path}")
    if errors:
        print("errors_found:")
        for error in errors:
            print(f"  - {error}")
        return 1

    print("errors_found: none")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_cli(main))
