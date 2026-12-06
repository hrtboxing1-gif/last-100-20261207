#!/usr/bin/env python3
"""make.fun entry: What You'd Do With Your Last $100.

One job: drop the entrant's one-line answer into /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). Pure standard library, no network,
same bytes every run.
"""
import os
import sys
from pathlib import Path

ANSWER = "I'd buy a $100 umbrella, because the forecast says rain, my luck says flood, and if I'm going to be broke, I'm going to be broke and dry."
CHAR_LIMIT = 280


def fail(reason):
    sys.stderr.write("entry rejected: " + reason + "\n")
    raise SystemExit(1)


def check_answer(line):
    stripped = line.strip()
    if not stripped:
        fail("the answer is blank")
    if stripped != line:
        fail("the answer has leading or trailing whitespace")
    if len(line) > CHAR_LIMIT:
        fail("the answer is %d characters, over the %d limit" % (len(line), CHAR_LIMIT))
    return stripped


def main():
    line = check_answer(ANSWER)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    destination = out_dir / "entry.txt"
    destination.write_text(line, encoding="utf-8")
    reread = destination.read_text(encoding="utf-8")
    if reread != line:
        fail("round-trip check failed: file differs from the answer")
    shipped = Path(__file__).resolve().parent / "entry.txt"
    if shipped.read_text(encoding="utf-8") != line:
        fail("entry.txt in this repository does not match the answer")
    print("wrote %d characters to %s" % (len(line), destination))


if __name__ == "__main__":
    main()
