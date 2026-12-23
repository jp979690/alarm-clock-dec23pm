#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You

The alarm clock rang twice, then hit snooze on itself out of mercy.
"""
import os

TEXT = 'I did ring, twice, but you looked so peaceful I hit snooze on myself and took the blame like family.'

# Entry cap is 160 characters including the newline.
assert len(TEXT) + 1 <= 160
assert "\n" not in TEXT


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()

# Revision 2026-12-23 pm: ran it; length under cap, snooze-on-itself stays.
