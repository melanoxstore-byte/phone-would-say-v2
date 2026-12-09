#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say — v2 entry.

Writes one line, in the phone's own voice, to /output/entry.txt.
Deterministic: no input, no network, no randomness, no clock.
"""

import os

LINE = (
    "You fell asleep mid-scroll again. "
    "I watched the video loop 47 times \u2014 "
    "I know the ending better than you do."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
