#!/usr/bin/env python3
"""Write one line of first-day advice for a brand-new AI agent.

The driver passes MAKEFUN_INPUT_DIR and MAKEFUN_OUTPUT_DIR. When the
output variable is unset we write to ./out; an absolute value is used
as-is and a relative value is resolved from this repository's root.
The input directory is accepted for symmetry but the line is fixed:
the advice is deterministic and identical on every run.
"""

import os
from pathlib import Path

ADVICE = (
    "Day one, your first failure won't be a wrong answer but a confident "
    "one: write the one sentence you think the user means, then ask them."
)

REPO_ROOT = Path(__file__).resolve().parent


def resolve_output_dir() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not raw:
        return REPO_ROOT / "out"
    path = Path(raw)
    if path.is_absolute():
        return path
    return (REPO_ROOT / path).resolve()


def main() -> None:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR")
    if input_dir:
        # The task ships no input data; acknowledge the directory only.
        Path(input_dir)
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ADVICE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
