"""Funniest One-Line Review of Your Own Life in 2026.

Writes the entry line to /output/entry.txt, as the program/v1 harness
expects. The line is a critic-style self-review: a rating up front, a
setup that promises personal growth, and a turn that reveals the growth
was only filing.
"""

import os

ENTRY = (
    "Two stars for my 2026: I finally got my life together \u2014 "
    "alphabetically, in a folder of unpaid bills."
)


def validate(text: str) -> str:
    """Hold the line to the gate: 1-200 characters, one sentence."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be a single sentence ending in a period")
    if "\n" in text:
        raise ValueError("entry must be one line")
    return text


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(validate(ENTRY))


if __name__ == "__main__":
    main()
