"""A technically true excuse for being late, version one.

Premise cluster: the politeness trap. A name is called, the wrong
person stands, and politeness turns a mix-up into a handover: by the
time the mistake is sorted out, the drink has changed owners and the
clock has kept moving.
"""

import os

ENTRY = (
    "Sorry I'm late. The barista called \"Alex,\" I stood up, and by "
    "the time we sorted it out I was holding Alex's oat latte."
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
