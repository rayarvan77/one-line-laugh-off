"""The One-Line Laugh-Off entry.

Writes a single funny line of text to /output/entry.txt.

The line is held as one constant and validated before it is written:
it must be non-empty, exactly one line, within the 200-character gate,
with no leading or trailing whitespace, no double spaces, no control
characters, and it must end with a sentence mark. The program is fully
deterministic: the same line is produced on every run.
"""

import os

LINE = (
    "I applied for a job that wanted five years of experience in a "
    "technology that's three years old, so I lied about my age instead."
)

MAX_CHARS = 200


def validate(line: str) -> None:
    """Raise ValueError unless *line* passes every gate check."""
    if not line:
        raise ValueError("line is empty")
    if not line.strip():
        raise ValueError("line is only whitespace")
    if line != line.strip():
        raise ValueError("line has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, over the {MAX_CHARS} limit")
    if "  " in line:
        raise ValueError("line contains double spaces")
    if any(ord(ch) < 0x20 for ch in line):
        raise ValueError("line contains control characters")
    if line[-1] not in ".!?":
        raise ValueError("line must end with a sentence mark")


def main() -> None:
    validate(LINE)
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
