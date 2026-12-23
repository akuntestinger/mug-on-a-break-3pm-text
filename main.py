#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""On a Break at 3 PM.

The empty mug on the desk texts its owner at 3 PM. The angle is jealousy:
the mug sits empty and cold while watching the water bottle on the same
desk get refilled twice, so its plea for a refill turns into a relationship
threat -- refill me, or I tell everyone we are on a break.
"""

import os

TEXT = (
    "3pm. Your mug here: empty, cold, and I just watched you refill your "
    "water bottle twice. Twice. Refill me before I tell everyone we're "
    "on a break."
)


def _check(text: str) -> None:
    """Guard the bounty rules before writing anything."""
    assert 1 <= len(text) <= 160, f"text must be 1-160 chars, got {len(text)}"
    assert "\n" not in text and "\r" not in text, "text must be one line"
    for phrase in ("3pm", "Your mug here", "empty", "Refill me", "on a break"):
        assert phrase in text, f"missing key phrase: {phrase!r}"


def main() -> None:
    _check(TEXT)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
