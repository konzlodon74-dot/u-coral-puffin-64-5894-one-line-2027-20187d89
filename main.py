#!/usr/bin/env python3
"""One Line, 2027 — writes a single bold prediction to /output/entry.txt.

The line ranks all three assets in one breath: gold demoted to desk
decoration, Bitcoin promoted to boring infrastructure, AI left as the
only holding that still compounds by learning.
"""
import os

LINE = (
    "By 2027, gold is a paperweight, Bitcoin is plumbing, "
    "and AI is the only thing in your portfolio that can still learn."
)

assert 1 <= len(LINE) <= 200, f"line length {len(LINE)} out of range 1..200"
assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
