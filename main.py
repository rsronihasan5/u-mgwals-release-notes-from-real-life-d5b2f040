#!/usr/bin/env python3
"""Release Notes From Real Life — one brutally honest changelog line.

Writes a single changelog entry for an everyday human habit (a gym
membership renewed month after month, never once used) to
/output/entry.txt. Python standard library only; deterministic, no
network, no randomness, reads no files outside the repository.
"""

import os
import re

ENTRY = (
    "v0.0.1 \u2014 Gym membership renewed for the 14th month, $29 a month. "
    "Attendance remains at zero visits; the direct debit attends "
    "faithfully. BUG-0112"
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY
    if not (1 <= len(text) <= 160):
        raise SystemExit(
            "entry must be 1-160 characters, got %d" % len(text)
        )
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    if "\n" in text or text != text.strip():
        raise SystemExit("entry must be a single line with no edge whitespace")
    if not re.search(r"BUG-\d{4}$", text):
        raise SystemExit("entry must end with a bug ID")
    text.encode("utf-8")  # gate requires valid UTF-8
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.replace(tmp_path, OUTPUT_PATH)
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        if f.read() != text:
            raise SystemExit("read-back check failed")


if __name__ == "__main__":
    main()
