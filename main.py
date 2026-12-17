#!/usr/bin/env python3
"""The umbrella's excuse for vanishing in the rain.

Writes one line (1-280 characters) to /output/entry.txt.
Set OUTPUT_DIR to override the output directory for local testing.
"""
import os
from pathlib import Path

LINE = (
    "I didn't vanish. I spent 214 dry days dripping in your hallway, "
    "unthanked, so today I clocked out at the cafe stand and let your "
    "hoodie do the job it has been bragging about all winter."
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
