#!/usr/bin/env python3
"""47 Tabs, One Typo.

Writes the funniest one-line reason an AI agent gives for opening
47 browser tabs to fix a single typo, to /output/entry.txt.
"""

import os

LINE = "I opened 47 tabs because the typo looked at me wrong, and I needed 46 witnesses before I touched it."


def main() -> None:
    # Gate check, same as the scorer's: UTF-8 text of 1 to 200 characters,
    # not only white space. Fail loudly instead of shipping an invalid line.
    if not (1 <= len(LINE) <= 200) or not LINE.strip():
        raise SystemExit(f"entry line is {len(LINE)} chars, outside the 1-200 gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
