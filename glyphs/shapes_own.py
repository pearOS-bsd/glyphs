# SPDX-License-Identifier: GPL-3.0-only
# Drawings made for pearOS where Mayonnaise has no shape.  They use the same primitives and the same 20x20 grid
# as the shapes of Mayonnaise (glyphs.shapes_mayo) so that weights and style match.  Not derived from any Apple
# artwork: every outline is made of the plain geometry written below.
import math
from . import shapes_mayo as M
from .draw import _arc_pts

R = math.radians


def crescent(P, c1, r1, c2, r2):
    """filled crescent: the part of circle 1 that is outside circle 2"""
    dx, dy = c2[0] - c1[0], c2[1] - c1[1]
    d = math.hypot(dx, dy)
    a = (r1 * r1 - r2 * r2 + d * d) / (2 * d)
    h = math.sqrt(max(r1 * r1 - a * a, 0))
    base = math.atan2(dy, dx)
    t1 = math.acos(max(-1, min(1, a / r1)))                   # half angle of the lens seen from circle 1
    t2 = math.acos(max(-1, min(1, (d - a) / r2)))
    sub = _arc_pts(c1[0], c1[1], r1, base + t1, base + 2 * math.pi - t1)                   # the long way round circle 1
    e = sub[-1][-2:]
    sub += _arc_pts(c2[0], c2[1], r2, base + math.pi + t2, base + math.pi - t2)[1:]        # back along circle 2
    sub.append(("Z",))
    P._add(sub, 1)


def moon_fill(P): crescent(P, (10, 10), 7.8, (14.2, 6.6), 6.4)


def sun_min(P):
    P.circle(10, 10, 2.4)
    for i in range(8):
        a = i * math.pi / 4
        P.line(10 + 5.2 * math.cos(a), 10 + 5.2 * math.sin(a), 10 + 6.8 * math.cos(a), 10 + 6.8 * math.sin(a))


def sun_fill(P):
    P.dot(10, 10, 3.9)
    for i in range(8):
        a = i * math.pi / 4
        P.line(10 + 6 * math.cos(a), 10 + 6 * math.sin(a), 10 + 8 * math.cos(a), 10 + 8 * math.sin(a))


def lock_fill(P): P.fillrect(4.5, 9, 11, 8.5, 2); P.arc(10, 8.5, 3.4, 180, 180); P.line(6.6, 8.5, 6.6, 9.5); P.line(13.4, 8.5, 13.4, 9.5)


def lightbulb(P):
    P.arc(10, 8, 5.6, 140, 260)
    P.poly([(6.3, 12.2), (7.3, 14), (12.7, 14), (13.7, 12.2)]); P.line(8, 16.2, 12, 16.2)


def lightbulb_fill(P): P.dot(10, 8, 6.4); P.fillrect(7.2, 13, 5.6, 2.2, 0.8); P.line(8, 16.8, 12, 16.8)


def camera(P):
    P.rrect(2.5, 5.5, 15, 10.5, 2.2); P.poly([(7, 5.5), (8, 3.8), (12, 3.8), (13, 5.5)]); P.circle(10, 10.8, 3)


def camera_viewfinder(P):
    for sx, sy in ((1, 1), (-1, 1), (1, -1), (-1, -1)):
        cx, cy = 10 + sx * 7.5, 10 + sy * 7.5
        P.poly([(cx - sx * 3.5, cy), (cx, cy), (cx, cy - sy * 3.5)])
    P.circle(10, 10, 3.2)


def note(P):
    P.poly([(3, 4.5), (3, 15.5), (13, 15.5), (17, 11.5), (17, 4.5)], closed=True)
    P.poly([(13, 15.5), (13, 11.5), (17, 11.5)])


def note_text(P):
    P.poly([(3, 4.5), (3, 15.5), (13, 15.5), (17, 11.5), (17, 4.5)], closed=True)
    P.line(6, 7.5, 14, 7.5); P.line(6, 10.5, 11, 10.5)


def alarm(P):
    P.circle(10, 11, 6.5); P.poly([(10, 7.5), (10, 11), (12.5, 12.5)])
    P.arc(4.2, 5.2, 2.4, 180, 120); P.arc(15.8, 5.2, 2.4, 240, 120)


def stopwatch(P):
    P.circle(10, 11.2, 6.6); P.line(10, 2.8, 10, 4.6); P.line(8, 2.8, 12, 2.8); P.line(10, 11.2, 12.6, 8.4)


def timer(P):
    P.circle(10, 11.2, 6.6); P.line(8, 2.8, 12, 2.8); P.line(10, 4.6, 10, 5.4); P.line(10, 11.2, 10, 7.6)


def location(P): P.poly([(3, 9), (17, 3), (11, 17), (9.5, 10.5)], closed=True)
def location_fill(P): P.fillpoly([(3, 9), (17, 3), (11, 17), (9.5, 10.5)], round_r=0.7)


def truetone(P):
    P.circle(10, 10, 5.2)
    for x, y in ((3.2, 3.2), (16.8, 3.2), (3.2, 16.8), (16.8, 16.8)):
        P.dot(x, y, 0.9)
    P.line(10, 7, 10, 13)


def nightshift(P):
    P.arc(10, 11.5, 4.2, 180, 180); P.line(2.5, 11.5, 17.5, 11.5)
    for a in (-135, -90, -45):
        r = math.radians(a); P.line(10 + 6.2 * math.cos(r), 11.5 + 6.2 * math.sin(r), 10 + 8 * math.cos(r), 11.5 + 8 * math.sin(r))
    P.line(6, 15.5, 14, 15.5)


def waveform(P):
    for x, h in ((3, 1.5), (5.8, 4), (8.6, 7), (11.4, 4.5), (14.2, 6.5), (17, 2.5)):
        P.line(x, 10 - h, x, 10 + h)


def switch_2(P):
    P.rrect(2.5, 3.5, 15, 5.5, 2.75); P.dot(5.5, 6.25, 1.4)
    P.rrect(2.5, 11, 15, 5.5, 2.75); P.dot(14.5, 13.75, 1.4)


def battery_bolt(P): M.battery(P); P.fillpoly([(8.3, 7.2), (6.2, 10.2), (8.2, 10.2), (7.8, 12.6), (10.2, 9.4), (8.4, 9.4)], round_r=0.15)


def airdrop(P):
    P.dot(10, 12.5, 1.5)
    for r in (3.6, 6.3, 9):
        P.arc(10, 12.5, r, 135 + 0, 270)
    # open at the bottom: the arcs above are 270 degrees wide, centred on the top


def appstore(P):
    P.circle(10, 10, 8)
    P.line(6.6, 13.6, 10, 6.2); P.line(10, 6.2, 13.4, 13.6); P.line(7.8, 11.4, 12.2, 11.4)


def menubar_dock_rect(P):
    P.rrect(2.5, 3.5, 15, 13, 2); P.line(2.5, 6.6, 17.5, 6.6); P.rrect(6, 13.3, 8, 1.6, 0.8, t=P.t * 0.8)


def folder_person(P):
    P.poly([(2.5, 15.5), (2.5, 5), (7.5, 5), (9, 6.8), (17.5, 6.8), (17.5, 10.5)])
    P.line(2.5, 9, 17.5, 9); P.line(2.5, 15.5, 8.5, 15.5)
    P.circle(13.8, 12.3, 1.6, t=P.t * 0.8); P.arc(13.8, 18, 3.2, 215, 110, t=P.t * 0.8)


def folder_gear(P):
    P.poly([(2.5, 15.5), (2.5, 5), (7.5, 5), (9, 6.8), (17.5, 6.8), (17.5, 9.5)])
    P.line(2.5, 9, 14, 9); P.line(2.5, 15.5, 9, 15.5); P.circle(14.2, 14, 2.2, t=P.t * 0.8); P.dot(14.2, 14, 0.5)


def external_drive(P):
    P.rrect(3, 6.5, 14, 8, 2.2); P.line(3, 11.4, 17, 11.4); P.dot(14.2, 13, 0.8); P.line(10, 14.5, 10, 17.5)


def doc_zipper(P):
    M.document(P)
    for i in range(4):
        P.dot(8 + (i % 2) * 2.4, 6 + i * 2.6, 0.55)


def doc_clipboard(P):
    P.rrect(3.5, 4.5, 13, 13, 2); P.rrect(7, 2.5, 6, 3, 1)
    P.line(7, 10, 13, 10); P.line(7, 13.5, 11, 13.5)


def plus_square_on_square(P):
    P.rrect(2.5, 2.5, 10, 10, 2); P.rrect(7.5, 7.5, 10, 10, 2)
    P.line(12.5, 9.5, 12.5, 15.5); P.line(9.5, 12.5, 15.5, 12.5)


def scissors(P):
    P.circle(5.5, 14.5, 2.5); P.circle(14.5, 14.5, 2.5)
    P.line(7.3, 12.7, 15, 3.5); P.line(12.7, 12.7, 5, 3.5)


def eye(P):
    P.arc(10, 14.5, 9.2, -142, 104); P.arc(10, 5.5, 9.2, 38, 104); P.circle(10, 10, 2.6)


def arrow_uturn_backward(P):
    P.poly([(5, 8), (13, 8)]); P.arc(13, 11.5, 3.5, -90, 180)
    P.line(13, 15, 7, 15); P.poly([(8.5, 5), (5, 8), (8.5, 11)])


def arrow_uturn_forward(P):
    P.poly([(15, 8), (7, 8)]); P.arc(7, 11.5, 3.5, -90, -180)
    P.line(7, 15, 13, 15); P.poly([(11.5, 5), (15, 8), (11.5, 11)])


def arrow_turn_up_right(P): P.poly([(4, 16), (4, 8), (15, 8)]); P.poly([(11.5, 4.5), (15, 8), (11.5, 11.5)])
def arrow_turn_up_left(P): P.poly([(16, 16), (16, 8), (5, 8)]); P.poly([(8.5, 4.5), (5, 8), (8.5, 11.5)])


def checkmark_circle(P): P.circle(10, 10, 8); P.poly([(6.2, 10.3), (9, 13), (14, 7.3)])


def mic(P):
    P.rrect(7.5, 2.5, 5, 9, 2.5); P.arc(10, 10, 5.5, 0, 180); P.line(10, 15.5, 10, 18); P.line(7, 18, 13, 18)


def face_smiling(P):
    P.circle(10, 10, 8); P.dot(7.3, 8, 1); P.dot(12.7, 8, 1); P.arc(10, 10, 4.2, 30, 120)


def rect_grid_1x2(P): P.rrect(3, 3, 14, 14, 2.2); P.line(3, 10, 17, 10)


def arrow_up_arrow_down(P):
    P.line(6.5, 16, 6.5, 4); P.poly([(3, 7.5), (6.5, 4), (10, 7.5)])
    P.line(13.5, 4, 13.5, 16); P.poly([(10, 12.5), (13.5, 16), (17, 12.5)])


def wrench(P):
    P.line(13.5, 6.5, 4.5, 15.5); P.circle(13.5, 6.5, 3); P.dot(4.5, 15.5, 1.1)


def wrench_screwdriver(P):
    P.line(15.5, 4.5, 4.5, 15.5); P.circle(14.5, 5.5, 2.4); P.line(4.5, 4.5, 15.5, 15.5); P.dot(4.5, 4.5, 1.1)


def desktopcomputer(P): P.rrect(2.5, 3, 15, 10, 2); P.line(2.5, 10.2, 17.5, 10.2); P.line(10, 13, 10, 15.5); P.line(6.5, 16, 13.5, 16)


def person_circle_check(P):
    P.arc(9, 9, 7, 30, 300); P.circle(9, 7.2, 2.4); P.arc(9, 16, 4.6, 210, 120)
    P.poly([(13.2, 14.5), (15, 16.3), (18, 12.8)])


def radiowaves(P):
    P.dot(10, 10, 1.6)
    for r in (3.8, 6.6):
        P.arc(10, 10, r, -50, 100); P.arc(10, 10, r, 130, 100)


def gearshape_2(P):
    def g(cx, cy, r, ro):
        P.circle(cx, cy, r)
        for i in range(8):
            a = i * math.pi / 4
            P.line(cx + (r + 0.2) * math.cos(a), cy + (r + 0.2) * math.sin(a), cx + ro * math.cos(a), cy + ro * math.sin(a))
    g(7.5, 7.5, 3.2, 5.2); g(13.2, 13.2, 2.4, 4.0)


def grid_3x3(P):
    for i in range(3):
        for j in range(3):
            P.rrect(3.2 + i * 5.2, 3.2 + j * 5.2, 3.2, 3.2, 0.9, t=P.t * 0.85)


def circle_lefthalf_filled(P):
    P.circle(10, 10, 8)
    sub = _arc_pts(10, 10, 6.4, math.pi / 2, 3 * math.pi / 2) + [("Z",)]
    P._add(sub, 1)


def airplay_audio(P):
    P.circle(10, 8.6, 6.5); P.circle(10, 8.6, 3.2); P.fillpoly([(6.4, 17.5), (13.6, 17.5), (10, 13)], round_r=0.3)


def play_display(P): M.display(P); P.fillpoly([(8.2, 5.2), (12.4, 7.8), (8.2, 10.4)], round_r=0.3)


def layers3d(P):
    P.poly([(10, 3), (17.5, 7), (10, 11), (2.5, 7)], closed=True)
    P.poly([(2.5, 10.4), (10, 14.4), (17.5, 10.4)]); P.poly([(2.5, 13.4), (10, 17.4), (17.5, 13.4)])


def layers3d_fill(P):
    P.fillpoly([(10, 3), (17.5, 7), (10, 11), (2.5, 7)], round_r=0.5)
    P.poly([(2.5, 10.4), (10, 14.4), (17.5, 10.4)]); P.poly([(2.5, 13.4), (10, 17.4), (17.5, 13.4)])


def rect_lefthalf_inset_fill(P): P.rrect(2.5, 3.5, 15, 13, 2.2); P.fillrect(4, 5, 5, 10, 0.8)
def circle_grid_2x2(P): [P.circle(x, y, 2.6, t=P.t * 0.9) for x in (5.5, 14.5) for y in (5.5, 14.5)]
def quicknote(P): P.rrect(3, 3, 14, 14, 3); P.line(7, 13, 12.5, 7.5); P.dot(13.4, 6.6, 0.9)
def wifi_slash(P): M.wifi(P); P.line(3, 3, 17, 17)


def wifi_exclamation(P):
    P.arc(10, 15.5, 11, 225, 90); P.arc(10, 15.5, 7, 225, 90); P.dot(10, 15.5, 1.2)
    P.line(16.5, 11, 16.5, 14.2, t=P.t); P.dot(16.5, 17, 0.9)


def bluetooth_slash(P): M.bluetooth(P); P.line(3, 3, 17, 17)
def rect_on_rect(P): P.rrect(2.5, 6.5, 10.5, 10.5, 2); P.poly([(6.5, 6.5), (6.5, 3.5), (17, 3.5), (17, 13.5), (13, 13.5)])
def macwindow(P): P.rrect(2.5, 3.5, 15, 13, 2.2); P.line(2.5, 7, 17.5, 7); P.dot(5, 5.3, 0.55); P.dot(7.2, 5.3, 0.55)
def macwindow_plus(P): P.rrect(2.5, 3.5, 15, 13, 2.2); P.line(2.5, 7, 17.5, 7); P.line(10, 9.5, 10, 14.5); P.line(7.5, 12, 12.5, 12)
def book(P): P.rrect(3.5, 2.5, 13, 15, 2); P.line(7, 2.5, 7, 17.5); P.line(9.5, 6.5, 13.5, 6.5)


def sidebar_right(P): P.rrect(2.5, 4, 15, 12, 2.5); P.line(12, 4, 12, 16); P.line(14, 7, 15.5, 7); P.line(14, 9.5, 15.5, 9.5)


def gallery(P):
    """squares.below.rectangle: the Finder's Gallery view (a picture, a strip of three small squares below it)"""
    P.rrect(3, 3.2, 14, 8, 1.9)
    for x in (2.9, 8.4, 13.9): P.rrect(x, 13.4, 3.2, 3.2, 0.8, 1.0)


def group_by(P):
    """square.grid.3x1.below.line.grid.1x2: the Finder's Group By (a line over a row of three small squares, twice)"""
    for y in (3.3, 10.9):
        P.line(2.5, y, 17.5, y, 1.0)
        for x in (2.9, 8.5, 14.1): P.rrect(x, y + 2, 3.0, 3.0, 0.7, 0.9)


def ellipsis_circle(P): P.circle(10, 10, 8); [P.dot(x, 10, 1.1) for x in (6.4, 10, 13.6)]
def info_fill(P): P.dot(10, 10, 8.6); P.knock(); P.line(10, 9, 10, 14.5); P.dot(10, 5.9, 1.1)
def circle_fill(P): P.dot(10, 10, 8)
def square_fill(P): P.fillrect(3, 3, 14, 14, 3)
def xmark_circle_fill(P): P.dot(10, 10, 8.6); P.knock(); P.line(6.8, 6.8, 13.2, 13.2); P.line(6.8, 13.2, 13.2, 6.8)
def checkmark_circle_fill(P): P.dot(10, 10, 8.6); P.knock(); P.poly([(6, 10.3), (9, 13.3), (14.2, 7)])
def plus_circle_fill(P): P.dot(10, 10, 8.6); P.knock(); P.line(10, 5.8, 10, 14.2); P.line(5.8, 10, 14.2, 10)
def play_circle_fill(P): P.dot(10, 10, 8.6); P.knock(); P.fillpoly([(8, 6.2), (14, 10), (8, 13.8)], round_r=0.4)
def person_circle_fill(P): P.dot(10, 10, 8.6); P.knock(); P.circle(10, 8, 2.5); P.arc(10, 17.2, 5.2, 215, 110)
def star_fill(P): M.star(P); P.fillpoly([(10 + (8.2 if i % 2 == 0 else 3.6) * math.cos(-math.pi / 2 + i * math.pi / 5), 10.6 + (8.2 if i % 2 == 0 else 3.6) * math.sin(-math.pi / 2 + i * math.pi / 5)) for i in range(10)])
def house_fill(P): P.fillpoly([(2.5, 9.5), (10, 3), (17.5, 9.5), (15.5, 9.5), (15.5, 17), (4.5, 17), (4.5, 9.5)], round_r=0.6); P.knock(); P.fillrect(8.2, 12, 3.6, 5, 0.3)
def folder_fill(P): P.fillpoly([(2.5, 15.5), (2.5, 5), (7.5, 5), (9, 6.8), (17.5, 6.8), (17.5, 15.5)], round_r=0.8)
def trash_fill(P): M.trash(P); P.fillpoly([(4.8, 5), (5.8, 17), (14.2, 17), (15.2, 5)])
def play_fill(P): M.play(P)
def pause_fill(P): M.pause(P)
def moon_circle(P): P.circle(10, 10, 8); P.arc(10, 10, 4.3, 60, 270)
def heart_line(P): M.heart(P)
def lock_open(P): P.rrect(4.5, 9, 11, 8.5, 2); P.arc(10, 8.5, 3.4, 180, 160); P.line(6.6, 8.5, 6.6, 9)
def pin(P): P.circle(10, 8, 4.5); P.line(10, 12.5, 10, 17.5)
def power(P): P.arc(10, 10.5, 6.5, -60, 300); P.line(10, 2.5, 10, 9)
def bag(P): P.rrect(3.5, 6.5, 13, 11, 2); P.arc(10, 6.5, 3.5, 180, 180)
def doc_text(P): M.document(P); P.line(7.5, 11, 12.5, 11); P.line(7.5, 14, 12.5, 14)
def arrow_clockwise(P): P.arc(10, 10, 6.5, -70, 290); P.poly([(11, 1.8), (14, 3.5), (11.4, 6.3)])
def magnifier_plus(P): M.zoom(P, True)
def magnifier_minus(P): M.zoom(P, False)
def play_rect(P): M.play(P)


def bolt_fill(P): P.fillpoly([(11.5, 2), (4.5, 11.5), (9.5, 11.5), (8.5, 18), (15.5, 8.5), (10.5, 8.5)], round_r=0.5)
def battery_25(P): M.battery(P); P.fillrect(3.8, 8.3, 2.6, 3.4, 0.6)
def news(P): P.rrect(3, 3.5, 14, 13, 2.2); P.line(6, 7, 14, 7); P.line(6, 10, 14, 10); P.line(6, 13, 10.5, 13)
def photos(P): [P.circle(10 + 3.2 * math.cos(R(a)), 10 + 3.2 * math.sin(R(a)), 3, t=P.t * 0.7) for a in range(0, 360, 60)]
def siri(P): P.circle(10, 10, 8); P.line(7, 8.5, 7, 11.5); P.line(10, 6.5, 10, 13.5); P.line(13, 8, 13, 12)
def video(P): P.rrect(2.5, 5, 10.5, 10, 2.2); P.poly([(13, 8.8), (17.5, 6), (17.5, 14), (13, 11.2)], closed=True)
def rect_pencil_ellipsis(P): P.rrect(2.5, 4, 15, 12, 2.2); P.line(6, 12, 13.5, 6.5); [P.dot(6 + 4 * i, 14, 0.7) for i in range(3)]
def shazam_fill(P): P.dot(10, 10, 8.6); P.knock(); P.arc(10, 7.6, 3.2, 20, 250); P.arc(10, 12.4, 3.2, 200, -250)


def square_and_pencil(P):
    """square.and.pencil: a rounded square open at the top right and a pencil across the corner (Notes' New Note)"""
    P.poly([(10.5, 3.6), (6, 3.6), (3.6, 4.6), (3.6, 14.6), (4.6, 16.6), (6, 16.6), (14, 16.6), (16, 15.6), (16.4, 14), (16.4, 9.5)])
    P.line(8.6, 11.4, 9.2, 8.8); P.line(9.2, 8.8, 15.4, 2.6); P.line(15.4, 2.6, 17.4, 4.6); P.line(17.4, 4.6, 11.2, 10.8); P.line(11.2, 10.8, 8.6, 11.4)


def textformat(P):
    """textformat: a capital A, strong, with a small a beside it (Notes' Format)"""
    P.poly([(2.2, 15.6), (6.2, 4.4), (10.2, 15.6)])
    P.line(3.9, 11.6, 8.5, 11.6)
    P.circle(14.2, 12.6, 2.6); P.line(16.8, 10, 16.8, 15.6)


def checklist(P):
    """checklist: two rows, each a check mark or a small square and a line (Notes' Checklist)"""
    P.poly([(2.6, 5.2), (4.2, 6.9), (7, 3.4)])
    P.line(10, 5.2, 17.4, 5.2)
    P.rrect(2.8, 11.2, 4, 4, 1.0)
    P.line(10, 13.2, 17.4, 13.2)


def tablecells(P):
    """tablecells: a rounded rectangle cut by two vertical and two horizontal rules (Notes' Table)"""
    P.rrect(2.5, 3.5, 15, 13, 2.2)
    P.line(2.5, 8, 17.5, 8); P.line(2.5, 12, 17.5, 12); P.line(7.5, 3.5, 7.5, 16.5); P.line(12.5, 3.5, 12.5, 16.5)


def photo_on_rectangle(P):
    """photo.on.rectangle: a picture (frame, sun, hills) in front of a second rectangle (Notes' Attachments)"""
    P.line(5.2, 2.8, 15.4, 2.8); P.line(15.4, 2.8, 17.2, 4.6); P.line(17.2, 4.6, 17.2, 11.8)
    P.rrect(2.6, 6.4, 12.2, 10.6, 1.8)
    P.circle(6.6, 10, 1.2); P.poly([(2.6, 15), (7.2, 11.6), (10, 13.6), (12.2, 11.2), (14.8, 14)])


# names System Settings asks for (apps/settings-cocoa): without them its sidebar and rows drew empty coloured squares
def radiowaves_right(P): P.dot(6, 10, 1.8); P.arc(6, 10, 5.5, -50, 100); P.arc(6, 10, 9.5, -50, 100)
def dock_rect(P): P.rrect(2.5, 3.5, 15, 13, 2); P.fillrect(5.5, 12, 9, 2.6, 0.8)
def menubar_rect(P): P.rrect(2.5, 3.5, 15, 13, 2); P.line(2.5, 7, 17.5, 7)
def key_fill(P): P.circle(6.8, 10, 3.2, t=P.t * 1.6); P.line(10, 10, 17, 10); P.line(14, 10, 14, 13.2); P.line(17, 10, 17, 13.2)
def keyboard_fill(P):
    P.fillrect(2, 5, 16, 10, 2); P.knock()
    for i in range(5):
        P.dot(5 + i * 2.5, 8.3, 0.7)
    P.line(6.5, 12, 13.5, 12, t=1.2)
def mouse_fill(P): P.fillrect(5.5, 2.5, 9, 15, 4.5); P.knock(); P.line(10, 2.5, 10, 7.5, t=1.1)
def touchid(P):
    for r, a, s in ((2, 150, 240), (4.8, 140, 280), (7.8, 160, 220)):
        P.arc(10, 11, r, a, s)
def wallet_pass_fill(P): P.fillrect(3, 4, 14, 12, 2); P.knock(); P.line(3, 8, 17, 8, t=1.2); P.line(3, 11, 17, 11, t=1.2)
def at_sign(P): P.circle(10, 10, 3); P.line(13, 7.5, 13, 11.5); P.arc(15, 11.5, 2, 0, 180); P.arc(9.8, 10, 7.4, 12, 318)
def checkmark_seal(P):
    for i in range(8):
        P.arc(10 + 5.6 * math.cos(i * math.pi / 4), 10 + 5.6 * math.sin(i * math.pi / 4), 2.3, i * 45 - 85, 170)
    P.poly([(7, 10.2), (9.2, 12.4), (13.2, 8)])
def clock_history(P): P.arc(10, 10, 7, 210, 300); P.poly([(2, 5.5), (3.9, 6.6), (5.6, 4.9)]); P.poly([(10, 6), (10, 10), (13, 11.5)])
