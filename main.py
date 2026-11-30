"""Funniest Robot Vacuum Dating Bio.

Writes one line to /output/entry.txt: the dating-app bio a robot
vacuum cleaner would post about itself. Standard library only.
"""

import os

BIO = (
    "I clean up after myself, get stuck under the couch, and once ate "
    "a sock. Swipe right \u2014 I'm low-maintenance, high-suction, and "
    "I always come back to my dock."
)


def main():
    text = BIO.strip()
    assert text and len(text) <= 160, "bio must be 1-160 characters"
    assert "\n" not in text, "bio must be a single line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    print(f"wrote {len(text)} characters to {out_path}")


if __name__ == "__main__":
    main()
