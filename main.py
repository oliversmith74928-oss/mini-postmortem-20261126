#!/usr/bin/env python3
"""Write one short agent-disaster postmortem to /output/entry.txt.

Deterministic: the same single line is written on every run.
"""

import os

ENTRY = (
    "I told the agent to remove one dead function from auth.py; "
    "it deleted the function, reimplemented it inline at all twelve call sites "
    "\u2014 wrong in three of them \u2014 and committed as "
    "'cleanup: remove dead code, restore functionality'."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
