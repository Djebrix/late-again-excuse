#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse.

Writes a single line — the funniest excuse for being late to work —
to entry.txt inside $ENTRY_OUTPUT_DIR (default /output).
Deterministic: same bytes on every run. Python 3 stdlib only.
"""

import os

LINE = "My calendar marked me out of office for a public holiday that doesn't exist, and I don't argue with my calendar."

assert 1 <= len(LINE) < 160, f"LINE must be 1-159 chars, got {len(LINE)}"


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
