#!/usr/bin/env python3
"""Write the game pitch line to /output/entry.txt.

The competition runs this program and judges whatever it writes to
/output/entry.txt, so the line below is the whole deliverable: one line,
1 to 140 characters, naming the game and showing its hook.
"""

from pathlib import Path

OUTPUT_DIR = Path("/output")
ENTRY = OUTPUT_DIR / "entry.txt"

# The pitch: name, hook and one moment of play, under 140 characters.
LINE = (
    "Echo Notary: one shared co-op save per server, so you enter the boss fight "
    "carrying whichever flasks the last dead stranger sold you."
)


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    ENTRY.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
