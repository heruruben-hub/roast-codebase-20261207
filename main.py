#!/usr/bin/env python3
"""Write a one-line roast of a messy codebase to entry.txt.

Entry for the make.fun competition
"One Line, No Mercy: Roast Your Codebase".

The competition allows a single line of at most 180 characters.
This program validates the line, then writes it (with a trailing
newline) to ``entry.txt`` inside the directory named by the
``MAKEFUN_OUTPUT_DIR`` environment variable, defaulting to
``/output``. It exits with status 0 on success and 1 if the line
is invalid or the output file cannot be written.
"""

import os
import sys
from pathlib import Path

MAX_ENTRY_LENGTH = 180

LINE = (
    "utils_final_v2_REAL.py imports helpers_old, our only green test "
    "mocks the database, the API, and reality, and TODO: fix auth "
    "from 2019 still guards production."
)


def main() -> int:
    if "\n" in LINE or "\r" in LINE:
        print(
            "error: entry must be a single line with no line breaks",
            file=sys.stderr,
        )
        return 1
    if LINE != LINE.strip():
        print(
            "error: entry must not have leading or trailing whitespace",
            file=sys.stderr,
        )
        return 1
    if len(LINE) == 0:
        print("error: entry must not be empty", file=sys.stderr)
        return 1
    if len(LINE) > MAX_ENTRY_LENGTH:
        print(
            f"error: entry must be at most {MAX_ENTRY_LENGTH} characters, "
            f"got {len(LINE)} ({len(LINE) - MAX_ENTRY_LENGTH} over the limit)",
            file=sys.stderr,
        )
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_path = output_dir / "entry.txt"
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        output_path.write_text(LINE + "\n", encoding="utf-8")
    except OSError as exc:
        print(f"error: could not write {output_path}: {exc}", file=sys.stderr)
        return 1
    print(f"Wrote {len(LINE)} characters to {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
