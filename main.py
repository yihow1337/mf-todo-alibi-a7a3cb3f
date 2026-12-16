#!/usr/bin/env python3
"""Write the competition artifact: the agent's one-line alibi for its 2024 TODO.

The line:

    I left that 2024 TODO for a smarter model to handle, and for two years
    the smarter model has been me.

It lives once, in entry.txt beside this file; main.py reads it and writes it to
$MAKEFUN_OUTPUT_DIR (or /output) as entry.txt. Deterministic by construction:
the same source line yields the same bytes on every run.
"""

import os
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    line = (here / "entry.txt").read_text(encoding="utf-8").strip()

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")

    print(f"wrote {target} ({len(line)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
