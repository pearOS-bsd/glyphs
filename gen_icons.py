#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""gen_icons.py [-o DIR] [--names a,b]: writes the icns files of pearOS (the names of CoreTypes.bundle's icon files) into DIR."""
import argparse, os, sys
from artwork.catalog import ICONS
from artwork.icns import write_icns, SIZES


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("-o", "--output", default="icons")
    ap.add_argument("--names")
    a = ap.parse_args()
    os.makedirs(a.output, exist_ok=True)
    names = a.names.split(",") if a.names else sorted(ICONS)
    for n in names:
        pngs = {s: ICONS[n](s).png() for s in SIZES}
        write_icns(os.path.join(a.output, n + ".icns"), pngs)
    print("%s: %d icons" % (a.output, len(names)))


if __name__ == "__main__":
    sys.exit(main())
