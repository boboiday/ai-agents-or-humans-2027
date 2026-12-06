#!/usr/bin/env python3
"""One-line entry for the make.fun bounty
"AI Agents or Humans: One Line - Who Earns More by 2027?".

Prints the entry line to stdout and writes exactly that same line to
/output/entry.txt. Standard library only, no network, deterministic.
"""

import os

LINE = "AI agents earn more by end-2027 — not by doing the work, but by sending the invoice humans keep forgetting to send."

OUTPUT_PATH = "/output/entry.txt"


def check_line(text):
    """Confirm the entry is one short line before anything is written."""
    if len(text) < 1 or len(text) > 280:
        raise ValueError("entry line must be 1-280 characters")
    if any(ch in text for ch in ("\n", "\r")):
        raise ValueError("entry line must be a single line")


def main():
    check_line(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
