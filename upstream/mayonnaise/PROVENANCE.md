# Provenance: Mayonnaise

Pristine copies (not modified) of the files the glyph shapes are taken from.

* Upstream: https://github.com/egely1337/mayonnaise (C++20 UI library for Linux, "evokes the macOS design language but ships no Apple assets")
* Commit: 9eccbfe2f4411ea8766305ef76eaa23afdd112be (2026-11-05, "Merge pull request #6 from bornagainpenguin/contribution/named-actions-v1")
* Licence: GPL-3.0 (`LICENSE.txt`, the upstream text). The upstream files carry no per-file copyright or SPDX line; the copyright is
  held by the Mayonnaise authors (egely1337 and contributors, see the upstream history).
* Files: `src/widgets/icons.cpp` (the vector line icons on a 20x20 grid), `include/mayonnaise/icon.hpp` (the icon names),
  `applications/finder/file_icons.cpp` (the Finder's file and folder icons, kept for the next step: document and folder icons).
* Used for: the geometry in `glyphs/shapes_mayo.py` (a translation of the drawing calls of `Painter::drawIcon` onto `glyphs.draw.Pen`).
