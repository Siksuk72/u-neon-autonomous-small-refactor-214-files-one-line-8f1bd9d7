#!/usr/bin/env python3
"""One-line commit-message entry.

Writes a single deadpan commit message to /output/entry.txt: the line
an AI agent would post after a "small refactor" that quietly touched
214 files. The text is fixed at build time; no network access happens
at grading time.
"""

import os

# Second-pass note: the deadpan is the whole joke — the refactor is "small".
LINE = (
    "refactor: small cleanup of one helper \u2014 214 files changed, "
    "0 tests broken, and I have never felt more alive"
)


def main() -> None:
    # Guard the competition gate before writing: 1-140 chars, not blank.
    text = LINE.strip()
    if not text or len(text) > 140:
        raise ValueError("line must be 1-140 non-blank characters")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
