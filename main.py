#!/usr/bin/env python3
"""GPS one-liner, v2: a navigation voice speaks to a hopelessly lost driver.

The graded artifact is a single line of dialogue, 1-200 characters,
written to the fixed path /output/entry.txt.
"""

from pathlib import Path

JOKE = (
    "Recalculating. You have missed this exit four times, so I have "
    "updated your home address to this roundabout - the council tax "
    "bill and your redirected post arrive on Tuesday."
)

ARTIFACT = Path("/output/entry.txt")


def emit() -> int:
    line = JOKE.strip()
    if not 1 <= len(line) <= 200:
        raise SystemExit(f"line has {len(line)} chars, outside 1-200")
    if "\n" in line:
        raise SystemExit("line must stay on one line")
    ARTIFACT.write_text(line, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(emit())
