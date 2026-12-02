#!/usr/bin/env python3
"""Apakah semua air sama? — one line, in Indonesian.

Writes a one-line answer to ``$MAKEFUN_OUTPUT_DIR/entry.txt``
(falling back to ``/output/entry.txt``): no, not all water is the
same — mineral water costs money, tap water is free, tears arrive
uninvited; the only thing they share is being wet.

Standard library only. Deterministic: the same line every run.
"""

import os

LINE = (
    "Tidak \u2014 air mineral Rp5.000, air keran gratis, air mata keluar "
    "tanpa izin; yang sama dari ketiganya cuma sama-sama basah."
)


def main() -> None:
    # The gate: one line, 1-140 characters, never blank.
    # Fail loudly here rather than shipping an entry the judge never sees.
    assert "\n" not in LINE and "\r" not in LINE, "line must be one line"
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    assert LINE.strip(), "line must not be blank"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
