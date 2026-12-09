"""Solana's lowest price in the next 24 hours: $57.43.

Craft: the number comes first and to the cent, because a range is
a hedge. The reasoning is one causal chain tied to today's facts —
SOL near $59.8 after an 18.6% weekly slide, the $58.58 shelf as
the obvious stop magnet, a Fed decision as the trigger — ending
on the wick that has to print before any reclaim counts.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "$57.43 — SOL cracks the $58.58 shelf on today's Fed decision, "
    "sweeps liquidations under $58, then reclaims $59 by midnight; "
    "the 18.6% weekly slide needs that wick first tonight."
)
CAP = 180


def main() -> int:
    if "\n" in ENTRY or len(ENTRY) > CAP or not ENTRY.startswith("$57.43 —"):
        print(f"gate violated: {len(ENTRY)} chars, cap {CAP}", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    try:
        target.chmod(0o644)
    except PermissionError:
        pass
    print(f"wrote {len(ENTRY)} chars to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
