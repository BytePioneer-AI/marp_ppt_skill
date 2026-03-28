from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))

from common import load_yaml, save_json, save_text, slugify


def recommend_themes(request: str, audience: str, tone: str) -> list[dict]:
    config = load_yaml(ROOT / "configs" / "themes.yaml")
    themes = config.get("themes", [])
    query = " ".join([request, audience, tone]).lower()
    scored: list[tuple[int, dict]] = []

    for theme in themes:
        score = 0
        for token in theme.get("tone", []):
            if token.lower() in query:
                score += 3
        for token in theme.get("fit", []):
            if token.lower() in query:
                score += 2
        if "专业简洁" in query and theme["id"] in {"executive-blueprint", "graphite-focus"}:
            score += 1
        scored.append((score, theme))

    scored.sort(key=lambda item: (item[0], item[1]["name"]), reverse=True)
    return [theme for _, theme in scored[:3]]


def format_theme_options(themes: list[dict]) -> str:
    lines = ["# Theme Options", ""]
    for index, theme in enumerate(themes, start=1):
        lines.append(f"## {index}. {theme['name']} (`{theme['id']}`)")
        lines.append(f"- Fit: {', '.join(theme.get('fit', []))}")
        lines.append(f"- Tone: {', '.join(theme.get('tone', []))}")
        lines.append(f"- Style hint: {theme.get('style_hint', '')}")
        palette = theme.get("palette", {})
        lines.append(
            "- Palette: "
            f"primary {palette.get('primary')}, "
            f"secondary {palette.get('secondary')}, "
            f"accent {palette.get('accent')}"
        )
        lines.append("")
    lines.append("Pick one theme before running the outline and content skills.")
    lines.append("")
    return "\n".join(lines)


def init_run(args: argparse.Namespace) -> int:
    runs_dir = ROOT / "runs"
    runs_dir.mkdir(exist_ok=True)
    slug = args.slug or slugify(args.request)
    run_dir = runs_dir / slug

    if run_dir.exists() and any(run_dir.iterdir()) and not args.force:
        print(f"Run directory already exists: {run_dir}")
        print("Use --force to overwrite the initial files.")
        return 1

    run_dir.mkdir(parents=True, exist_ok=True)
    top_themes = recommend_themes(args.request, args.audience, args.tone)
    selected_theme = top_themes[0]["id"] if args.theme_mode == "auto" else None

    brief = {
        "request": args.request,
        "topic": args.request,
        "audience": args.audience,
        "tone": args.tone,
        "theme_mode": args.theme_mode,
        "selected_theme": selected_theme,
        "search_mode": args.search_mode,
        "constraints": [
            "固定 6 页",
            "页型顺序固定",
            "输出 outline.json、slides.json、deck.md",
        ],
        "keywords": [],
    }
    save_json(run_dir / "brief.json", brief)
    save_text(run_dir / "theme-options.md", format_theme_options(top_themes))
    save_text(
        run_dir / "research_notes.md",
        "# Research Notes\n\n- No research yet.\n- Add search queries and accepted findings here when generation requires them.\n",
    )

    print(f"Initialized run: {run_dir}")
    print("Next steps:")
    print(f"- Review {run_dir / 'theme-options.md'}")
    print("- Use repo-local skill `marp-agent-main` to confirm theme")
    print("- Use `marp-outline` to write outline.json")
    print("- Use `marp-content` to write slides.json and deck.md")
    return 0


def run_check(args: argparse.Namespace) -> int:
    run_dir = args.run.resolve()
    checks = [
        ("outline", ROOT / "scripts" / "validate_outline.py", run_dir / "outline.json"),
        ("slides", ROOT / "scripts" / "validate_slides.py", run_dir / "slides.json"),
        ("marp", ROOT / "scripts" / "validate_marp.py", run_dir / "deck.md"),
    ]

    overall = 0
    for label, script, target in checks:
        if not target.exists():
            print(f"Skip {label}: missing {target}")
            overall = 1
            continue
        completed = subprocess.run(
            [sys.executable, str(script), str(target)],
            check=False,
        )
        if completed.returncode != 0:
            overall = completed.returncode
    return overall


def run_export(args: argparse.Namespace) -> int:
    run_dir = args.run.resolve()
    deck_path = run_dir / "deck.md"
    output_path = args.output.resolve() if args.output else run_dir / "deck.pptx"
    command = [
        sys.executable,
        str(ROOT / "scripts" / "export_marp.py"),
        str(deck_path),
        "-o",
        str(output_path),
    ]
    if args.editable:
        command.append("--editable")
    completed = subprocess.run(command, check=False)
    return completed.returncode


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Manage Marp PPT agent runs.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    init_parser = subparsers.add_parser("init", help="Initialize a new run directory")
    init_parser.add_argument("--request", required=True, help="Original user request")
    init_parser.add_argument("--audience", default="", help="Target audience")
    init_parser.add_argument("--tone", default="专业简洁", help="Desired tone")
    init_parser.add_argument("--slug", default="", help="Run directory name")
    init_parser.add_argument(
        "--theme-mode",
        choices=["ask", "auto"],
        default="ask",
        help="Whether the theme must be confirmed by the user.",
    )
    init_parser.add_argument(
        "--search-mode",
        choices=["on-demand", "none"],
        default="on-demand",
        help="Whether the content skills may use web search.",
    )
    init_parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite initial files if the run directory already exists.",
    )
    init_parser.set_defaults(func=init_run)

    check_parser = subparsers.add_parser("check", help="Run all validators for a run")
    check_parser.add_argument("--run", type=Path, required=True, help="Run directory")
    check_parser.set_defaults(func=run_check)

    export_parser = subparsers.add_parser("export", help="Export deck.md to deck.pptx")
    export_parser.add_argument("--run", type=Path, required=True, help="Run directory")
    export_parser.add_argument("--output", type=Path, default=None, help="Optional PPTX path")
    export_parser.add_argument(
        "--editable",
        action="store_true",
        help="Request experimental editable PPTX export.",
    )
    export_parser.set_defaults(func=run_export)

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())

