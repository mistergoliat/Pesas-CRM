import argparse

from common import ensure_project_dirs, get_node_count, request_json, run_cli
from common import save_sanitized_json, workflow_output_path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Fetch one workflow by id from n8n.")
    parser.add_argument("workflow_id", help="Workflow id to read.")
    return parser.parse_args()


def fetch_workflow_by_id(workflow_id: str) -> dict:
    ensure_project_dirs()
    workflow_detail = request_json(f"/workflows/{workflow_id}")
    return save_sanitized_json(
        workflow_output_path(workflow_detail),
        workflow_detail,
    )


def main() -> int:
    args = parse_args()
    sanitized_detail = fetch_workflow_by_id(args.workflow_id)

    print(
        "Saved workflow id={id} name={name} active={active} node_count={node_count}".format(
            id=sanitized_detail.get("id"),
            name=sanitized_detail.get("name"),
            active=sanitized_detail.get("active"),
            node_count=get_node_count(sanitized_detail),
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(run_cli(main))
