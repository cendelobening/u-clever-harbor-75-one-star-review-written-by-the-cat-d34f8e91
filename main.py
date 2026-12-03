#!/usr/bin/env python3
"""One-Star Review, Written by the Cat.

Writes a single short one-star review, in the voice of a house cat,
of its owner's work-from-home setup, to $OUTPUT_DIR/entry.txt
(default /output/entry.txt).

Pure Python standard library only. No network access.
"""

import os

REVIEW = (
    "One star. He bought a chair for himself; I got the keyboard. "
    "I type his emails now. The calls never end. Feed me."
)


def main() -> None:
    # Fail loudly instead of ever writing an entry the gate would refuse:
    # 1-130 UTF-8 characters, not only whitespace.
    if not 1 <= len(REVIEW) <= 130 or not REVIEW.strip():
        raise ValueError("review fails the 1-130 character gate")
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(REVIEW)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
