#!/usr/bin/env python3
"""Write one line from a suitcase after the trip to /output/entry.txt."""

import os

ENTRY = (
    "You sat on me to force the souvenirs in, dragged me across the "
    "airport floor, then left me unopened by the door for a week with "
    "your damp socks."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
