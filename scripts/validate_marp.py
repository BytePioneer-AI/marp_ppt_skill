from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import yaml

from common import load_page_rules


FRONTMATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.DOTALL)


def validate_marp(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    rules = load_page_rules()
    expected_count = len(rules.get("required_order", []))
    issues: list[str] = []

    frontmatter_match = FRONTMATTER_RE.match(text)
    if not frontmatter_match:
        return ["Missing or invalid Marp frontmatter."]

    try:
        frontmatter = yaml.safe_load(frontmatter_match.group(1)) or {}
    except yaml.YAMLError as exc:
        return [f"Frontmatter YAML is invalid: {exc}"]

    if frontmatter.get("marp") is not True:
        issues.append("Frontmatter must include 'marp: true'.")

    body = text[frontmatter_match.end() :].strip()
    if not body:
        issues.append("Deck body is empty.")
        return issues

    slide_breaks = re.findall(r"(?m)^---\s*$", body)
    slide_count = len(slide_breaks) + 1
    if slide_count != expected_count:
        issues.append(
            f"Expected {expected_count} slides in deck.md, found {slide_count}."
        )

    for marker in ("TODO", "TBD", "{{", "}}"):
        if marker in text:
            issues.append(f"Unresolved placeholder detected: {marker}")

    if "<style>" in text.lower():
        issues.append("Inline <style> tags are discouraged; prefer frontmatter style block.")

    return issues


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate deck.md")
    parser.add_argument("deck", type=Path, help="Path to deck.md")
    args = parser.parse_args()

    issues = validate_marp(args.deck)
    if issues:
        print("Marp validation failed:")
        for issue in issues:
            print(f"- {issue}")
        return 1

    print(f"Marp validation passed: {args.deck}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

