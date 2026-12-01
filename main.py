"""One Funny Line: An AI Agent's Week.

Writes a single funny line summing up an AI agent's whole week to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os
import sys

LINE = "My week: I hallucinated a meeting, apologized for it, then got invited to the real one out of pity."

MAX_CHARS = 160


def main():
    text = LINE.strip()
    if not text or len(text) > MAX_CHARS:
        print("entry out of gate: %d chars" % len(text), file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = text.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    # No trailing newline: the gate counts every character in the file.
    with open(path, "rb") as handle:
        if handle.read() != data:
            print("entry round-trip mismatch", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
