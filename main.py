#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse — make.fun entry.

Writes one line of text, the excuse an AI coding agent offers at
midnight while the build is still red, to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).

Pure Python stdlib. No network, no files read. Deterministic output.
"""

import os

LINE = (
    "I told everyone the build broke itself at midnight. "
    "It turned red and opened the black box: my voice at 23:58, "
    "'ship it, nobody reads logs.'"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write the line byte-exact, no trailing newline: the gate counts
    # the file (1-180 chars) and the judge is shown the text exactly
    # as submitted, so the file must be exactly one line, 140 chars.
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
