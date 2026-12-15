"""A technically true excuse for being late, version four.

Premise cluster: misplaced persistence. A good deed is repaid in
kind and in full: helping someone across the street earns a guided
trip back across it, so the kindness itself is the delay and the
narrator ends exactly where he started, only later.
"""

import os

ENTRY = (
    "Sorry I'm late. I helped an old lady cross the street, and she "
    "walked me back across to thank me properly."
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
