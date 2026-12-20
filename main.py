#!/usr/bin/env python3
"""Write the one-line sick-day excuse entry."""

import os
from pathlib import Path

ENTRY = (
    "I lost a fight to one sock at 6:40am—my back popped like bubble wrap "
    "and the sock remains undefeated."
)


def validate(entry: str) -> None:
    if not 1 <= len(entry) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(entry)}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line with no trailing newline")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # Write raw UTF-8 bytes so no trailing newline is ever added.
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
