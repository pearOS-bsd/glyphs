# SPDX-License-Identifier: GPL-3.0-only
# Shapes transcribed from Mayonnaise, src/widgets/icons.cpp, Painter::drawIcon (https://github.com/egely1337/mayonnaise,
# GPL-3.0, commit 9eccbfe2f4411ea8766305ef76eaa23afdd112be).  The geometry (coordinates on the 20x20 grid) is the
# upstream's; the code is a translation of the C++ drawing calls onto glyphs.draw.Pen.  Keys are the Icon enumerators.
import math

D = math.radians


def star(P):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        r = 8.2 if i % 2 == 0 else 3.6
        pts.append((10 + r * math.cos(a), 10.6 + r * math.sin(a)))
    P.poly(pts, closed=True)


def checkmark(P): P.poly([(4.5, 10.5), (8.2, 14.5), (15.5, 5.5)])
def xmark(P): P.line(5, 5, 15, 15); P.line(5, 15, 15, 5)
def plus(P): P.line(10, 4, 10, 16); P.line(4, 10, 16, 10)
def minus(P): P.line(4, 10, 16, 10)
def ellipsis(P): [P.dot(x, 10, 1.4) for x in (4.5, 10, 15.5)]
def chevron_left(P): P.poly([(12.5, 4), (6.5, 10), (12.5, 16)])
def chevron_right(P): P.poly([(7.5, 4), (13.5, 10), (7.5, 16)])
def chevron_up(P): P.poly([(4, 12.5), (10, 6.5), (16, 12.5)])
def chevron_down(P): P.poly([(4, 7.5), (10, 13.5), (16, 7.5)])
def chevron_updown(P): P.poly([(6, 7.5), (10, 3.5), (14, 7.5)]); P.poly([(6, 12.5), (10, 16.5), (14, 12.5)])
def arrow_left(P): P.line(16, 10, 4, 10); P.poly([(9, 5), (4, 10), (9, 15)])
def arrow_right(P): P.line(4, 10, 16, 10); P.poly([(11, 5), (16, 10), (11, 15)])
def arrow_up(P): P.line(10, 16, 10, 4); P.poly([(5, 9), (10, 4), (15, 9)])
def arrow_down(P): P.line(10, 4, 10, 16); P.poly([(5, 11), (10, 16), (15, 11)])
def magnifier(P): P.circle(8.5, 8.5, 5.5); P.line(12.6, 12.6, 16.5, 16.5)


def gear(P):
    P.circle(10, 10, 2.6); P.circle(10, 10, 5.6)
    for i in range(8):
        a = i * math.pi / 4
        P.line(10 + 5.8 * math.cos(a), 10 + 5.8 * math.sin(a), 10 + 8 * math.cos(a), 10 + 8 * math.sin(a))


def sidebar(P):
    P.rrect(2.5, 4, 15, 12, 2.5); P.line(8, 4, 8, 16); P.line(4.5, 7, 6, 7); P.line(4.5, 9.5, 6, 9.5)


def info(P): P.circle(10, 10, 8); P.line(10, 9, 10, 14.5); P.dot(10, 6, 1.1)


def bell(P):
    P.arc(10, 8.5, 4.8, 180, 180); P.line(5.2, 8.5, 5.2, 12.5); P.line(14.8, 8.5, 14.8, 12.5)
    P.line(3.5, 14.5, 16.5, 14.5); P.line(5.2, 12.5, 3.5, 14.5); P.line(14.8, 12.5, 16.5, 14.5); P.arc(10, 15.5, 2, 0, 180)


def person(P): P.circle(10, 6.5, 3.5); P.arc(10, 18, 6.5, 180, 180)
def person_circle(P): P.circle(10, 10, 8.5); P.circle(10, 8, 2.8); P.arc(10, 17.5, 5.5, 210, 120)
def wifi(P): [P.arc(10, 15.5, r, 225, 90) for r in (11, 7, 3)]; P.dot(10, 15.5, 1.2)
def bluetooth(P): P.poly([(6, 6.5), (14, 13.5), (10, 17), (10, 3), (14, 6.5), (6, 13.5)])


def globe(P):
    P.circle(10, 10, 8); P.line(2, 10, 18, 10); P.rrect(6.2, 2, 7.6, 16, 3.8)


def moon(P): P.arc(10, 10, 7, 60, 270); P.arc(13.6, 6.8, 5.6, 75, 135)


def sun(P):
    P.circle(10, 10, 3.6)
    for i in range(8):
        a = i * math.pi / 4
        P.line(10 + 6 * math.cos(a), 10 + 6 * math.sin(a), 10 + 8 * math.cos(a), 10 + 8 * math.sin(a))


def lock(P):
    P.rrect(4.5, 9, 11, 8.5, 2); P.arc(10, 8.5, 3.4, 180, 180); P.line(6.6, 8.5, 6.6, 9); P.line(13.4, 8.5, 13.4, 9)


def paintbrush(P):
    P.line(16.5, 3.5, 10.8, 9.2); P.line(10.8, 9.2, 9.4, 10.6, t=P.t * 2.2); P.dot(7.4, 12.6, 2.6)
    P.line(6.2, 14.2, 3.4, 16.8, t=P.t * 1.6)


def display(P): P.rrect(2.5, 3.5, 15, 10, 1.8); P.line(10, 13.5, 10, 16.5); P.line(6.5, 16.5, 13.5, 16.5)
def battery(P): P.rrect(2, 6.5, 14, 7, 2); P.fillrect(3.8, 8.3, 7, 3.4, 0.8); P.line(18, 9, 18, 11)


def speaker(P):
    P.poly([(3, 8), (6, 8), (10, 4.5), (10, 15.5), (6, 12), (3, 12)], closed=True)
    P.arc(10, 10, 3.5, -50, 100); P.arc(10, 10, 6.5, -50, 100)


def heart(P):
    P.arc(6.8, 7.6, 3.6, 135, 225); P.arc(13.2, 7.6, 3.6, 180, 225)
    P.line(4.25, 10.15, 10, 16); P.line(15.75, 10.15, 10, 16)


def folder(P):
    P.poly([(2.5, 15.5), (2.5, 5), (7.5, 5), (9, 6.8), (17.5, 6.8), (17.5, 15.5)], closed=True); P.line(2.5, 9, 17.5, 9)


def document(P):
    P.poly([(4.5, 2.5), (11.5, 2.5), (15.5, 6.5), (15.5, 17.5), (4.5, 17.5)], closed=True)
    P.poly([(11.5, 2.5), (11.5, 6.5), (15.5, 6.5)])


def trash(P):
    P.line(3, 5, 17, 5); P.poly([(7.5, 5), (8, 2.8), (12, 2.8), (12.5, 5)])
    P.poly([(4.8, 5), (5.8, 17), (14.2, 17), (15.2, 5)]); P.line(8.3, 8, 8.5, 14); P.line(11.7, 8, 11.5, 14)


def share(P):
    P.poly([(7, 7.5), (4.5, 7.5), (4.5, 17.5), (15.5, 17.5), (15.5, 7.5), (13, 7.5)])
    P.line(10, 2.5, 10, 12); P.poly([(7, 5.5), (10, 2.5), (13, 5.5)])


def house(P):
    P.poly([(2.5, 9.5), (10, 3), (17.5, 9.5)]); P.poly([(4.5, 8), (4.5, 17), (15.5, 17), (15.5, 8)])
    P.poly([(8.2, 17), (8.2, 12), (11.8, 12), (11.8, 17)])


def clock(P): P.circle(10, 10, 8); P.poly([(10, 5), (10, 10), (13.5, 12)])
def hand(P): P.rrect(5, 8, 10, 9.5, 4); P.line(7.3, 8.5, 7.3, 4); P.line(10, 8, 10, 2.8); P.line(12.7, 8.5, 12.7, 3.8)
def keyboard(P): P.rrect(2, 5, 16, 10, 2); [P.dot(5 + i * 2.5, 8.3, 0.7) for i in range(5)]; P.line(6.5, 12, 13.5, 12)
def photo(P): P.rrect(2.5, 4, 15, 12, 2); P.poly([(2.5, 14), (7.5, 9), (11, 12.5), (13, 10.5), (17.5, 15)]); P.dot(13.5, 7.5, 1.3)
def square(P): P.rrect(3, 3, 14, 14, 3)
def circle(P): P.circle(10, 10, 7.5)


def grid(P):
    for x, y in ((3, 3), (11.5, 3), (3, 11.5), (11.5, 11.5)):
        P.rrect(x, y, 5.5, 5.5, 1.4)


def listing(P):
    for i in range(3):
        y = 5 + i * 5
        P.dot(4, y, 1.1); P.line(7.5, y, 17, y)


def bolt(P): P.poly([(11.5, 2), (4.5, 11.5), (9.5, 11.5), (8.5, 18), (15.5, 8.5), (10.5, 8.5)], closed=True)


def cloud(P):
    P.arc(7, 11.5, 3.5, 90, 180); P.arc(10.5, 9, 4.5, 190, 150); P.arc(14.5, 12, 3, 280, 170); P.line(7, 15, 14.5, 15)


def envelope(P): P.rrect(2.5, 4.5, 15, 11, 2); P.poly([(3, 5.5), (10, 11), (17, 5.5)])
def calendar(P): P.rrect(2.5, 4, 15, 13, 2.2); P.line(2.5, 8, 17.5, 8); P.line(6.5, 2.5, 6.5, 5); P.line(13.5, 2.5, 13.5, 5)


def heart_fill(P):
    P.dot(6.6, 7.8, 4.0); P.dot(13.4, 7.8, 4.0); P.fillpoly([(2.4, 9.0), (17.6, 9.0), (10, 16.8)])


def importing(P): P.line(10, 2.5, 10, 12.5); P.poly([(6.5, 9), (10, 12.5), (13.5, 9)]); P.poly([(3, 12), (3, 17), (17, 17), (17, 12)])


def zoom(P, plus_sign):
    P.circle(8.5, 8.5, 5.8); P.line(12.8, 12.8, 17, 17); P.line(6, 8.5, 11, 8.5)
    if plus_sign:
        P.line(8.5, 6, 8.5, 11)


def play(P): P.fillpoly([(6, 3.5), (16.5, 10), (6, 16.5)], round_r=0.6)
def pause(P): P.fillrect(4.8, 3.5, 3.6, 13, 1.2); P.fillrect(11.6, 3.5, 3.6, 13, 1.2)


def double_tri(P, fwd):
    for x0, x1 in ((2.5, 10), (10, 17.5)):
        if not fwd:
            x0, x1 = x1, x0
        P.fillpoly([(x0, 5), (x1, 10), (x0, 15)], round_r=0.4)


def expand(P):
    P.poly([(3.5, 8), (3.5, 3.5), (8, 3.5)]); P.poly([(12, 16.5), (16.5, 16.5), (16.5, 12)])
    P.line(3.5, 3.5, 8.5, 8.5); P.line(16.5, 16.5, 11.5, 11.5)


def contract(P):
    P.poly([(4, 8.5), (8.5, 8.5), (8.5, 4)]); P.poly([(11.5, 16), (11.5, 11.5), (16, 11.5)])
    P.line(3, 3, 8.5, 8.5); P.line(17, 17, 11.5, 11.5)


def speaker_slash(P):
    P.poly([(3, 8), (6, 8), (10, 4.5), (10, 15.5), (6, 12), (3, 12)], closed=True)
    P.line(12.5, 7.5, 17.5, 12.5); P.line(17.5, 7.5, 12.5, 12.5)


def film(P):
    P.rrect(3, 2.5, 14, 15, 2); P.line(6.5, 2.5, 6.5, 17.5); P.line(13.5, 2.5, 13.5, 17.5)
    for y in (10, 6.2, 13.8):
        P.line(3, y, 6.5, y); P.line(13.5, y, 17, y)


def repeat(P):
    P.poly([(4, 9), (4, 6), (15, 6)]); P.poly([(12.5, 3.5), (15, 6), (12.5, 8.5)])
    P.poly([(16, 11), (16, 14), (5, 14)]); P.poly([(7.5, 11.5), (5, 14), (7.5, 16.5)])


def arrow_down_circle(P): P.circle(10, 10, 7.8); P.line(10, 5.6, 10, 14); P.poly([(6.6, 10.8), (10, 14.2), (13.4, 10.8)])


def music_note(P):
    P.line(7.6, 14.5, 7.6, 4.8); P.line(15.4, 12.8, 15.4, 3.2); P.line(7.6, 4.6, 15.4, 3.0, t=P.t * 1.6)
    P.dot(5.7, 14.8, 2.25); P.dot(13.5, 13.1, 2.25)


def hard_drive(P): P.rrect(2.5, 5.5, 15, 9, 2.2); P.line(2.5, 10.8, 17.5, 10.8); P.dot(14.6, 12.7, 0.9)
def eject(P): P.poly([(10, 4), (16, 11), (4, 11)], closed=True); P.line(4, 15, 16, 15)
def columns(P): P.rrect(2.5, 4, 15, 12, 2); P.line(7.5, 4, 7.5, 16); P.line(12.5, 4, 12.5, 16)
def tag(P): P.poly([(3, 4.5), (3, 10), (10.5, 17.5), (17.5, 10.5), (10, 3), (4.5, 3)], closed=True); P.dot(6.8, 6.8, 1.2)
def doc_on_doc(P): P.poly([(3.5, 13.5), (3.5, 4.5), (5, 3), (12.5, 3)]); P.rrect(6.5, 6, 10, 11.5, 1.8)


def folder_plus(P):
    P.poly([(2.5, 15.5), (2.5, 5), (7.5, 5), (9, 6.8), (17.5, 6.8), (17.5, 15.5)], closed=True)
    P.line(10, 9.5, 10, 13.5); P.line(8, 11.5, 12, 11.5)


def arrow_up_right(P): P.rrect(2.5, 2.5, 15, 15, 3); P.line(7, 13, 13, 7); P.poly([(8.5, 7), (13, 7), (13, 11.5)])
def terminal(P): P.rrect(2.5, 3.5, 15, 13, 2.2); P.poly([(5.5, 8), (8, 10), (5.5, 12)]); P.line(9.5, 12.5, 13.5, 12.5)
def pencil(P): P.poly([(13.5, 3), (17, 6.5), (7, 16.5), (3, 17), (3.5, 13)], closed=True); P.line(11.5, 5, 15, 8.5)
def mouse(P): P.rrect(5.5, 2.5, 9, 15, 4.5); P.line(10, 2.8, 10, 8); P.line(5.6, 8, 14.4, 8)


def accessibility(P):
    P.circle(10, 10, 8.5); P.dot(10, 5.6, 1.3); P.line(5.5, 8.2, 14.5, 8.2); P.line(10, 8.2, 10, 11.5)
    P.poly([(7.3, 15.5), (10, 11.5), (12.7, 15.5)])


def network(P):
    P.rrect(7.5, 2.5, 5, 4, 1); P.rrect(2.5, 13.5, 5, 4, 1); P.rrect(12.5, 13.5, 5, 4, 1)
    P.line(10, 6.5, 10, 10); P.poly([(5, 13.5), (5, 10), (15, 10), (15, 13.5)])


def windows(P): P.rrect(2.5, 6, 11, 9, 1.8); P.poly([(6.5, 6), (6.5, 3), (17.5, 3), (17.5, 12), (13.5, 12)])


def hourglass(P):
    P.line(5, 2.5, 15, 2.5); P.line(5, 17.5, 15, 17.5)
    P.poly([(6, 2.5), (6, 5.5), (10, 10), (6, 14.5), (6, 17.5)]); P.poly([(14, 2.5), (14, 5.5), (10, 10), (14, 14.5), (14, 17.5)])


def shield(P):
    P.poly([(10, 2.5), (16.5, 5), (16, 11), (10, 17.5), (4, 11), (3.5, 5)], closed=True); P.poly([(7.2, 10), (9.3, 12.2), (13, 7.8)])


def printer(P): P.rrect(2.5, 7, 15, 7.5, 1.8); P.poly([(5.5, 7), (5.5, 2.5), (14.5, 2.5), (14.5, 7)]); P.rrect(5.5, 11.5, 9, 6, 0.8)


def sparkles(P):
    P.poly([(8, 3), (9.5, 8.5), (15, 10), (9.5, 11.5), (8, 17), (6.5, 11.5), (1, 10), (6.5, 8.5)], closed=True)
    P.line(15, 2.5, 15, 6.5); P.line(13, 4.5, 17, 4.5)


def captions(P): P.rrect(2.5, 4.5, 15, 11, 2.5); P.arc(7.6, 10, 2.1, 45, 270); P.arc(13.1, 10, 2.1, 45, 270)


def library(P):
    P.rrect(2.5, 6.5, 15, 10.5, 2); P.line(4.5, 4.2, 15.5, 4.2); P.line(6.5, 2.2, 13.5, 2.2)
    P.fillpoly([(8.5, 9.3), (12.6, 11.75), (8.5, 14.2)], round_r=0.3)


def shuffle(P):
    P.poly([(3, 6), (6.5, 6), (12.5, 14), (16, 14)]); P.poly([(13.5, 11.5), (16, 14), (13.5, 16.5)])
    P.poly([(3, 14), (6.5, 14), (12.5, 6), (16, 6)]); P.poly([(13.5, 3.5), (16, 6), (13.5, 8.5)])


def repeat_one(P): repeat(P); P.poly([(8.9, 9.1), (10.2, 8.2), (10.2, 11.8)])
def album(P): P.rrect(2.5, 2.5, 15, 15, 2.5); P.circle(10, 10, 4.3); P.dot(10, 10, 1.1)
