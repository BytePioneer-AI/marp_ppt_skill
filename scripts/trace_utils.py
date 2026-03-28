from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path
from typing import Any
from uuid import uuid4

from common import ROOT, load_yaml


TRACE_FILE_NAME = "trace.jsonl"
TRACE_HTML_NAME = "trace.html"


def trace_file_path(run_dir: Path) -> Path:
    return run_dir / TRACE_FILE_NAME


def trace_html_path(run_dir: Path) -> Path:
    return run_dir / TRACE_HTML_NAME


def now_iso() -> str:
    return datetime.now().astimezone().isoformat(timespec="seconds")


def normalize_artifacts(run_dir: Path, artifacts: list[str] | None) -> list[str]:
    if not artifacts:
        return []

    normalized: list[str] = []
    for artifact in artifacts:
        candidate = Path(artifact)
        if candidate.is_absolute():
            try:
                candidate = candidate.resolve().relative_to(run_dir.resolve())
            except ValueError:
                candidate = Path(candidate.name)
        normalized.append(candidate.as_posix())
    return normalized


def parse_meta_items(items: list[str] | None) -> dict[str, str]:
    payload: dict[str, str] = {}
    for item in items or []:
        if "=" not in item:
            raise ValueError(f"Metadata must use key=value form: {item}")
        key, value = item.split("=", 1)
        payload[key.strip()] = value.strip()
    return payload


def build_event(
    run_dir: Path,
    *,
    actor: str,
    stage: str,
    action: str,
    status: str,
    summary: str = "",
    artifacts: list[str] | None = None,
    meta: dict[str, Any] | None = None,
) -> dict[str, Any]:
    return {
        "event_id": uuid4().hex,
        "ts": now_iso(),
        "run_id": run_dir.name,
        "actor": actor,
        "stage": stage,
        "action": action,
        "status": status,
        "summary": summary,
        "artifacts": normalize_artifacts(run_dir, artifacts),
        "meta": meta or {},
    }


def load_trace_events(run_dir: Path) -> list[dict[str, Any]]:
    trace_path = trace_file_path(run_dir)
    if not trace_path.exists():
        return []

    events: list[dict[str, Any]] = []
    for line in trace_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        events.append(json.loads(line))
    return events


def append_trace_event(run_dir: Path, event: dict[str, Any]) -> dict[str, Any]:
    trace_path = trace_file_path(run_dir)
    trace_path.parent.mkdir(parents=True, exist_ok=True)

    payload = dict(event)

    with trace_path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(payload, ensure_ascii=False))
        handle.write("\n")

    return payload


def configured_artifact_names() -> list[str]:
    config = load_yaml(ROOT / "configs" / "generation_rules.yaml")
    contract = config.get("artifact_contract", {})
    names = [str(name) for name in contract.values()]
    names.extend(["deck.pptx", TRACE_FILE_NAME, TRACE_HTML_NAME])

    deduped: list[str] = []
    for name in names:
        if name not in deduped:
            deduped.append(name)
    return deduped
