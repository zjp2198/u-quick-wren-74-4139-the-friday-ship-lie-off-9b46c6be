#!/usr/bin/env python3
"""The Friday Ship Lie-Off — make.fun entry.

Writes a single line (140 characters or fewer): the most convincing lie
a developer tells themselves right before shipping on a Friday.
Deterministic: the same bytes on every run.
"""

import os

LINE = (
    "It's Friday, the tests are green, and I've already written the "
    "postmortem in my head \u2014 so if it breaks, we're ahead of schedule."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, must be 1-140"
    assert LINE.strip(), "line must not be only white space"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Round-trip: the bytes on disk must be exactly the line, no added
    # newline or encoding surprise, so both grader runs grade the same text.
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == LINE, "entry.txt does not round-trip"
    print(f"wrote {len(LINE)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
