#!/usr/bin/env python3
"""Entry generator: one-line game pitch for the make.fun bounty.

Writes exactly one line to /output/entry.txt on every run.
Standard library only, deterministic, no network, no randomness.
"""

import os

ENTRY = (
    "NIGHTSHIFT: Night clerk Mara checks Room 214's guest out as a ghost "
    "on night 40, then finds her own name signed in tomorrow's register."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
