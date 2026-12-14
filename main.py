"""Phone battery at 3%: one line, delivered deadpan.

The entry is a single sentence in the voice of a phone battery on
its last 3% charge, summing up the choices that led here. It was
picked from 64 candidates across two pairwise tournaments: the
winner had to show the behaviour, escalate inside one sentence,
and close on a twist noun instead of explaining the joke.
"""

import os
import sys

ENTRY = (
    "You texted 'on my way' from the shower, checked if your ex "
    "saw it, and at 3%, I die as your alibi."
)

MAX_WORDS = 25
MAX_CHARS = 200


def validate(text):
    """Hold the line to the competition gate before writing it."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry must not be blank")
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("entry must be one line")
    words = stripped.split()
    if not 1 <= len(words) <= MAX_WORDS:
        raise ValueError(f"entry must be 1-{MAX_WORDS} words, got {len(words)}")
    if not 1 <= len(stripped) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(stripped)}")
    return stripped


def output_path():
    """The grader reads /output/entry.txt; local runs may redirect."""
    override = os.environ.get("ENTRY_OUTPUT")
    if override:
        return override
    return "/output/entry.txt"


def main():
    text = validate(ENTRY)
    path = output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
