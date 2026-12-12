#!/usr/bin/env python3
"""Write the one-line Wi-Fi excuse entry to entry.txt.

Standard library only. The entry is written exactly as given, in UTF-8,
with no trailing newline, into the directory named by the
MAKEFUN_OUTPUT_DIR environment variable (default: /output).
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "You gave my password to 19 wedding guests, so I dropped out "
    "before your toaster could start livestreaming the vows."
)

MAX_CHARACTERS = 200

# Self-imposed guard rails: the excuse stays one tight line, so reject
# stray surrounding whitespace and any control character before writing.
FORBIDDEN_CONTROL_RANGES = ((0x00, 0x1F), (0x7F, 0x9F))
REQUIRED_SUBJECT = "You gave my password"


def _has_control_character(text: str) -> bool:
    return any(
        low <= ord(char) <= high
        for char in text
        for low, high in FORBIDDEN_CONTROL_RANGES
    )


def validate(entry: str) -> None:
    if not entry:
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_CHARACTERS:
        raise ValueError(
            f"entry must be at most {MAX_CHARACTERS} characters, "
            f"got {len(entry)}"
        )
    if entry != entry.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if _has_control_character(entry):
        raise ValueError("entry must not contain control characters")
    if not entry.startswith(REQUIRED_SUBJECT):
        raise ValueError("entry must open with the Wi-Fi's own accusation")


def main() -> int:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_bytes(ENTRY.encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
