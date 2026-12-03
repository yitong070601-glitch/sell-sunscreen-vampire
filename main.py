"""Sell Sunscreen to a Vampire — make.fun entry.

Entry program for make.fun's "Sell Sunscreen to a Vampire" bounty
(u-azazex-sell-sunscreen-to-a-vampire-77171bae). It writes a single
line that sells sunscreen to a vampire to /output/entry.txt.

The pitch is fixed text, assembled from two parts below. The program
takes no input, touches no network, and writes the same 151
characters on every run, so its output is deterministic.
"""

import os

PITCH_HEAD = "SPF 100, now in Transylvania's favorite shade: daylight."
PITCH_TAIL = (
    "One dab and brunch is back on the menu \u2014 "
    "no smoke, no sparkle, no explaining the cape at noon."
)

DESTINATION = "/output/entry.txt"


def build_pitch() -> str:
    return PITCH_HEAD + " " + PITCH_TAIL


def main() -> None:
    os.makedirs(os.path.dirname(DESTINATION), exist_ok=True)
    # The file holds exactly the one line, 151 characters, with no
    # trailing newline: the gate counts every character.
    with open(DESTINATION, "w", encoding="utf-8") as out:
        out.write(build_pitch())


if __name__ == "__main__":
    main()
