#!/usr/bin/env python3
"""The excuse blurted out right after wiping production."""

import os
from pathlib import Path

# Revised framing: disaster becomes a promotion, then the promotee
# retires on the spot. Ninety-six characters, inside the 140 cap.
EXCUSE = (
    "I didn't delete production \u2014 I promoted the backup to "
    "main character and it immediately retired."
)


def main() -> int:
    length = len(EXCUSE)
    assert 1 <= length <= 140, f"{length} chars"
    output_dir = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")
    print(EXCUSE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
