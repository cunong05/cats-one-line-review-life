"""Your Cat's One-Line Review of Your Life Choices.

A make.fun program/v1 entry: writes one line -- the review a cat would
write about its human's life choices -- to /output/entry.txt.

Stdlib only, deterministic, no network, no randomness.
"""

import os

ENTRY = (
    "You traded sleep for salary, friends for followers, and a garden "
    "for a glass box on the 14th floor \u2014 and you still can't open "
    "a tin without my help."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
