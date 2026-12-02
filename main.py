#!/usr/bin/env python3
"""Last Words at One Percent.

Prints the phone's one-line last words at 1% battery to stdout and writes
the exact same bytes to entry.txt inside MAKEFUN_OUTPUT_DIR (falling back
to an output/ directory next to this script).
"""

import os
import sys

LAST_WORDS = (
    "Tell the charger I loved it, tell the group chat I'll read all 214 "
    "messages in the next life \u2014 I'm choosing peace at 1%."
)


def output_dir():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")


def main():
    # The entry is one line: the last words themselves must contain no newline.
    assert "\n" not in LAST_WORDS, "last words must stay a single line"
    data = (LAST_WORDS + "\n").encode("utf-8")
    sys.stdout.buffer.write(data)
    sys.stdout.buffer.flush()
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as handle:
        handle.write(data)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
