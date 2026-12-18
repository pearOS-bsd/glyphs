# SPDX-License-Identifier: GPL-3.0-only
# Drawings made for pearOS: the symbols that the applications of the `apps` repository ask for and that neither Mayonnaise nor
# shapes_own.py had.  Without them `+[NSImage imageWithSystemSymbolName:accessibilityDescription:]` returns nil, and an application
# that puts that into an array literal or a toolbar group raises an exception in applicationDidFinishLaunching: AppKit swallows it
# and the window of the program is never ordered in (docs/development/APPS-ON-PEAROS.md in pearOS-bsd/docs).  Same 20x20 grid and
# pen as the other shape files; plain geometry, not derived from any Apple artwork.
import math
from . import shapes_mayo as M, shapes_own as O


def _ring(P, glyph):
    P.circle(10, 10, 8)
    glyph(P)


def xmark_circle(P): _ring(P, lambda P: (P.line(7, 7, 13, 13), P.line(13, 7, 7, 13)))
def plus_circle(P): _ring(P, lambda P: (P.line(10, 6, 10, 14), P.line(6, 10, 14, 10)))
def minus_circle(P): _ring(P, lambda P: P.line(6, 10, 14, 10))
def play_circle(P): _ring(P, lambda P: P.fillpoly([(8.2, 6.6), (13.8, 10), (8.2, 13.4)], round_r=0.4))
def pause_circle(P): _ring(P, lambda P: (P.line(8, 6.8, 8, 13.2), P.line(12, 6.8, 12, 13.2)))
def line_3_decrease_circle(P): _ring(P, lambda P: (P.line(5.5, 7.5, 14.5, 7.5), P.line(7.2, 10.2, 12.8, 10.2), P.line(8.8, 12.9, 11.2, 12.9)))
def largecircle_fill_circle(P): P.circle(10, 10, 8.2); P.dot(10, 10, 4.6)


def stop_fill(P): P.fillrect(4.5, 4.5, 11, 11, 2)


def arrow_up_left_circle_fill(P):
    P.dot(10, 10, 8.6); P.knock(); P.line(13, 13, 7.2, 7.2); P.poly([(7, 11.4), (7, 7), (11.4, 7)])


def chart_bar_fill(P):
    P.fillrect(3, 10.5, 3.6, 6.5, 0.8); P.fillrect(8.2, 4.5, 3.6, 12.5, 0.8); P.fillrect(13.4, 8, 3.6, 9, 0.8)


def exclamationmark_triangle(P):
    P.poly([(10, 3.2), (17.6, 16.6), (2.4, 16.6)], closed=True); P.line(10, 8, 10, 11.6); P.dot(10, 13.9, 0.95)


def point_topleft_curvepath(P):
    P.dot(4.4, 4.4, 1.8); P.dot(15.6, 15.6, 1.8)
    P.line(6.4, 4.4, 10, 4.4); P.arc(10, 8, 3.6, -90, 180); P.line(10, 11.6, 13.6, 11.6)
    P.line(10, 4.4, 10, 4.5)


def book_closed(P): P.rrect(4.5, 2.5, 11, 15, 1.8); P.line(7.8, 2.5, 7.8, 17.5)


def book_fill(P):
    P.fillpoly([(4, 3.5), (16, 3.5), (16, 16.5), (4, 16.5)], round_r=1.2); P.knock(); P.line(7.6, 3.6, 7.6, 16.4)


def doc_richtext(P):
    M.document(P); P.rrect(6.8, 6.6, 3, 3, 0.6); P.line(11.5, 7.2, 13.4, 7.2); P.line(6.8, 12, 13.4, 12); P.line(6.8, 14.4, 11, 14.4)


def map_fill(P):
    P.fillpoly([(2.5, 5.2), (7, 3.6), (13, 5.8), (17.5, 4.2), (17.5, 14.8), (13, 16.4), (7, 14.2), (2.5, 15.8)], round_r=0.5)
    P.knock(); P.line(7, 4, 7, 14); P.line(13, 6, 13, 16)


def person_2(P):
    P.circle(7.4, 6.6, 2.8); P.arc(7.4, 18, 5.6, 180, 180); P.circle(13.6, 7.4, 2.3); P.arc(13.6, 17, 4, 215, 110)


def person_2_fill(P):
    P.dot(7.4, 6.6, 3.1); P.fillpoly([(1.8, 17), (2.6, 13.6), (5, 11.8), (9.8, 11.8), (12.2, 13.6), (13, 17)], round_r=0.8)
    P.dot(13.8, 7.4, 2.5); P.fillpoly([(12.6, 11.9), (16.4, 11.9), (18.2, 13.8), (18.4, 16.6), (14.6, 16.6)], round_r=0.6)


def person_crop_square(P): P.rrect(2.5, 2.5, 15, 15, 2.6); P.circle(10, 8.2, 2.5); P.arc(10, 17.2, 5.2, 215, 110)


def turn_diamond(P):
    P.poly([(10, 2.4), (17.6, 10), (10, 17.6), (2.4, 10)], closed=True)
    P.poly([(7.4, 12.6), (7.4, 9.4), (12.4, 9.4)]); P.poly([(10.8, 7.5), (12.8, 9.4), (10.8, 11.3)])


def fork_knife(P):
    P.line(4.6, 3, 4.6, 8); P.line(7.6, 3, 7.6, 8); P.arc(6.1, 8, 1.5, 0, 180); P.line(6.1, 9.5, 6.1, 17)
    P.line(14, 3.2, 14, 17); P.poly([(14, 3.2), (16.6, 6.2), (16.6, 10.2), (14, 10.2)])


def newspaper_fill(P):
    P.fillrect(2.5, 3.5, 15, 13, 2.2); P.knock(); P.fillrect(5, 6.2, 4.6, 4.2, 0.4)
    P.line(11.2, 7, 15, 7); P.line(11.2, 9.6, 15, 9.6); P.line(5, 13.2, 15, 13.2)


def n_square(P): P.rrect(2.5, 2.5, 15, 15, 3); P.poly([(7, 14), (7, 6), (13, 14), (13, 6)])


def flag(P): P.line(5.5, 3, 5.5, 17.5); P.poly([(5.5, 4), (15.2, 4), (12.6, 7.6), (15.2, 11.2), (5.5, 11.2)], closed=True)
def flag_fill(P): P.line(5.5, 3, 5.5, 17.5); P.fillpoly([(5.5, 4), (15.2, 4), (12.6, 7.6), (15.2, 11.2), (5.5, 11.2)], round_r=0.3)


def list_bullet_rectangle(P):
    P.rrect(2.5, 3, 15, 14, 2.6)
    for y in (7.2, 10, 12.8):
        P.dot(6, y, 0.9); P.line(8.6, y, 14, y)


def calendar_badge_clock(P):
    P.rrect(2.5, 4, 11.5, 11.5, 2); P.line(2.5, 8, 14, 8); P.line(5.5, 2.5, 5.5, 5.2); P.line(11, 2.5, 11, 5.2)
    P.circle(14, 14, 4); P.poly([(14, 11.8), (14, 14), (15.6, 14.9)])


def tray(P):
    P.poly([(2.5, 10.8), (5, 4), (15, 4), (17.5, 10.8), (17.5, 15), (2.5, 15)], closed=True)
    P.poly([(2.5, 10.8), (7, 10.8), (8, 12.8), (12, 12.8), (13, 10.8), (17.5, 10.8)])


def tray_fill(P):
    P.fillpoly([(2.5, 10.8), (5, 4), (15, 4), (17.5, 10.8), (17.5, 15), (2.5, 15)], round_r=0.8)
    P.knock(); P.poly([(2.5, 10.8), (7, 10.8), (8, 12.8), (12, 12.8), (13, 10.8), (17.5, 10.8)])


def chart_line_uptrend(P):
    P.poly([(3, 3), (3, 17), (17, 17)]); P.poly([(6, 13.2), (9.6, 9.6), (12, 11.8), (17, 5.6)]); P.poly([(13.4, 5.6), (17, 5.6), (17, 9.2)])


def laptop_and_phone(P):
    P.rrect(2.5, 4, 10.6, 7.6, 1.2); P.line(1.5, 14.6, 14, 14.6); P.rrect(14, 8.2, 3.6, 7.8, 1)


def _skip(P, forward):
    sgn = 1 if forward else -1
    cx = 10
    P.arc(cx, 10.8, 6.6, -90 if forward else -90, 300 if forward else -300)
    tip = 4.2 if forward else -4.2
    P.poly([(cx + tip * 0.2, 1.8), (cx + tip * 0.2 + sgn * 2.6, 4), (cx + tip * 0.2, 6.2)])
    P.line(8.4, 8.8, 8.4, 12.8); P.poly([(12.6, 8.8), (10.6, 8.8), (10.4, 10.6), (11.8, 10.6), (12.6, 11.4), (12.6, 12.2), (11.8, 12.9), (10.4, 12.9)])


def gobackward_15(P): _skip(P, False)
def goforward_15(P): _skip(P, True)


def hammer(P):
    P.line(4, 16, 10.6, 9.4); P.fillpoly([(7.6, 5.6), (12.6, 2.8), (17.2, 7.4), (14.4, 12.4), (11.4, 9.4), (10.6, 9.4)], round_r=0.4)


def rect_bottomthird_inset_fill(P):
    P.rrect(2.5, 3, 15, 14, 2.6); P.fillrect(4.2, 12, 11.6, 3.6, 0.8)


def return_arrow(P): P.poly([(16, 4), (16, 10), (5, 10)]); P.poly([(8.6, 6.4), (5, 10), (8.6, 13.6)])


def highlighter(P):
    P.poly([(4.4, 12.2), (11.8, 4.8), (15.4, 8.4), (8, 15.8)], closed=True); P.poly([(4.4, 12.2), (3.6, 16.4), (8, 15.8)]); P.line(11.8, 4.8, 14, 2.6)


def _align(P, lines):
    for y, x0, x1 in lines:
        P.line(x0, y, x1, y)


def text_alignleft(P): _align(P, [(5, 3, 17), (8.5, 3, 12), (12, 3, 17), (15.5, 3, 12)])
def text_aligncenter(P): _align(P, [(5, 3, 17), (8.5, 5.5, 14.5), (12, 3, 17), (15.5, 5.5, 14.5)])
def text_alignright(P): _align(P, [(5, 3, 17), (8.5, 8, 17), (12, 3, 17), (15.5, 8, 17)])
def text_justify(P): _align(P, [(5, 3, 17), (8.5, 3, 17), (12, 3, 17), (15.5, 3, 17)])


def square_on_square(P): P.rrect(2.5, 2.5, 10.4, 10.4, 2); P.rrect(7.1, 7.1, 10.4, 10.4, 2)


def rect_stack(P): P.rrect(2.5, 7, 15, 9.6, 2.2); P.line(4.6, 4.2, 15.4, 4.2); P.line(6.6, 1.8, 13.4, 1.8)


def square_arrow_down_on_square_fill(P):
    P.fillpoly([(6, 6), (17.5, 6), (17.5, 17.5), (6, 17.5)], round_r=1.2); P.rrect(2.5, 2.5, 8.6, 8.6, 1.6)
    P.knock(); P.line(11.8, 8.8, 11.8, 14.4); P.poly([(9.4, 12.2), (11.8, 14.6), (14.2, 12.2)])


def plus_forwardslash_minus(P):
    P.line(3.5, 6.5, 8.5, 6.5); P.line(6, 4, 6, 9); P.line(11.5, 13.5, 16.5, 13.5); P.line(15, 3, 5, 17)


def delete_left(P):
    P.poly([(7.2, 4.6), (17, 4.6), (17, 15.4), (7.2, 15.4), (2.6, 10)], closed=True); P.line(10.2, 7.6, 13.8, 12.4); P.line(13.8, 7.6, 10.2, 12.4)


def alarm_fill(P):
    P.line(3.4, 5.6, 6.6, 3); P.line(16.6, 5.6, 13.4, 3)
    P.dot(10, 11, 7); P.knock(); P.line(10, 11, 10, 7.4); P.line(10, 11, 12.6, 12.6)


def arrow_counterclockwise(P): P.arc(10, 10, 6.5, -110, -290); P.poly([(9, 1.8), (6, 3.5), (8.6, 6.3)])


def chart_pie(P): P.circle(10, 10, 7.6); P.line(10, 2.4, 10, 10); P.line(10, 10, 16.7, 13.8)


def internaldrive_fill(P):
    P.fillrect(2.5, 7, 15, 6.6, 1.8); P.knock(); P.dot(14.4, 10.3, 0.9); P.line(5, 10.3, 9, 10.3)


def question_mark(P):
    P.arc(10, 7.2, 3.6, 180, 220); P.poly([(12.76, 9.5), (10, 11.3), (10, 13)]); P.dot(10, 16.4, 1)


def pin(P): P.poly([(7, 3), (13, 3), (12, 8), (15, 11.2), (5, 11.2), (8, 8)], closed=True); P.line(10, 11.2, 10, 17.5)
def bookmark(P): P.poly([(5, 3), (15, 3), (15, 17), (10, 13.2), (5, 17)], closed=True)
def headphones(P): P.arc(10, 11, 6.8, 180, 180); P.fillrect(2.6, 10.6, 3.6, 6.2, 1.2); P.fillrect(13.8, 10.6, 3.6, 6.2, 1.2)
def tv(P): P.rrect(2.5, 4.5, 15, 10, 2); P.line(7, 17.2, 13, 17.2)
def link(P): P.rrect(1.8, 7.6, 9.4, 4.8, 2.4); P.rrect(8.8, 7.6, 9.4, 4.8, 2.4)
def cpu(P): P.rrect(5, 5, 10, 10, 1.6); [P.line(x, 2.5, x, 5) or P.line(x, 15, x, 17.5) for x in (7.5, 10, 12.5)]; [P.line(2.5, y, 5, y) or P.line(15, y, 17.5, y) for y in (7.5, 10, 12.5)]


def fan(P):
    P.circle(10, 10, 1.3)
    for i in range(3):
        a = math.radians(90 + 120 * i)
        P.circle(10 + 4.6 * math.cos(a), 10 - 4.6 * math.sin(a), 3.1)


# the names Pames, FindIt, Mail and Shortcuts ask for (plain geometry on the same grid)
def gamecontroller_fill(P):
    P.fillpoly([(3.2, 5.6), (16.8, 5.6), (18.6, 12.4), (17.2, 15.4), (13.8, 13.8), (6.2, 13.8), (2.8, 15.4), (1.4, 12.4)], round_r=2.2)
    P.knock(); P.line(5.4, 9.6, 9, 9.6); P.line(7.2, 7.8, 7.2, 11.4); P.dot(12.6, 8.6, 0.9); P.dot(14.6, 10.6, 0.9)


def person_2_circle(P):
    P.circle(10, 10, 8.2); P.circle(7.8, 7.8, 1.7); P.circle(12.4, 7.8, 1.7)
    P.arc(7.8, 14.6, 3.3, 180, 180); P.arc(12.4, 14.6, 3.3, 180, 180)


def star_square_on_square(P):
    P.rrect(2.5, 2.5, 10.4, 10.4, 2)
    P.fillrect(7.1, 7.1, 10.4, 10.4, 2); P.knock()
    pts = []
    for i in range(10):
        a = math.radians(90 + 36 * i); r = 3.4 if i % 2 == 0 else 1.5
        pts.append((12.3 + r * math.cos(a), 12.6 - r * math.sin(a)))
    P.poly(pts, closed=True)


def view_3d(P):
    P.poly([(10, 2.4), (16.8, 6.2), (16.8, 13.8), (10, 17.6), (3.2, 13.8), (3.2, 6.2)], closed=True)
    P.line(3.2, 6.2, 10, 10); P.line(16.8, 6.2, 10, 10); P.line(10, 10, 10, 17.6)


def _turn_left(P, dx):
    P.poly([(2.6 + dx, 9), (8.2 + dx, 3.6), (8.2 + dx, 6.8), (12.4 + dx, 6.8), (16.4 + dx, 10.6), (16.4 + dx, 16.4), (14.6 + dx, 16.4), (14.6 + dx, 11.8),
            (11.6 + dx, 8.8), (8.2 + dx, 8.8), (8.2 + dx, 14.4)], closed=True)


def arrowshape_turn_up_left(P): _turn_left(P, 0)
def arrowshape_turn_up_left_2(P): _turn_left(P, -0.8); _turn_left(P, 1.8)


def arrowshape_turn_up_right(P):
    P.poly([(17.4, 9), (11.8, 3.6), (11.8, 6.8), (7.6, 6.8), (3.6, 10.6), (3.6, 16.4), (5.4, 16.4), (5.4, 11.8), (8.4, 8.8), (11.8, 8.8), (11.8, 14.4)], closed=True)


def xmark_bin(P):
    P.line(2.8, 4.4, 17.2, 4.4); P.line(8, 2.6, 12, 2.6)
    P.poly([(4.4, 4.4), (5.4, 17), (14.6, 17), (15.6, 4.4)], closed=False)
    P.line(8, 8.4, 12, 13); P.line(12, 8.4, 8, 13)


def square_stack_3d_up_fill(P):
    P.fillpoly([(10, 2.5), (17.5, 6.2), (10, 9.9), (2.5, 6.2)], round_r=0.8)
    P.poly([(2.5, 9.4), (10, 13.1), (17.5, 9.4)]); P.poly([(2.5, 12.6), (10, 16.3), (17.5, 12.6)])


def map_outline(P):
    P.poly([(2.5, 5.2), (7, 3.6), (13, 5.8), (17.5, 4.2), (17.5, 14.8), (13, 16.4), (7, 14.2), (2.5, 15.8)], closed=True)
    P.line(7, 3.8, 7, 14); P.line(13, 5.9, 13, 16.2)


def archivebox(P):
    P.rrect(2.5, 3.2, 15, 4.2, 1.2); P.poly([(3.8, 7.4), (3.8, 16.6), (16.2, 16.6), (16.2, 7.4)]); P.line(8, 10.8, 12, 10.8)


def paperplane(P):
    P.poly([(2.4, 9.6), (17.6, 2.8), (13.6, 17.4), (9.4, 11.4)], closed=True); P.line(9.4, 11.4, 17.6, 2.8)
