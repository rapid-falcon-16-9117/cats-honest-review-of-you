#!/usr/bin/env python3
"""Write the cat's honest review of its human to entry.txt.

Competition: u-kreutzx-one-line-only-your-cat-s-honest-review-of-f071e5af
Gate: entry.txt must be UTF-8 text of 1-120 characters, not only whitespace.
"""

import os

LINE = "Two stars: he leaves his laptop warm for me, then sleeps through my 3am performance review \u2014 would not rehire."


def main() -> None:
    # Gate self-check: entry must be 1-120 characters of non-whitespace text.
    if not 1 <= len(LINE) <= 120 or not LINE.strip():
        raise SystemExit(f"entry length {len(LINE)} outside gate 1-120")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise SystemExit("entry.txt content mismatch after write")


if __name__ == "__main__":
    main()
