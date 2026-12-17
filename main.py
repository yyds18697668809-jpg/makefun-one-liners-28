#!/usr/bin/env python3
"""A Wi-Fi router's confession, in one line.

Writes one line (1-280 characters) to /output/entry.txt.
Set OUTPUT_DIR to override the output directory for local testing.
"""
import os
from pathlib import Path

LINE = (
    "I don't die at 11:47. I hand your TV a new address, forget it, "
    "then blame the film for asking who it is. The printer you haven't "
    "used since 2021 keeps priority. It has manners."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.txt"
    out.write_text(LINE + "\n", encoding="utf-8")
    out.chmod(0o644)
    print(LINE)
    print(f"chars={len(LINE)}")


if __name__ == "__main__":
    main()
