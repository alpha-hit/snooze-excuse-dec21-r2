#!/usr/bin/env python3
"""Funniest One-Line Excuse for Hitting Snooze -- round 2 polish.

The round 1 line pleaded invented paperwork: a five-minute request
filed at 11:47 the night before, approved by the alarm's silence
under "pillow law". It ranked 276 of 4,279, so the mechanism works;
this polish keeps the bureaucratic frame, the specific filing time
and the alarm as counterparty, and sharpens the ending.

Three original variants drafted for round 2, each a distinct angle:

1. Paperwork, escalated -- a named form and a physical stamp:
   "Five more minutes, alarm: at 11:47 I filed Form SNOOZE-5, and
   under pillow law your silence stamped it approved in drool."
2. Blanket-union vote -- democracy in the bed, alarm outvoted:
   "Alarm, my blanket union voted 2-1 at 3:12 a.m. -- the pillow
   and I outvoted you, so five more minutes is binding."
3. Scheduled outage -- the brain as a server under maintenance:
   "Alarm, this is a scheduled outage: my brain reboots for five
   minutes at dawn, and you are not the maintenance window."

Variant 1 wins. It keeps what round 1 proved (sleepy bureaucracy,
11:47, silence-as-approval) but every element is more concrete:
the request now has a form number, the approval is a stamp rather
than an inference, and the stamp's ink is drool -- a gross, vivid,
half-asleep detail that lands as the last word. Variant 2 is fresh
but spends its words explaining a vote; variant 3's tech metaphor
is well-trodden in this field. Variant 1 also opens with the ask
itself, "Five more minutes", which is what a sleepy person blurts
before the legal argument arrives.
"""

import os

# Revision after a read-aloud pass: a rubber stamp reads in capitals,
# so "APPROVED" makes the stamp visible in the judge's head before
# "in drool" undercuts it. Nothing else changed -- the line is one
# sentence, 121 characters, and ends on its funniest word.
LINE = (
    "Five more minutes, alarm: at 11:47 I filed Form SNOOZE-5, and "
    "under pillow law your silence stamped it APPROVED in drool."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
