#!/usr/bin/env python3
"""Print a three-word production outage alert."""

import os

ENTRY = "Prod Is Haunted (the ghost only deploys on Fridays, and signs the commits as me)"


def main():
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
