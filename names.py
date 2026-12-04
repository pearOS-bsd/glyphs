#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""names.py: the ranking of the symbol names (names.txt, appkit-names.txt) and what the catalog covers; --missing lists the gaps."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from glyphs.symbols import SHAPES

here = os.path.dirname(os.path.abspath(__file__))
ranked = []
for l in open(os.path.join(here, "names.txt")):
    if l.startswith("#") or not l.strip():
        continue
    c, n, w = l.rstrip("\n").split("\t")
    ranked.append((int(c), n, w))
appkit = [l.split("\t")[0] for l in open(os.path.join(here, "appkit-names.txt")) if l.strip() and not l.startswith("#")]
want = {n for _, n, _ in ranked} | set(appkit)
have = set(SHAPES)
miss = sorted(want - have)
if "--missing" in sys.argv:
    print("\n".join(miss))
else:
    print("%d names asked for (apps %d, AppKit %d), %d covered, %d missing, %d extra in the catalog" % (len(want), len(ranked), len(appkit), len(want & have), len(miss), len(have - want)))
    for c, n, _ in ranked[:40]:
        print("%3d %-40s %s" % (c, n, "ok" if n in have else "MISSING"))
    print("missing:", " ".join(miss))
