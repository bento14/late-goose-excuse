#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late (v2): write one excuse line to
/output/entry.txt.

Chosen by the copywriter method: 25 candidates drafted, shortlist scored on
the judge's criteria, then a 5-pass edit. This v2 replaces the v1 goose line
(round 1 rank 29/2970) only because it beat it head-to-head on the criteria
in order: it is plainly an excuse for being late, it gets two laughs instead
of one (the absurd imprinting, then the deadpan claim of fatherhood), its
turn is rarer than a goose at a crossing, it stays tight at 61 characters,
and its last three words are the part a friend would repeat. The semicolon
is deliberate: read aloud, the pause lets the fatherhood land deadpan.
"""

import os

# Setup: an ordinary crossing, an irreversible attachment formed on it.
SETUP = "A duckling imprinted on me at the crossing"
# Reveal: the speaker did not just get delayed; he gained a dependent.
REVEAL = "I'm a father now"


def build_line() -> str:
    """Join setup and reveal into the single excuse line."""
    return f"{SETUP}; {REVEAL}."


def validate(line: str) -> str:
    """Gate: one line, 1-200 characters, not only whitespace."""
    if not line or len(line) > 200 or not line.strip():
        raise ValueError("entry must be 1-200 non-blank characters")
    if "\n" in line.strip():
        raise ValueError("entry must be a single line")
    return line


def main() -> None:
    line = validate(build_line())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
