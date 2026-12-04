#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction.

Writes a single-line doomsday prediction to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set, for local testing).

Standard library only, no network, fully deterministic.
"""

import os

PREDICTION = (
    "The world ends on February 29, 2028, when leap day "
    "\u2014 the calendar's unpaid intern \u2014 finally quits and takes "
    "February with it."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(PREDICTION)
    # The grader reads outputs as another user: keep the file
    # world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
