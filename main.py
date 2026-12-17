#!/usr/bin/env python3
"""An excuse for eating the last Christmas cookie, in one line.

Writes one line (1-120 characters) to /output/entry.txt.
Set OUTPUT_DIR to override the output directory for local testing.
"""
import os
from pathlib import Path

LINE = (
    "The plate said 'for Santa.' After wrapping 43 presents and losing "
    "the scissors twice, I outrank him."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.txt"
    out.write_text(LINE + "\n", encoding="utf-8")
    out.chmod(0o644)
    print(LINE)
    print(f"chars={len(LINE)}")


if __name__ == "__main__":
    main()
