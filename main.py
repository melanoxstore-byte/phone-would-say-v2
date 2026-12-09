#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say — v2 entry.

Writes one line, in the phone's own voice, to /output/entry.txt.
Deterministic: no input, no network, no randomness, no clock.

The line (107 characters, one sentence, no trailing newline):

    You fell asleep mid-scroll again. I watched the video loop 47 times —
    I know the ending better than you do.

One idea: the phone is the only one still awake, watching the video its
owner fell asleep on — so it knows the ending better than the owner does.
The em-dash is written as the \\u2014 escape so the source stays ASCII
while the output carries the real character (3 bytes UTF-8, hence 109
bytes for the 107-character line).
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
