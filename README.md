# glyphs: the pearOS artwork

This repository is the artwork repository of pearOS (the name `glyphs` stays): the symbol glyphs (`CoreGlyphs.car`, below) and the pictures of the system
(folders, documents, applications, the trash, the network ... as `.icns`, section "Pictures").  All of it is ours or from GPL-3.0 Mayonnaise, none of it Apple's.

The symbol glyphs of pearOS: a vector icon catalog (`CoreGlyphs.car`) under the names of the system symbols
(`chevron.right`, `square.grid.2x2`, `wifi`, ...), drawn from the vector shapes of
[Mayonnaise](https://github.com/egely1337/mayonnaise) and from our own drawings where Mayonnaise has no shape.
It replaces the glyph catalog of Apple that the image used to carry.

## Licence model (owner decision, 2026-12-04)

* **This repository is GPL-3.0** (`LICENSE`).  The shapes come from Mayonnaise (GPL-3.0, commit in `upstream/mayonnaise/PROVENANCE.md`);
  the generator in this repository is a derived work, so it is GPL-3.0 too.  Upstream copyright and attribution are kept; every source file
  of ours has an SPDX line.
* **The BSD-2-Clause repositories of pearOS do not contain and do not link any of this code.**  This is the only place where the GPL
  material lives (the same arrangement as `pearOS-bsd/metal2vulkan`).
* **The image ships only data**: the generated `CoreGlyphs.car` (a data file that Apple's `CoreUI` reads at run time; nothing
  of this repository is linked into a program), the licence text and a pointer to this repository.  Source stays open here.
* **No Apple artwork is used.**  Only the vector shapes of Mayonnaise and our own drawings.  The *names* of the symbols are API
  (what AppKit, the Finder and the Dock ask for) and are used as keys.  The catalog layout (BOM store, keys, SVG renditions) is the
  file format `CoreUI` reads; we learned it by reading the system's catalogs and wrote our own writer.
  Nothing from those catalogs is copied.

## What is in it

`glyphs/symbols.py` is the table: the symbol name -> shape.  `names.py` ranks the names by how much the Finder, Dock, Control Center,
menus and AppKit use them (`python3 names.py` prints the ranking and what is not covered yet).  For every name the catalog holds
the renditions `CoreUI` asks for: weight 1 (ultralight), 4 (regular) and 9 (black) at glyph size 1, and regular at the sizes 2 (medium) and 3 (large).

Layout (see `glyphs/car.py`): a BOM store with `CARHEADER`, `KEYFORMAT`, `FACETKEYS` (name -> identifier), `RENDITIONS` (one `ISTC` record per
weight and size, layout 1017: an SVG symbol document in a stored `RAWD` block, plus the metrics record 1018), `APPEARANCEKEYS`.

## Build

```
python3 gen.py -o CoreGlyphs.car          # all symbols
python3 tools/preview.py CoreGlyphs.car sheet.png 4   # contact sheet (needs pycairo)
python3 -m unittest discover tests
```

Install: `CoreGlyphs.car` goes to `/System/Library/CoreServices/CoreGlyphs.bundle/Contents/Resources/Assets.car` (what the
image's `GLYPHS=own` switch does).  `iso/build.sh` of pearOS fetches the generated file from this repository's release; the
licence note is installed as `/usr/share/doc/pearos/GLYPHS-LICENSE.txt`.

## Tested

* `tools/symtest.m` loads a catalogue with the system's own `CoreUI` (`CUICatalog namedVectorGlyphWithName:`, and AppKit's `NSImage imageWithSystemSymbolName:`) and renders a symbol; all symbols at all five weight/size
  combinations render (build VM, `tools/build-symtest.sh`).  `CCSymbolImage` passes `NSAppearanceNameDarkAqua`, which finds nothing even in the system's catalogue: use Aqua or nil.
* The Cocoa Finder on the GPU VM shows these glyphs in toolbar, sidebar and menus when the catalogue is mounted over the system's (docs: `FINDER-PIXEL-DIFF.md`, section "Own glyphs").

## Adding a symbol

Write a function with the pen primitives (`line`, `poly`, `circle`, `arc`, `dot`, `rrect`, `fillpoly` ... on a 20x20 grid, see
`glyphs/shapes_own.py`), register it under the SF symbol name in `glyphs/symbols.py`, add the name to `names.py` if the apps use it.

## Pictures (`artwork/`, `gen_icons.py`)

`python3 gen_icons.py -o icons` writes the `.icns` files the system reads for file and folder pictures, under the **file names that CoreTypes.bundle uses**
(`GenericFolderIcon.icns`, `GenericDocumentIcon.icns`, `GenericApplicationIcon.icns`, `TrashIcon.icns`, `FullTrashIcon.icns`, `DownloadsFolder.icns`, `DesktopFolderIcon.icns` ...:
the table is `artwork/catalog.py`).  IconServices, LaunchServices' type records and the Dock look these names up, so a file of the same name is a drop-in replacement.
Each file holds PNG renditions at 16 ... 1024 px (the public `icns` container, `artwork/icns.py`).  The drawings are ours (pycairo, `artwork/icons.py`); the small symbols on the
special folders are the glyphs of this repository.  Only the *placement* of the ink inside the square was measured from the system's pictures, so that the page / folder sits where
the composition code of IconServices expects it.  The image installs them over the same names of the Mac's CoreTypes bundle at boot (`iso/overlay/etc-rc.d-wsbsd_macdeps`).
The pictures that are still the Mac's (device pictures of Macs, iPhones and displays, the Sidebar template images, the type backgrounds of CoreTypes' `Assets.car`) come from the user's Mac, never from a repository.
