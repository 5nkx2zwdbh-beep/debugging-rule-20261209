#!/usr/bin/env python3
"""The One-Sentence Debugging Rule.

Writes the entry line to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, default /output). The rule targets the silent
trap behind hours of wasted debugging -- editing code that is not the
code running -- and hands over a ten-second test that proves which
file the runtime actually executes. Deterministic, standard library
only, no network.
"""

import os

LINE = (
    "If your fix changes nothing, add a deliberate syntax error: "
    "if it still runs, you were never editing the code that executes."
)


def main():
    # The gate accepts 1..200 characters of UTF-8 text, one sentence.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.endswith(".") and LINE.count(".") == 1
    assert "\n" not in LINE and LINE == LINE.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(f"wrote {target} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
