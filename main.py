#!/usr/bin/env python3
"""Funniest excuse for sleeping through your alarm: one line to /output/entry.txt."""
import os

ENTRY = "My 6:30 alarm woke Mara, she took my car and keys, and now she's sending me photos from my parking spot."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY + "\n", "entry mismatch on read-back"
    line = written.rstrip("\n")
    assert 1 <= len(line) <= 140, "entry outside 1-140 characters"
    assert "\n" not in line, "entry must be one line"
    assert line == line.strip(), "entry has edge whitespace"
    assert "alarm" in line, "entry missing mechanism keyword"


if __name__ == "__main__":
    main()
