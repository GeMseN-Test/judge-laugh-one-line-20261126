#!/usr/bin/env python3
"""Make the Judge Laugh in One Line — entry program.

Reads the single funny line from entry.txt (same directory) and writes it
to /output/entry.txt, the file the sealed scorer checks (UTF-8, 1-200 chars).
"""
import os
import sys

LINE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main() -> int:
    with open(LINE_FILE, "r", encoding="utf-8") as f:
        line = f.read().strip()
    if not 1 <= len(line) <= 200:
        raise SystemExit(f"entry must be 1-200 characters, got {len(line)}")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(line)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
