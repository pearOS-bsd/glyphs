# SPDX-License-Identifier: GPL-3.0-only
# Vector pen: the primitives of Mayonnaise's icon painter (line, poly, circle, arc, dot, rounded rect, filled
# shapes) turned into filled outlines.  Strokes become closed outlines (capsules, annuli) that all wind the same
# way, so overlapping pieces union under the non-zero fill rule and holes (annulus centres) wind the other way.
import math

K = 0.5522847498      # cubic Bezier circle constant


def _arc_pts(cx, cy, r, a0, a1):
    """cubic pieces (<= 90 degrees) of the circle arc from angle a0 to a1 (radians, y down); first point included."""
    n = max(1, int(math.ceil(abs(a1 - a0) / (math.pi / 2) - 1e-9)))
    d = (a1 - a0) / n
    k = 4.0 / 3.0 * math.tan(d / 4.0)
    segs = [("M", cx + r * math.cos(a0), cy + r * math.sin(a0))]
    for i in range(n):
        s, e = a0 + i * d, a0 + (i + 1) * d
        segs.append(("C", cx + r * (math.cos(s) - k * math.sin(s)), cy + r * (math.sin(s) + k * math.cos(s)),
                     cx + r * (math.cos(e) + k * math.sin(e)), cy + r * (math.sin(e) - k * math.cos(e)),
                     cx + r * math.cos(e), cy + r * math.sin(e)))
    return segs


def _cont(segs):
    return segs[1:]       # drop the move of an arc that continues the current subpath


def sample(sub, per=8):
    pts, cur = [], None
    for s in sub:
        if s[0] == "M" or s[0] == "L":
            cur = (s[1], s[2]); pts.append(cur)
        elif s[0] == "C":
            x0, y0 = cur
            for i in range(1, per + 1):
                t = i / per; u = 1 - t
                pts.append((u**3 * x0 + 3 * u * u * t * s[1] + 3 * u * t * t * s[3] + t**3 * s[5],
                            u**3 * y0 + 3 * u * u * t * s[2] + 3 * u * t * t * s[4] + t**3 * s[6]))
            cur = (s[5], s[6])
    return pts


def area(sub):
    p = sample(sub)
    return 0.5 * sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))


def reverse(sub):
    """the same closed outline traversed the other way"""
    segs = [s for s in sub if s[0] != "Z"]
    pts = []
    cur = None
    for s in segs:
        if s[0] in "ML":
            pts.append(("L" if s[0] == "L" else "M", (s[1], s[2]), None)); cur = (s[1], s[2])
        else:
            pts.append(("C", (s[5], s[6]), ((s[3], s[4]), (s[1], s[2]), cur))); cur = (s[5], s[6])
    out = [("M", pts[-1][1][0], pts[-1][1][1])]
    for i in range(len(pts) - 1, 0, -1):
        kind, _, extra = pts[i]
        tx, ty = pts[i - 1][1]
        if kind == "C":
            out.append(("C", extra[0][0], extra[0][1], extra[1][0], extra[1][1], tx, ty))
        else:
            out.append(("L", tx, ty))
    out.append(("Z",))
    return out


class Pen:
    """collects closed subpaths; t is the stroke thickness in grid units (Mayonnaise's pen width)"""

    def __init__(self, t):
        self.t = t
        self.subs = []       # (layer, closed subpath); layer 0 paints, layer 1 knocks out of layer 0
        self.layer = 0

    def knock(self):
        """the following shapes are cut out of everything drawn before (the glyph of a filled enclosure)"""
        self.layer = 1

    # ---- helpers
    def _add(self, sub, sign=1):
        sub = list(sub)
        if sub[-1][0] != "Z":
            sub.append(("Z",))
        a = area(sub)
        if a * sign < 0:
            sub = reverse(sub)
        self.subs.append((self.layer, sub))

    # ---- filled shapes
    def dot(self, cx, cy, r):
        self._add(_arc_pts(cx, cy, r, 0, 2 * math.pi), 1)

    def fillpoly(self, pts, round_r=0.0):
        sub = [("M", *pts[0])] + [("L", *p) for p in pts[1:]]
        self._add(sub, 1)
        if round_r > 0:
            self.poly(pts, closed=True, t=2 * round_r)

    def fillrect(self, x, y, w, h, r):
        self._add(self._rrect(x, y, w, h, r), 1)

    @staticmethod
    def _rrect(x, y, w, h, r):
        r = max(0.0, min(r, w / 2, h / 2))
        if r < 1e-6:
            return [("M", x, y), ("L", x + w, y), ("L", x + w, y + h), ("L", x, y + h), ("Z",)]
        k = r * (1 - K)
        return [("M", x + r, y), ("L", x + w - r, y),
                ("C", x + w - k, y, x + w, y + k, x + w, y + r), ("L", x + w, y + h - r),
                ("C", x + w, y + h - k, x + w - k, y + h, x + w - r, y + h), ("L", x + r, y + h),
                ("C", x + k, y + h, x, y + h - k, x, y + h - r), ("L", x, y + r),
                ("C", x, y + k, x + k, y, x + r, y), ("Z",)]

    # ---- strokes
    def line(self, x1, y1, x2, y2, t=None):
        t = self.t if t is None else t
        h = t / 2
        dx, dy = x2 - x1, y2 - y1
        L = math.hypot(dx, dy)
        if L < 1e-9:
            return self.dot(x1, y1, h)
        a = math.atan2(dy, dx)
        # outline: start-cap (half circle behind p1), side, end-cap, side
        sub = _arc_pts(x1, y1, h, a + math.pi / 2, a + 3 * math.pi / 2)
        sub += _cont(_arc_pts(x2, y2, h, a - math.pi / 2, a + math.pi / 2))
        sub.append(("Z",))
        self._add(sub, 1)

    def poly(self, pts, closed=False, t=None):
        t = self.t if t is None else t
        n = len(pts)
        for i in range(n - 1):
            self.line(*pts[i], *pts[i + 1], t=t)
        if closed and n > 2:
            self.line(*pts[-1], *pts[0], t=t)
        if t > 0:
            for p in (pts[1:-1] if not closed else pts):     # round joins
                self.dot(p[0], p[1], t / 2)

    def circle(self, cx, cy, r, t=None):
        t = self.t if t is None else t
        h = t / 2
        self._add(_arc_pts(cx, cy, r + h, 0, 2 * math.pi), 1)
        # the hole is always there (a speck when the stroke fills the circle): CoreUI interpolates between the weights and
        # needs the same number of points in every one (it raises "Incompatible points" otherwise, and AppKit's menu tracking dies with it)
        self._add(_arc_pts(cx, cy, max(r - h, 0.02), 0, 2 * math.pi), -1)

    def arc(self, cx, cy, r, start_deg, sweep_deg, t=None):
        t = self.t if t is None else t
        h = t / 2
        a0 = math.radians(start_deg)
        a1 = a0 + math.radians(sweep_deg)
        if abs(sweep_deg) >= 359.9:
            return self.circle(cx, cy, r, t)
        s = 1 if a1 > a0 else -1
        ro, ri = r + h, max(r - h, 0.0)
        sub = _arc_pts(cx, cy, ro, a0, a1)
        e = (cx + r * math.cos(a1), cy + r * math.sin(a1))
        sub += _cont(_arc_pts(e[0], e[1], h, a1, a1 + s * math.pi))
        sub += _cont(_arc_pts(cx, cy, ri, a1, a0))
        b = (cx + r * math.cos(a0), cy + r * math.sin(a0))
        sub += _cont(_arc_pts(b[0], b[1], h, a0 + s * math.pi, a0 + 2 * s * math.pi))
        sub.append(("Z",))
        self._add(sub, 1)

    def rrect(self, x, y, w, h, r, t=None):
        """stroked rounded rectangle; (x, y, w, h, r) describe the centre line, as in Mayonnaise"""
        t = self.t if t is None else t
        hh = t / 2
        self._add(self._rrect(x - hh, y - hh, w + t, h + t, r + hh), 1)
        iw, ih = max(w - t, 0.02), max(h - t, 0.02)       # the hole is always there, with rounded corners (same point count at every weight, see circle)
        self._add(self._rrect(x + w / 2 - iw / 2, y + h / 2 - ih / 2, iw, ih, max(r - hh, 1e-3)), -1)

    # ---- result
    def bbox(self):
        pts = [p for _, s in self.subs for p in sample(s, 16)]
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        return min(xs), min(ys), max(xs), max(ys)
