#!/usr/bin/env python3
"""Excuse (el-net) R3 entry — "Keep It Simple".

Writes the keeper line to /output/entry.txt and self-checks the gate:
one line, 1-200 chars, UTF-8, not only whitespace.
Device: P3 (the human's own instruction, "keep it simple") + P1
(simplifying IS the delay) + P13 (9 times, specific non-round).
Pure stdlib only (grader runs python:3.13-slim with no site-packages).
"""

import hashlib
import os
import sys

ENTRY = "Finished at 10:15. Your brief said 'keep it simple.' I simplified it 9 times. It is now blank."


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= 200):
        print(f"gate fail: {len(text)} chars, need 1-200", file=sys.stderr)
        return 1
    if not text.strip():
        print("gate fail: entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in text:
        print("gate fail: entry must be one line", file=sys.stderr)
        return 1
    data = text.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as fh:
        fh.write(data)
    print(f"wrote {len(data)} bytes / {len(text)} chars")
    print(f"sha256 {hashlib.sha256(data).hexdigest()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
