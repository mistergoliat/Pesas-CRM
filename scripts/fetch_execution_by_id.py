import argparse

from common import ensure_project_dirs, execution_output_path, request_json, run_cli
from common import save_sanitized_json


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Fetch one execution by id from n8n.")
    parser.add_argument("execution_id", help="Execution id to read.")
    return parser.parse_args()


def fetch_execution_by_id(execution_id: str) -> dict:
    ensure_project_dirs()
    execution_payload = request_json(f"/executions/{execution_id}")
    return save_sanitized_json(
        execution_output_path(execution_id),
        execution_payload,
    )


def main() -> int:
    args = parse_args()
    sanitized_payload = fetch_execution_by_id(args.execution_id)

    print(
        "Saved execution id={id} finished={finished} mode={mode}".format(
            id=sanitized_payload.get("id"),
            finished=sanitized_payload.get("finished"),
            mode=sanitized_payload.get("mode"),
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(run_cli(main))
