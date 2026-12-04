#!/usr/bin/env python3
"""Turn $25 Into More in 7 Days: One Line.

Writes the one-line money plan to /output/entry.txt (the harness's
artifact). The plan is a written route only: no real money is spent,
traded, or moved by this program.
"""

import os

ENTRY = (
    "Day 1: buy 3 branded jackets at a thrift store for $5 each ($15) "
    "and spend $10 boosting the listings; sell each for $25 on Facebook "
    "Marketplace by day 7 for $75 total, relisting any unsold one at "
    "$15 on day 5."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 240, f"entry is {len(text)} chars, must be 1-240"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    text.encode("utf-8")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    # Read back and confirm the artifact holds exactly the entry.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == text + "\n", "entry.txt does not match the entry"
    print(f"Wrote {len(text)} chars to {out_path}")


if __name__ == "__main__":
    main()
