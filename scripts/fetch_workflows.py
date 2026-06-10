from common import WORKFLOWS_DIR, ensure_project_dirs, extract_items, get_next_cursor
from common import get_node_count, request_json, run_cli
from common import save_sanitized_json, workflow_output_path


def fetch_workflows() -> list[dict]:
    ensure_project_dirs()

    payload = request_json("/workflows")
    workflow_items = extract_items(payload)
    total_count = len(workflow_items)
    next_cursor = get_next_cursor(payload, workflow_items)
    seen_cursors: set[str] = set()

    while next_cursor and next_cursor not in seen_cursors:
        seen_cursors.add(next_cursor)
        page_payload = request_json("/workflows", params={"cursor": next_cursor})
        page_items = extract_items(page_payload)
        if not page_items:
            break
        workflow_items.extend(page_items)
        total_count = len(workflow_items)
        next_cursor = get_next_cursor(page_payload, page_items)

    index_payload = {
        "count": total_count,
        "data": workflow_items,
    }
    save_sanitized_json(WORKFLOWS_DIR / "index.json", index_payload)

    saved_workflows: list[dict] = []
    for workflow_item in workflow_items:
        workflow_id = workflow_item.get("id")
        if workflow_id is None:
            continue

        workflow_detail = request_json(f"/workflows/{workflow_id}")
        sanitized_detail = save_sanitized_json(
            workflow_output_path(workflow_detail),
            workflow_detail,
        )
        saved_workflows.append(sanitized_detail)
        print(
            "id={id} name={name} active={active} node_count={node_count}".format(
                id=sanitized_detail.get("id"),
                name=sanitized_detail.get("name"),
                active=sanitized_detail.get("active"),
                node_count=get_node_count(sanitized_detail),
            )
        )

    return saved_workflows


def main() -> int:
    fetch_workflows()
    return 0


if __name__ == "__main__":
    raise SystemExit(run_cli(main))
