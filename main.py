#!/usr/bin/env python3
"""Write the ETH price call to the grader's output file.

Standard library only. Reads entry.txt next to this program and writes its
contents unchanged to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "r", encoding="utf-8") as f:
        text = f.read()
    # The gate requires 1-240 non-blank characters; fail loudly instead of
    # writing an entry the grader would reject.
    if not 1 <= len(text.strip()) <= 240:
        print("entry.txt must hold 1-240 non-blank characters", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
