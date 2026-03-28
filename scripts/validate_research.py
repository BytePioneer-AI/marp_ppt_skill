from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

from common import load_json


PLACEHOLDER_MARKERS = (
    "No research yet.",
    "未执行外部搜索",
    "This sample was drafted without live web search.",
    "Pending at least one web search",
)

QUERY_RE = re.compile(r"(?im)^\s*[-*]?\s*(Query|查询词)\s*:\s*\S+")
ADOPTED_RE = re.compile(r"(?im)^\s*[-*]?\s*(Adopted|采用)\s*:\s*\S+")
IGNORED_RE = re.compile(r"(?im)^\s*[-*]?\s*(Ignored|忽略)\s*:\s*\S+")


def validate_research(research_path: Path, brief_path: Path) -> list[str]:
    issues: list[str] = []

    if not research_path.exists():
        return [f"Missing research notes: {research_path}"]
    if not brief_path.exists():
        return [f"Missing brief file: {brief_path}"]

    brief = load_json(brief_path)
    search_mode = str(brief.get("search_mode", "on-demand")).strip().lower()
    text = research_path.read_text(encoding="utf-8").strip()

    if not text:
        issues.append("research_notes.md is empty.")
        return issues

    if search_mode != "required":
        return issues

    for marker in PLACEHOLDER_MARKERS:
        if marker in text:
            issues.append(
                f"research_notes.md still contains placeholder text for required search mode: {marker}"
            )

    if not QUERY_RE.search(text):
        issues.append(
            "research_notes.md must include at least one 'Query:' entry when search_mode is required."
        )
    if not ADOPTED_RE.search(text):
        issues.append(
            "research_notes.md must include at least one 'Adopted:' entry when search_mode is required."
        )
    if not IGNORED_RE.search(text):
        issues.append(
            "research_notes.md must include at least one 'Ignored:' entry when search_mode is required."
        )

    return issues


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate research_notes.md against brief.json")
    parser.add_argument("research", type=Path, help="Path to research_notes.md")
    parser.add_argument("--brief", type=Path, required=True, help="Path to brief.json")
    args = parser.parse_args()

    issues = validate_research(args.research, args.brief)
    if issues:
        print("Research validation failed:")
        for issue in issues:
            print(f"- {issue}")
        return 1

    print(f"Research validation passed: {args.research}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
