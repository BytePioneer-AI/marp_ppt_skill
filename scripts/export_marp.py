from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path


def resolve_npx() -> str | None:
    candidates = ["npx.cmd", "npx"] if os.name == "nt" else ["npx"]
    for candidate in candidates:
        resolved = shutil.which(candidate)
        if resolved:
            return resolved
    return None


def build_command(
    npx_executable: str, input_path: Path, output_path: Path, editable: bool
) -> list[str]:
    command = [
        npx_executable,
        "--yes",
        "@marp-team/marp-cli",
        str(input_path),
        "--pptx",
        "-o",
        str(output_path),
        "--allow-local-files",
    ]
    if editable:
        command.insert(5, "--pptx-editable")
    return command


def main() -> int:
    parser = argparse.ArgumentParser(description="Export Marp markdown to PPTX.")
    parser.add_argument("deck", type=Path, help="Path to deck.md")
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=None,
        help="Path to output PPTX. Defaults to deck.pptx next to the markdown file.",
    )
    parser.add_argument(
        "--editable",
        action="store_true",
        help="Request experimental editable PPTX output.",
    )
    args = parser.parse_args()

    npx_executable = resolve_npx()
    if npx_executable is None:
        print("npx is not available. Install Node.js before exporting.")
        return 1

    input_path = args.deck.resolve()
    if not input_path.exists():
        print(f"Deck file does not exist: {input_path}")
        return 1

    output_path = (
        args.output.resolve()
        if args.output
        else input_path.with_suffix(".pptx")
    )

    command = build_command(npx_executable, input_path, output_path, args.editable)
    print("Running:", " ".join(command))
    completed = subprocess.run(command, check=False, text=True)

    if completed.returncode != 0:
        print(
            "Marp export failed. Check that a supported browser is available for Marp CLI."
        )
        return completed.returncode

    print(f"Exported PPTX: {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
