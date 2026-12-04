#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""preview.py CAR OUT.png [weight] [cols]: draws the vector glyphs of a catalog as a contact sheet (pycairo)."""
import os, re, struct, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import cairo
from glyphs.bom import BomReader

KF = [7, 13, 1, 2, 4, 17, 8, 9, 10, 14, 12, 19, 18, 25, 26, 27]


def load(path):
    b = BomReader(open(path, "rb").read())
    names = {}
    for k, v in b.tree("FACETKEYS"):
        n = struct.unpack("<H", v[4:6])[0]
        names[dict(struct.unpack("<HH", v[6 + 4 * i:10 + 4 * i]) for i in range(n))[17]] = k.decode()
    out = {}
    for key, val in b.tree("RENDITIONS"):
        d = dict(zip(KF, struct.unpack("<16H", key)))
        if d[2] != 59:
            continue
        tl = struct.unpack("<I", val[168:172])[0]
        pl = val[184 + tl:]
        stream = pl[12:12 + struct.unpack("<I", pl[8:12])[0]]
        svg = (stream[8:-4] if stream[:4] == b"bvx-" else stream).decode()
        out[(names[d[17]], d[26], d[27])] = svg
    return out


def draw_svg(ctx, svg, size):
    m = re.search(r'matrix\(([\d.]+) 0 0 ([\d.]+) (-?[\d.]+) (-?[\d.]+)\)', svg)
    sc, tx, ty = float(m[1]), float(m[3]), float(m[4])
    paths = re.findall(r'<path class="([^"]*)" d="([^"]*)"', svg)
    ctx.push_group()
    for cls, d in paths:
        knock = "monochrome-1" in cls
        ctx.push_group()
        for cmd, args in re.findall(r"([MLCZ])([^MLCZ]*)", d):
            v = [float(x) * sc + (tx if i % 2 == 0 else ty) for i, x in enumerate(args.split())]
            v = [x * size for x in v]
            if cmd == "M": ctx.move_to(*v)
            elif cmd == "L": ctx.line_to(*v)
            elif cmd == "C": ctx.curve_to(*v)
            else: ctx.close_path()
        ctx.set_fill_rule(cairo.FILL_RULE_WINDING)
        ctx.set_source_rgb(0, 0, 0); ctx.fill()
        ctx.pop_group_to_source()
        if knock:
            ctx.set_operator(cairo.OPERATOR_DEST_OUT); ctx.paint(); ctx.set_operator(cairo.OPERATOR_OVER)
        else:
            ctx.paint()
    ctx.pop_group_to_source(); ctx.paint()


def main():
    car, out = sys.argv[1], sys.argv[2]
    weight = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    cols = int(sys.argv[4]) if len(sys.argv) > 4 else 12
    syms = load(car)
    names = sorted({n for n, w, s in syms if w == weight and s == 1})
    cell, rows = 110, (len(names) + cols - 1) // cols
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, cols * cell, rows * cell)
    c = cairo.Context(surf); c.set_source_rgb(1, 1, 1); c.paint()
    for i, n in enumerate(names):
        x, y = (i % cols) * cell, (i // cols) * cell
        c.save(); c.translate(x + 20, y + 14); c.scale(1, 1)
        draw_svg(c, syms[(n, weight, 1)], 6.2)      # 1 pt = 6.2 px: a 13 pt symbol is ~80 px
        c.restore()
        c.set_source_rgb(0.4, 0, 0); c.set_font_size(8); c.move_to(x + 3, y + cell - 4); c.show_text(n[:20])
    surf.write_to_png(out)
    print(out, len(names))


main()
