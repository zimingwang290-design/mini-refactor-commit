"""
Module for generating the 3 a.m. AI refactor commit message competition entry.
"""

import os
from pathlib import Path

MAX_CHARS = 160
ENTRY_TEXT = """Successfully deleted production timezone validation so database timestamps could finally achieve spiritual liberation."""


def main() -> None:
    text = ENTRY_TEXT.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"Length {len(text)} exceeds MAX_CHARS {MAX_CHARS}"

    output_dir_str = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_dir = Path(output_dir_str)
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_path = output_dir / "entry.txt"
    entry_path.write_text(text, encoding="utf-8")
    entry_path.chmod(0o644)

    print(len(text))


if __name__ == "__main__":
    main()
