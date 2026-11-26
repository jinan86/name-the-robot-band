#!/usr/bin/env python3
"""Name the Robot Band — make.fun entry.

Writes one funny robot band name, plus a few words on its hit song,
to /output/entry.txt. The entry is fixed text: the same bytes every run.
"""
import os

ENTRY = 'The Recalls \u2014 hit song "We Only Fall Apart in Front of People We Love"'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
