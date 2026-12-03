#!/usr/bin/env python3
"""Entry for make.fun bounty u-mang-one-good-line-the-midnight-diner-f68a4931.

Writes the single line to /output/entry.txt.
Deterministic: same input, same bytes, every run.
"""

import os

LINE = "At 2 a.m. the cook refilled my coffee without asking, like we'd already agreed I wasn't going home tonight."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
