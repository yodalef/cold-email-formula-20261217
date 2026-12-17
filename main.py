#!/usr/bin/env python3
"""Emit the cold email formula entry text.

The formula is a fill-in-the-blanks template: subject options up top,
a trigger-based opener, one low-friction ask, and a short bump for
three days later. Bracketed bits are the only parts a rep edits.
"""

import os

# Hard ceiling from the competition gate; the template sits under it.
MAX_CHARS = 1000

# The follow-up stays at two lines on purpose: a bump that reads like a
# second pitch gets deleted, while a polite either/or earns a reply.

FORMULA = """SUBJECT (pick one): [FirstName], quick idea for [Company] / [Trigger] at [Company]? / [Pain] fix in 15 min? / How [Peer] cut [Metric] by [X]%

Hi [FirstName],

Saw [Company] [trigger: just hired 12 reps / opened a second office / shipped a new product]. Teams at that stage usually run into [specific pain] right about now, so this seemed worth one note.

[Product] helps [role] [outcome] without [usual cost or hassle]. [Peer company] used it to [result with a number] in [timeframe], with no extra headcount.

Worth a look? Reply "send" and I'll share a 2-minute teardown of how [Company] could get the same, or we can grab 15 minutes Thursday instead. Your pick.

[YourName], [Title] at [Product]

P.S. Not your patch? Point me to whoever owns [area] and I'll leave you in peace.

FOLLOW-UP (3 days later):
[FirstName], floating this back up. Want the teardown, or should I close the loop? Either answer works for me."""


def deliver() -> int:
    """Write the formula to entry.txt under the output directory."""
    if not 1 <= len(FORMULA) <= MAX_CHARS:
        raise ValueError(f"formula is {len(FORMULA)} chars, limit {MAX_CHARS}")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(FORMULA)
    print(f"wrote {len(FORMULA)} characters to {target}")
    return len(FORMULA)


if __name__ == "__main__":
    deliver()
