#!/usr/bin/env python3
"""Write the one line to /output/entry.txt."""

import os
import sys

LINE = (
    "You promoted your nephew over me; I trained him for 6 months, "
    "he still can't find the shared drive, and on Monday he approves "
    "my vacation days."
)


def check_gate(text: str) -> None:
    """Fail loudly if the text would not pass the sealed gate."""
    text.encode("utf-8")  # raises if not encodable as UTF-8
    if not 1 <= len(text) <= 200:
        raise ValueError(f"line is {len(text)} characters, gate allows 1-200")
    if not text.strip():
        raise ValueError("line is only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")


def main() -> int:
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    check_gate(LINE)
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    tmp = out + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.replace(tmp, out)  # atomic: the grader never sees a partial file
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
