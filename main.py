#!/usr/bin/env python3
"""Cold Email Formula Any Sales Team Can Send.

Writes a reusable cold-email formula to /output/entry.txt, the file
the make.fun gate checks (UTF-8 text, at most 1000 characters).

The formula is deliberately boring in the best way: three subject
lines to rotate, a personalization opener with placeholders a rep
can fill in 30 seconds, one low-friction call to action, and a
follow-up that adds value instead of just "bumping this up".
"""

import os
import sys

MESSAGE = """COLD EMAIL FORMULA (fill the [brackets], send Tue-Thu 8-10am)

SUBJECTS (rotate): 1) [FirstName], quick idea for [Company]  2) Saw [trigger event]  3) 14% more [metric]?

OPENER: Hi [FirstName] — saw [Company] just [trigger: hired 3 AEs / launched X / opened a Berlin office]. Teams at that stage usually hit [specific pain] around week 6. We helped [similar company] cut [pain] from [before] to [after] in [timeframe] by [one-line mechanism].

CTA: Worth a 15-min look Thursday 10:30? If not, reply "no" and I'll close the loop.

FOLLOW-UP (day 4): [FirstName], made you a 2-min teardown of [Company]'s [funnel/page] — 3 fixes, no pitch. Want me to send it?

BREAKUP (day 9): Should I close your file, [FirstName]? A one-word reply is fine — "later" works too.

RULES: one ask per email, under 75 words, plain text, no attachments, personalization must be true, stop after the breakup."""


def output_path() -> str:
    """Where the entry goes: /output/entry.txt, overridable for local tests."""
    override = os.environ.get("MAKEFUN_OUTPUT")
    if override:
        return override
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    text = MESSAGE.strip()
    assert text, "entry must not be empty"
    assert len(text) + 1 <= 1000, f"entry is {len(text)} chars, gate allows 1000"
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
