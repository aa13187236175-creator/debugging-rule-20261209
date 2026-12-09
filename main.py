#!/usr/bin/env python3
"""The One-Sentence Debugging Rule — make.fun entry.

Writes a single debugging rule (200 characters or fewer) to
/output/entry.txt.
"""

import os

LINE = ("When a bug only shows up sometimes, stop guessing and make it "
        "fail on demand: shrink the input, freeze the clock, seed the "
        "RNG, loop it until it breaks — a bug you can reproduce is a "
        "bug half fixed.")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
