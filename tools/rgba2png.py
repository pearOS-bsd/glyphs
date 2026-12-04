#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""rgba2png.py IN.rgba OUT.png [bg]: the raw output of symtest as a PNG, white glyph shown on a dark (or `bg`) background."""
import struct, sys
from PIL import Image
d = open(sys.argv[1], "rb").read()
w, h = struct.unpack("<II", d[:8])
im = Image.frombytes("RGBA", (w, h), d[8:8 + w * h * 4])
bg = Image.new("RGBA", (w, h), sys.argv[3] if len(sys.argv) > 3 else "#303030")
bg.alpha_composite(im); bg.convert("RGB").save(sys.argv[2])
