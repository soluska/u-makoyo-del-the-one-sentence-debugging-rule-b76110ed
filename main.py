#!/usr/bin/env python3
"""Write one debugging rule to /output/entry.txt."""

import os

RULE = (
    "Freeze the failing input, seed, and env, make it fail twice "
    "unchanged, then change one thing and rerun that frozen case — "
    "a fix you cannot re-break is not verified."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RULE + "\n")


if __name__ == "__main__":
    main()
