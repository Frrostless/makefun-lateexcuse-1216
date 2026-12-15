"""A technically true excuse for being late, champion version.

Premise cluster: the semantic literal. The shortcut really is
shorter; it simply never promised to be faster. Two plain claims
that both survive scrutiny, then the distinction between them
delivered as the verdict, so the excuse is true in every word and
still an admission.
"""

import os

ENTRY = (
    "Sorry I'm late. I took the shortcut. It is shorter. It is not "
    "faster. Those are different promises."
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
