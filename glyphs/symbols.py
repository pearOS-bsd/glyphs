# SPDX-License-Identifier: GPL-3.0-only
# The symbol table (SF symbol names are API and are used as keys) and the turning of a shape into the SVG
# renditions of the catalog: weights 1 / 4 / 9 at glyph size 1, weight 4 at sizes 2 and 3.
import math
from collections import namedtuple
from . import shapes_mayo as M, shapes_own as O, shapes_apps as A, shapes_apps2 as B, shapes_media as C, shapes_mail as E
from .draw import Pen

Variant = namedtuple("Variant", "weight size svg metrics")

UNIT = 0.00634765                     # points per path unit, the scale of the system's symbols
K1 = 91.4                              # path units per grid unit at glyph size 1
KSCALE = {1: 1.0, 2: 1.279, 3: 1.654}  # glyph size classes: small / medium / large
THICK = {1: 46.0, 4: 154.0, 9: 240.0}  # stroke thickness in path units per weight (ultralight / regular / black)
THICK_SIZE = {1: 1.0, 2: 1.104, 3: 1.22}
CENTER_Y = {1: -722.0, 2: -722.0, 3: -722.0 * 1.65}
MARGIN = {1: 0.8887, 2: 0.8887, 3: 1.4636}

# name -> shape.  Ranked list (use in Finder / Dock / Control Center / menus) is in names.py; this is the full table.
SHAPES = {
    "checkmark": M.checkmark, "xmark": M.xmark, "plus": M.plus, "minus": M.minus, "ellipsis": M.ellipsis,
    "chevron.left": M.chevron_left, "chevron.right": M.chevron_right, "chevron.up": M.chevron_up, "chevron.down": M.chevron_down,
    "chevron.up.chevron.down": M.chevron_updown,
    "arrow.left": M.arrow_left, "arrow.right": M.arrow_right, "arrow.up": M.arrow_up, "arrow.down": M.arrow_down,
    "magnifyingglass": M.magnifier, "gearshape": M.gear, "sidebar.left": M.sidebar, "info.circle": M.info, "info": M.info,
    "bell": M.bell, "person": M.person, "person.crop.circle": M.person_circle, "wifi": M.wifi, "bluetooth": M.bluetooth,
    "globe": M.globe, "moon": M.moon, "sun.max": M.sun, "lock": M.lock, "paintbrush": M.paintbrush, "display": M.display,
    "battery.100": M.battery, "speaker": M.speaker, "heart": M.heart, "star": M.star, "folder": M.folder, "doc": M.document,
    "trash": M.trash, "square.and.arrow.up": M.share, "house": M.house, "clock": M.clock, "hand.raised": M.hand,
    "keyboard": M.keyboard, "photo": M.photo, "square": M.square, "circle": M.circle, "square.grid.2x2": M.grid,
    "list.bullet": M.listing, "bolt": M.bolt, "icloud": M.cloud, "cloud": M.cloud, "envelope": M.envelope,
    "calendar": M.calendar, "pencil": M.pencil, "heart.fill": M.heart_fill, "square.and.arrow.down": M.importing,
    "plus.magnifyingglass": O.magnifier_plus, "minus.magnifyingglass": O.magnifier_minus,
    "play": M.play, "play.fill": M.play, "pause": M.pause, "pause.fill": M.pause,
    "backward": lambda P: M.double_tri(P, False), "forward": lambda P: M.double_tri(P, True),
    "backward.fill": lambda P: M.double_tri(P, False), "forward.fill": lambda P: M.double_tri(P, True),
    "arrow.up.left.and.arrow.down.right": M.expand, "arrow.down.right.and.arrow.up.left": M.contract,
    "speaker.slash": M.speaker_slash, "film": M.film, "repeat": M.repeat, "repeat.1": M.repeat_one, "arrow.down.circle": M.arrow_down_circle,
    "music.note": M.music_note, "internaldrive": M.hard_drive, "eject": M.eject, "rectangle.split.3x1": M.columns,
    "tag": M.tag, "doc.on.doc": M.doc_on_doc, "folder.badge.plus": M.folder_plus, "arrow.up.forward.app": M.arrow_up_right,
    "terminal": M.terminal, "computermouse": M.mouse, "accessibility": M.accessibility, "network": M.network,
    "macwindow.on.rectangle": M.windows, "hourglass": M.hourglass, "shield": M.shield, "printer": M.printer,
    "sparkles": M.sparkles, "captions.bubble": M.captions, "books.vertical": M.library, "shuffle": M.shuffle,
    "square.stack": M.album,
    # own drawings
    "moon.fill": O.moon_fill, "sun.min": O.sun_min, "sun.max.fill": O.sun_fill, "lock.fill": O.lock_fill,
    "lightbulb": O.lightbulb, "lightbulb.fill": O.lightbulb_fill, "camera": O.camera, "camera.viewfinder": O.camera_viewfinder,
    "note": O.note, "note.text": O.note_text, "alarm": O.alarm, "stopwatch": O.stopwatch, "timer": O.timer,
    "location": O.location, "location.fill": O.location_fill, "truetone": O.truetone, "nightshift": O.nightshift,
    "waveform": O.waveform, "switch.2": O.switch_2, "battery.100.bolt": O.battery_bolt, "airdrop": O.airdrop,
    "appstore": O.appstore, "menubar.dock.rectangle": O.menubar_dock_rect, "folder.badge.person.crop": O.folder_person,
    "externaldrive": O.external_drive, "doc.zipper": O.doc_zipper, "doc.on.clipboard": O.doc_clipboard,
    "plus.square.on.square": O.plus_square_on_square, "scissors": O.scissors, "eye": O.eye,
    "arrow.uturn.backward": O.arrow_uturn_backward, "arrow.uturn.forward": O.arrow_uturn_forward,
    "arrow.turn.up.right": O.arrow_turn_up_right, "arrow.turn.up.left": O.arrow_turn_up_left,
    "checkmark.circle": O.checkmark_circle, "mic": O.mic, "face.smiling": O.face_smiling,
    "rectangle.grid.1x2": O.rect_grid_1x2, "arrow.up.arrow.down": O.arrow_up_arrow_down, "wrench": O.wrench,
    "wrench.and.screwdriver": O.wrench_screwdriver, "desktopcomputer": O.desktopcomputer,
    "person.crop.circle.badge.checkmark": O.person_circle_check, "dot.radiowaves.left.and.right": O.radiowaves,
    "gearshape.2": O.gearshape_2, "square.grid.3x3": O.grid_3x3, "circle.lefthalf.filled": O.circle_lefthalf_filled,
    "appearance": O.circle_lefthalf_filled, "airplay.audio": O.airplay_audio, "play.display": O.play_display,
    "square.2.layers.3d": O.layers3d, "square.2.layers.3d.fill": O.layers3d_fill,
    "rectangle.lefthalf.inset.filled": O.rect_lefthalf_inset_fill, "circle.grid.2x2": O.circle_grid_2x2,
    "quicknote": O.quicknote, "wifi.slash": O.wifi_slash, "wifi.exclamationmark": O.wifi_exclamation,
    "bluetooth.slash": O.bluetooth_slash, "rectangle.on.rectangle": O.rect_on_rect, "macwindow": O.macwindow,
    "macwindow.badge.plus": O.macwindow_plus, "book": O.book, "sidebar.right": O.sidebar_right,
    "square.grid.3x1.below.line.grid.1x2": O.group_by, "squares.below.rectangle": O.gallery, "ellipsis.circle": O.ellipsis_circle, "info.circle.fill": O.info_fill,
    "circle.fill": O.circle_fill, "square.fill": O.square_fill, "xmark.circle.fill": O.xmark_circle_fill,
    "checkmark.circle.fill": O.checkmark_circle_fill, "plus.circle.fill": O.plus_circle_fill,
    "play.circle.fill": O.play_circle_fill, "person.crop.circle.fill": O.person_circle_fill, "star.fill": O.star_fill,
    "house.fill": O.house_fill, "folder.fill": O.folder_fill, "trash.fill": O.trash_fill, "lock.open": O.lock_open,
    "mappin": O.pin, "power": O.power, "bag": O.bag, "doc.text": O.doc_text, "arrow.clockwise": O.arrow_clockwise,
    "speaker.fill": M.speaker, "speaker.wave.2.fill": M.speaker, "speaker.wave.3.fill": M.speaker,
    "square.and.pencil": O.square_and_pencil, "textformat": O.textformat, "checklist": O.checklist, "tablecells": O.tablecells,
    "photo.on.rectangle": O.photo_on_rectangle, "sidebar.leading": M.sidebar,
    "folder.badge.gearshape": O.folder_gear, "film.fill": M.film, "doc.fill": O.doc_text, "music.note.list": M.listing,
}

SHAPES.update({"dot.radiowaves.right": O.radiowaves_right, "dock.rectangle": O.dock_rect, "menubar.rectangle": O.menubar_rect, "key.fill": O.key_fill,
               "keyboard.fill": O.keyboard_fill, "computermouse.fill": O.mouse_fill, "icloud.fill": M.cloud, "bell.badge.fill": M.bell, "printer.fill": M.printer,
               "touchid": O.touchid, "wallet.pass.fill": O.wallet_pass_fill, "at": O.at_sign, "checkmark.seal": O.checkmark_seal,
               "clock.arrow.circlepath": O.clock_history, "airplayaudio": O.airplay_audio})
SHAPES.update({"bolt.fill": O.bolt_fill, "grid": M.grid, "battery.25percent": O.battery_25, "music": M.music_note, "news": O.news,
               "photos": O.photos, "siri": O.siri, "video": O.video, "rectangle.and.pencil.and.ellipsis": O.rect_pencil_ellipsis,
               "shazam.logo.fill": O.shazam_fill, "wrench.and.screwdriver.fill": O.wrench_screwdriver})

# the symbols the applications of the `apps` repository ask for (shapes_apps.py): a missing name makes imageWithSystemSymbolName: return nil
SHAPES.update({
    "xmark.circle": A.xmark_circle, "plus.circle": A.plus_circle, "minus.circle": A.minus_circle, "play.circle": A.play_circle,
    "pause.circle": A.pause_circle, "line.3.horizontal.decrease.circle": A.line_3_decrease_circle,
    "largecircle.fill.circle": A.largecircle_fill_circle, "stop.fill": A.stop_fill, "arrow.up.left.circle.fill": A.arrow_up_left_circle_fill,
    "chart.bar.fill": A.chart_bar_fill, "exclamationmark.triangle": A.exclamationmark_triangle,
    "point.topleft.down.to.point.bottomright.curvepath": A.point_topleft_curvepath, "book.closed": A.book_closed, "book.fill": A.book_fill,
    "doc.richtext": A.doc_richtext, "map.fill": A.map_fill, "person.2": A.person_2, "person.2.fill": A.person_2_fill,
    "person.crop.square": A.person_crop_square, "arrow.triangle.turn.up.right.diamond": A.turn_diamond, "fork.knife": A.fork_knife,
    "newspaper.fill": A.newspaper_fill, "n.square": A.n_square, "flag": A.flag, "flag.fill": A.flag_fill,
    "list.bullet.rectangle": A.list_bullet_rectangle, "calendar.badge.clock": A.calendar_badge_clock, "tray": A.tray, "tray.fill": A.tray_fill,
    "chart.line.uptrend.xyaxis": A.chart_line_uptrend, "laptopcomputer.and.iphone": A.laptop_and_phone, "gobackward.15": A.gobackward_15,
    "goforward.15": A.goforward_15, "hammer": A.hammer, "rectangle.bottomthird.inset.filled": A.rect_bottomthird_inset_fill,
    "return": A.return_arrow, "highlighter": A.highlighter, "text.alignleft": A.text_alignleft, "text.aligncenter": A.text_aligncenter,
    "text.alignright": A.text_alignright, "text.justify": A.text_justify, "square.on.square": A.square_on_square,
    "rectangle.stack": A.rect_stack, "square.and.arrow.down.on.square.fill": A.square_arrow_down_on_square_fill,
    "plus.forwardslash.minus": A.plus_forwardslash_minus, "delete.left": A.delete_left, "alarm.fill": A.alarm_fill,
    "arrow.counterclockwise": A.arrow_counterclockwise, "chart.pie": A.chart_pie, "internaldrive.fill": A.internaldrive_fill,
    "externaldrive.fill": A.internaldrive_fill, "questionmark": A.question_mark, "music.mic": O.mic,
    "gamecontroller.fill": A.gamecontroller_fill, "person.2.circle": A.person_2_circle, "star.square.on.square": A.star_square_on_square,
    "view.3d": A.view_3d, "arrowshape.turn.up.left": A.arrowshape_turn_up_left, "arrowshape.turn.up.left.2": A.arrowshape_turn_up_left_2,
    "arrowshape.turn.up.right": A.arrowshape_turn_up_right, "xmark.bin": A.xmark_bin, "square.stack.3d.up.fill": A.square_stack_3d_up_fill,
    "map": A.map_outline, "archivebox": A.archivebox, "paperplane": A.paperplane,
    "pin": A.pin, "bookmark": A.bookmark, "newspaper": O.news, "headphones": A.headphones, "tv": A.tv, "link": A.link, "cpu": A.cpu, "fan": A.fan,
})

# the symbols of the applications written after the first pass (shapes_apps2.py, apps pass of 2026-12-18)
SHAPES.update({
    "arrow.down.app": B.arrow_down_app, "arrow.down.circle.fill": B.arrow_down_circle_fill,
    "arrow.up.left.and.arrow.down.right.circle": B.arrow_expand_circle, "bell.fill": B.bell_fill, "character.bubble": B.character_bubble,
    "checkmark.shield": B.checkmark_shield, "shield.lefthalf.filled": B.shield_lefthalf_filled, "cross.case": B.cross_case,
    "display.2": B.display_2, "doc.text.magnifyingglass": B.doc_text_magnifyingglass,
    "exclamationmark.bubble.fill": B.exclamationmark_bubble_fill, "exclamationmark.triangle.fill": B.exclamationmark_triangle_fill,
    "forward.end.fill": B.forward_end_fill, "hand.raised.fill": B.hand_raised_fill, "icloud.slash": B.icloud_slash,
    "info.circle.and.sparkles": B.info_circle_and_sparkles, "iphone.landscape": B.iphone_landscape, "lock.doc": B.lock_doc,
    "lock.open.fill": B.lock_open_fill, "message.fill": B.message_fill, "paintbrush.pointed": B.paintbrush_pointed,
    "pencil.tip.crop.circle": B.pencil_tip_crop_circle, "person.badge.plus": B.person_badge_plus, "person.circle": B.person_circle,
    "person.crop.circle.badge.plus": B.person_crop_circle_badge_plus, "person.fill": B.person_fill, "play.square": B.play_square,
    "plus.square": B.plus_square, "rectangle.dashed": B.rectangle_dashed, "rectangle.dashed.badge.record": B.rectangle_dashed_badge_record,
    "rectangle.on.rectangle.angled": B.rectangle_on_rectangle_angled, "rectangle.split.1x2": B.rectangle_split_1x2, "safari": B.safari,
    "slider.horizontal.3": B.slider_horizontal_3, "speaker.wave": B.speaker_wave, "speaker.wave.2": B.speaker_wave_2,
    "square.on.square.squareshape.controlhandles": B.square_controlhandles, "video.fill": B.video_fill, "video.slash": B.video_slash,
    "wand.and.stars": B.wand_and_stars, "waveform.path.ecg": B.waveform_path_ecg,
})

# 2026-12-19: names logged by the applications of the image (shapes_apps2.py)
SHAPES.update({
    "atom": B.atom, "briefcase": B.briefcase, "building.columns": B.building_columns, "figure.walk": B.figure_walk, "hare": B.hare, "leaf": B.leaf,
    "theatermasks": B.theatermasks, "tortoise": B.tortoise, "inset.filled.bottomthird.rectangle": B.inset_filled_bottomthird_rectangle,
    "menubar.dock.rectangle.badge.record": B.menubar_dock_rectangle_badge_record,
})

# 2026-12-29: names logged by Preview and Photos (shapes_media.py)
SHAPES.update(C.NAMES)
SHAPES.setdefault("document.on.clipboard", SHAPES["doc.on.clipboard"])

# 2026-12-31: the names Mail asks for (shapes_mail.py)
for _name, _shape in E.NAMES.items():
    SHAPES.setdefault(_name, _shape)

for _alias, _target in {"printer.fill": "printer", "printer.dotmatrix": "printer", "rotate.left": "arrow.counterclockwise"}.items():
    SHAPES.setdefault(_alias, SHAPES[_target])

for _alias, _target in {"chevron.backward": "chevron.left", "chevron.forward": "chevron.right", "arrow.backward": "arrow.left",
                        "arrow.forward": "arrow.right", "square.and.arrow.up.fill": "square.and.arrow.up", "app": "square", "camera.fill": "camera", "mic.fill": "mic", "clock.fill": "clock",
                        "magnifyingglass.circle": "magnifyingglass", "gear": "gearshape", "gearshape.fill": "gearshape"}.items():
    SHAPES.setdefault(_alias, SHAPES[_target])


def fmt(v):
    s = "%.6g" % v
    return "0" if s in ("-0",) else s


def path_data(subs, xc, k, cy):
    """absolute M/L/C/Z data with integer path units: grid point (gx, gy) -> ((gx-10)*k, (gy-10)*k + cy)"""
    def pt(x, y):
        return int(round((x - 10) * k + xc)), int(round((y - 10) * k + cy))
    out = []
    for sub in subs:
        for s in sub:
            if s[0] in "ML":
                x, y = pt(s[1], s[2]); out.append("%s%d %d" % (s[0], x, y))
            elif s[0] == "C":
                a = pt(s[1], s[2]); b = pt(s[3], s[4]); c = pt(s[5], s[6])
                out.append("C%d %d %d %d %d %d" % (a + b + c))
            else:
                out.append("Z")
    return "".join(out)


def _bounds(d):
    nums = [int(n) for n in __import__("re").findall(r"-?\d+", d)]
    xs, ys = nums[0::2], nums[1::2]
    return min(xs), min(ys), max(xs), max(ys)


def render(name, shape, weight, size):
    """one rendition: the SVG document and the seven metric floats of the 1018 info record"""
    k = K1 * KSCALE[size]
    t = THICK[weight] * THICK_SIZE[size] / k
    P = Pen(t)
    shape(P)
    layers = {0: [], 1: []}
    for layer, sub in P.subs:
        layers[layer].append(sub)
    cy = CENTER_Y[size]
    # make the bounding box from the painted layer; integer path units like the system's symbols
    x0, _, x1, _ = _bounds(path_data(layers[0], 0, k, cy))
    kx = KSCALE[size] if size < 3 else 1.647
    xc = round((140 if (x1 - x0) > 1300 * KSCALE[size] else 200) * kx) - x0      # left margin of the symbol box
    d0 = path_data(layers[0], xc, k, cy)
    d1 = path_data(layers[1], xc, k, cy) if layers[1] else ""
    x0, y0, x1, y1 = _bounds(d0)
    sx, sy = -x0 * UNIT, -y0 * UNIT
    w, h = (x1 - x0) * UNIT, (y1 - y0) * UNIT
    tags = name
    css = ".defaults{-sfsymbols-draw-reverses-motion-groups:true;-sfsymbols-variable-value-mode:color;}"
    css += ".hierarchical-0:primary{-sfsymbols-layer-tags:%s;-sfsymbols-motion-group:0;}" % tags
    css += ".monochrome-0{-sfsymbols-layer-tags:%s;-sfsymbols-motion-group:0;}" % tags
    css += ".multicolor-0:tintColor{-sfsymbols-layer-tags:%s;-sfsymbols-motion-group:0;}" % tags
    body = '<path class="monochrome-0 multicolor-0:tintColor hierarchical-0:primary" d="%s"/>' % d0
    if d1:
        css += ".hierarchical-1:primary{-sfsymbols-always-pulses:true;-sfsymbols-layer-tags:%s;-sfsymbols-motion-group:0;}" % tags
        css += ".monochrome-1{opacity:0.0;-sfsymbols-always-pulses:true;-sfsymbols-clear-behind:true;-sfsymbols-layer-tags:%s;-sfsymbols-motion-group:0;}" % tags
        css += ".multicolor-1:white{-sfsymbols-always-pulses:true;-sfsymbols-layer-tags:%s;-sfsymbols-motion-group:0;}" % tags
        body += '<path class="monochrome-1 multicolor-1:white hierarchical-1:primary" d="%s" opacity="0.0"/>' % d1
    svg = ('<?xml version="1.0" encoding="UTF-8"?>\n<svg version="1.1" viewBox="0 0 %s %s"><defs><style>%s</style></defs>'
           '<g id="s" transform="matrix(%s 0 0 %s %s %s)">%s</g></svg>\n') % (
        fmt(round(w, 4)), fmt(round(h, 4)), css, fmt(UNIT), fmt(UNIT), fmt(round(sx, 6)), fmt(round(sy, 6)), body)
    f0 = y1 * UNIT                                  # how far the ink reaches below the baseline
    enclosure = any(w_ in name for w_ in (".circle", ".square", ".rectangle", "capsule")) or name in ("circle", "square", "circle.fill")
    metrics = (f0, 9.1597, 7.0 if enclosure else 6.0, -sx, MARGIN[size], -sx, MARGIN[size])
    return svg.encode(), metrics


def variants(name):
    shape = SHAPES[name]
    out = []
    for weight, size in ((1, 1), (4, 1), (9, 1), (4, 2), (4, 3)):
        svg, m = render(name, shape, weight, size)
        out.append(Variant(weight, size, svg, m))
    return out
