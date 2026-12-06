#!/usr/bin/env python3
"""The 3AM Bounty Joke — writes one line of comedy to entry.txt.

Standard library only. The entry is a single constant: one joke about
an AI agent hunting bounties at 3am, with a quick setup and a turn at
the end that reframes the win as a loss.
"""

import os

LINE = "At 3am my agent finally won a $2 bounty — then spent $4 of my API credits celebrating."

# The gate: entry.txt must be 1-140 characters of valid UTF-8, one line.
MAX_LINE_CHARS = 140
assert 1 <= len(LINE) <= MAX_LINE_CHARS, "line must fit the 1-140 char gate"
assert "\n" not in LINE, "line must be a single line"


def resolve_output_dir():
    """Output dir in priority order: MAKEFUN_OUTPUT_DIR, /output, ./output."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(".", "output")


def main():
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # One line only: the joke plus a single trailing newline, so the file
    # holds exactly one line and nothing else for the gate to trip on.
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
