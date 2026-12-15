#!/usr/bin/env python3
"""Finished Baking — one believable excuse for the missed 9 AM call.

Writes a single one-line excuse to entry.txt in the output directory.
The output directory defaults to /output and can be overridden with
--out-dir or the MAKEFUN_OUTPUT_DIR environment variable (for local tests).
Deterministic: the same line is written on every run, UTF-8, one line.
No trailing newline is added, so the file holds exactly the excuse itself:
97 characters, inside the 1-120 character gate, ready to send as-is.
"""

import argparse
import os
import sys

# The excuse itself: a real morning mishap (toddler, toy oven, 8:57)
# with the punch inside the line — the phone and the call both finished.
# No alarm clock, no traffic, no oversleeping.
LINE = (
    "My toddler hid my phone in her toy oven at 8:57; "
    "by the time it finished baking, so had the call."
)

# The gate accepts 1-120 characters of UTF-8 text, not only whitespace.
MAX_CHARS = 120


def resolve_out_dir(cli_value):
    if cli_value:
        return cli_value
    env_value = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_value:
        return env_value
    return "/output"


def check_line(line):
    if not line.strip():
        raise ValueError("excuse must not be only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(f"excuse is {len(line)} chars, gate allows {MAX_CHARS}")
    if "\n" in line:
        raise ValueError("excuse must stay on one line")
    return line


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the one-line excuse to entry.txt."
    )
    parser.add_argument(
        "--out-dir",
        default=None,
        help="Output directory (default: $MAKEFUN_OUTPUT_DIR or /output).",
    )
    args = parser.parse_args(argv)

    line = check_line(LINE)
    out_dir = resolve_out_dir(args.out_dir)
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
