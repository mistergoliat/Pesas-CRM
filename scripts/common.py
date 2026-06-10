import json
import os
import re
import sys
import unicodedata
from pathlib import Path
from typing import Any
from urllib.parse import urlencode, urlparse

import requests

from sanitize_json import sanitize_data

ROOT_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT_DIR / "data"
WORKFLOWS_DIR = DATA_DIR / "workflows"
EXECUTIONS_DIR = DATA_DIR / "executions"
SANITIZED_DIR = DATA_DIR / "sanitized"
AUDITS_DIR = ROOT_DIR / "audits"
ENV_FILE = ROOT_DIR / ".env"
DEFAULT_TIMEOUT_SECONDS = 30
DEFAULT_PAGE_SIZE = 100
MAX_EXECUTIONS_LIMIT = 200
DEBUG_ENV_VAR = "N8N_AUDITOR_DEBUG"

ALLOWED_PATH_PATTERNS = (
    re.compile(r"^/workflows$"),
    re.compile(r"^/workflows/[^/]+$"),
    re.compile(r"^/executions$"),
    re.compile(r"^/executions/[^/]+$"),
)

LIST_RESPONSE_KEYS = ("data", "items", "results", "workflows", "executions")


class AuditorError(RuntimeError):
    pass


def load_dotenv_if_present() -> None:
    if not ENV_FILE.exists():
        return

    for raw_line in ENV_FILE.read_text(encoding="utf-8-sig").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue

        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        os.environ.setdefault(key, value)


def get_required_env(name: str) -> str:
    load_dotenv_if_present()
    value = os.environ.get(name, "").strip()
    if not value:
        raise AuditorError(
            f"Missing required environment variable: {name}. "
            "Set it in the environment or create a local .env from .env.example."
        )
    return value


def get_base_url() -> str:
    base_url = get_required_env("N8N_BASE_URL").rstrip("/")
    parsed = urlparse(base_url)
    if parsed.scheme not in {"http", "https"} or not parsed.netloc:
        raise AuditorError("N8N_BASE_URL must be a valid http(s) URL.")
    return base_url


def get_headers() -> dict[str, str]:
    return {
        "Accept": "application/json",
        "X-N8N-API-KEY": get_required_env("N8N_API_KEY"),
    }


def ensure_project_dirs() -> None:
    for path in (WORKFLOWS_DIR, EXECUTIONS_DIR, SANITIZED_DIR, AUDITS_DIR):
        path.mkdir(parents=True, exist_ok=True)


def is_allowed_path(path: str) -> bool:
    return any(pattern.fullmatch(path) for pattern in ALLOWED_PATH_PATTERNS)


def is_debug_enabled() -> bool:
    value = os.environ.get(DEBUG_ENV_VAR, "").strip().lower()
    return value in {"1", "true", "yes", "on"}


def build_safe_url(path: str, params: dict[str, Any] | None = None) -> str:
    url = f"{get_base_url()}{path}"
    filtered_params = {
        key: value
        for key, value in (params or {}).items()
        if value is not None and value != ""
    }
    if not filtered_params:
        return url
    return f"{url}?{urlencode(filtered_params, doseq=True)}"


def debug_log(message: str) -> None:
    if is_debug_enabled():
        print(f"DEBUG: {message}", file=sys.stderr)


def request_json(path: str, params: dict[str, Any] | None = None) -> Any:
    if not is_allowed_path(path):
        raise AuditorError(f"Path not allowed for this readonly auditor: {path}")

    safe_url = build_safe_url(path, params=params)
    debug_log(f"GET {safe_url}")

    try:
        response = requests.get(
            f"{get_base_url()}{path}",
            headers=get_headers(),
            params=params,
            timeout=DEFAULT_TIMEOUT_SECONDS,
        )
        debug_log(f"status={response.status_code}")
        response.raise_for_status()
    except requests.HTTPError as exc:
        status_code = exc.response.status_code if exc.response is not None else "unknown"
        response_body = ""
        if exc.response is not None:
            response_body = exc.response.text[:500]
        debug_log(f"error_status={status_code}")
        if response_body:
            debug_log(f"error_body={response_body}")
        raise AuditorError(f"HTTP error {status_code} while requesting {path}.") from exc
    except requests.RequestException as exc:
        debug_log(f"request_exception={exc}")
        raise AuditorError(f"Request failed while requesting {path}: {exc}") from exc

    try:
        return response.json()
    except ValueError as exc:
        raise AuditorError(f"Invalid JSON response received from {path}.") from exc


def write_json(output_path: Path, payload: Any) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="\n") as handle:
        json.dump(payload, handle, ensure_ascii=False, indent=2)
        handle.write("\n")


def save_sanitized_json(output_path: Path, payload: Any) -> Any:
    sanitized = sanitize_data(payload)
    write_json(output_path, sanitized)
    return sanitized


def slugify(value: str, fallback: str = "workflow") -> str:
    normalized = unicodedata.normalize("NFKD", value)
    ascii_value = normalized.encode("ascii", "ignore").decode("ascii")
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", ascii_value).strip("-").lower()
    return slug or fallback


def extract_items(payload: Any) -> list[dict[str, Any]]:
    if isinstance(payload, list):
        return [item for item in payload if isinstance(item, dict)]

    if isinstance(payload, dict):
        for key in LIST_RESPONSE_KEYS:
            items = payload.get(key)
            if isinstance(items, list):
                return [item for item in items if isinstance(item, dict)]

    raise AuditorError("Unexpected API response format: cannot extract item list.")


def get_response_count(payload: Any) -> int | None:
    if isinstance(payload, dict) and isinstance(payload.get("count"), int):
        return payload["count"]
    return None


def get_next_cursor(
    payload: Any,
    items: list[dict[str, Any]],
    *,
    response_cursor_keys: tuple[str, ...] = ("nextCursor", "next_cursor"),
    infer_from_last_id: bool = False,
) -> str | None:
    if isinstance(payload, dict):
        for key in response_cursor_keys:
            value = payload.get(key)
            if isinstance(value, str) and value:
                return value

    if infer_from_last_id and items:
        last_id = items[-1].get("id")
        if last_id is not None:
            return str(last_id)

    return None


def fetch_collection(
    path: str,
    *,
    params: dict[str, Any] | None = None,
    limit: int | None = None,
    page_size: int = DEFAULT_PAGE_SIZE,
    cursor_param_name: str | None = None,
    response_cursor_keys: tuple[str, ...] = ("nextCursor", "next_cursor"),
    include_limit_param: bool = True,
    infer_cursor_from_last_id: bool = False,
) -> tuple[list[dict[str, Any]], int | None]:
    if limit is not None and limit <= 0:
        raise AuditorError("limit must be a positive integer.")

    all_items: list[dict[str, Any]] = []
    total_count: int | None = None
    next_cursor: str | None = None
    seen_cursors: set[str] = set()

    while True:
        request_params = {
            key: value
            for key, value in dict(params or {}).items()
            if value is not None and value != ""
        }
        current_page_size = page_size
        if limit is not None:
            current_page_size = min(page_size, max(limit - len(all_items), 1))

        if include_limit_param:
            request_params.setdefault("limit", current_page_size)
        if cursor_param_name and next_cursor:
            request_params[cursor_param_name] = next_cursor

        payload = request_json(path, params=request_params)
        items = extract_items(payload)
        total_count = get_response_count(payload) or total_count

        if next_cursor and seen_cursors and next_cursor in seen_cursors:
            break
        if next_cursor:
            seen_cursors.add(next_cursor)

        if not items:
            break

        if next_cursor and all_items and str(items[0].get("id")) == next_cursor:
            items = items[1:]
            if not items:
                break

        all_items.extend(items)

        if limit is not None and len(all_items) >= limit:
            all_items = all_items[:limit]
            break

        inferred_cursor = get_next_cursor(
            payload,
            items,
            response_cursor_keys=response_cursor_keys,
            infer_from_last_id=infer_cursor_from_last_id,
        )
        if not inferred_cursor:
            break

        if total_count is not None and len(all_items) >= total_count:
            break

        if inferred_cursor == next_cursor:
            break

        next_cursor = inferred_cursor

    return all_items, total_count


def workflow_output_path(workflow: dict[str, Any]) -> Path:
    workflow_id = str(workflow.get("id", "unknown"))
    workflow_name = slugify(str(workflow.get("name", workflow_id)), fallback=workflow_id)
    return WORKFLOWS_DIR / f"{workflow_name}_{workflow_id}.json"


def execution_output_path(execution_id: str) -> Path:
    return EXECUTIONS_DIR / f"execution_{execution_id}.json"


def get_node_count(workflow: dict[str, Any]) -> int:
    nodes = workflow.get("nodes")
    if isinstance(nodes, list):
        return len(nodes)
    return 0


def safe_int(value: Any, default: int) -> int:
    try:
        return int(value)
    except (TypeError, ValueError):
        return default


def print_cli_error(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)


def run_cli(entrypoint: Any) -> int:
    try:
        return int(entrypoint() or 0)
    except AuditorError as exc:
        print_cli_error(str(exc))
        return 1
    except FileNotFoundError as exc:
        print_cli_error(f"File not found: {exc.filename}")
        return 1
    except json.JSONDecodeError as exc:
        print_cli_error(f"Invalid JSON file: {exc}")
        return 1
