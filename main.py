#!/usr/bin/env python3
"""One-line Wi-Fi roast entry for make.fun.

Writes a single roast line to /output/entry.txt and prints it to stdout.
Standard library only; no network access.
"""

import os

LINE = "My Wi-Fi shows full bars and loads nothing \u2014 it's not a connection, it's a museum display of a dead signal."


def main() -> None:
    if not 1 <= len(LINE) <= 180:
        raise ValueError("roast line must be 1-180 characters, got %d" % len(LINE))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
