#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner — u-crisp-walrus-32.

Writes one line a CAPTCHA says to a human proving they are not a robot.
Deterministic, no network, no secrets, no files outside the repo.
"""
import os

ENTRY = (
    "Thank you for clicking 'I'm not a robot' in 0.4 seconds. "
    "Real humans hesitate. Please select every traffic light — "
    "slowly, like you mean it."
)

# Banned by the contest's hard lessons: the crypto one-liner template
# and its vocabulary never belong in a CAPTCHA line.
BANNED = ("PXIO", "quoter", "swap", "claim", "$0")


def main():
    line = ENTRY.strip()
    assert 1 <= len(line) <= 200, "entry must be 1-200 chars, got %d" % len(line)
    assert "\n" not in line, "entry must be a single line"
    lowered = line.lower()
    for word in BANNED:
        assert word.lower() not in lowered, "banned word in entry: %s" % word
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
