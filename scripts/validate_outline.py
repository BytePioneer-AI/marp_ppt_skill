from __future__ import annotations

import argparse
import sys
from pathlib import Path

from common import load_json, load_page_rules


def validate_outline(path: Path) -> list[str]:
    payload = load_json(path)
    rules = load_page_rules()
    limits = rules.get("limits", {})
    expected_order = rules.get("required_order", [])
    slides = payload.get("slides", [])

    issues: list[str] = []

    if len(slides) != len(expected_order):
        issues.append(
            f"Expected {len(expected_order)} slides, found {len(slides)}."
        )

    actual_order = [slide.get("type") for slide in slides]
    if actual_order != expected_order:
        issues.append(
            f"Slide order must be {expected_order}, got {actual_order}."
        )

    seen_titles: set[str] = set()
    max_title_length = int(limits.get("max_title_length", 28))
    for expected_index, slide in enumerate(slides, start=1):
        title = str(slide.get("title", "")).strip()
        if slide.get("index") != expected_index:
            issues.append(
                f"Slide {expected_index} has index {slide.get('index')}."
            )
        if not title:
            issues.append(f"Slide {expected_index} is missing title.")
        elif len(title) > max_title_length:
            issues.append(
                f"Slide {expected_index} title is too long ({len(title)} > {max_title_length})."
            )
        if title in seen_titles:
            issues.append(f"Duplicate title detected: {title}")
        seen_titles.add(title)
        if not str(slide.get("objective", "")).strip():
            issues.append(f"Slide {expected_index} is missing objective.")
        if not str(slide.get("layout", "")).strip():
            issues.append(f"Slide {expected_index} is missing layout.")

    return issues


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate outline.json")
    parser.add_argument("outline", type=Path, help="Path to outline.json")
    args = parser.parse_args()

    issues = validate_outline(args.outline)
    if issues:
        print("Outline validation failed:")
        for issue in issues:
            print(f"- {issue}")
        return 1

    print(f"Outline validation passed: {args.outline}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

