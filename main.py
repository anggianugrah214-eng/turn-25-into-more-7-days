#!/usr/bin/env python3
"""Turn $25 Into More in 7 Days: One Line.

Writes the one-line money plan to /output/entry.txt (the harness's
artifact). The plan is a written route only: no real money is spent,
traded, or moved by this program.
"""

import os
import sys

ENTRY = (
    "Day 1: buy 3 branded jackets at a thrift store for $5 each ($15) "
    "and spend $10 boosting the listings; sell each for $25 on Facebook "
    "Marketplace by day 7 for $75 total, relisting any unsold one at "
    "$15 on day 5."
)

MIN_CHARS = 1
MAX_CHARS = 240


def validate(text: str) -> list[str]:
    """Check the entry line against the gate; return a list of problems."""
    problems = []
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        problems.append(
            f"entry is {len(text)} chars, must be {MIN_CHARS}-{MAX_CHARS}"
        )
    if text != text.strip() or not text.strip():
        problems.append("entry must not be blank or padded with whitespace")
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    if any(ord(ch) < 32 for ch in text):
        problems.append("entry must not contain control characters")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("entry must be valid UTF-8 text")
    return problems


def main() -> int:
    text = ENTRY.strip()
    problems = validate(text)
    if problems:
        for problem in problems:
            print(f"INVALID: {problem}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    # Read back and confirm the artifact holds exactly the entry.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text + "\n":
        print("INVALID: entry.txt does not match the entry", file=sys.stderr)
        return 1
    print(f"OK: wrote {len(text)} chars to {out_path}")
    print(f"OK: entry is one line of {len(text)} chars (limit {MAX_CHARS})")
    print("OK: entry.txt verified against the entry line")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
