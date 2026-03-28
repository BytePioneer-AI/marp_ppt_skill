from __future__ import annotations

import argparse
import html
from datetime import datetime
from pathlib import Path
from typing import Any

from common import ROOT, load_json
from trace_utils import (
    TRACE_FILE_NAME,
    configured_artifact_names,
    load_trace_events,
    now_iso,
    trace_html_path,
)


TEMPLATE_PATH = ROOT / "assets" / "trace-template.html"

ACTOR_MAP = {
    "workflow": "工作流",
    "user": "用户",
    "skill": "技能",
    "script": "脚本",
}

STATUS_MAP = {
    "started": "开始",
    "completed": "完成",
    "failed": "失败",
    "waiting": "等待",
    "skipped": "跳过",
    "info": "信息",
}

STAGE_MAP = {
    "theme-selection": "主题选择",
    "outline": "大纲生成",
    "content": "内容生成",
    "validation": "校验",
    "export": "导出",
}

ACTION_MAP = {
    "prepare-theme-options": "准备主题候选",
    "select-theme": "确认主题",
    "generate-outline": "生成大纲",
    "generate-deck-content": "生成页面内容",
    "validate-outline": "校验大纲",
    "validate-slides": "校验结构化页面",
    "validate-marp": "校验 Marp 文稿",
    "quality-checks": "汇总校验结果",
    "export-pptx": "导出 PPTX",
}


def format_file_size(size: int) -> str:
    if size < 1024:
        return f"{size} B"
    if size < 1024 * 1024:
        return f"{size / 1024:.1f} KB"
    return f"{size / (1024 * 1024):.1f} MB"


def artifact_rows(run_dir: Path) -> str:
    rows: list[str] = []
    for artifact_name in configured_artifact_names():
        path = run_dir / artifact_name
        exists = path.exists()
        status_class = "present" if exists else "missing"
        status_text = "已生成" if exists else "缺失"
        href = html.escape(path.name)
        size = format_file_size(path.stat().st_size) if exists else "-"
        modified = (
            datetime.fromtimestamp(path.stat().st_mtime).astimezone().isoformat(timespec="seconds")
            if exists
            else "-"
        )
        filename = html.escape(artifact_name)
        link = f'<a href="{href}">{filename}</a>' if exists else filename
        rows.append(
            "<tr>"
            f"<td>{link}</td>"
            f'<td class="artifact-status {status_class}">{status_text}</td>'
            f"<td>{html.escape(size)}</td>"
            f"<td>{html.escape(modified)}</td>"
            "</tr>"
        )
    return "\n".join(rows)


def event_card(event: dict[str, Any]) -> str:
    status = str(event.get("status", "info"))
    summary = str(event.get("summary", "")).strip() or "无摘要"
    meta = event.get("meta", {})
    artifacts = event.get("artifacts", [])
    localized_stage = STAGE_MAP.get(str(event.get("stage", "")), str(event.get("stage", "")))
    localized_action = ACTION_MAP.get(str(event.get("action", "")), str(event.get("action", "")))
    localized_actor = ACTOR_MAP.get(str(event.get("actor", "")), str(event.get("actor", "")))
    localized_status = STATUS_MAP.get(status, status)

    meta_html = ""
    if meta:
        meta_items = "".join(
            f"<li><strong>{html.escape(str(key))}</strong>: {html.escape(str(value))}</li>"
            for key, value in meta.items()
        )
        meta_html = f'<div class="event-meta"><div class="event-label">元数据</div><ul>{meta_items}</ul></div>'

    artifact_html = ""
    if artifacts:
        artifact_items = "".join(
            f'<li><a href="{html.escape(str(item).split("/")[-1])}">{html.escape(str(item))}</a></li>'
            for item in artifacts
        )
        artifact_html = f'<div class="event-meta"><div class="event-label">关联产物</div><ul>{artifact_items}</ul></div>'

    return (
        f'<article class="event-card status-{html.escape(status)}">'
        '<div class="event-header">'
        f'<div><div class="event-stage">{html.escape(localized_stage)}</div>'
        f'<h3>{html.escape(localized_action)}</h3></div>'
        f'<div class="event-badges"><span class="badge actor">{html.escape(localized_actor)}</span>'
        f'<span class="badge status">{html.escape(localized_status)}</span></div>'
        "</div>"
        f'<div class="event-time">{html.escape(str(event.get("ts", "")))}</div>'
        f'<p class="event-summary">{html.escape(summary)}</p>'
        f"{artifact_html}"
        f"{meta_html}"
        "</article>"
    )


def timeline_html(events: list[dict[str, Any]]) -> str:
    if not events:
        return '<div class="empty">当前还没有链路事件。</div>'
    return "\n".join(event_card(event) for event in events)


def summary_cards(run_dir: Path, events: list[dict[str, Any]]) -> str:
    brief_path = run_dir / "brief.json"
    brief = load_json(brief_path) if brief_path.exists() else {}
    latest = events[-1] if events else {}

    cards = [
        ("运行标识", run_dir.name),
        ("主题", str(brief.get("topic", "未设置"))),
        ("受众", str(brief.get("audience", "未设置"))),
        ("已选主题", str(brief.get("selected_theme") or "等待选择")),
        ("最新状态", STATUS_MAP.get(str(latest.get("status", "idle")), "空闲")),
        ("事件数", str(len(events))),
    ]

    return "\n".join(
        "<div class=\"summary-card\">"
        f"<div class=\"summary-label\">{html.escape(label)}</div>"
        f"<div class=\"summary-value\">{html.escape(value)}</div>"
        "</div>"
        for label, value in cards
    )


def render_trace(run_dir: Path, output_path: Path | None = None) -> Path:
    events = load_trace_events(run_dir)
    template = TEMPLATE_PATH.read_text(encoding="utf-8")
    target = output_path.resolve() if output_path else trace_html_path(run_dir)

    page = (
        template.replace("__PAGE_TITLE__", html.escape(f"链路追踪 · {run_dir.name}"))
        .replace("__RUN_NAME__", html.escape(run_dir.name))
        .replace("__RUN_PATH__", html.escape(str(run_dir.resolve())))
        .replace("__GENERATED_AT__", html.escape(now_iso()))
        .replace("__SUMMARY_CARDS__", summary_cards(run_dir, events))
        .replace("__TIMELINE_ITEMS__", timeline_html(events))
        .replace("__ARTIFACT_ROWS__", artifact_rows(run_dir))
        .replace("__TRACE_FILE_NAME__", TRACE_FILE_NAME)
    )

    target.write_text(page, encoding="utf-8")
    return target


def main() -> int:
    parser = argparse.ArgumentParser(description="Render trace.html from trace.jsonl.")
    parser.add_argument("run", type=Path, help="Run directory")
    parser.add_argument("-o", "--output", type=Path, default=None, help="Optional HTML output path")
    args = parser.parse_args()

    output = render_trace(args.run.resolve(), args.output)
    print(f"Rendered trace HTML: {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
