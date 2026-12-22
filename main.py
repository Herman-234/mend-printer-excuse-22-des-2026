#!/usr/bin/env python3
"""Write the printer's jamming excuse (gate: <=160 chars, one line)."""
import os
from pathlib import Path

LINE = (
    "I jammed on page 2 of your visa form because page 1 called me "
    "reliable in writing, and I refuse to let that lie stand."
)

def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    if Path("/output").is_dir() and os.access("/output", os.W_OK):
        return Path("/output")
    return Path("./output")

def validate(line: str) -> str:
    assert "\n" not in line and 1 <= len(line) <= 160 and line.strip()
    return line

def main() -> None:
    validate(LINE)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)

if __name__ == "__main__":
    main()
