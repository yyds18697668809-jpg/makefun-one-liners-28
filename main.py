#!/usr/bin/env python3
"""The pillow's midnight text, in one line ending with a period.

Writes one line (1-140 characters) to /output/entry.txt.
Set OUTPUT_DIR to override the output directory for local testing.
"""
import os
from pathlib import Path

LINE = (
    "12:00. We need to talk. You stole my cool side at 11:40, drooled "
    "at 11:57, and your ear is folded like a receipt. I'm not unfolding it."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.endswith(".")
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.txt"
    out.write_text(LINE + "\n", encoding="utf-8")
    out.chmod(0o644)
    print(LINE)
    print(f"chars={len(LINE)}")


if __name__ == "__main__":
    main()
