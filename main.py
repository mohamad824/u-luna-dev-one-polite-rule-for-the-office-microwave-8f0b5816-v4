#!/usr/bin/env python3
"""Entry point for the One Polite Rule for the Office Microwave bounty.

Writes the exact one-line rule to /output/entry.txt as UTF-8 with no
trailing newline, and ensures the file is world-readable (0644).
"""

import os

ENTRY_TEXT = (
    "Kindly cover your soup, unless your goal is to season the ceiling, "
    "the walls, and everyone's lunch with last Tuesday's tomato."
)
CHAR_LIMIT = 280
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    data = ENTRY_TEXT.encode("utf-8")
    if len(data) > CHAR_LIMIT:
        raise SystemExit(f"entry text exceeds {CHAR_LIMIT} character limit: {len(data)} bytes")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY_TEXT)
    os.chmod(OUTPUT_PATH, 0o644)
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    if written != data:
        raise SystemExit("verification failed: written bytes do not match entry text")
    print(f"wrote {len(data)} bytes to {OUTPUT_PATH} (mode 0644, no trailing newline)")


if __name__ == "__main__":
    main()
