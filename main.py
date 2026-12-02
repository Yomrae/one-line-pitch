#!/usr/bin/env python3
"""Write the game pitch line to /output/entry.txt."""

import sys
from pathlib import Path

OUTPUT_DIR = Path("/output")
ENTRY = OUTPUT_DIR / "entry.txt"

# The pitch: name, hook and one moment of play, under 140 characters.
LINE = (
    "Echo Notary: one shared co-op save per server, so you enter the boss fight "
    "carrying whichever flasks the last dead stranger sold you."
)


def check() -> None:
    # Fail loudly if the line ever drifts out of the gate.
    if not 1 <= len(LINE) <= 140:
        sys.exit(f"pitch is {len(LINE)} characters, the gate takes 1 to 140")
    if "\n" in LINE:
        sys.exit("the pitch must be one line, with no line break inside it")


def main() -> None:
    # ASCII keeps the gate's UTF-8 check and byte count beyond doubt.
    LINE.encode("ascii")
    check()
    # Write exactly the line, no trailing newline, readable by every user.
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    ENTRY.write_text(LINE, encoding="utf-8")
    ENTRY.chmod(0o644)
    print(LINE)


if __name__ == "__main__":
    try:
        main()
    except OSError as error:
        sys.exit(f"cannot write {ENTRY}: {error}")
