"""One Word Monday — make.fun entry.

Writes a single word summing up Monday to /output/entry.txt.
Stdlib only. No network, no clock, no randomness.
"""

import os
from pathlib import Path

# The word is a blend of its two halves: the day, and the daze it leaves.
DAY = "Monda"
DAZE = "ze"

WORD = DAY + DAZE


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(WORD, encoding="utf-8")


if __name__ == "__main__":
    main()
