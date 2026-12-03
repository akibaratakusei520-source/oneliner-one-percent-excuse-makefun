#!/usr/bin/env python3
"""The One Percent Excuse — make.fun entry.

Writes one line: the excuse a laptop gives as it dies at one percent
battery. The laptop spends its last percent on its resignation.
"""

import os

LINE = "One percent left, and I'm spending it on my resignation — effective immediately, no notice period, no forwarding address."

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
