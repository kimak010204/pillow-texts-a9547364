#!/usr/bin/env python3
"""Write one midnight text from a pillow to the grader output file.

The program is deterministic and uses only the standard library.
It writes a single UTF-8 line ending with a period to
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set, and to
/output/entry.txt otherwise. It never writes into the repository,
which the grader mounts read-only.
"""

import os
from pathlib import Path

MESSAGE = "New rule: if you're going to cry into me, tell me who did it so I can haunt their pillow."


def output_path() -> Path:
    """Return the entry.txt path inside the configured output directory."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(base) / "entry.txt"


def main() -> None:
    # Guard the gate invariants: one line, 1-140 characters, ends in a period.
    assert 1 <= len(MESSAGE) <= 140
    assert MESSAGE.strip()
    assert MESSAGE.endswith(".")
    assert "\n" not in MESSAGE
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(MESSAGE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
