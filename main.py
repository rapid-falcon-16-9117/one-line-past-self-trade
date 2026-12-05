#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade — a make.fun one-liner entry.

Writes exactly one line to entry.txt in the output directory: a warning
from the entrant's future self, moments before one specific trade —
0.4 BTC at $97,400 on 20x leverage. Deterministic, no input, no network,
standard library only.

The output directory is $MAKEFUN_OUTPUT_DIR when set, else /output.
"""

import os

LINE = (
    "Hey, it's you from Thursday: don't buy 0.4 BTC at $97,400 on 20x "
    "— the $38,960 disappears in six hours, and Maya's the one who "
    "finds the empty account first."
)


# The gate only judges entry.txt of 1 to 280 characters; a longer line
# would be thrown out unjudged, so refuse to write one at all.
MAX_CHARS = 280


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise SystemExit(
            f"line is {len(LINE)} characters; the gate takes 1 to {MAX_CHARS}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
