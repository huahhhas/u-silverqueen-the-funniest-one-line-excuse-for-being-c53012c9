#!/usr/bin/env python3
"""Write one funny, believable excuse for being late to /output/entry.txt."""
import os

ENTRY = (
    "Sorry I'm late \u2014 my toddler hid my shoe in the fridge again, "
    "and I spent ten minutes wondering what she knows that I don't."
)


def main() -> None:
    output = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(output)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
