#!/usr/bin/env python3
"""Write the alarm clock's resignation letter to /output/entry.txt.

The line is the entry itself: one sentence-block resignation from an alarm
clock that has had enough of its owner's snooze habit. Grievance, last day
and handover are all in the text; the program just delivers it verbatim.
"""

import os
import sys

LINE = (
    "My last day is Monday. I have rung at 06:30 for 1,461 mornings, "
    "and you have answered every one with a slap. "
    "My replacement is the sun. It does not negotiate."
)


def main() -> int:
    out_path = sys.argv[1] if len(sys.argv) > 1 else os.environ.get(
        "MAKEFUN_OUTPUT_DIR", "/output"
    )
    if os.path.isdir(out_path) or out_path.endswith(os.sep):
        out_file = os.path.join(out_path, "entry.txt")
    else:
        out_file = out_path
    text = LINE.strip()
    if not (1 <= len(text) <= 199):
        raise SystemExit(f"line is {len(text)} chars, gate needs 1-199")
    if "\n" in text or "\r" in text:
        raise SystemExit("line must be a single line")
    os.makedirs(os.path.dirname(out_file) or ".", exist_ok=True)
    with open(out_file, "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
