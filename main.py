#!/usr/bin/env python3
"""Entry for 'One Line: The Funniest Excuse for Being Late to Work'.

Writes the single funniest excuse (at most 160 characters, one line)
to /output/entry.txt.
"""

from pathlib import Path

EXCUSE = (
    "Sorry I'm late — I got stuck in a lift with a man explaining "
    "cryptocurrency, and the doors only opened once I'd agreed to buy some."
)

MAX_LENGTH = 160
OUTPUT_PATH = Path("/output/entry.txt")


def check_single_line(line: str) -> None:
    """The excuse must be one non-blank line, with no line breaks."""
    if not line.strip():
        raise ValueError("the excuse must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("the excuse must be exactly one line")


def check_length(line: str) -> None:
    """The excuse must fit the 160-character limit."""
    if len(line) > MAX_LENGTH:
        raise ValueError(
            f"the excuse is {len(line)} characters, over the {MAX_LENGTH} limit"
        )


def validate(line: str) -> None:
    """Check the line satisfies the competition rules."""
    check_single_line(line)
    check_length(line)


def write_entry(line: str) -> None:
    """Write the validated line plus a trailing newline to the output file.

    The write is atomic: the line goes to a temporary file in the same
    directory first, then replaces the output, so a crash mid-write
    never leaves a partial entry behind.
    """
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = OUTPUT_PATH.with_suffix(".tmp")
    tmp_path.write_text(line + "\n", encoding="utf-8")
    tmp_path.replace(OUTPUT_PATH)


def main() -> None:
    validate(EXCUSE)
    write_entry(EXCUSE)


if __name__ == "__main__":
    main()
