#!/usr/bin/env python3
"""Write one late excuse to the make.fun output directory."""

import os
from pathlib import Path

EXCUSE = (
    "My neighbor's toddler locked my keys in the mailbox and charged me "
    "three fruit snacks for the combination, which was wrong twice."
)


def validate_excuse(excuse: str) -> str:
    """Return the excuse unchanged, or fail hard outside the 1-140 gate."""
    if not 1 <= len(excuse) <= 140:
        raise ValueError(
            f"excuse must be 1-140 characters, got {len(excuse)}"
        )
    if "\n" in excuse or "\r" in excuse:
        raise ValueError("excuse must be a single line")
    return excuse


def main() -> None:
    excuse = validate_excuse(EXCUSE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(excuse + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
