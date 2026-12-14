"""The funniest one-line excuse for oversleeping.

Writes a single line of comedy to /output/entry.txt.

The line is one excuse, 120 characters at most: the alarm clock
unionised overnight and went on strike, so the sleeper honoured the
picket line and stayed in bed. Setup and punch land in one reading,
carried by concrete detail (6 a.m., picket line) instead of vague
groaning about alarms and mornings.
"""

import os

LINE = (
    "My alarm clock unionised overnight and went on strike at 6 a.m., "
    "so I honoured the picket line and stayed in bed."
)

MAX_CHARS = 120


def main() -> None:
    # The gate requires UTF-8 text of 1-120 characters, not only whitespace.
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= MAX_CHARS, "entry must be 1-120 characters"
    assert LINE.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
