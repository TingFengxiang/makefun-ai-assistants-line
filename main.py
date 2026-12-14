#!/usr/bin/env python3
"""Write the AI-assistant one-liner to /output/entry.txt.

Praise first, then the one thing it cannot remember.
"""
import os
from pathlib import Path

PRAISE = "Living with an AI assistant is great:"
CAVEAT = "it remembers everything except why I opened the fridge."

ENTRY_LINE = f"{PRAISE} {CAVEAT}"


def write_entry() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    write_entry()
