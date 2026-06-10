import argparse
from typing import Any

from common import DEFAULT_PAGE_SIZE, EXECUTIONS_DIR, MAX_EXECUTIONS_LIMIT
from common import AuditorError, ensure_project_dirs, fetch_collection, run_cli
from common import save_sanitized_json


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Fetch recent n8n executions with optional filters."
    )
    parser.add_argument(
        "--workflow-id",
        dest="workflow_id",
        help="Optional workflow id filter.",
    )
    parser.add_argument("--status", help="Optional execution status filter.")
    parser.add_argument(
        "--limit",
        type=int,
        default=25,
        help=f"Max number of executions to request (1-{MAX_EXECUTIONS_LIMIT}).",
    )
    return parser.parse_args()


def fetch_recent_executions(
    *,
    workflow_id: str | None = None,
    status: str | None = None,
    limit: int = 25,
) -> dict[str, Any]:
    ensure_project_dirs()

    if limit <= 0 or limit > MAX_EXECUTIONS_LIMIT:
        raise AuditorError(
            f"limit must be between 1 and {MAX_EXECUTIONS_LIMIT} for /executions."
        )

    params: dict[str, Any] = {}
    if workflow_id:
        params["workflowId"] = workflow_id
    if status:
        params["status"] = status

    execution_items, total_count = fetch_collection(
        "/executions",
        params=params,
        limit=limit,
        page_size=min(DEFAULT_PAGE_SIZE, limit),
        cursor_param_name="lastId",
        response_cursor_keys=("lastId", "nextCursor", "next_cursor"),
        infer_cursor_from_last_id=True,
    )

    payload = {
        "count": total_count if total_count is not None else len(execution_items),
        "data": execution_items,
    }
    save_sanitized_json(EXECUTIONS_DIR / "recent.json", payload)
    return payload


def main() -> int:
    args = parse_args()
    payload = fetch_recent_executions(
        workflow_id=args.workflow_id,
        status=args.status,
        limit=args.limit,
    )
    execution_items = payload.get("data", [])
    print(f"Saved {len(execution_items)} executions to data/executions/recent.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_cli(main))
