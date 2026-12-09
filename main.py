"""Four Words, One Room: The Line You Said Out Loud.

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt, falling back
to ./output/entry.txt when the variable is unset or blank.

The entry is one sentence actually said out loud in a room and
immediately regretted, preceded by at most one sentence of context.
The gate requires entry.txt to be UTF-8 text of 1 to 140 characters,
with no trailing newline.
"""

import os
import sys

ENTRY = (
    'First day, I marched into the big office and pointed at the '
    'stranger behind the desk: "Wait, you\'re the boss?"'
)


def main() -> int:
    if not 1 <= len(ENTRY) <= 140:
        print(f"entry must be 1-140 characters, got {len(ENTRY)}", file=sys.stderr)
        return 1

    output_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    if not output_dir:
        output_dir = os.path.join(".", "output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
