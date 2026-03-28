from __future__ import annotations

import argparse
import sys
from pathlib import Path

from common import load_json, load_page_rules, slide_char_count


def validate_slides(path: Path) -> list[str]:
    payload = load_json(path)
    rules = load_page_rules()
    limits = rules.get("limits", {})
    expected_order = rules.get("required_order", [])
    slides = payload.get("slides", [])

    issues: list[str] = []
    max_blocks = int(limits.get("max_blocks_per_slide", 4))
    max_block_chars = int(limits.get("max_block_text_length", 110))
    max_total_chars = int(limits.get("max_total_chars_per_slide", 320))

    if len(slides) != len(expected_order):
        issues.append(
            f"Expected {len(expected_order)} structured slides, found {len(slides)}."
        )

    actual_order = [slide.get("type") for slide in slides]
    if actual_order != expected_order:
        issues.append(
            f"Structured slide order must be {expected_order}, got {actual_order}."
        )

    seen_titles: set[str] = set()
    for expected_index, slide in enumerate(slides, start=1):
        title = str(slide.get("title", "")).strip()
        if slide.get("index") != expected_index:
            issues.append(
                f"Slide {expected_index} has index {slide.get('index')}."
            )
        if not title:
            issues.append(f"Slide {expected_index} is missing title.")
        elif title in seen_titles:
            issues.append(f"Duplicate title detected: {title}")
        seen_titles.add(title)

        if not str(slide.get("visual_hint", "")).strip():
            issues.append(f"Slide {expected_index} is missing visual_hint.")

        blocks = slide.get("blocks", [])
        if not isinstance(blocks, list) or not blocks:
            issues.append(f"Slide {expected_index} must contain at least one block.")
            continue
        if len(blocks) > max_blocks:
            issues.append(
                f"Slide {expected_index} has too many blocks ({len(blocks)} > {max_blocks})."
            )
        for block_index, block in enumerate(blocks, start=1):
            kind = str(block.get("kind", "")).strip()
            text = str(block.get("text", "")).strip()
            if not kind:
                issues.append(
                    f"Slide {expected_index} block {block_index} is missing kind."
                )
            if not text:
                issues.append(
                    f"Slide {expected_index} block {block_index} is missing text."
                )
            elif len(text) > max_block_chars:
                issues.append(
                    f"Slide {expected_index} block {block_index} is too long ({len(text)} > {max_block_chars})."
                )

        total_chars = slide_char_count(slide)
        if total_chars > max_total_chars:
            issues.append(
                f"Slide {expected_index} is too dense ({total_chars} > {max_total_chars})."
            )

    return issues


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate slides.json")
    parser.add_argument("slides", type=Path, help="Path to slides.json")
    args = parser.parse_args()

    issues = validate_slides(args.slides)
    if issues:
        print("Structured slide validation failed:")
        for issue in issues:
            print(f"- {issue}")
        return 1

    print(f"Structured slide validation passed: {args.slides}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

