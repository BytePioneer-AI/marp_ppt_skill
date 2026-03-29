from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(ROOT / "scripts"))

from common import load_json, load_yaml, save_json, save_text, slugify
from render_trace import render_trace
from trace_utils import append_trace_event, build_event, parse_meta_items


TRACE_EVENT_REGISTRY: dict[str, dict] = {
    "theme-options-ready": {
        "actor": "workflow",
        "stage": "theme-selection",
        "action": "prepare-theme-options",
        "status": "waiting",
        "summary": "已初始化运行目录并生成主题候选，等待用户明确选择主题。",
        "artifacts": ["brief.json", "theme-options.md", "research_notes.md"],
    },
    "theme-selected": {
        "actor": "user",
        "stage": "theme-selection",
        "action": "select-theme",
        "status": "completed",
        "summary": "已选择主题，可以继续后续生成。",
        "artifacts": ["brief.json"],
    },
    "outline-started": {
        "actor": "skill",
        "stage": "outline",
        "action": "generate-outline",
        "status": "started",
        "summary": "开始生成大纲。",
        "artifacts": [],
    },
    "outline-completed": {
        "actor": "skill",
        "stage": "outline",
        "action": "generate-outline",
        "status": "completed",
        "summary": "已写入 outline.json，且通过大纲校验。",
        "artifacts": ["outline.json"],
    },
    "outline-failed": {
        "actor": "skill",
        "stage": "outline",
        "action": "generate-outline",
        "status": "failed",
        "summary": "大纲生成或校验失败。",
        "artifacts": ["outline.json"],
    },
    "content-started": {
        "actor": "skill",
        "stage": "content",
        "action": "generate-deck-content",
        "status": "started",
        "summary": "开始生成结构化页面内容和最终文稿。",
        "artifacts": [],
    },
    "content-completed": {
        "actor": "skill",
        "stage": "content",
        "action": "generate-deck-content",
        "status": "completed",
        "summary": "已写入 slides.json 和 deck.md，且通过内容校验。",
        "artifacts": ["slides.json", "deck.md"],
    },
    "content-failed": {
        "actor": "skill",
        "stage": "content",
        "action": "generate-deck-content",
        "status": "failed",
        "summary": "结构化页面生成、文稿组装或校验失败。",
        "artifacts": ["slides.json", "deck.md"],
    },
}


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


def theme_map() -> dict[str, dict]:
    config = load_yaml(ROOT / "configs" / "themes.yaml")
    return {theme["id"]: theme for theme in config.get("themes", [])}


def record_trace(
    run_dir: Path,
    *,
    actor: str,
    stage: str,
    action: str,
    status: str,
    summary: str,
    artifacts: list[str] | None = None,
    meta: dict | None = None,
) -> None:
    event = build_event(
        run_dir,
        actor=actor,
        stage=stage,
        action=action,
        status=status,
        summary=summary,
        artifacts=artifacts,
        meta=meta,
    )
    append_trace_event(run_dir, event)
    render_trace(run_dir)


def record_named_trace(
    run_dir: Path,
    event_id: str,
    *,
    summary: str | None = None,
    artifacts: list[str] | None = None,
    meta: dict | None = None,
) -> None:
    definition = TRACE_EVENT_REGISTRY[event_id]
    merged_artifacts = list(definition.get("artifacts", []))
    for artifact in artifacts or []:
        if artifact not in merged_artifacts:
            merged_artifacts.append(artifact)
    record_trace(
        run_dir,
        actor=str(definition["actor"]),
        stage=str(definition["stage"]),
        action=str(definition["action"]),
        status=str(definition["status"]),
        summary=summary or str(definition["summary"]),
        artifacts=merged_artifacts,
        meta=meta or {},
    )


def format_theme_options(themes: list[dict]) -> str:
    lines = ["# Theme Options", ""]
    for index, theme in enumerate(themes, start=1):
        lines.append(f"## {index}. {theme['name']} (`{theme['id']}`)")
        lines.append(f"- Fit: {', '.join(theme.get('fit', []))}")
        lines.append(f"- Tone: {', '.join(theme.get('tone', []))}")
        lines.append(f"- Design direction: {theme.get('design_direction', '')}")
        lines.append(f"- Signature motif: {theme.get('signature_motif', '')}")
        font = theme.get("font", {})
        lines.append(
            "- Typography: "
            f"heading {font.get('heading')}, "
            f"body {font.get('body')}"
        )
        lines.append(f"- Style hint: {theme.get('style_hint', '')}")
        palette = theme.get("palette", {})
        lines.append(
            "- Palette: "
            f"primary {palette.get('primary')}, "
            f"secondary {palette.get('secondary')}, "
            f"accent {palette.get('accent')}"
        )
        if theme.get("layout_principles"):
            lines.append("- Layout principles: " + "; ".join(theme.get("layout_principles", [])))
        if theme.get("avoid"):
            lines.append("- Avoid: " + "; ".join(theme.get("avoid", [])))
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
    brief = {
        "request": args.request,
        "topic": args.request,
        "audience": args.audience,
        "tone": args.tone,
        "theme_mode": "ask",
        "selected_theme": None,
        "search_mode": args.search_mode,
        "constraints": [
            "固定 6 页",
            "页型顺序固定",
            "输出 outline.json、slides.json、deck.md",
            "必须至少执行一次搜索并记录到 research_notes.md",
        ],
        "keywords": [],
    }
    save_json(run_dir / "brief.json", brief)
    save_text(run_dir / "theme-options.md", format_theme_options(top_themes))
    save_text(
        run_dir / "research_notes.md",
        "# Research Notes\n\n"
        f"- search_mode: {args.search_mode}\n"
        "- Status: Pending at least one web search before outline and content generation.\n\n"
        "## Search Log\n"
        "- Query: \n"
        "- Adopted: \n"
        "- Ignored: \n",
    )
    record_named_trace(
        run_dir,
        "theme-options-ready",
        meta={
            "audience": args.audience or "Not set",
            "tone": args.tone,
            "recommended_themes": ", ".join(theme["id"] for theme in top_themes),
        },
    )

    print(f"Initialized run: {run_dir}")
    print("Next steps:")
    print(f"- Review {run_dir / 'theme-options.md'}")
    print("- Ask the user to choose one theme")
    print("- Run at least one web search and capture Query / Adopted / Ignored notes")
    print("- After the theme is confirmed, use `marp-outline` to write outline.json")
    print("- Then use `marp-content` to write slides.json and deck.md")
    return 0


def select_theme(args: argparse.Namespace) -> int:
    run_dir = args.run.resolve()
    brief_path = run_dir / "brief.json"
    if not brief_path.exists():
        print(f"Missing brief.json: {brief_path}")
        return 1

    themes = theme_map()
    if args.theme not in themes:
        print(f"Unknown theme id: {args.theme}")
        print("Available themes:")
        for theme_id in themes:
            print(f"- {theme_id}")
        return 1

    brief = load_json(brief_path)
    brief["theme_mode"] = "ask"
    brief["selected_theme"] = args.theme
    save_json(brief_path, brief)

    chosen_theme = themes[args.theme]
    record_named_trace(
        run_dir,
        "theme-selected",
        summary=f"已选择主题 `{args.theme}`，可以继续后续生成。",
        meta={
            "theme_id": args.theme,
            "theme_name": chosen_theme.get("name", args.theme),
        },
    )
    print(f"Selected theme for {run_dir.name}: {args.theme}")
    return 0


def mark_trace(args: argparse.Namespace) -> int:
    run_dir = args.run.resolve()
    meta = parse_meta_items(args.meta)
    record_named_trace(
        run_dir,
        args.event,
        summary=args.summary or None,
        artifacts=args.files,
        meta=meta,
    )
    print(f"Recorded trace event for {run_dir.name}: {args.event}")
    return 0


def run_check(args: argparse.Namespace) -> int:
    run_dir = args.run.resolve()
    checks = [
        (
            "research",
            [
                sys.executable,
                str(ROOT / "scripts" / "validate_research.py"),
                str(run_dir / "research_notes.md"),
                "--brief",
                str(run_dir / "brief.json"),
            ],
            [run_dir / "research_notes.md", run_dir / "brief.json"],
        ),
        (
            "outline",
            [sys.executable, str(ROOT / "scripts" / "validate_outline.py"), str(run_dir / "outline.json")],
            [run_dir / "outline.json"],
        ),
        (
            "slides",
            [sys.executable, str(ROOT / "scripts" / "validate_slides.py"), str(run_dir / "slides.json")],
            [run_dir / "slides.json"],
        ),
        (
            "marp",
            [sys.executable, str(ROOT / "scripts" / "validate_marp.py"), str(run_dir / "deck.md")],
            [run_dir / "deck.md"],
        ),
    ]

    overall = 0
    for label, command, targets in checks:
        missing_targets = [target for target in targets if not target.exists()]
        if missing_targets:
            print(f"Skip {label}: missing {missing_targets[0]}")
            record_trace(
                run_dir,
                actor="workflow",
                stage="validation",
                action=f"validate-{label}",
                status="skipped",
                summary=f"已跳过 {label} 校验，因为目标文件不存在。",
                artifacts=[target.name for target in targets],
            )
            overall = 1
            continue
        record_trace(
            run_dir,
            actor="workflow",
                stage="validation",
                action=f"validate-{label}",
                status="started",
                summary=f"开始 {label} 校验。",
                artifacts=[target.name for target in targets],
            )
        completed = subprocess.run(
            command,
            check=False,
        )
        if completed.returncode != 0:
            record_trace(
                run_dir,
                actor="workflow",
                stage="validation",
                action=f"validate-{label}",
                status="failed",
                summary=f"{label} 校验失败，退出码为 {completed.returncode}。",
                artifacts=[target.name for target in targets],
            )
            overall = completed.returncode
        else:
            record_trace(
                run_dir,
                actor="workflow",
                stage="validation",
                action=f"validate-{label}",
                status="completed",
                summary=f"{label} 校验通过。",
                artifacts=[target.name for target in targets],
            )
    record_trace(
        run_dir,
        actor="workflow",
        stage="validation",
        action="quality-checks",
        status="completed" if overall == 0 else "failed",
        summary="已完成所有可用校验。" if overall == 0 else "校验流程结束，但存在一个或多个失败项。",
        artifacts=["brief.json", "research_notes.md", "outline.json", "slides.json", "deck.md"],
    )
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
    record_trace(
        run_dir,
        actor="workflow",
        stage="export",
        action="export-pptx",
        status="started",
        summary="开始将 deck.md 导出为 PPTX。",
        artifacts=["deck.md", output_path.name],
        meta={"editable": str(bool(args.editable)).lower()},
    )
    completed = subprocess.run(command, check=False)
    record_trace(
        run_dir,
        actor="workflow",
        stage="export",
        action="export-pptx",
        status="completed" if completed.returncode == 0 else "failed",
        summary="已成功导出 PPTX。" if completed.returncode == 0 else f"PPTX 导出失败，退出码为 {completed.returncode}。",
        artifacts=["deck.md", output_path.name],
        meta={"editable": str(bool(args.editable)).lower()},
    )
    return completed.returncode


def run_render_trace(args: argparse.Namespace) -> int:
    run_dir = args.run.resolve()
    output = render_trace(run_dir, args.output)
    print(f"Rendered trace HTML: {output}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Manage Marp PPT agent runs.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    init_parser = subparsers.add_parser("init", help="Initialize a new run directory")
    init_parser.add_argument("--request", required=True, help="Original user request")
    init_parser.add_argument("--audience", default="", help="Target audience")
    init_parser.add_argument("--tone", default="专业简洁", help="Desired tone")
    init_parser.add_argument("--slug", default="", help="Run directory name")
    init_parser.add_argument(
        "--search-mode",
        choices=["required", "on-demand"],
        default="required",
        help="Whether the content skills must use web search or may use it on demand.",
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

    select_theme_parser = subparsers.add_parser("select-theme", help="Persist the user-selected theme for a run")
    select_theme_parser.add_argument("--run", type=Path, required=True, help="Run directory")
    select_theme_parser.add_argument("--theme", required=True, help="Theme id from configs/themes.yaml")
    select_theme_parser.set_defaults(func=select_theme)

    mark_parser = subparsers.add_parser("mark", help="Record a predefined trace event for a run")
    mark_parser.add_argument("--run", type=Path, required=True, help="Run directory")
    mark_parser.add_argument(
        "--event",
        required=True,
        choices=sorted(TRACE_EVENT_REGISTRY),
        help="Predefined event id",
    )
    mark_parser.add_argument("--summary", default="", help="Optional summary override")
    mark_parser.add_argument(
        "--file",
        action="append",
        default=[],
        dest="files",
        help="Artifact path relative to the run directory. Repeat for multiple files.",
    )
    mark_parser.add_argument(
        "--meta",
        action="append",
        default=[],
        help="Metadata in key=value form. Repeat for multiple items.",
    )
    mark_parser.set_defaults(func=mark_trace)

    export_parser = subparsers.add_parser("export", help="Export deck.md to deck.pptx")
    export_parser.add_argument("--run", type=Path, required=True, help="Run directory")
    export_parser.add_argument("--output", type=Path, default=None, help="Optional PPTX path")
    export_parser.add_argument(
        "--editable",
        action="store_true",
        help="Request experimental editable PPTX export.",
    )
    export_parser.set_defaults(func=run_export)

    render_trace_parser = subparsers.add_parser("render-trace", help="Render trace.html for a run")
    render_trace_parser.add_argument("--run", type=Path, required=True, help="Run directory")
    render_trace_parser.add_argument("--output", type=Path, default=None, help="Optional HTML output path")
    render_trace_parser.set_defaults(func=run_render_trace)

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
