# SPDX-License-Identifier: GPL-3.0-only
# The pictures of pearOS: folders, documents, applications, the trash, the network ... drawn with pycairo on a 1024 unit canvas
# (our own drawings; the small symbols on the special folders are the pearOS glyphs of this repository).  Nothing of Apple's artwork
# is used or traced: the geometry (where the ink sits inside the square) was only MEASURED from the system's icons so that the
# composition code of IconServices (page + type background + glyph) finds the page where it expects it.
import io, math, os, sys
import cairo
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from glyphs.symbols import variants  # noqa: E402

W = 1024.0
FOLDER_TOP, FOLDER_BOTTOM, FOLDER_BACK = (0x78, 0xCB, 0xFF), (0x2B, 0x8C, 0xEE), (0x2A, 0x78, 0xD2)


def rgb(c, a=1.0):
    return (c[0] / 255.0, c[1] / 255.0, c[2] / 255.0, a)


def rrect(c, x, y, w, h, r):
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    c.close_path()


def squircle(c, x, y, w, h, n=5.0):
    """superellipse |x|^n + |y|^n = 1 (the continuous-corner square of application icons)"""
    cx, cy, a, b = x + w / 2, y + h / 2, w / 2, h / 2
    c.new_sub_path()
    for i in range(0, 361, 3):
        t = math.radians(i); ct, st = math.cos(t), math.sin(t)
        px = cx + a * math.copysign(abs(ct) ** (2 / n), ct); py = cy + b * math.copysign(abs(st) ** (2 / n), st)
        (c.move_to if i == 0 else c.line_to)(px, py)
    c.close_path()


def vgrad(y0, y1, top, bottom, ta=1.0, ba=1.0):
    g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgba(0, *rgb(top, ta)); g.add_color_stop_rgba(1, *rgb(bottom, ba)); return g


def _blur(a, r):
    """three box passes (a gaussian) over the alpha plane"""
    if r < 0.5:
        return a
    k = max(1, int(round(r * 0.6)))
    for _ in range(3):
        for ax in (0, 1):
            cs = np.cumsum(np.pad(a, [(k + 1, k) if i == ax else (0, 0) for i in range(2)], mode="edge"), axis=ax, dtype=np.float64)
            hi = np.take(cs, range(2 * k + 1, cs.shape[ax]), axis=ax); lo = np.take(cs, range(0, cs.shape[ax] - 2 * k - 1), axis=ax)
            a = (hi - lo) / (2 * k + 1)
    return a


class Canvas:
    def __init__(self, size):
        self.px = size
        self.surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, size, size)
        self.c = cairo.Context(self.surf); self.c.scale(size / W, size / W)
        self.k = size / W

    def shadow(self, path, dy=14, blur=22, alpha=0.30, color=(0, 0, 0)):
        """a soft shadow of the shape that `path(ctx)` builds"""
        if self.px < 24:
            return
        m = cairo.ImageSurface(cairo.FORMAT_A8, self.px, self.px); mc = cairo.Context(m); mc.scale(self.k, self.k); mc.translate(0, dy)
        path(mc); mc.set_source_rgba(0, 0, 0, 1); mc.fill(); m.flush()
        stride = m.get_stride(); a = np.frombuffer(m.get_data(), np.uint8).reshape(self.px, stride)[:, :self.px].astype(np.float64) / 255.0
        a = _blur(a, blur * self.k) * alpha
        out = np.zeros((self.px, self.px, 4), np.uint8)       # premultiplied BGRA
        out[..., 0] = color[2] * a; out[..., 1] = color[1] * a; out[..., 2] = color[0] * a; out[..., 3] = a * 255
        out[..., 0] = (color[2] / 255.0) * a * 255; out[..., 1] = (color[1] / 255.0) * a * 255; out[..., 2] = (color[0] / 255.0) * a * 255
        s = cairo.ImageSurface.create_for_data(bytearray(out.tobytes()), cairo.FORMAT_ARGB32, self.px, self.px)
        self.c.save(); self.c.identity_matrix(); self.c.set_source_surface(s, 0, 0); self.c.paint(); self.c.restore()

    def fill(self, path, source, edge=None, ew=3.0):
        c = self.c; path(c)
        c.set_source(source) if not isinstance(source, tuple) else c.set_source_rgba(*source)
        if edge is None:
            c.fill()
        else:
            c.fill_preserve(); c.set_source_rgba(*edge); c.set_line_width(ew); c.stroke()

    def glyph(self, name, x, y, size, color, weight=4):
        """a symbol of this repository, size x size units at (x, y), flat colour"""
        v = [t for t in variants(name) if t.weight == weight and t.size == 1][0]
        import re
        m = re.search(rb'matrix\(([\d.]+) 0 0 ([\d.]+) (-?[\d.]+) (-?[\d.]+)\)', v.svg)
        sc, tx, ty = float(m[1]), float(m[3]), float(m[4])
        c = self.c; c.save(); c.translate(x, y)
        # the SVG's own box is about 3.5 x 3.5 em at 1 unit = sc; fit the ink into `size`
        paths = re.findall(rb'<path class="([^"]*)" d="([^"]*)"', v.svg)
        pts = []
        segs = []
        for cls, d in paths:
            sub = []
            for cmd, args in re.findall(rb"([MLCZ])([^MLCZ]*)", d):
                vals = [float(q) for q in args.split()]
                vals = [vv * sc + (tx if i % 2 == 0 else ty) for i, vv in enumerate(vals)]
                sub.append((cmd.decode(), vals)); pts += list(zip(vals[0::2], vals[1::2]))
            segs.append((b"monochrome-1" in cls, sub))
        if not pts:
            c.restore(); return
        x0, x1 = min(p[0] for p in pts), max(p[0] for p in pts); y0, y1 = min(p[1] for p in pts), max(p[1] for p in pts)
        s = size / max(x1 - x0, y1 - y0)
        c.translate((size - (x1 - x0) * s) / 2, (size - (y1 - y0) * s) / 2); c.scale(s, s); c.translate(-x0, -y0)
        c.push_group()
        for knock, sub in segs:
            if knock:
                continue
            for cmd, v2 in sub:
                {"M": c.move_to, "L": c.line_to, "C": c.curve_to}.get(cmd, lambda *a: c.close_path())(*v2) if cmd != "Z" else c.close_path()
        c.set_fill_rule(cairo.FILL_RULE_WINDING); c.set_source_rgba(*color); c.fill()
        c.pop_group_to_source(); c.paint()
        c.restore()

    def png(self):
        self.surf.flush(); b = io.BytesIO(); self.surf.write_to_png(b); return b.getvalue()


# ---------------------------------------------------------------------------------------------------------------- folders
def _folder_paths(open_=False):
    def back(c):
        rrect(c, 40, 214, 944, 640, 56)
        rrect(c, 40, 160, 400, 140, 48)
    def front(c):
        if not open_:
            rrect(c, 40, 322, 944, 560, 64)
        else:
            c.new_sub_path(); c.move_to(110, 342); c.line_to(1014, 342); c.line_to(924, 878); c.curve_to(918, 882, 910, 884, 900, 884)
            c.line_to(64, 884); c.curve_to(48, 884, 40, 872, 42, 856); c.close_path()
    return back, front


def folder(size, glyph=None, open_=False, tint=None):
    cv = Canvas(size); top, bot, bk = tint or (FOLDER_TOP, FOLDER_BOTTOM, FOLDER_BACK)
    back, front = _folder_paths(open_)
    cv.shadow(lambda c: (back(c), front(c)), dy=18, blur=30, alpha=0.32)
    cv.fill(back, vgrad(160, 860, tuple(int(v * 0.88) for v in bk), bk))
    # a sheet of paper in the folder
    def sheet(c): rrect(c, 120, 262 if not open_ else 230, 784, 440, 26)
    cv.fill(sheet, vgrad(262, 700, (0xFF, 0xFF, 0xFF), (0xE4, 0xE9, 0xF0)), edge=(0, 0, 0, 0.10), ew=2)
    cv.fill(front, vgrad(322, 884, top, bot))
    c = cv.c
    # the light edge along the top of the front panel and a little darkening at the bottom
    c.save(); front(c); c.clip()
    g = cairo.LinearGradient(0, 322, 0, 402); g.add_color_stop_rgba(0, 1, 1, 1, 0.55); g.add_color_stop_rgba(1, 1, 1, 1, 0.0)
    c.set_source(g); c.rectangle(0, 322, W, 90); c.fill()
    g = cairo.LinearGradient(0, 760, 0, 884); g.add_color_stop_rgba(0, 0, 0.1, 0.4, 0.0); g.add_color_stop_rgba(1, 0, 0.1, 0.4, 0.18)
    c.set_source(g); c.rectangle(0, 760, W, 130); c.fill(); c.restore()
    front(c); c.set_source_rgba(1, 1, 1, 0.35); c.set_line_width(3); c.stroke()
    if glyph:
        engraved(cv, glyph, 512, 640, 330, (0x15, 0x55, 0xA8))
    return cv


def engraved(cv, name, cx, cy, size, color):
    """a symbol pressed into a surface: a light copy one unit below, the dark glyph on top"""
    cv.glyph(name, cx - size / 2, cy - size / 2 + 6, size, (1, 1, 1, 0.45))
    cv.glyph(name, cx - size / 2, cy - size / 2, size, rgb(color, 0.62))


# -------------------------------------------------------------------------------------------------------------- documents
def _page(c, x=128, y=2, w=768, h=994, fold=210, r=52):
    c.new_sub_path(); c.move_to(x + r, y); c.line_to(x + w - fold, y); c.line_to(x + w, y + fold); c.line_to(x + w, y + h - r)
    c.arc(x + w - r, y + h - r, r, 0, math.pi / 2); c.line_to(x + r, y + h); c.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    c.line_to(x, y + r); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()


def document(size, glyph=None, color=(0x6B, 0x74, 0x80)):
    cv = Canvas(size); c = cv.c
    page = lambda cc: _page(cc, 138, 40, 748, 940, 200, 50)
    cv.shadow(page, dy=14, blur=26, alpha=0.30)
    cv.fill(page, vgrad(40, 980, (0xFF, 0xFF, 0xFF), (0xEC, 0xEF, 0xF4)), edge=(0, 0, 0, 0.14), ew=3)
    # the folded corner
    def corner(cc):
        cc.new_sub_path(); cc.move_to(686, 40); cc.line_to(886, 240); cc.line_to(736, 240)
        cc.curve_to(706, 240, 686, 220, 686, 190); cc.close_path()
    cv.fill(corner, vgrad(40, 240, (0xDD, 0xE2, 0xEA), (0xB9, 0xC1, 0xCD)), edge=(0, 0, 0, 0.12), ew=2)
    if glyph:
        engraved(cv, glyph, 512, 640, 330, color)
    return cv


def doc_with_lines(size):
    cv = document(size)
    c = cv.c
    for i, w in enumerate((470, 530, 470, 530, 330)):
        rrect(c, 250, 330 + i * 92, w, 30, 15); c.set_source_rgba(0.55, 0.6, 0.68, 0.45); c.fill()
    return cv


# ---------------------------------------------------------------------------------------------------------- application
def application(size):
    cv = Canvas(size); c = cv.c
    sq = lambda cc: squircle(cc, 100, 100, 824, 824, 5.0)
    cv.shadow(sq, dy=22, blur=36, alpha=0.34)
    cv.fill(sq, vgrad(100, 924, (0x8E, 0xA2, 0xFF), (0x3E, 0x4F, 0xE0)))
    c.save(); sq(c); c.clip()
    g = cairo.LinearGradient(0, 100, 0, 420); g.add_color_stop_rgba(0, 1, 1, 1, 0.38); g.add_color_stop_rgba(1, 1, 1, 1, 0)
    c.set_source(g); c.rectangle(0, 100, W, 330); c.fill(); c.restore()
    sq(c); c.set_source_rgba(1, 1, 1, 0.30); c.set_line_width(4); c.stroke()
    # a drafting "A": two strokes, a crossbar and a pencil
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    def A(col, off):
        c.set_source_rgba(*col); c.set_line_width(70)
        c.move_to(330 + off, 730 + off); c.line_to(512 + off, 300 + off); c.line_to(694 + off, 730 + off); c.stroke()
        c.move_to(410 + off, 600 + off); c.line_to(614 + off, 600 + off); c.stroke()
    A((0, 0, 0.3, 0.22), 10); A((1, 1, 1, 0.96), 0)
    return cv


# ---------------------------------------------------------------------------------------------------------------- trash
def _bin(c):
    c.new_sub_path(); c.move_to(210, 340); c.line_to(814, 340); c.line_to(770, 900)
    c.curve_to(766, 940, 740, 960, 700, 960); c.line_to(324, 960); c.curve_to(284, 960, 258, 940, 254, 900); c.close_path()


def trash(size, full=False):
    cv = Canvas(size); c = cv.c
    cv.shadow(lambda cc: (_bin(cc), rrect(cc, 170, 250, 684, 110, 40)), dy=16, blur=28, alpha=0.30)
    if full:
        for pts, col in ((((250, 300), (410, 120), (560, 230), (470, 330)), (0xFF, 0xFF, 0xFF)),
                         (((520, 330), (640, 96), (800, 190), (740, 330)), (0xF1, 0xF3, 0xF7)),
                         (((330, 330), (360, 160), (520, 150), (540, 330)), (0xE2, 0xE7, 0xEE))):
            c.new_sub_path(); [(c.move_to if i == 0 else c.line_to)(*p) for i, p in enumerate(pts)]; c.close_path()
            c.set_source_rgba(*rgb(col)); c.fill_preserve(); c.set_source_rgba(0, 0, 0, 0.18); c.set_line_width(3); c.stroke()
    cv.fill(_bin, vgrad(340, 960, (0xE4, 0xE8, 0xEE), (0x98, 0xA2, 0xB0)), edge=(0, 0, 0, 0.16), ew=3)
    # the wire ribs
    c.save(); _bin(c); c.clip()
    for i in range(1, 6):
        x = 210 + i * 100.5
        c.move_to(x - (i - 3) * 6 * 0, 360); c.line_to(210 + (i * 100.5) * 0.99 + 4 - 0, 950); c.set_source_rgba(0.2, 0.25, 0.35, 0.28); c.set_line_width(14); c.stroke()
    for y in (470, 590, 710, 830):
        c.move_to(200, y); c.line_to(830, y); c.set_source_rgba(0.2, 0.25, 0.35, 0.14); c.set_line_width(10); c.stroke()
    g = cairo.LinearGradient(210, 0, 814, 0); g.add_color_stop_rgba(0, 1, 1, 1, 0.35); g.add_color_stop_rgba(0.3, 1, 1, 1, 0.0); g.add_color_stop_rgba(1, 0, 0, 0.2, 0.18)
    c.set_source(g); c.rectangle(200, 340, 640, 620); c.fill(); c.restore()
    # the rim
    rim = lambda cc: rrect(cc, 170, 262, 684, 100, 46)
    cv.fill(rim, vgrad(262, 362, (0xF4, 0xF6, 0xF9), (0xB4, 0xBC, 0xC8)), edge=(0, 0, 0, 0.2), ew=3)
    rrect(c, 214, 292, 596, 34, 17); c.set_source_rgba(0.25, 0.3, 0.4, 0.3); c.fill()
    return cv


# ---------------------------------------------------------------------------------------------------------------- network
def network(size):
    cv = Canvas(size); c = cv.c
    disc = lambda cc: cc.arc(512, 512, 420, 0, 2 * math.pi)
    cv.shadow(disc, dy=20, blur=34, alpha=0.32)
    g = cairo.RadialGradient(400, 330, 40, 512, 512, 430); g.add_color_stop_rgba(0, *rgb((0x9C, 0xDC, 0xFF))); g.add_color_stop_rgba(1, *rgb((0x1F, 0x6F, 0xD8)))
    cv.fill(disc, g)
    c.save(); disc(c); c.clip(); c.set_source_rgba(1, 1, 1, 0.78); c.set_line_width(26)
    for rx in (0.0, 150, 290, 400):
        c.save(); c.translate(512, 512); c.scale(max(rx, 1) / 420.0, 1); c.arc(0, 0, 420, 0, 2 * math.pi); c.restore(); c.stroke()
    for y in (-210, 0, 210):
        c.move_to(92, 512 + y); c.line_to(932, 512 + y); c.stroke()
    c.restore(); disc(c); c.set_source_rgba(1, 1, 1, 0.4); c.set_line_width(5); c.stroke()
    return cv


def url_icon(size):
    cv = document(size); engraved(cv, "globe", 512, 640, 380, (0x1A, 0x62, 0xC8)); return cv


def question(size):
    cv = Canvas(size); c = cv.c
    disc = lambda cc: cc.arc(512, 512, 400, 0, 2 * math.pi)
    cv.shadow(disc, dy=18, blur=30, alpha=0.30)
    cv.fill(disc, vgrad(112, 912, (0xB9, 0xC1, 0xCE), (0x7C, 0x87, 0x98)))
    c.set_source_rgba(1, 1, 1, 0.95); c.set_line_width(86); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_sub_path(); c.arc(512, 400, 112, math.pi * 1.05, math.pi * 2.0 + 0.5); c.curve_to(560, 540, 512, 560, 512, 640); c.stroke()
    c.arc(512, 770, 6, 0, 2 * math.pi); c.set_line_width(88); c.stroke()
    return cv


def unknown(size):
    cv = document(size); c = cv.c
    c.set_source_rgba(0.35, 0.4, 0.5, 0.55); c.set_line_width(70); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.new_sub_path(); c.arc(512, 560, 100, math.pi * 1.05, math.pi * 2.0 + 0.5); c.curve_to(556, 690, 512, 700, 512, 760); c.stroke()
    c.arc(512, 860, 4, 0, 2 * math.pi); c.set_line_width(72); c.stroke()
    return cv


def alias_badge(size):
    """the small arrow badge in the lower left corner (the icon is the whole square, ink only in the corner)"""
    cv = Canvas(size); c = cv.c
    b = lambda cc: rrect(cc, 10, 820, 190, 190, 46)
    cv.shadow(b, dy=8, blur=16, alpha=0.35)
    cv.fill(b, vgrad(820, 1010, (0xFF, 0xFF, 0xFF), (0xE2, 0xE6, 0xEC)), edge=(0, 0, 0, 0.2), ew=3)
    c.set_source_rgba(0.1, 0.1, 0.12, 0.9); c.set_line_width(22); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.move_to(60, 940); c.curve_to(70, 890, 100, 880, 140, 880); c.stroke()
    c.move_to(112, 848); c.line_to(150, 880); c.line_to(112, 912); c.stroke()
    return cv


def disk(size, kind="internal"):
    cv = Canvas(size); c = cv.c
    body = lambda cc: rrect(cc, 80, 330, 864, 400, 70)
    cv.shadow(body, dy=18, blur=30, alpha=0.30)
    cv.fill(body, vgrad(330, 730, (0xEC, 0xEF, 0xF3), (0x9A, 0xA3, 0xB0)), edge=(0, 0, 0, 0.2), ew=3)
    rrect(c, 80, 330, 864, 90, 70); c.set_source_rgba(1, 1, 1, 0.45); c.fill()
    rrect(c, 120, 690, 784, 8, 4); c.set_source_rgba(0, 0, 0, 0.18); c.fill()
    c.arc(840, 600, 28, 0, 2 * math.pi); c.set_source_rgba(0.2, 0.8, 0.4, 1) if kind != "external" else c.set_source_rgba(1, 0.65, 0.2, 1); c.fill()
    rrect(c, 140, 560, 380, 40, 20); c.set_source_rgba(0.25, 0.3, 0.4, 0.35); c.fill()
    return cv
