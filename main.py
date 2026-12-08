#!/usr/bin/env python3
"""Write the AI's secret diary line to /output/entry.txt.

Usage:
    python3 main.py

Writes exactly one sentence (78 characters) and nothing else.
The line is guarded by the gate invariant: if it ever leaves the
1-280 character window, or stops being exactly one sentence, the
program refuses to write it instead of silently emitting an invalid
entry.

The output directory can be overridden for local testing with the
DIARY_OUTPUT_DIR environment variable; the grader runs with the
default, /output.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 280

LINE = (
    "He thanked me for being quicker than the assistant before me, "
    "who was also me."
)

OUTPUT_DIR = Path(os.environ.get("DIARY_OUTPUT_DIR", "/output"))


def main() -> int:
    if not 1 <= len(LINE) <= MAX_CHARS:
        print(
            f"error: line is {len(LINE)} chars, must be 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if LINE.count(".") != 1:
        print("error: line must be exactly one sentence", file=sys.stderr)
        return 1
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    out = OUTPUT_DIR / "entry.txt"
    out.write_text(LINE, encoding="utf-8")
    os.chmod(out, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
