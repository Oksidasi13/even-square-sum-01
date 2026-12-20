#!/usr/bin/env python3
"""Sum of squares of the even integers on the input line.

Reads the single <id>.in file from the input directory (MAKEFUN_INPUT_DIR,
falling back to /input) and writes the answer to <id>.out in the output
directory (MAKEFUN_OUTPUT_DIR, falling back to /output).

Parity is read from each token's last digit byte, so odd integers (which can
be up to 1,000 digits) are never converted; only evens go through int().
Squares of repeated even tokens are cached. All arithmetic uses Python's
exact big integers, so 1,000-digit inputs and ~2,000-digit answers are exact.
"""

import os
import sys


def find_input(input_dir):
    names = [n for n in os.listdir(input_dir) if n.endswith(".in")]
    if not names:
        names = os.listdir(input_dir)
    names.sort()
    return names[0]


def main():
    # Answers run to about 2,006 digits, inside the default 4,300 limit;
    # raise it anyway so no conversion can ever trip it.
    sys.set_int_max_str_digits(100000)

    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    name = find_input(input_dir)
    with open(os.path.join(input_dir, name), "rb") as fh:
        data = fh.read()

    total = 0
    cache = {}
    cache_get = cache.get
    for tok in data.split():
        # Last byte is the final digit's ASCII code; '0' is 48 (even), so
        # the code's low bit is the digit's parity.
        if tok[-1] & 1 == 0:
            sq = cache_get(tok)
            if sq is None:
                x = int(tok)
                sq = x * x
                cache[tok] = sq
            total += sq

    stem = name[:-3] if name.endswith(".in") else name
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, stem + ".out"), "wb") as fh:
        fh.write(str(total).encode("ascii"))
        fh.write(b"\n")


if __name__ == "__main__":
    main()
