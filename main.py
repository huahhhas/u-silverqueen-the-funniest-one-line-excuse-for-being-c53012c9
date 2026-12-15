#!/usr/bin/env python3
"""The funniest one-line excuse for being late.

Writes exactly one line to /output/entry.txt (falling back to a local
output directory when /output is not writable, for local testing).
"""
import os

# Draft 1: the cyclist/carpooling line from the previous round was
# specific but a little long. This round leads with the cat: everyone
# with a cat knows the unwritten law that you do not move a settled
# cat, and dressing that law up as paperwork makes the excuse feel
# both absurd and oddly official.
LINE = (
    "Sorry I'm late \u2014 I was ready early, but my cat sat on my shoes, "
    "and legally I can't move until she files the paperwork."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        # Local fallback so the program still runs outside the harness.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
