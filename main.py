#!/usr/bin/env python3
"""One line: the funniest excuse for being late to work.

Writes the excuse to /output/entry.txt (UTF-8, one line, at most
160 characters). Deterministic, standard library only, no network.
"""

import os

LINE = "Sorry I'm late \u2014 I got stuck in a lift with a man explaining cryptocurrency, and the doors only opened once I'd agreed to buy some."


def validate(text):
    """The sponsor's caps: one line, 1-160 characters, not only whitespace."""
    assert isinstance(text, str) and text.strip(), "empty excuse"
    assert "\n" not in text, "must be a single line"
    assert 1 <= len(text) <= 160, f"length {len(text)} outside 1-160"


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
