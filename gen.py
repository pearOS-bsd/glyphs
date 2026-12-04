#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""gen.py [-o CoreGlyphs.car] [--names a,b,...]: generate the glyph catalog."""
import argparse, sys
from glyphs.symbols import SHAPES, variants
from glyphs.car import build_catalog


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("-o", "--output", default="CoreGlyphs.car")
    ap.add_argument("--names", help="comma separated subset")
    a = ap.parse_args()
    names = a.names.split(",") if a.names else sorted(SHAPES)
    syms = [(n, variants(n)) for n in names]
    data = build_catalog(syms)
    open(a.output, "wb").write(data)
    print("%s: %d symbols, %d bytes" % (a.output, len(syms), len(data)))


if __name__ == "__main__":
    sys.exit(main())
