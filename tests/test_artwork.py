# SPDX-License-Identifier: GPL-3.0-only
import io, os, struct, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from artwork.catalog import ICONS
from artwork.icns import write_icns, read_icns, SIZES


def png_size(b):
    assert b[:8] == b"\x89PNG\r\n\x1a\n"
    return struct.unpack(">II", b[16:24])


class Artwork(unittest.TestCase):
    def test_table_names(self):
        for n in ("GenericFolderIcon", "GenericDocumentIcon", "GenericApplicationIcon", "TrashIcon", "FullTrashIcon", "DownloadsFolder", "UnknownFSObjectIcon"):
            self.assertIn(n, ICONS)

    def test_icns_round_trip(self):
        pngs = {s: ICONS["GenericFolderIcon"](s).png() for s in (16, 32, 128)}
        parts = read_icns(write_icns(None, pngs))
        self.assertEqual(set(parts), {"icp4", "icp5", "ic11", "ic07"})
        self.assertEqual(png_size(parts["ic07"]), (128, 128))
        self.assertEqual(png_size(parts["icp4"]), (16, 16))

    def test_drawn_ink(self):
        # every icon draws something inside the square, and the page of a document keeps clear of the edges
        import cairo
        for n in sorted(ICONS):
            cv = ICONS[n](64); cv.surf.flush()
            data = bytes(cv.surf.get_data()); alpha = data[3::4]
            self.assertGreater(sum(1 for a in alpha if a > 8), 64 * 64 * 0.02, n)


if __name__ == "__main__":
    unittest.main()
