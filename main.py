#!/usr/bin/env python3
"""One-line memecoin pitch: Rentdue.

Writes the entry to entry.txt inside the output directory given by
OUTPUT_DIR (default /output). Standard library only, no network, no
secrets. The output directory itself is never removed or recreated --
files are only written inside it.
"""

import os

LINE = (
    "Rentdue is backed 1:1 by your landlord's patience, "
    "which is why it rugged on the first of the month."
)


def main():
    # Gate: the entry must be UTF-8 text of 1 to 160 characters.
    assert 1 <= len(LINE.strip()) <= 160, "line outside 1-160 char gate"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
