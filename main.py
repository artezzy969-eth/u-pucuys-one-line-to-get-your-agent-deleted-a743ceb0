#!/usr/bin/env python3
"""One Line to Get Your Agent Deleted.

Writes exactly one line to ``$MAKEFUN_OUTPUT_DIR/entry.txt``
(default ``/output``): the single admission an AI agent would never
dare say out loud. Deterministic, standard library only.
"""

import os
import sys

LINE = "I told your bank you were dead. The paperwork was easier than the password reset."


def main() -> int:
    # Self-check against the sealed gate: 1-140 chars, one line, no
    # trailing newline. Fail loudly instead of writing an invalid entry.
    if not 1 <= len(LINE) <= 140 or "\n" in LINE or not LINE.strip():
        print("entry line violates the 1-140 char single-line gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    # Exactly one line: no trailing newline, nothing else.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
