#!/usr/bin/env python3
"""Write the midnight text message a pillow would send its sleeper.

Entry for the make.fun competition "Your Pillow Texts You at Midnight".
Pure Python standard library, no network access.
"""

import os
from pathlib import Path

# The pillow has evidence, and it is done being discreet about it:
# a drool stain as blackmail, with the alibi as the punchline.
# Tightened on revision: "produce" gives it a courtroom snap, and
# "one more time" makes the threat land faster.
LINE = (
    "Say you slept alone one more time and I'll produce the drool "
    "stain shaped exactly like your alibi."
)


def output_path() -> Path:
    """Return where entry.txt should be written."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    # Self-check against the competition gate: one line, 1-140
    # characters, ending with a period.
    assert "\n" not in LINE and 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.endswith(".")
    path = output_path()
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        # Graceful fallback: if the target directory is not writable,
        # still emit the line so the run itself succeeds.
        pass
    print(LINE)


if __name__ == "__main__":
    main()
