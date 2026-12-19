# SPDX-License-Identifier: GPL-3.0-only
# More drawings made for pearOS (2026-12-18 apps pass): the symbols that the applications written since the first pass ask for
# (Pafari, Installer, Setup Assistant, Automator, Screen Sharing, Feedback Assistant, Journal, Pane Editor, Screenshot ...).
# Same 20x20 grid and pen as shapes_apps.py; plain geometry, not derived from any Apple artwork.
import math
from . import shapes_mayo as M, shapes_own as O, shapes_apps as A


def _arrow_down(P, y0, y1, w=2.7):
    P.line(10, y0, 10, y1); P.poly([(10 - w, y1 - w), (10, y1), (10 + w, y1 - w)])


def arrow_down_app(P): P.rrect(2.8, 2.8, 14.4, 14.4, 3.4); _arrow_down(P, 6.4, 13)


def arrow_down_circle_fill(P):
    P.dot(10, 10, 8.6); P.knock(); P.line(10, 5.8, 10, 13.4); P.poly([(6.7, 10.4), (10, 13.7), (13.3, 10.4)])


def arrow_expand_circle(P):
    P.circle(10, 10, 8.2); P.line(7.2, 7.2, 12.8, 12.8)
    P.poly([(7, 10), (7, 7), (10, 7)]); P.poly([(13, 10), (13, 13), (10, 13)])


def bell_fill(P):
    P.fillpoly([(10, 2.6), (13.8, 5.6), (14.2, 10.6), (16.4, 14), (3.6, 14), (5.8, 10.6), (6.2, 5.6)], round_r=1.4); P.dot(10, 16.4, 1.5)


def character_bubble(P):
    P.rrect(2.5, 3, 15, 11, 3.2); P.poly([(6.5, 14), (6.5, 17.4), (10, 14)])
    P.line(7.2, 11.2, 10, 5.4); P.line(10, 5.4, 12.8, 11.2); P.line(8.2, 9.3, 11.8, 9.3)


def checkmark_shield(P):
    P.poly([(10, 2.4), (16.6, 4.8), (16.6, 10), (10, 17.6), (3.4, 10), (3.4, 4.8)], closed=True)
    P.poly([(6.8, 9.4), (9, 11.6), (13.2, 7.2)])


def shield_lefthalf_filled(P):
    P.fillpoly([(10, 2.4), (3.4, 4.8), (3.4, 10), (10, 17.6)], round_r=0.4)
    P.poly([(10, 2.4), (16.6, 4.8), (16.6, 10), (10, 17.6), (3.4, 10), (3.4, 4.8)], closed=True)


def cross_case(P):
    P.rrect(2.5, 5.6, 15, 11, 2.4); P.poly([(7.4, 5.6), (7.4, 3.4), (12.6, 3.4), (12.6, 5.6)])
    P.line(10, 8.4, 10, 13.6); P.line(7.4, 11, 12.6, 11)


def display_2(P): P.rrect(1.8, 4, 10.6, 7.6, 1.3); P.rrect(7.6, 8.4, 10.6, 7.6, 1.3)


def doc_text_magnifyingglass(P):
    M.document(P); P.line(6.8, 7, 12.4, 7); P.line(6.8, 9.6, 9.6, 9.6); P.circle(12, 12.6, 2.6); P.line(13.9, 14.5, 16.4, 17)


def exclamationmark_bubble_fill(P):
    P.fillpoly([(2.5, 3.5), (17.5, 3.5), (17.5, 13.5), (11.4, 13.5), (7, 17.4), (7, 13.5), (2.5, 13.5)], round_r=1.6)
    P.knock(); P.line(10, 6.2, 10, 9.2); P.dot(10, 11.4, 0.95)


def exclamationmark_triangle_fill(P):
    P.fillpoly([(10, 3), (17.8, 16.8), (2.2, 16.8)], round_r=1.3); P.knock(); P.line(10, 8, 10, 11.8); P.dot(10, 14.2, 0.95)


def forward_end_fill(P):
    P.fillpoly([(3.4, 5), (11, 10), (3.4, 15)], round_r=0.6); P.fillpoly([(9.6, 5), (15, 10), (9.6, 15)], round_r=0.6); P.fillrect(15, 5, 2, 10, 0.7)


def hand_raised_fill(P):
    P.fillpoly([(5, 10), (5, 5.8), (7, 5.8), (7, 9), (8.1, 9), (8.1, 3.6), (10, 3.6), (10, 9), (11.1, 9), (11.1, 4.2), (13, 4.2), (13, 9.4),
                (14.1, 9.4), (14.1, 6.8), (16, 6.8), (16, 13), (12.4, 17.4), (8.4, 17.4)], round_r=0.7)


def icloud_slash(P): M.cloud(P); P.line(3, 3.4, 17, 16.6)


def info_circle_and_sparkles(P):
    P.circle(9, 10, 7); P.line(9, 9, 9, 13.4); P.dot(9, 6.6, 0.9)
    P.line(16, 2.6, 16, 7.2); P.line(13.7, 4.9, 18.3, 4.9)


def iphone_landscape(P): P.rrect(2.2, 5.4, 15.6, 9.2, 2.2); P.dot(15, 10, 0.75)


def lock_doc(P): M.document(P); P.rrect(9.6, 11.4, 7.4, 6, 1.2); P.arc(13.3, 11.4, 1.9, 180, 180)


def lock_open_fill(P):
    P.fillrect(4.5, 9, 11, 8.5, 2); P.arc(10, 8.5, 3.4, 180, 160); P.line(6.6, 8.5, 6.6, 9)


def message_fill(P):
    P.fillpoly([(2.6, 4), (17.4, 4), (17.4, 13.6), (9.2, 13.6), (5, 17.2), (5, 13.6), (2.6, 13.6)], round_r=1.8)


def paintbrush_pointed(P):
    P.line(15.8, 2.8, 9.6, 10); P.fillpoly([(9.6, 10.4), (6.6, 10.4), (4, 16.6), (9.8, 14.6)], round_r=0.5)


def _ring_pencil(P):
    P.circle(10, 10, 8.2); P.line(13, 6.6, 7.4, 12.2); P.poly([(7.4, 12.2), (6.8, 13.8), (8.4, 13.2)], closed=True)


def pencil_tip_crop_circle(P): _ring_pencil(P)


def person_badge_plus(P):
    P.circle(8, 6.4, 3.2); P.arc(8, 17.6, 6, 180, 180); P.line(15.4, 9.2, 15.4, 15.2); P.line(12.4, 12.2, 18.4, 12.2)


def person_circle(P): P.circle(10, 10, 8.2); P.circle(10, 8, 2.6); P.arc(10, 17, 5.2, 215, 110)


def person_crop_circle_badge_plus(P):
    P.circle(9, 10, 7.4); P.circle(9, 8.2, 2.4); P.arc(9, 16.2, 4.6, 215, 110); P.line(16.2, 13.6, 16.2, 18.4); P.line(13.8, 16, 18.6, 16)


def person_fill(P):
    P.dot(10, 6.4, 3.5); P.fillpoly([(3.6, 17.4), (4.6, 13.8), (10, 11.8), (15.4, 13.8), (16.4, 17.4)], round_r=1.6)


def play_square(P): P.rrect(3, 3, 14, 14, 3); P.fillpoly([(8.2, 6.8), (13.6, 10), (8.2, 13.2)], round_r=0.4)
def plus_square(P): P.rrect(3, 3, 14, 14, 3); P.line(10, 6.6, 10, 13.4); P.line(6.6, 10, 13.4, 10)


def _dashed_rect(P, x, y, w, h):
    for (a, b) in ((x + 2.2, x + 5.8), (x + w - 5.8, x + w - 2.2)):
        P.line(a, y, b, y); P.line(a, y + h, b, y + h)
    for (a, b) in ((y + 2.2, y + 5.2), (y + h - 5.2, y + h - 2.2)):
        P.line(x, a, x, b); P.line(x + w, a, x + w, b)


def rectangle_dashed(P): _dashed_rect(P, 2.6, 4.2, 14.8, 11.6)
def rectangle_dashed_badge_record(P): _dashed_rect(P, 2.6, 4.2, 14.8, 11.6); P.dot(10, 10, 2.6)


def rectangle_on_rectangle_angled(P):
    P.rrect(2.4, 7, 10.6, 8.6, 1.6); P.poly([(5.6, 5), (15.4, 3.4), (17.6, 12.6)])


def rectangle_split_1x2(P): P.rrect(3, 2.8, 14, 14.4, 2.4); P.line(3, 10, 17, 10)


def safari(P):
    P.circle(10, 10, 8.2); P.fillpoly([(13.8, 6.2), (11.2, 11.2), (6.2, 13.8), (8.8, 8.8)], round_r=0.2)


def slider_horizontal_3(P):
    for y, x in ((5, 7), (10, 13), (15, 8.4)):
        P.line(2.8, y, 17.2, y); P.dot(x, y, 2);


def _speaker(P): P.poly([(2.6, 8), (6, 8), (9.6, 4.8), (9.6, 15.2), (6, 12), (2.6, 12)], closed=True)
def speaker_wave(P): _speaker(P); P.arc(10, 10, 3.6, -50, 100)
def speaker_wave_2(P): _speaker(P); P.arc(10, 10, 3.6, -50, 100); P.arc(10, 10, 6.8, -50, 100)


def square_controlhandles(P):
    A.square_on_square(P)
    for (x, y) in ((2.6, 2.6), (12.9, 2.6), (2.6, 12.9)): P.dot(x, y, 0.8)


def video_fill(P):
    P.fillrect(2.4, 5.4, 10.8, 9.2, 2.2); P.fillpoly([(14, 8.6), (17.6, 6.2), (17.6, 13.8), (14, 11.4)], round_r=0.5)


def video_slash(P):
    P.rrect(2.4, 5.4, 10.8, 9.2, 2.2); P.poly([(14, 8.6), (17.6, 6.2), (17.6, 13.8), (14, 11.4)], closed=True); P.line(2.8, 17, 17.2, 3)


def wand_and_stars(P):
    P.line(3.6, 16.4, 12.4, 7.6); P.line(14.6, 3, 14.6, 7.4); P.line(12.4, 5.2, 16.8, 5.2); P.dot(16.6, 12.6, 0.9); P.dot(7.6, 4.6, 0.8)


def waveform_path_ecg(P): P.poly([(1.6, 10.4), (5.4, 10.4), (7.4, 5), (10.4, 15.4), (12.6, 7.4), (14.2, 10.4), (18.4, 10.4)])


# --- 2026-12-19, first run of the applications from the image: names that the programs asked for and the catalogue lacked (pearSymbol: log lines) ---
def atom(P):
    P.dot(10, 10, 1.4)
    for a in (0, 60, 120):
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        pts = [(10 + 8 * math.cos(t) * c - 3.4 * math.sin(t) * s, 10 + 8 * math.cos(t) * s + 3.4 * math.sin(t) * c) for t in [i * math.pi / 12 for i in range(25)]]
        P.poly(pts, closed=True)


def briefcase(P):
    P.rrect(2.4, 6, 15.2, 10.4, 2.2); P.poly([(7.2, 6), (7.2, 3.8), (12.8, 3.8), (12.8, 6)]); P.line(2.6, 10.6, 17.4, 10.6)


def building_columns(P):
    P.poly([(2.4, 7), (10, 2.8), (17.6, 7)], closed=True); P.line(2.4, 16.8, 17.6, 16.8)
    for x in (4.8, 8.2, 11.8, 15.2): P.line(x, 8.8, x, 14.4)
    P.line(3.4, 14.8, 16.6, 14.8)


def figure_walk(P):
    P.dot(11.2, 3.6, 1.6); P.poly([(11, 6.4), (9.2, 11), (6.4, 12.6)]); P.poly([(9.2, 11), (11.4, 13.6), (11.4, 17.4)])
    P.poly([(11, 6.4), (13.8, 9.2), (15.6, 8.6)]); P.line(11, 6.4, 8, 8.4)


def hare(P):
    P.poly([(3, 15.4), (3, 12), (6.4, 9.6), (12, 9.6), (15.6, 12.4), (16.8, 15.4), (3, 15.4)], closed=True)
    P.poly([(11.2, 9.6), (12.4, 3.2), (13.8, 3.4), (14, 10.2)]); P.dot(15, 12.4, 0.8)


def leaf(P):
    P.poly([(3.2, 16.8), (4, 9), (9.2, 4.4), (16.8, 3.2), (16, 10.6), (11, 15.8), (3.2, 16.8)], closed=True); P.line(3.4, 16.6, 11.6, 8.4)


def theatermasks(P):
    P.poly([(2.8, 4.4), (11.6, 4.4), (11.6, 9.6), (7.2, 15.6), (2.8, 9.6)], closed=True); P.line(4.8, 8, 6, 8); P.line(8.2, 8, 9.4, 8); P.arc(7.2, 10.8, 2, 20, 140)
    P.poly([(13.2, 7), (17.6, 7), (17.6, 12.4), (15.4, 16.4), (13.2, 12.4)], closed=True)


def tortoise(P):
    P.arc(9, 12.6, 6.6, 180, 180); P.line(2.4, 12.6, 15.6, 12.6)
    P.poly([(15.6, 12.6), (17.6, 10.6), (17.6, 12.6)]); P.line(5, 12.6, 5, 15.4); P.line(12.6, 12.6, 12.6, 15.4)


def inset_filled_bottomthird_rectangle(P):
    P.rrect(2.4, 3, 15.2, 14, 2.4); P.fillpoly([(3.4, 12), (16.6, 12), (16.6, 15), (14.4, 16.2), (5.6, 16.2), (3.4, 15)], round_r=0.4)


def menubar_dock_rectangle_badge_record(P):
    P.rrect(2.4, 3, 15.2, 14, 2.4); P.line(2.6, 6, 17.4, 6); P.line(5.6, 14.4, 14.4, 14.4); P.dot(13.4, 9.8, 2.2)
