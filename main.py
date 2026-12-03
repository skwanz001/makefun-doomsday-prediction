#!/usr/bin/env python3
"""Doomsday prediction entry for make.fun.

Writes one single-line prediction to /output/entry.txt: the day the
world ends plus a short funny reason. Standard library only, fully
deterministic: the same line on every run.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# The prediction. One line, one date, one reason.
# The joke: 19 January 2038 at 03:14:07 UTC is the exact second signed
# 32-bit Unix time overflows, wrapping to 13 December 1901. The date IS
# the reason: the world does not end with a bang, it ends on a clock bug.
PREDICTION = (
    "January 19, 2038, 03:14:07 UTC: 32-bit time runs out, every computer "
    "decides it's 1901 again, and the world ends on a rounding error."
)


def _check_gate(text: str) -> None:
    """Mirror the sealed gate: UTF-8, 1-200 chars, single non-blank line."""
    text.encode("utf-8")
    assert 1 <= len(text) <= 200, f"length {len(text)} outside 1-200"
    assert "\n" not in text and "\r" not in text, "must be a single line"
    assert text.strip(), "must not be only whitespace"


def main() -> None:
    """Write the prediction to /output/entry.txt, no trailing newline."""
    _check_gate(PREDICTION)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(PREDICTION)


if __name__ == "__main__":
    main()
