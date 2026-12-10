#!/usr/bin/env python3
"""The Printer Excuse Open — make.fun bounty entry.

Writes one line to /output/entry.txt: the excuse for the missing report
when the printer died at 4:59.
Deterministic, no network.
"""
import os

LINE = "The printer died at 4:59, so the report is now a dramatic reading \u2014 I will perform it live at the meeting, with sound effects."
# 126 chars: one line, the printer died at 4:59, the report becomes a live performance.


def main():
    assert 1 <= len(LINE) <= 160, f"entry is {len(LINE)} chars, limit is 1-160"
    assert LINE.strip() == LINE and "\n" not in LINE, "entry must be a single line"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
