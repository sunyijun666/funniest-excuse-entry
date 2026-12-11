#!/usr/bin/env python3
"""make.fun entry: Funniest One-Line Excuse for Being Late.

Prints exactly one line of at most 200 characters, and writes that same
line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt), the file
the judge compares.
"""
import os

LINE = "Sorry I'm late \u2014 I was on time, but my GPS took me on a tour of the city I didn't ask for."

if __name__ == "__main__":
    assert "\n" not in LINE and len(LINE) <= 200, f"line invalid: {len(LINE)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
