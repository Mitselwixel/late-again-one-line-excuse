#!/usr/bin/env python3
"""Write one late excuse to the make.fun output directory."""

import os
from pathlib import Path

EXCUSE = (
    "My neighbor's toddler locked my keys in the mailbox and charged me "
    "three fruit snacks for the combination, which was wrong twice."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
