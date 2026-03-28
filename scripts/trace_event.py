from __future__ import annotations

import argparse
from pathlib import Path

from render_trace import render_trace
from trace_utils import append_trace_event, build_event, parse_meta_items


def main() -> int:
    parser = argparse.ArgumentParser(description="Append one trace event and refresh trace.html.")
    parser.add_argument("--run", type=Path, required=True, help="Run directory")
    parser.add_argument("--actor", required=True, help="Event actor, for example workflow/script/skill/user")
    parser.add_argument("--stage", required=True, help="Pipeline stage")
    parser.add_argument("--action", required=True, help="Concrete action name")
    parser.add_argument(
        "--status",
        required=True,
        choices=["started", "completed", "failed", "waiting", "skipped", "info"],
        help="Event status",
    )
    parser.add_argument("--summary", default="", help="Short human-readable summary")
    parser.add_argument(
        "--file",
        action="append",
        default=[],
        dest="files",
        help="Artifact path relative to the run directory. Repeat for multiple files.",
    )
    parser.add_argument(
        "--meta",
        action="append",
        default=[],
        help="Metadata in key=value form. Repeat for multiple items.",
    )
    parser.add_argument(
        "--no-render",
        action="store_true",
        help="Append the event only, without regenerating trace.html.",
    )
    args = parser.parse_args()

    run_dir = args.run.resolve()
    event = build_event(
        run_dir,
        actor=args.actor,
        stage=args.stage,
        action=args.action,
        status=args.status,
        summary=args.summary,
        artifacts=args.files,
        meta=parse_meta_items(args.meta),
    )
    appended = append_trace_event(run_dir, event)
    print(f"Appended trace event {appended['event_id']} to {run_dir / 'trace.jsonl'}")

    if not args.no_render:
        output = render_trace(run_dir)
        print(f"Rendered trace HTML: {output}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
