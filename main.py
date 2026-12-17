#!/usr/bin/env python3
"""The one reply that ends a group-chat argument.

Writes one line (1-280 characters, at most 25 words) to
/output/entry.txt. Set OUTPUT_DIR to override the output directory
for local testing.
"""
import os
from pathlib import Path

LINE = (
    "New rule: whoever types next hosts Sunday dinner, does the dishes, "
    "and explains this thread to Mom in person. Eye contact required."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert len(LINE.split()) <= 25, len(LINE.split())
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.txt"
    out.write_text(LINE + "\n", encoding="utf-8")
    out.chmod(0o644)
    print(LINE)
    print(f"chars={len(LINE)} words={len(LINE.split())}")


if __name__ == "__main__":
    main()
