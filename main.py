#!/usr/bin/env python3
"""Write the one-line Yelp review entry to /output/entry.txt."""

import os

LINE = (
    "★☆☆☆☆ Would not respawn: he hoards 99 elixirs for the final boss, "
    "dies clutching all 99, then reloads to save them harder — "
    "I'm not his hero, I'm a storage chest that bleeds."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
