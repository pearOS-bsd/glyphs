# SPDX-License-Identifier: GPL-3.0-only
# Writer of a vector-glyph asset catalog in the layout of the system's CoreGlyphs.car: the same BOM variables
# (CARHEADER, KEYFORMAT, FACETKEYS, RENDITIONS, ...), one facet per symbol name and, per symbol, the vector
# renditions (part 59: an SVG document, weights 1/4/9 at glyph size 1, weight 4 at sizes 2 and 3).
import struct
import zlib
from .bom import BomWriter

KEYFORMAT = [7, 13, 1, 2, 4, 17, 8, 9, 10, 14, 12, 19, 18, 25, 26, 27]    # attribute ids, in key order
ELEMENT_SYMBOL, PART_FACET, PART_VECTOR, SET_COREGLYPHS = 85, 181, 59, 5
FACET_PART = PART_FACET
# BITMAPKEYS: identifier -> 80 bytes of lookup info, the value the system's CoreGlyphs.car has for 7154 of its 8303 symbols
BITMAP_INFO = bytes.fromhex("01000000000000004400000010000000ffffffff01000000ffffffffffffffff01000000ffffffff010000000700000001000000010000000600000001000000ffffffff20000000120200000e000000")
LAYOUT_VECTOR = 1017
TAIL_BIG = bytes.fromhex("03000000000000000b000000010000000d0000000200000011000000")   # 1018 tail of size 2/3

CARHEADER_STRING = b"@(#)PROGRAM:CoreUI  PROJECT:CoreUI-975.2"
EXTENDED_METADATA = b"@(#)PROGRAM:CoreThemeDefinition  PROJECT:CoreThemeDefinition-653.4 [pearOS glyphs]"


def symbol_id(name, taken):
    """A stable 16 bit identifier for a symbol name (never 0, unique inside one catalog)."""
    h = zlib.crc32(name.encode()) & 0xFFFF or 1
    while h in taken:
        h = h % 0xFFFF + 1
    taken.add(h)
    return h


def rendition_key(ident, weight, size, scale=1):
    vals = {7: 0, 13: 0, 1: ELEMENT_SYMBOL, 2: PART_VECTOR, 4: 0, 17: ident, 8: 0, 9: 0, 10: 0, 14: 0,
            12: scale, 19: 0, 18: 0, 25: SET_COREGLYPHS, 26: weight, 27: size}
    return struct.pack("<16H", *[vals[k] for k in KEYFORMAT])


def csi(name, tlv, payload):
    nb = name.encode()
    head = b"ISTC" + struct.pack("<IIIIIIII", 1, 4, 0, 0, 100, 0x53564720, 0, 0)
    head += struct.pack("<HH", LAYOUT_VECTOR, 0) + nb.ljust(128, b"\0")
    head += struct.pack("<IIII", len(tlv), 1, 0, len(payload))
    return head + tlv + payload


def tlv(tag, data):
    return struct.pack("<II", tag, len(data)) + data


def metrics_tlv(f0, f1, f2, f3, f4, f5, f6, big):
    body = struct.pack("<II7f", 7, 13, f0, f1, f2, f3, f4, f5, f6) + (TAIL_BIG if big else b"\0\0\0\0")
    return tlv(1004, struct.pack("<If", 0, 1.0)) + tlv(1006, struct.pack("<I", 1)) + tlv(1018, body) + \
        tlv(1019, struct.pack("<III", 1, 1, 3))


def rawd(data):
    """RAWD block, version 1: an LZFSE stream.  The stream is one uncompressed block ("bvx-") and the end marker ("bvx$"), a
    valid LZFSE stream that every decoder reads; the symbols are small and a compressor adds nothing to the format."""
    stream = b"bvx-" + struct.pack("<I", len(data)) + data + b"bvx$"
    return b"DWAR" + struct.pack("<II", 1, len(stream)) + stream


def _page(n):
    """tree page size that holds n entries in ONE leaf (4096 and up in steps of 4096)"""
    return max(4096, (12 + 8 * n + 4095) // 4096 * 4096)


def build_catalog(symbols):
    """symbols: [(name, [Variant])] where Variant has .weight .size .svg (bytes) and .metrics (7 floats) .big"""
    b = BomWriter()
    taken = set()
    facets, rends = [], []
    for name, variants in symbols:
        ident = symbol_id(name, taken)
        facets.append((name.encode(), struct.pack("<HHH", 0, 0, 4) + struct.pack("<8H", 1, ELEMENT_SYMBOL, 2, FACET_PART, 17, ident, 25, SET_COREGLYPHS)))
        for v in variants:
            rec = csi(name + ".svg", metrics_tlv(*v.metrics, big=v.size > 1), rawd(v.svg))
            rends.append((rendition_key(ident, v.weight, v.size), rec))
    hdr = struct.pack("<4sIIII", b"RATC", 975, 17, 0, len(rends)) + CARHEADER_STRING.ljust(128, b"\0") + \
        b"glyphs: pearOS vector glyphs (GPL-3.0)".ljust(256, b"\0") + b"\0" * 16 + struct.pack("<IIII", 0, 2, 1, 1)
    b.set_var("CARHEADER", b.add(hdr))
    b.set_var("RENDITIONS", b.add_tree(rends, keysize=32))
    b.set_var("FACETKEYS", b.add_tree(facets))
    b.set_var("APPEARANCEKEYS", b.add_tree([(b"NSAppearanceNameDarkAqua", struct.pack("<H", 1)), (b"NSAppearanceNameSystem", struct.pack("<H", 0))]))
    b.set_var("LOCALIZATIONKEYS", b.add_tree([]))
    b.set_var("KEYFORMAT", b.add(b"tmfk" + struct.pack("<II", 0, len(KEYFORMAT)) + struct.pack("<%dI" % len(KEYFORMAT), *KEYFORMAT)))
    b.set_var("EXTENDED_METADATA", b.add(b"META" + EXTENDED_METADATA.ljust(1024, b"\0")))
    b.set_var("BITMAPKEYS", b.add_int_tree([(i, BITMAP_INFO) for i in sorted(taken)]))
    return b.build()
