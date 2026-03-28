from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import yaml


ROOT = Path(__file__).resolve().parents[1]


def load_yaml(path: Path | str) -> dict[str, Any]:
    with Path(path).open("r", encoding="utf-8") as handle:
        data = yaml.safe_load(handle)
    return data or {}


def load_json(path: Path | str) -> dict[str, Any]:
    with Path(path).open("r", encoding="utf-8") as handle:
        return json.load(handle)


def save_json(path: Path | str, payload: dict[str, Any]) -> None:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("w", encoding="utf-8") as handle:
        json.dump(payload, handle, ensure_ascii=False, indent=2)
        handle.write("\n")


def save_text(path: Path | str, text: str) -> None:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("w", encoding="utf-8") as handle:
        handle.write(text)


def load_page_rules() -> dict[str, Any]:
    return load_yaml(ROOT / "configs" / "page_rules.yaml")


def required_slide_order() -> list[str]:
    rules = load_page_rules()
    return list(rules.get("required_order", []))


def slide_char_count(slide: dict[str, Any]) -> int:
    total = len(str(slide.get("title", ""))) + len(str(slide.get("objective", "")))
    for block in slide.get("blocks", []):
        total += len(str(block.get("text", "")))
    return total


def slugify(text: str) -> str:
    normalized = []
    previous_dash = False
    for char in text.lower():
        if char.isalnum():
            normalized.append(char)
            previous_dash = False
        else:
            if not previous_dash:
                normalized.append("-")
            previous_dash = True
    result = "".join(normalized).strip("-")
    return result or "marp-run"

