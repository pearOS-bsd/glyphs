# SPDX-License-Identifier: GPL-3.0-only
# Writer of .icns files (the icon container of macOS: 'icns', big-endian total length, then (type, length, data) elements).
# The element types and sizes are the public format: ic07 128, ic08 256, ic09 512, ic10 1024 and the @2x names ic11 (32), ic12 (64),
# ic13 (256), ic14 (512); every element here holds a PNG.  No icp4/icp5/icp6 (16/32/64 px PNG): IconServices drew them as coloured
# noise at small sizes on pearOS (window title icons, Spotlight); ImageIO scales the larger ones instead.
import struct

# type -> pixel size
ELEMENTS = [("ic11", 32), ("ic12", 64), ("ic07", 128), ("ic13", 256),
            ("ic08", 256), ("ic14", 512), ("ic09", 512), ("ic10", 1024)]
SIZES = sorted({s for _, s in ELEMENTS})


def write_icns(path_or_none, pngs):
    """pngs: {pixel size: PNG bytes}.  Returns the file bytes (and writes them when a path is given)."""
    body = b""
    for t, s in ELEMENTS:
        if s in pngs:
            body += t.encode() + struct.pack(">I", 8 + len(pngs[s])) + pngs[s]
    data = b"icns" + struct.pack(">I", 8 + len(body)) + body
    if path_or_none:
        open(path_or_none, "wb").write(data)
    return data


def read_icns(data):
    """{type: bytes} of an icns file (for the tests)"""
    out, i = {}, 8
    while i < len(data):
        t = data[i:i + 4].decode("latin1"); n = struct.unpack(">I", data[i + 4:i + 8])[0]
        out[t] = data[i + 8:i + n]; i += n
    return out
