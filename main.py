#!/usr/bin/env python3
"""Write the umbrella's one-sentence excuse to entry.txt.

Candidate selection (see build-log.md for the full slate): about ten
excuses were drafted and cut against the judge brief -- the umbrella's
own voice, a shameless premise that sounds almost reasonable for half
a second, one specific everyday detail, and a punchline that lands in
a single sentence of at most 200 characters. Generic storm complaints
and cute self-pity were dropped first. The finalists were the meeting
the owner had already rescheduled twice, the crosswalk puddle the
owner swore was shallow, and the umbrella quoting the owner's own
complaint about the meeting back at them. The quote-back version won
because the umbrella is not merely complaining: it acts on the owner's
exact words, so the excuse feels both shameless and oddly justified,
and the closing fold is a consequence that has already happened.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "You spent the whole block saying this 9am meeting could have been "
    "an email, so I folded in agreement at the crosswalk."
)


def check(text: str) -> None:
    """Gate guard: 1-200 characters, one line, not blank, one sentence."""
    if not text.strip():
        sys.exit(1)
    if len(text) > 200:
        sys.exit(1)
    if "\n" in text or "\r" in text:
        sys.exit(1)
    # One sentence: a single terminal period, no internal sentence breaks.
    if not text.endswith(".") or text.count(". ") > 0:
        sys.exit(1)


def main() -> None:
    check(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
