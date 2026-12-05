#!/usr/bin/env python3
"""Write one prediction about Bitcoin and AI agents to /output/entry.txt."""

import os

# The dip and the celebration are the same trade wearing different hats.

LINE = (
    "Next week 42,000 AI agents will front-run each other's dip alerts "
    "to pump Bitcoin 23%, then front-run each other's victory laps to "
    "crash it 19% and invoice their humans for tuition."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
