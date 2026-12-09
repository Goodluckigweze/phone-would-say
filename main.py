#!/usr/bin/env python3
"""Entry for make.fun: The Funniest Thing Your Phone Would Say.

The phone keeps a list of every 'just one more video' and snitches
to the alarm clock. Lessons applied: #72 (exact count + a secret the
device knows), #124 (the device's own counter-move: it keeps the list
and acts on it), #122 (named artifact + an authority acting + the turn
back on the narrator), #85 (named artifacts, witnessed habit).

Second pass: tightened the count into one breath (colon form) and
sharpened the punch from "goes off an hour earlier now" to "rings an
hour early now" so the line is shorter and more repeatable.

RIVAL-directed revision: the final beat had no teeth (the alarm clock
is a peer device and an early ring is silenced in seconds), so the
phone now removes the snooze button itself — the revenge cannot be
dismissed at the first tap.
"""

import os

ENTRY = (
    "I keep a list of every time you said 'just one more video': "
    "1,847 entries, 63 last night. "
    "I sent the list to your alarm clock. "
    "It rings an hour early now, and I removed the snooze button."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
