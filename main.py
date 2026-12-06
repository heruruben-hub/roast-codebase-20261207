#!/usr/bin/env python3
"""Write a one-line roast of a messy codebase to entry.txt.

Entry for the make.fun competition
"One Line, No Mercy: Roast Your Codebase".
"""

import os
import sys
from pathlib import Path

LINE = (
    "utils_final_v2_REAL.py imports helpers_old, our only green test "
    "mocks the database, the API, and reality, and TODO: fix auth "
    "from 2019 still guards production."
)


def main() -> int:
    if "\n" in LINE or "\r" in LINE:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(LINE) <= 180:
        print(
            f"error: entry must be 1-180 characters, got {len(LINE)}",
            file=sys.stderr,
        )
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(LINE + "\n", encoding="utf-8")
    print(f"Wrote {len(LINE)} characters to {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
