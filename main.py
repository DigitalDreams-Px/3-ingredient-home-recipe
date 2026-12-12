#!/usr/bin/env python3
"""Writes one single-line 3-ingredient home recipe that tastes expensive."""

import os

# The recipe: dark chocolate, cream, flaky salt folded into a ganache; the trick
# is chilling it overnight. Revised "melt" to "fold ... into whipped cream".
LINE = (
    "Fold melted dark chocolate into whipped cream with a pinch of "
    "flaky salt, then chill overnight \u2014 tastes like a $28 "
    "restaurant truffle."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
