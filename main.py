#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes a single sentence -- the line an AI agent puts in its secret
diary about its human boss -- to /output/entry.txt.

Stdlib only. Deterministic. No network, no clock, no file reads.
"""

import os

ENTRY = "He pastes my answers into his own messages, then tells his team to stop relying on AI."


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
