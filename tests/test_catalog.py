# SPDX-License-Identifier: GPL-3.0-only
import os, re, struct, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from glyphs.bom import BomReader
from glyphs.car import build_catalog, KEYFORMAT
from glyphs.symbols import SHAPES, variants


class Catalog(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.names = ["chevron.right", "xmark.circle.fill", "wifi", "folder"]
        cls.data = build_catalog([(n, variants(n)) for n in cls.names])
        cls.bom = BomReader(cls.data)

    def test_vars(self):
        for v in ("CARHEADER", "RENDITIONS", "FACETKEYS", "KEYFORMAT", "APPEARANCEKEYS", "EXTENDED_METADATA"):
            self.assertIn(v, self.bom.vars)

    def test_facets_and_renditions(self):
        facets = self.bom.tree("FACETKEYS")
        self.assertEqual(sorted(k.decode() for k, _ in facets), sorted(self.names))
        rends = self.bom.tree("RENDITIONS")
        self.assertEqual(len(rends), 5 * len(self.names))
        keys = [k for k, _ in rends]
        self.assertEqual(keys, sorted(keys))                       # trees are kept in key order
        for key, val in rends:
            self.assertEqual(len(key), 2 * len(KEYFORMAT))
            self.assertEqual(val[:4], b"ISTC")
            tl = struct.unpack("<I", val[168:172])[0]
            pl = val[184 + tl:]
            self.assertEqual(pl[:4], b"DWAR")
            self.assertEqual(struct.unpack("<I", val[180:184])[0], len(pl))
            self.assertEqual(struct.unpack('<II', pl[4:12])[0], 1)
            svg = pl[12:].replace(b'bvx-', b'', 1)[4:-4].decode()
            self.assertTrue(svg.startswith("<?xml"))
            self.assertRegex(svg, r'viewBox="0 0 [\d.]+ [\d.]+"')
            self.assertRegex(svg, r'matrix\(0.00634765 0 0 0.00634765 ')

    def test_knockout_layer(self):
        svg = variants("xmark.circle.fill")[1].svg.decode()
        self.assertEqual(svg.count("<path"), 2)
        self.assertIn("clear-behind", svg)

    def test_same_points_at_every_weight(self):
        # CoreUI interpolates between the weights (a symbol asked for a weight that is not 1/4/9) and raises "Incompatible points when attempting to
        # interpolate" when the weights differ in the number of points; AppKit's menu tracking dies with that exception (a menu with the "printer"
        # symbol never opens).  Every symbol must have the same path commands in all five renditions.
        import re
        for n in SHAPES:
            sig = [[re.sub(r"[-\d ]+", "", d) for d in re.findall(r'd="([^"]*)"', v.svg.decode())] for v in variants(n)]
            for s in sig[1:]:
                self.assertEqual(s, sig[0], n)

    def test_every_shape_renders(self):
        for n in SHAPES:
            v = variants(n)
            self.assertEqual(len(v), 5)
            for x in v:
                self.assertIn(b"<path", x.svg)

    def test_names_the_apps_ask_for(self):
        """a name that is not in the catalog makes imageWithSystemSymbolName: return nil, and an application that puts the result into an array
        literal or a toolbar group raises in applicationDidFinishLaunching: AppKit swallows it and the window is never ordered in"""
        need = [l.strip() for l in open(os.path.join(os.path.dirname(__file__), "..", "apps-names.txt")) if l.strip() and not l.startswith("#")]
        self.assertGreater(len(need), 50)
        self.assertEqual([n for n in need if n not in SHAPES], [])


if __name__ == "__main__":
    unittest.main()
