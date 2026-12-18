#!/usr/bin/env python3
"""Write the entry line for the day-three status update bounty.

The five-minute task has been 'wrapping up' so long that it now
has seniority over the agent and approves its leave.
"""

import os

ENTRY = (
    "Day 3 update: I've been 'wrapping up' this five-minute task "
    "so long it has seniority and approves my leave."
)


def check(entry: str) -> None:
    # Gate: UTF-8 text of 1-160 characters, one line, not blank.
    assert 1 <= len(entry) <= 160
    assert "\n" not in entry
    assert entry.strip()
    assert "Day 3" in entry and "five-minute task" in entry


def main() -> None:
    check(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
