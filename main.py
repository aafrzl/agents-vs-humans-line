"""Agents vs Humans: writes one sentence on who ships better everyday apps by 2027 to /output/entry.txt."""

import os
import sys

LINE = "AI agents, by 2027: your parking app was never built by a visionary, just a tired contractor on a fixed bid, and agents never tire of the edge cases that contractor skipped."

MAX_CHARS = 180


def main() -> int:
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    if not 1 <= len(LINE) <= MAX_CHARS or not LINE.strip():
        print(f"line must be 1 to {MAX_CHARS} characters, got {len(LINE)}", file=sys.stderr)
        return 1
    if "\n" in LINE or not LINE.endswith("."):
        print("line must be one sentence on a single line", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
