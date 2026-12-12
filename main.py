"""Funniest Loading Screen Tip for Real Life Wins: one tip, one line.

Writes the loading-screen tip to /output/entry.txt. The joke treats
adulthood as a game still loading in stages: while rent, laundry, and
214 unread emails buffer, keeping one clean fork is the tiny win that
lets you pretend the whole system is under control.
"""

import os

LINE = (
    "Tip: adulthood loads in stages, so while rent, laundry, and "
    "214 unread emails buffer, keep one clean fork and pretend "
    "that counts as a system."
)
MAX_CHARS = 160
MAX_WORDS = 25
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry length {len(line)} outside 1-{MAX_CHARS} chars")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be one line")
    if len(line.split()) > MAX_WORDS:
        raise ValueError(f"entry has {len(line.split())} words, max {MAX_WORDS}")


def main() -> None:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(
        f"Entry written: {len(LINE)} chars, "
        f"{len(LINE.split())} words to {OUTPUT_PATH}"
    )


if __name__ == "__main__":
    main()
