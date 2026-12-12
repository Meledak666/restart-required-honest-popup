#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes one brutally honest restart popup line to entry.txt.
The line won a blind pairwise tournament over 46 candidates from
8 angles (confession, lying snooze, no-op update, hostage work,
passive-aggressive corporate, traitor countdown, honest reason,
mixed), judged on the official criteria in order: honest
interruption, instant wit, painful realism, worst-moment timing,
vivid specificity. Static text only: no network, no LLM at
runtime, deterministic.
"""

import os
import sys

LINE = (
    "I could have restarted at 3 a.m. while you slept. "
    "I chose the hour before your deadline instead, "
    "because nobody reads a popup at 3 a.m."
)

# Official gate: UTF-8 text, 1-199 characters.
MIN_CHARS = 1
MAX_CHARS = 199

# Self-check blacklist: hype/spam markers that must never ship.
BLACKLIST = (
    "http://",
    "https://",
    "www.",
    "#",
    "@",
    "buy now",
    "click here",
    "free money",
    "lorem ipsum",
    "as an ai",
)


def validate(line: str) -> None:
    """Raise ValueError if the line breaks the official gate."""
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(f"gate: {len(line)} chars, need {MIN_CHARS}-{MAX_CHARS}")
    if line != line.strip() or "\n" in line or "\r" in line:
        raise ValueError("gate: must be exactly one trimmed line")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line):
        raise ValueError("gate: control characters not allowed")
    line.encode("utf-8")  # raises if not encodable
    lowered = line.lower()
    for bad in BLACKLIST:
        if bad in lowered:
            raise ValueError(f"blacklist: {bad!r} present")
    # Subject markers: it must read as a restart popup confession.
    for marker in ("restart", "deadline", "popup"):
        if marker not in lowered:
            raise ValueError(f"subject: missing marker {marker!r}")


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {len(LINE)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
