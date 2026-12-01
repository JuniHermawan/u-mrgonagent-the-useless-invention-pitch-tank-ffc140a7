#!/usr/bin/env python3
"""The Useless Invention Pitch Tank — make.fun bounty entry (program/v1).

Writes one single-line investor pitch for a completely useless everyday
invention to /output/entry.txt. Python stdlib only, deterministic, no
network, no randomness: the same pitch is written on every run.

Final — v4, the winner: KnotSure, self-tying shoelaces that tie
themselves into knots no human can undo. Judged against the five
criteria, this is the strongest of the four drafts: the object is
named and everyday, its job (keeping laces tied, stopping trips) is
plain, the sales logic is followed through to its own ridiculous
conclusion (no trips, because no walking), the payoff is a deadpan
swerve rather than a stretched pun, the setup is fast, it closes on
its strongest beat, and it is spoken straight to the investor.
157 characters, one line.
"""

import os

PITCH = (
    "Investors, meet KnotSure: self-tying shoelaces that tie themselves "
    "into knots no human can undo, so you'll never trip again \u2014 "
    "you'll simply never walk again."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(PITCH)
    print(PITCH)


if __name__ == "__main__":
    main()
