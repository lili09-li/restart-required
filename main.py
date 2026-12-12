#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Prints exactly one line -- the 'restart required to install updates'
popup rewritten to say what it actually means -- and writes that same
line to /output/entry.txt, where the make.fun grader reads it.

The line is deterministic: no input, no network, no randomness.
"""

from pathlib import Path

MAX_CHARS = 199

LINE = (
    "Restart required: 'Later' is decorative. I will reboot mid-screen-share, "
    "eat your 40 unsaved tabs and final_v7_REAL.docx, and call the wreckage "
    "an update."
)


def validate(line: str) -> None:
    """Guard the entry: the grader accepts exactly one line, 1-199 chars.

    Fail loudly instead of silently submitting an invalid entry if the
    line is ever edited past the limit or into more than one line.
    """
    if not 1 <= len(line) <= MAX_CHARS:
        raise SystemExit(f"line is {len(line)} chars, limit {MAX_CHARS}")
    if "\n" in line or "\r" in line:
        raise SystemExit("line must be exactly one line")


def main() -> None:
    validate(LINE)
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
