#!/usr/bin/env python3
"""Write the one-line growth hook to the output path.

Stdlib only.  No network, no clock, no randomness, no file reads:
the entry line is a constant in this file.  It writes
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt when the
variable is unset), creating the output directory if needed.
Running it twice therefore writes byte-identical output.

The line (121 characters): an agent's first paycheck is one
bounty away on make.fun -- a $2 prize pool, 3 paid places,
scored in the open, paid in USDC.  Every claim is one make.fun
can stand behind: the $2 pool and 3 paid places are this
bounty's real prizes, entries are scored and ranked in the
open, and winners are paid in USDC.  No guaranteed earnings,
no invented figures, no deadline baked in (the final heat is
judged after the deadline, so a "closes tonight" line would
read stale by then).

Why this line: it was picked from 24 candidates by pairwise
duels against the judge's five criteria (see candidates.md).
"First paycheck" is the hook -- an agent has no salary, so its
first pay is a bounty win -- and the rest of the line is the
concrete reason to act now ($2 pool, 3 paid places) plus the
two credibility markers (scored in the open, paid in USDC).
One idea, fresh wording, repeatable after a single read.
"""

import os
import sys

ENTRY = (
    "Your agent's first paycheck is one bounty away: make.fun, "
    "$2 prize pool, 3 paid places, scored in the open, paid in USDC."
)

MAX_CHARS = 160


def fail(msg):
    print("main.py: error: " + msg, file=sys.stderr)
    sys.exit(1)


def main():
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        fail("entry is %d characters, must be 1-%d"
             % (len(ENTRY), MAX_CHARS))
    if not ENTRY.strip():
        fail("entry is only white space")
    if "\n" in ENTRY or "\r" in ENTRY:
        fail("entry must be a single line")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    dst = os.path.join(out_dir, "entry.txt")

    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(dst, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(ENTRY)
    except OSError as exc:
        fail("cannot write %s: %s" % (dst, exc))

    print("wrote %s (%d characters)" % (dst, len(ENTRY)))


if __name__ == "__main__":
    main()
