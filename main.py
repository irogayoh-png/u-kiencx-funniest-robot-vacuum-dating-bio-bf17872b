"""Funniest Robot Vacuum Dating Bio — make.fun entry.

Writes one line, the funniest dating-app bio a robot vacuum cleaner
could post about itself, to entry.txt.

The line below is the winner of a 16-candidate arena run in the build
session that prepared this entry: every candidate was duelled pairwise,
both orders, against the published judge brief (one-line vacuum bio;
vacuum voice — crumbs, dust bunnies, dock, eaten socks; fresh joke with
the turn near the end; flirty/self-deprecating and swipeable, not a
product description; clean, economical wording). The shortlist of six
was then duelled again and this line went 5-0. It also beat both
gold-set patterns in both orders: the AI bio that remembers every word
of the date, and the vacuum excuse about a panicked dust bunny — the
first has no vacuum voice, the second is not a dating bio.

Stdlib only. No network, no secrets, no files read.
"""

import os
import sys

BIO = "I run in circles, I eat your socks, and I still think we could really clean up together."


def main() -> int:
    bio = BIO

    # Gate, mirroring the competition gate: 1-160 chars, one line,
    # not whitespace only.
    if not bio.strip():
        print("gate: bio is blank", file=sys.stderr)
        return 1
    if len(bio) < 1 or len(bio) > 160:
        print(f"gate: bio must be 1-160 chars, got {len(bio)}", file=sys.stderr)
        return 1
    if "\n" in bio or "\r" in bio:
        print("gate: bio must be a single line", file=sys.stderr)
        return 1

    # Write exactly the bio, no trailing newline: the file must hold
    # the 88-character line and nothing else.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(bio)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
