# SPDX-License-Identifier: GPL-3.0-only
# Drawings made for pearOS for the names Preview and Photos log as missing (2026-12-29).
# Same 20x20 grid and pen as shapes_apps.py; plain geometry, not derived from any Apple artwork.
from . import shapes_mayo as M


def _glass(P, x=8.5, y=8.5, r=5.5):
    P.circle(x, y, r); P.line(x + r * 0.73, y + r * 0.73, 17, 17)


def _head(P, x, y, dx, dy, s=2.6):
    """arrow head with its tip at (x, y), pointing along (dx, dy)"""
    P.poly([(x - s * dx + s * dy, y - s * dy - s * dx), (x, y), (x - s * dx - s * dy, y - s * dy + s * dx)])


def one_magnifyingglass(P): _glass(P); P.poly([(7.2, 7), (8.9, 5.8), (8.9, 11.2)])


def arrows_magnifyingglass(P): _glass(P); P.line(6.3, 10.7, 10.7, 6.3); _head(P, 10.7, 6.3, 0.7, -0.7, 2); _head(P, 6.3, 10.7, -0.7, 0.7, 2)


def text_magnifyingglass(P):
    P.line(2.5, 4, 16, 4); P.line(2.5, 8, 7, 8); P.line(2.5, 12, 6, 12); P.line(2.5, 16, 10, 16); P.circle(12, 11, 3.4); P.line(14.4, 13.4, 17.4, 16.4)


def loupe(P): _glass(P, 8.5, 8.5, 6.2); P.circle(8.5, 8.5, 3.4)


def arrow_down_document(P): M.document(P); P.line(10, 8, 10, 14.5); _head(P, 10, 14.5, 0, 1)


def arrow_up_document(P): M.document(P); P.line(10, 8.5, 10, 15); _head(P, 10, 8.5, 0, -1)


def arrow_turn_down_right(P): P.poly([(4, 4), (4, 12), (15.5, 12)]); _head(P, 15.5, 12, 1, 0, 3.4)


def flip_horizontal(P):
    P.line(10, 7, 10, 17.5); P.poly([(2.5, 16.5), (7.5, 7.5), (7.5, 16.5)], closed=True); P.fillpoly([(17.5, 16.5), (12.5, 7.5), (12.5, 16.5)])
    P.arc(10, 8, 5.5, 210, 120)


def flip_vertical(P):
    P.line(7, 10, 17.5, 10); P.poly([(16.5, 2.5), (7.5, 7.5), (16.5, 7.5)], closed=True); P.fillpoly([(16.5, 17.5), (7.5, 12.5), (16.5, 12.5)])
    P.arc(8, 10, 5.5, 120, 120)


def crop(P): P.poly([(5.5, 2), (5.5, 14.5), (18, 14.5)]); P.poly([(2, 5.5), (14.5, 5.5), (14.5, 18)])


def ellipsis_rectangle(P):
    P.rrect(2, 4, 16, 12, 2.4)
    for x in (6, 10, 14):
        P.dot(x, 10, 1.15)


def lasso_sparkles(P):
    P.circle(8, 8, 5.2); P.poly([(5.6, 12.6), (5, 15), (7, 17.5)])
    P.line(15, 11, 15, 17); P.line(12, 14, 18, 14); P.line(16.5, 2.5, 16.5, 5.5); P.line(15, 4, 18, 4)


def list_bullet_indent(P):
    for x, y in ((3.5, 5), (6.5, 10), (6.5, 15)):
        P.dot(x, y, 1.2); P.line(x + 3.2, y, 17, y)


def mappin_and_ellipse(P): P.dot(10, 5.5, 3.3); P.line(10, 7, 10, 14); P.poly([(6.5, 12.6), (3, 14.5), (6, 17), (14, 17), (17, 14.5), (13.5, 12.6)])


def paintpalette(P):
    P.circle(10, 10, 7.8); P.dot(6.4, 8.2, 1.2); P.dot(9.8, 5.9, 1.2); P.dot(13.6, 7.6, 1.2); P.dot(7.2, 12.6, 1.2); P.circle(12.8, 12.8, 1.7)


def swatchpalette(P):
    P.rrect(3, 2.8, 5, 14.4, 2.4); P.poly([(8, 7), (12, 3.6), (15.2, 7), (8, 14)]); P.poly([(11.4, 11), (17, 11), (17, 17.2), (5.5, 17.2)]); P.dot(5.5, 14.3, 1.2)


def rectangle_plain(P): P.rrect(2, 4.5, 16, 11, 2)


def rectangle_righthalf_filled(P): rectangle_plain(P); P.fillrect(10, 4.5, 8, 11, 1.6)


def rectangle_split_2x1(P): rectangle_plain(P); P.line(10, 4.5, 10, 15.5)


def play_rectangle(P): rectangle_plain(P); P.fillpoly([(8, 7), (13.5, 10), (8, 13)], round_r=0.4)


def pattern_circle(P):
    P.rrect(2.5, 2.5, 15, 15, 3); P.dot(10, 10, 5); P.line(3.5, 12, 12, 3.5); P.line(8, 16.5, 16.5, 8)


def rotate_right(P): P.rrect(3, 9, 9, 8.5, 1.5); P.arc(10, 10, 6.5, 225, 135); _head(P, 16.5, 10, 0, 1)


def scanner(P): P.rrect(2.5, 9, 15, 7, 1.8); P.line(4, 9, 16, 3.5); P.line(5, 12.5, 15, 12.5)


def scroll(P):
    P.poly([(5, 14), (5, 3), (15.5, 3), (15.5, 17), (4, 17), (2.8, 14), (12, 14), (13, 17)]); P.line(8, 7, 12.5, 7); P.line(8, 10.2, 12.5, 10.2)


def selection_pin(P):
    for x, y, dx, dy in ((2.5, 5, 1, 1), (17.5, 5, -1, 1), (2.5, 17.5, 1, -1), (17.5, 17.5, -1, -1)):
        P.poly([(x, y + 3 * dy), (x, y), (x + 3 * dx, y)])
    P.dot(10, 8.5, 2.6); P.line(10, 10, 10, 15)


def sidebar_squares_leading(P):
    P.rrect(2, 3.5, 16, 13, 2.5); P.line(8, 3.5, 8, 16.5)
    for y in (6, 9.2, 12.4):
        P.fillrect(3.8, y, 2.4, 1.8, 0.4)


def square_arrow_up_on_square(P):
    P.poly([(6.5, 7), (4.5, 7), (4.5, 15), (12.5, 15), (12.5, 7), (10.5, 7)]); P.line(8.5, 2.5, 8.5, 11); _head(P, 8.5, 2.5, 0, -1)
    P.poly([(12.5, 9.5), (16, 9.5), (16, 17.8), (8, 17.8), (8, 15)])


def grid_3x3_square(P):
    P.rrect(2.5, 2.5, 15, 15, 3)
    for x in (6.5, 10, 13.5):
        for y in (6.5, 10, 13.5):
            P.dot(x, y, 1.1)


def square_resize(P): P.rrect(3, 3, 14, 14, 3); P.poly([(3, 10), (10, 10), (10, 17)]); P.line(10, 10, 14, 6); _head(P, 14, 6, 0.7, -0.7, 2.4)


def text_redaction(P): P.line(2.5, 4.5, 17.5, 4.5); P.fillrect(2.5, 8, 15, 4, 0.8); P.line(2.5, 15.5, 12, 15.5)


def wrench_adjustable(P):
    P.line(11.5, 8.5, 4.5, 15.5, t=P.t * 1.8); P.arc(13.5, 6.5, 3.6, 0, 270); P.circle(4.5, 15.5, 1.4)


NAMES = {
    "1.magnifyingglass": one_magnifyingglass, "arrow.up.left.and.down.right.magnifyingglass": arrows_magnifyingglass,
    "text.magnifyingglass": text_magnifyingglass, "loupe": loupe, "arrow.down.document": arrow_down_document,
    "arrow.up.document": arrow_up_document, "arrow.turn.down.right": arrow_turn_down_right,
    "arrow.trianglehead.left.and.right.righttriangle.left.righttriangle.right": flip_horizontal,
    "arrow.trianglehead.up.and.down.righttriangle.up.righttriangle.down": flip_vertical, "crop": crop,
    "ellipsis.rectangle": ellipsis_rectangle, "lasso.badge.sparkles": lasso_sparkles, "list.bullet.indent": list_bullet_indent,
    "mappin.and.ellipse": mappin_and_ellipse, "paintpalette": paintpalette, "swatchpalette": swatchpalette, "rectangle": rectangle_plain,
    "rectangle.righthalf.filled": rectangle_righthalf_filled, "rectangle.split.2x1": rectangle_split_2x1, "play.rectangle": play_rectangle,
    "circle.rectangle.filled.pattern.diagonalline": pattern_circle, "rotate.right": rotate_right, "scanner": scanner, "scroll": scroll,
    "selection.pin.in.out": selection_pin, "sidebar.squares.leading": sidebar_squares_leading,
    "square.and.arrow.up.on.square": square_arrow_up_on_square, "square.grid.3x3.square": grid_3x3_square, "square.resize": square_resize,
    "text.redaction": text_redaction, "wrench.adjustable": wrench_adjustable,
}
