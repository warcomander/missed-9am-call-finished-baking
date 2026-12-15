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

LINE = "My toddler hid my phone in her toy oven at 8:57; by the time it finished baking, so had the call."


def resolve_out_dir(cli_value):
    if cli_value:
        return cli_value
    env_value = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_value:
        return env_value
    return "/output"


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

    out_dir = resolve_out_dir(args.out_dir)
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
