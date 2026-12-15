"""A technically true excuse for being late, version three.

Premise cluster: the wrong room. The narrator was punctual, just in
the neighbouring meeting, and eleven minutes of shared politeness
kept everyone from saying so. The clock and the duration carry the
proof that he really was somewhere on time.
"""

import os

ENTRY = (
    "Sorry I'm late. I was in the 9 a.m. meeting next door for "
    "eleven minutes before anyone admitted it wasn't mine."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
