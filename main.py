"""A technically true excuse for being late, version two.

Premise cluster: the institution hijack. Security stops the narrator
to check whether he belongs in the building, and the check itself
recruits him: the person questioned about access ends up repairing
the access system.
"""

import os

ENTRY = (
    "Sorry I'm late. Building security stopped me to ask if I worked "
    "here, then asked me to fix the badge reader."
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
