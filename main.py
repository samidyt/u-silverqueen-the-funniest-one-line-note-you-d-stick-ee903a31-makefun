#!/usr/bin/env python3
"""Entrypoint for make.fun bounty: The Funniest One-Line Note You'd Stick on a Bathroom Mirror.

Writes the one-line bathroom-mirror note to entry.txt in the output
directory ($MAKEFUN_OUTPUT_DIR, default /output).
"""

import os

NOTE = "Morning, love. You look like someone who needs coffee and a hug. Both are downstairs."


def main() -> None:
    # Gate: the entry must be 1-140 characters, one line, not only whitespace.
    if not 1 <= len(NOTE) <= 140 or "\n" in NOTE or not NOTE.strip():
        raise SystemExit("entry violates the 140-character one-line gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Exactly the line and nothing else: no trailing newline, no extra text.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(NOTE)
    print(NOTE)


if __name__ == "__main__":
    main()
