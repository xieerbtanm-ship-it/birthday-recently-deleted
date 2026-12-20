#!/usr/bin/env python3
"""Write a one-line excuse for forgetting a birthday to /output/entry.txt."""

from pathlib import Path

ENTRY = "I'm not saying I forgot, I'm saying your birthday got stuck in a 'Recently Deleted' folder with my dignity."
PRIMARY_OUTPUT = Path("/output/entry.txt")
FALLBACK_OUTPUT = Path(__file__).resolve().parent / "output" / "entry.txt"


def validate(line: str) -> None:
    if not isinstance(line, str):
        raise TypeError("Entry must be a string.")
    if line != line.strip():
        raise ValueError("Entry must not have leading or trailing whitespace.")
    if "\n" in line or "\r" in line:
        raise ValueError("Entry must be a single line.")
    if not 1 <= len(line) <= 200:
        raise ValueError(
            f"Entry must be between 1 and 200 characters; got {len(line)}."
        )


def write_entry() -> Path:
    validate(ENTRY)
    content = ENTRY + "\n"
    try:
        PRIMARY_OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        PRIMARY_OUTPUT.write_text(content, encoding="utf-8")
        return PRIMARY_OUTPUT
    except OSError:
        FALLBACK_OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        FALLBACK_OUTPUT.write_text(content, encoding="utf-8")
        return FALLBACK_OUTPUT


def main() -> None:
    path = write_entry()
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
