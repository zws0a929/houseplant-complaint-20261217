#!/usr/bin/env python3
"""Write a one-line houseplant complaint text message to entry.txt.

The bounty asks for a single short funny line: the text message a
houseplant sends after being forgotten without water for a week.
The voice should carry quiet guilt, brittle dignity, sarcasm, or
a hint of menace, all inside one message.

Gate rules enforced here:
- UTF-8 text, between 1 and 160 characters inclusive.
- Exactly one line, with no embedded newline characters.
- Written to argv[1] when given, otherwise /output/entry.txt.
"""

import os
import sys

# The entry line itself. Sarcastic patience first ("no rush"),
# then brittle dignity via the will, then quiet menace: the mug
# the owner brags with is reclassified as evidence.
ENTRY = (
    "day 7 without water. no rush, i've updated my will — the "
    "fern gets my sunbeam, and your 'plant parent' mug is now evidence."
)

MIN_CHARS = 1
MAX_CHARS = 160
DEFAULT_OUTPUT = "/output/entry.txt"


def validate(text: str) -> str:
    """Return text if it passes the gate, otherwise raise ValueError."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing space")
    count = len(text)
    if count < MIN_CHARS or count > MAX_CHARS:
        raise ValueError(f"entry must be 1-160 chars, got {count}")
    # Ensure it round-trips as UTF-8 without loss.
    text.encode("utf-8").decode("utf-8")
    return text


def write_entry(path: str, text: str) -> None:
    """Validate, write, chmod 0644, and read back to verify."""
    validate(text)
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8") as handle:
        read_back = handle.read()
    if read_back != text + "\n":
        raise ValueError("read-back mismatch")
    validate(read_back.rstrip("\n"))


def main(argv: list[str]) -> int:
    """Entry point: optional argv[1] overrides the output path."""
    output_path = argv[1] if len(argv) > 1 else DEFAULT_OUTPUT
    write_entry(output_path, ENTRY)
    print(f"wrote {len(ENTRY)} chars to {output_path}: {ENTRY}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
