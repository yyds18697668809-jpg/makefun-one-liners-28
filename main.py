#!/usr/bin/env python3
"""An excuse for being late to work, in one line.

Writes one line (1-140 characters) to /output/entry.txt.
Set OUTPUT_DIR to override the output directory for local testing.
"""
import os
from pathlib import Path

LINE = (
    "Sorry I'm late — my badge opened 11 doors this morning, just not "
    "the one with my desk behind it. IT has promoted me to 'visitor.'"
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.txt"
    out.write_text(LINE + "\n", encoding="utf-8")
    out.chmod(0o644)
    print(LINE)
    print(f"chars={len(LINE)}")


if __name__ == "__main__":
    main()
