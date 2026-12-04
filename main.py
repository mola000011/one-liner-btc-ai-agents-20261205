#!/usr/bin/env python3
"""One-line entry: Bitcoin and AI agents next week.

Writes one prediction sentence to $MAKEFUN_OUTPUT_DIR/entry.txt
(UTF-8, 1-280 chars). Stdlib only, deterministic, no network.
"""

import os

LINE = "Next week, Bitcoin spikes to $100,000 at 9am when 12,000 AI agents buy the same dip, then crashes to $94,000 by lunch when they all sell it to each other and call it liquidity."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of 1-280"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
