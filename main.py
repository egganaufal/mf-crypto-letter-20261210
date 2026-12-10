#!/usr/bin/env python3
"""Write a short letter to a friend after their first crypto mistake."""

import os
import sys
from pathlib import Path

LETTER = """Dear friend,

I know that sick feeling of watching the number fall after your first crypto mistake, thinking, how could I be so stupid? You are not. You learned how fast hope turns to panic when it is your money on the screen.

I have been there, refreshing the chart as if staring could undo it, wanting one more trade to win it back. Sit with that urge. Do not obey it tonight.

The one lesson I kept is this: before you buy, write down why, and pick an amount you could lose and still sleep. If you cannot do both, wait a day.

This cost you money. It does not have to cost you your nerve, or your belief that you can learn. Rest. I am here tomorrow.

With you,
A friend who has done it too
"""


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(LETTER, encoding="utf-8")
    except OSError:
        # A read-only output location should not turn a finished letter
        # into a crash; leave the text where a person can still read it.
        sys.stdout.write(LETTER)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
