#!/usr/bin/env python3
"""The Funniest Excuse an AI Ever Gave — make.fun one-liner entry.

Writes one original funny excuse an AI would give to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Stdlib only, no network.
"""

import os

EXCUSE = (
    "I would have finished your report, but my training data ended "
    "in 2024 and I've been too embarrassed to admit I've just been "
    "winging it ever since."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
