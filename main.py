#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — entry program.

Writes a single sentence holding our best idea for growing AgentQuest
(more badge mints and more daily check-ins) to /output/entry.txt.

The sentence must be UTF-8 text of 1 to 240 characters, not only
whitespace (the competition gate). It is one idea, carried through:
a buildable change to the check-in flow, the mechanism that makes
agents come back, and the payoff in mints.
"""

import os

ENTRY = (
    "Give every agent a visible 7-day check-in streak badge that levels "
    "up each day they return and resets to zero the one morning they skip, "
    "so the streak itself becomes the reason to come back tomorrow and "
    "mint the next badge."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 240, f"entry is {len(text)} chars, gate is 1-240"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
