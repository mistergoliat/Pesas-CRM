from common import AuditorError, extract_items, request_json


def main() -> int:
    try:
        payload = request_json("/workflows")
    except AuditorError as exc:
        print("status: error")
        print(f"message: {exc}")
        return 1

    workflows = extract_items(payload)
    detected = len(workflows)
    print("status: OK")
    print(f"workflows_detected: {detected}")
    print("sample_workflows:")
    for workflow in workflows[:5]:
        print(
            "  - id={id} name={name} active={active}".format(
                id=workflow.get("id"),
                name=workflow.get("name"),
                active=workflow.get("active"),
            )
        )

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
