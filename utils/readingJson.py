import json
from pathlib import Path
from typing import Any, Optional

def read_json(json_path: str | Path) -> Any:
    """Read a JSON file and return the parsed object.

    Args:
        json_path: Path to the JSON file.

    Returns:
        Parsed JSON (typically dict or list).

    Raises:
        FileNotFoundError: If the file doesn't exist.
        json.JSONDecodeError: If the file contains invalid JSON.
    """
    p = Path(json_path)
    with p.open("r", encoding="utf-8") as f:
        return json.load(f)


def read_json_key(json_path: str | Path, key: str, default: Optional[Any] = None) -> Any:
    """Read a top-level key from a JSON file, returning `default` if missing.

    This is a convenience wrapper when JSON files contain simple dicts.
    """
    data = read_json(json_path)
    if isinstance(data, dict):
        return data.get(key, default)
    return default


__all__ = ["read_json", "read_json_key"]
