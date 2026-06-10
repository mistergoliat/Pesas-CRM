import argparse
import json
import re
from pathlib import Path
from typing import Any

SENSITIVE_FIELDS = {
    "authorization",
    "cookie",
    "password",
    "secret",
    "token",
    "access_token",
    "refresh_token",
    "api_key",
    "apikey",
    "credential",
    "credentials",
    "x-n8n-api-key",
}

REDACTED_VALUE = "[REDACTED]"
NAME_LIKE_KEYS = {"name", "key", "field", "property", "header"}
VALUE_LIKE_KEYS = {"value", "headerValue", "propertyValue"}
_NORMALIZED_SENSITIVE_FIELDS = {
    re.sub(r"[^a-z0-9]+", "", field.lower()) for field in SENSITIVE_FIELDS
}


def normalize_key(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", value.lower())


def is_sensitive_key(key: str) -> bool:
    normalized_key = normalize_key(key)
    return any(
        sensitive_key and sensitive_key in normalized_key
        for sensitive_key in _NORMALIZED_SENSITIVE_FIELDS
    )


def should_redact_by_name_value_pair(payload: dict[str, Any]) -> bool:
    for key, value in payload.items():
        if key in NAME_LIKE_KEYS and isinstance(value, str) and is_sensitive_key(value):
            return True
    return False


def sanitize_data(value: Any) -> Any:
    if isinstance(value, dict):
        redact_sibling_values = should_redact_by_name_value_pair(value)
        sanitized = {}
        for key, item in value.items():
            if is_sensitive_key(str(key)):
                sanitized[key] = REDACTED_VALUE
            elif redact_sibling_values and key in VALUE_LIKE_KEYS:
                sanitized[key] = REDACTED_VALUE
            else:
                sanitized[key] = sanitize_data(item)
        return sanitized

    if isinstance(value, list):
        return [sanitize_data(item) for item in value]

    return value


def build_default_output_path(input_path: Path) -> Path:
    project_root = Path(__file__).resolve().parents[1]
    output_dir = project_root / "data" / "sanitized"
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir / f"{input_path.stem}_sanitized.json"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Sanitize a JSON file by redacting sensitive fields."
    )
    parser.add_argument("input_json", help="Path to the input JSON file.")
    parser.add_argument(
        "output_json",
        nargs="?",
        help="Optional output path. Defaults to data/sanitized/<name>_sanitized.json.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    input_path = Path(args.input_json).resolve()
    output_path = (
        Path(args.output_json).resolve()
        if args.output_json
        else build_default_output_path(input_path)
    )

    with input_path.open("r", encoding="utf-8-sig") as handle:
        payload = json.load(handle)

    sanitized = sanitize_data(payload)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", encoding="utf-8", newline="\n") as handle:
        json.dump(sanitized, handle, ensure_ascii=False, indent=2)
        handle.write("\n")

    print(f"Sanitized JSON saved to: {output_path}")
    return 0


if __name__ == "__main__":
    from common import run_cli

    raise SystemExit(run_cli(main))
