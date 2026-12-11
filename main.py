#!/usr/bin/env python3
"""Print a dying laptop's last words and write them to the entry file."""

import os

LINE = "1%: I'm not flickering, I'm blinking back tears while my fan screams my eulogy."


def main() -> None:
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
