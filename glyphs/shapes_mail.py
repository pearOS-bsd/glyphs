# SPDX-License-Identifier: GPL-3.0-only
# Drawings made for pearOS for the names Mail asks for (mailboxes, message actions, buckets, the editor).  Without the bucket pictures
# MailUI unwraps nil and Mail dies (MUIBucket).  Same 20x20 grid and pen as the other files; plain geometry, not derived from any Apple artwork.
import math
from . import shapes_mayo as M, shapes_apps as A, shapes_apps2 as B


def _slash(P): P.line(3, 3.2, 17, 16.8)


# ---- arrows and triangles
def _head(P, tip, ang, s=3.0):
    """arrow head at tip pointing to ang (degrees, clockwise from right)"""
    x, y = tip
    pts = [(x - s * math.cos(math.radians(ang + d)), y - s * math.sin(math.radians(ang + d))) for d in (-45, 45)]
    P.poly([pts[0], tip, pts[1]])


def arrow_cycle(P):
    P.arc(10, 10, 6.6, -60, 150); _head(P, (10, 16.6), 180); P.arc(10, 10, 6.6, 120, 150); _head(P, (10, 3.4), 0)


def arrow_cycle_ccw(P): P.arc(10, 10, 6.6, -50, 310); _head(P, (6.4, 4.4), -30)
def arrow_up_bin(P): P.poly([(3, 9), (3, 16.6), (17, 16.6), (17, 9)]); P.line(10, 12.6, 10, 3.4); _head(P, (10, 3.4), -90)


def clock_badge_up(P):
    P.arc(9, 10, 7, 30, 300); P.poly([(9, 6), (9, 10), (12, 11.6)]); P.line(15.6, 13, 15.6, 6.6); _head(P, (15.6, 6.6), -90, 2.4)


def arrow_up_circle_fill(P): P.dot(10, 10, 8.6); P.knock(); P.line(10, 14, 10, 6.4); _head(P, (10, 6.4), -90, 4)
def arrow_uturn_circle(P): P.circle(10, 10, 8.4); P.poly([(6.6, 8), (12, 8)]); P.arc(12, 10.6, 2.6, -90, 180); P.line(12, 13.2, 9, 13.2); _head(P, (6.6, 8), 180, 2.4)


def _turn(P, x, filled):
    """the reply arrow: head at the left, stem bending down on the right"""
    if filled:
        P.fillpoly([(x, 8.4), (x + 5.6, 3.6), (x + 5.6, 13.2)], round_r=0.5); P.line(x + 5, 8.4, x + 9, 8.4, t=3.2)
    else:
        P.poly([(x, 8.4), (x + 5.6, 3.6), (x + 5.6, 6.6), (x + 9, 6.6)]); P.poly([(x, 8.4), (x + 5.6, 13.2), (x + 5.6, 10.2), (x + 9, 10.2)])


def reply(P): _turn(P, 2.4, False); P.arc(11.4, 12.4, 5.8, -90, 90); P.arc(11.4, 12.4, 2.2, -90, 90); P.line(13.6, 12.4, 17.2, 16.6)
def reply_fill(P): _turn(P, 2.4, True); P.arc(11, 12.8, 4.6, -90, 90, t=3.2)


def reply_all(P):
    P.poly([(6, 4), (1.6, 8.4), (6, 12.8)]); _turn(P, 6, False); P.arc(15, 12, 3, -90, 90); P.line(18, 12, 18, 16)


def _mirrored(fn):
    def draw(P):
        fn(P)
        P.subs = [(l, [(c[0],) + tuple(20 - v if i % 2 == 0 else v for i, v in enumerate(c[1:])) for c in s]) for l, s in P.subs]
        P.subs = [(l, _ccw(s)) for l, s in P.subs]
    return draw


def _ccw(sub):
    from .draw import reverse
    return reverse(sub)            # a mirror image turns every outline the other way: turn it back


def arrow_zigzag_forward_fill(P):
    P.poly([(2.6, 16), (7, 8), (10, 12), (13.6, 7.4)], t=2.6); P.fillpoly([(10.8, 4), (18, 3), (16.8, 10.2)], round_r=0.4)


def triangle_down_fill(P): P.fillpoly([(4.4, 6.6), (15.6, 6.6), (10, 14.6)], round_r=0.8)
def triangle_up_fill(P): P.fillpoly([(4.4, 13.4), (15.6, 13.4), (10, 5.4)], round_r=0.8)
def forward_2(P): P.poly([(4, 4.6), (9.4, 10), (4, 15.4)]); P.poly([(10.6, 4.6), (16, 10), (10.6, 15.4)])
def chevron_down_circle(P): P.circle(10, 10, 8.2); P.poly([(6.6, 8.6), (10, 12), (13.4, 8.6)])
def chevron_forward_circle(P): P.circle(10, 10, 8.2); P.poly([(8.6, 6.6), (12, 10), (8.6, 13.4)])
def code(P): P.poly([(5.4, 6), (1.8, 10), (5.4, 14)]); P.poly([(14.6, 6), (18.2, 10), (14.6, 14)]); P.line(11.6, 4.6, 8.4, 15.4)
def circlebadge_fill(P): P.dot(10, 10, 5.4)


# ---- bolt, bell, flag, hands
_BOLT = [(11.6, 2.4), (4.8, 11), (9.4, 11), (8.4, 17.6), (15.2, 9), (10.6, 9)]
def bolt_horizontal_shape(P): P.poly([(18, 8.4), (9.4, 15.2), (9.4, 10.6), (2, 11.6), (10.6, 4.8), (10.6, 9.4)], closed=True)
def bolt_horizontal_fill(P): P.fillpoly([(18, 8.4), (9.4, 15.2), (9.4, 10.6), (2, 11.6), (10.6, 4.8), (10.6, 9.4)], round_r=0.4)


def bolt_horizontal_circle_fill(P):
    P.dot(10, 10, 8.6); P.knock(); P.fillpoly([(15.2, 9), (9.6, 13.4), (9.6, 10.4), (4.8, 11), (10.4, 6.6), (10.4, 9.6)])


def bell_slash(P): M.bell(P); _slash(P)
def bell_slash_fill(P): B.bell_fill(P); _slash(P)
def flag_slash_fill(P): A.flag_fill(P); _slash(P)


def thumbsup(P):
    P.rrect(2.6, 9, 3, 8, 0.8); P.poly([(5.6, 9.6), (9, 9), (10.4, 3.4), (12.8, 4.4), (12, 8.6), (17, 8.6), (15.6, 16.6), (5.6, 16.2)])


def thumbsdown(P):
    P.rrect(2.6, 3, 3, 8, 0.8); P.poly([(5.6, 10.4), (9, 11), (10.4, 16.6), (12.8, 15.6), (12, 11.4), (17, 11.4), (15.6, 3.4), (5.6, 3.8)])


# ---- envelopes
def _env_fill(P, x=2.2, y=4.4, w=15.6, h=11.4):
    P.fillrect(x, y, w, h, 2); P.knock(); P.poly([(x + 0.6, y + 1.4), (x + w / 2, y + h * 0.6), (x + w - 0.6, y + 1.4)])


def envelope_badge(P): M.envelope(P); P.dot(16.6, 4.8, 3)
def envelope_badge_fill(P): _env_fill(P); P.layer = 0; P.dot(16.6, 4.8, 3)


def envelope_badge_minus(P): M.envelope(P); P.dot(15.6, 14.6, 4); P.knock(); P.line(13.4, 14.6, 17.8, 14.6)


def envelope_badge_shield(P):
    M.envelope(P); P.fillpoly([(11.4, 10.4), (18.4, 10.4), (18.4, 14.4), (14.9, 18), (11.4, 14.4)], round_r=0.6)


def envelope_open(P): P.poly([(2.6, 8), (10, 2.8), (17.4, 8), (17.4, 17), (2.6, 17)], closed=True); P.poly([(2.6, 8.4), (10, 13), (17.4, 8.4)])


def envelope_open_fill(P):
    P.fillpoly([(2.6, 8), (10, 2.8), (17.4, 8), (17.4, 17), (2.6, 17)], round_r=1); P.knock(); P.poly([(3.2, 8.6), (10, 13), (16.8, 8.6)])


def envelope_open_badge_clock(P):
    envelope_open(P); P.dot(15.4, 14.8, 4.2); P.knock(); P.poly([(15.4, 12.6), (15.4, 14.8), (17, 15.6)])


def envelope_stack(P): P.rrect(2, 6.6, 13.4, 10, 1.8); P.poly([(2.6, 7.6), (8.7, 12.4), (14.8, 7.6)]); P.poly([(5, 3.6), (18, 3.6), (18, 13.6)])


def envelope_arrows(P):
    P.rrect(2.2, 7.4, 11, 8.6, 1.6); P.poly([(2.8, 8.4), (7.7, 12.2), (12.6, 8.4)]); P.line(10, 4, 17.4, 4); _head(P, (17.4, 4), 0, 2.4); P.line(13, 4, 17, 9.6)


def envelope_arrow_3_down(P):
    P.rrect(2.6, 2.8, 14.8, 8.6, 1.6); P.poly([(3.2, 3.8), (10, 8), (16.8, 3.8)])
    for x in (5.4, 10, 14.6):
        P.line(x, 13, x, 17.4); _head(P, (x, 17.4), 90, 2)


def mail_stack(P): P.rrect(2.4, 8, 15.2, 9, 1.8); P.poly([(3, 9), (10, 13.4), (17, 9)]); P.line(4, 5.6, 16, 5.6); P.line(5.6, 3.2, 14.4, 3.2)


def mail_stack_fill(P):
    _env_fill(P, 2.4, 8, 15.2, 9); P.layer = 0; P.line(4, 5.6, 16, 5.6); P.line(5.6, 3.2, 14.4, 3.2)


def mail_search(P): P.rrect(2, 3.6, 12.6, 9, 1.6); P.poly([(2.6, 4.6), (8.3, 8.8), (14, 4.6)]); P.circle(12.8, 13.2, 3); P.line(15, 15.4, 17.8, 18)


def paperplane_fill(P):
    P.fillpoly([(2.4, 9.6), (17.6, 2.8), (13.6, 17.4), (9.4, 11.4)], round_r=0.5); P.knock(); P.line(9.4, 11.4, 16, 4.4)


def archivebox_fill(P):
    P.fillrect(2.5, 3.2, 15, 4.2, 1.2); P.fillrect(3.6, 8.8, 12.8, 8.4, 1.2); P.knock(); P.line(8, 11.4, 12, 11.4)


def xmark_bin_fill(P):
    P.fillrect(2.5, 3.2, 15, 3.8, 1.2); P.fillrect(3.6, 8.4, 12.8, 9, 1.2); P.knock(); P.line(7.8, 10.8, 12.2, 15.2); P.line(12.2, 10.8, 7.8, 15.2)


def tray_2(P):
    for y in (2.6, 10.2):
        P.poly([(2.5, y + 4), (5, y), (15, y), (17.5, y + 4), (17.5, y + 7), (2.5, y + 7)], closed=True)
        P.poly([(2.5, y + 4), (7, y + 4), (8, y + 5), (12, y + 5), (13, y + 4), (17.5, y + 4)])


def tray_arrow_up(P): P.poly([(2.5, 11), (2.5, 16.6), (17.5, 16.6), (17.5, 11)]); P.line(10, 12.4, 10, 3); _head(P, (10, 3), -90)


# ---- the buckets (Transactions, Updates, Promotions) and marks
def _cart(P, filled):
    P.poly([(1.8, 3.4), (4.4, 3.4), (7, 13), (15.6, 13)])
    body = [(5.2, 5.6), (17.8, 5.6), (16, 11), (6.6, 11)]
    P.fillpoly(body, round_r=0.6) if filled else P.poly(body, closed=True)
    P.dot(8, 16, 1.4); P.dot(14.6, 16, 1.4)


def cart_fill(P): _cart(P, True)
def cart_badge_clock(P): _cart(P, False); P.dot(14.8, 13.6, 4.4); P.knock(); P.poly([(14.8, 11.4), (14.8, 13.6), (16.6, 14.4)])


def megaphone(P):
    P.poly([(3, 8), (8, 8), (15.4, 3.4), (15.4, 15.4), (8, 11.8), (3, 11.8)], closed=True); P.poly([(5, 11.8), (6.4, 17), (8.8, 16.4), (7.8, 11.8)]); P.line(17.8, 8, 17.8, 11)


def megaphone_fill(P):
    P.fillpoly([(3, 8), (8, 8), (15.4, 3.4), (15.4, 15.4), (8, 11.8), (3, 11.8)], round_r=0.8); P.poly([(5.4, 11.8), (6.6, 17), (8.6, 16.6), (7.8, 11.8)], t=1.8); P.line(17.8, 8, 17.8, 11)


_BUBBLE = [(2.5, 3.5), (17.5, 3.5), (17.5, 13.5), (11.4, 13.5), (7, 17.4), (7, 13.5), (2.5, 13.5)]
def text_bubble(P): P.poly(_BUBBLE, closed=True); P.line(6, 7, 14, 7); P.line(6, 10, 11.6, 10)
def text_bubble_fill(P): P.fillpoly(_BUBBLE, round_r=1.6); P.knock(); P.line(6, 7, 14, 7); P.line(6, 10, 11.6, 10)
def exclamationmark_bubble(P): P.poly(_BUBBLE, closed=True); P.line(10, 6, 10, 8.8); P.dot(10, 11, 0.95)
def text_bubble_badge_clock(P): text_bubble(P); P.dot(15.2, 14.4, 4.2); P.knock(); P.poly([(15.2, 12.2), (15.2, 14.4), (16.8, 15.2)])


def person_badge_clock_fill(P): B.person_fill(P); P.dot(15, 14.6, 4.2); P.knock(); P.poly([(15, 12.4), (15, 14.6), (16.6, 15.4)])


def _person_left(P): P.dot(8, 6.4, 3.3); P.fillpoly([(2.2, 17.4), (3.2, 13.6), (8, 11.8), (12.8, 13.6), (13.8, 17.4)], round_r=1.4)
def person_fill_badge_plus(P): _person_left(P); P.line(15.8, 7, 15.8, 12.6); P.line(13, 9.8, 18.6, 9.8)
def person_fill_badge_minus(P): _person_left(P); P.line(13, 9.8, 18.6, 9.8)
def person_fill_checkmark(P): _person_left(P); P.poly([(13, 10), (15, 12), (18.4, 7.8)])


def person_circle_fill_badge_xmark(P):
    P.dot(9, 10, 8); P.knock(); P.dot(9, 7.8, 2.6); P.fillpoly([(4.4, 15), (6, 12.4), (9, 11.6), (12, 12.4), (13.6, 15)], round_r=0.6)
    P.layer = 0; P.line(13.6, 13.6, 18, 18); P.line(18, 13.6, 13.6, 18)


def person_crop_rectangle(P): P.rrect(2.4, 3.6, 15.2, 12.8, 2.4); P.circle(10, 8.4, 2.2); P.arc(10, 16.4, 4.6, 200, 140)


def airplane_circle_fill(P):
    P.dot(10, 10, 8.6); P.knock(); P.line(10, 4.8, 10, 15, t=1.8); P.poly([(4.8, 11.4), (10, 8.4), (15.2, 11.4)]); P.poly([(7.8, 15.4), (10, 14), (12.2, 15.4)])


def bed_circle_fill(P):
    P.dot(10, 10, 8.6); P.knock(); P.line(5, 6.6, 5, 14.4); P.line(5, 11.8, 15, 11.8); P.line(15, 9.4, 15, 14.4); P.line(7.6, 9.4, 14, 9.4); P.dot(7.2, 9, 1.2)


def mappin_circle_fill(P): P.dot(10, 10, 8.6); P.knock(); P.dot(10, 7.6, 2.6); P.line(10, 9, 10, 15.4)
def exclamationmark_circle_fill(P): P.dot(10, 10, 8.6); P.knock(); P.line(10, 5.6, 10, 11); P.dot(10, 14, 1.1)
def questionmark_circle_fill(P): P.dot(10, 10, 8.6); P.knock(); P.arc(10, 8, 2.6, 180, 270); P.line(10, 10.6, 10, 11.6); P.dot(10, 14.4, 1.1)
def exclamationmark(P): P.line(10, 3.6, 10, 12.4, t=2.6); P.dot(10, 16.2, 1.6)


def exclamationmark_2(P):
    for x in (7, 13):
        P.line(x, 3.6, x, 12.4, t=2.6); P.dot(x, 16.2, 1.6)


# ---- seals, filters, clocks
def _seal(cx=10, cy=10, r=8, n=8):
    return [(cx + (r if i % 2 == 0 else r - 1.4) * math.cos(math.pi * i / n), cy + (r if i % 2 == 0 else r - 1.4) * math.sin(math.pi * i / n)) for i in range(2 * n)]


def checkmark_seal_fill(P): P.fillpoly(_seal(), round_r=1); P.knock(); P.poly([(6.6, 10.2), (9, 12.6), (13.4, 7.6)])
def xmark_seal(P): P.poly(_seal(), closed=True); P.line(7.4, 7.4, 12.6, 12.6); P.line(12.6, 7.4, 7.4, 12.6)
def xmark_seal_fill(P): P.fillpoly(_seal(), round_r=1); P.knock(); P.line(7.4, 7.4, 12.6, 12.6); P.line(12.6, 7.4, 7.4, 12.6)


def filter_lines(P): P.line(3, 5.6, 17, 5.6); P.line(5.6, 10, 14.4, 10); P.line(8, 14.4, 12, 14.4)
def filter_circle_fill(P): P.dot(10, 10, 8.6); P.knock(); P.line(5, 7.2, 15, 7.2); P.line(6.8, 10.4, 13.2, 10.4); P.line(8.6, 13.6, 11.4, 13.6)


def clock_badge_x(P): P.circle(9, 9.4, 6.8); P.poly([(9, 5.6), (9, 9.4), (11.8, 10.8)]); P.dot(15, 14.8, 4); P.knock(); P.line(13.4, 13.2, 16.6, 16.4); P.line(16.6, 13.2, 13.4, 16.4)
def clock_badge_x_fill(P): P.dot(9, 9.4, 7.4); P.knock(); P.poly([(9, 5.2), (9, 9.4), (12, 11)]); P.layer = 0; P.line(13.4, 13.4, 17.8, 17.8); P.line(17.8, 13.4, 13.4, 17.8)
def clock_badge_check_fill(P): P.dot(9, 9.4, 7.4); P.knock(); P.poly([(9, 5.2), (9, 9.4), (12, 11)]); P.layer = 0; P.poly([(12.6, 15.6), (14.6, 17.6), (18.4, 13)])
def nosign_badge_clock(P): P.circle(9, 9.4, 6.8); P.line(4.4, 4.8, 13.6, 14); P.dot(15, 14.8, 4); P.knock(); P.poly([(15, 12.8), (15, 14.8), (16.6, 15.6)])
def nosign(P): P.circle(10, 10, 8); P.line(4.4, 4.4, 15.6, 15.6)
def moon_circle_fill(P): P.dot(10, 10, 8.6); P.knock(); P.dot(9.6, 10.4, 4.6); P.layer = 0; P.dot(12.6, 8, 3.6)


# ---- text, documents, links
def _lines(P, ys, x0=5.6, x1=14.4):
    for y in ys:
        P.line(x0, y, x1, y)


def text_document(P): M.document(P); _lines(P, (8, 11, 14), 7, 13)
def richtext_page(P): P.rrect(4, 2.4, 12, 15.2, 2); P.fillrect(6.6, 5, 6.8, 4.6, 0.6); _lines(P, (12.2, 14.8), 6.8, 13.2)
def text_summary_2(P): _lines(P, (4.4, 7.4), 2.6, 17.4); _lines(P, (13, 16), 6, 17.4)
def text_summary_3(P): _lines(P, (3.6, 6.6, 9.6), 2.6, 17.4); _lines(P, (13.8, 16.8), 6, 17.4)
def placeholder_fill(P): P.fillrect(2.5, 6.4, 15, 7.2, 3.4); P.knock(); _lines(P, (10,), 6, 14)


def quotelevel(P): P.line(3.4, 4, 3.4, 16, t=2.2); _lines(P, (5.6, 10, 14.4), 7.4, 17.4)
def quote_increase(P): P.line(3, 4, 3, 16); _lines(P, (4.6, 15.4), 7, 17.4); P.line(8, 10, 16.4, 10); _head(P, (16.4, 10), 0)
def quote_decrease(P): P.line(3, 4, 3, 16); _lines(P, (4.6, 15.4), 7, 17.4); P.line(8, 10, 16.4, 10); _head(P, (8, 10), 180)


def paperclip(P): P.arc(10, 5.6, 3.4, 180, 180); P.line(13.4, 5.6, 13.4, 14.4); P.arc(11, 14.4, 2.4, 0, 180); P.line(8.6, 14.4, 8.6, 7); P.arc(9.9, 7, 1.3, 180, 180); P.line(11.2, 7, 11.2, 13); P.line(6.6, 5.6, 6.6, 12.6)
def paperclip_rect(P): P.rrect(2.4, 3.6, 15.2, 12.8, 2.4); P.arc(10, 8, 2.2, 180, 180); P.line(12.2, 8, 12.2, 12); P.arc(10.6, 12, 1.6, 0, 180); P.line(9, 12, 9, 8.6); P.line(7.8, 8, 7.8, 11)
def paperclip_rect_dashed(P): B._dashed_rect(P, 2.4, 3.6, 15.2, 12.8); P.arc(10, 8, 2.2, 180, 180); P.line(12.2, 8, 12.2, 12); P.arc(10.6, 12, 1.6, 0, 180); P.line(9, 12, 9, 8.6)


def link_badge_plus(P): A.link(P); P.line(15, 2.4, 15, 6.4); P.line(13, 4.4, 17, 4.4)
def link_cloud(P): M.cloud(P); P.line(7.6, 11.6, 12.4, 11.6)
def cloud_arrow_down(P): P.arc(6.4, 10, 3.6, 90, 180); P.arc(10, 7.2, 4.6, 195, 160); P.arc(14.4, 9.6, 3.4, 270, 180); P.line(10, 8.6, 10, 17.4); _head(P, (10, 17.4), 90)
def app_badge(P): P.rrect(3, 4.6, 12.4, 12.4, 3.2); P.dot(15.6, 4.8, 3.2)


def intelligence(P):
    for i in range(6):
        a = math.pi * i / 3
        P.arc(10 + 3.6 * math.cos(a), 10 + 3.6 * math.sin(a), 3.8, math.degrees(a) - 90, 180)


def writing_tools(P): P.line(3.6, 16.4, 12.4, 7.6, t=2.6); P.dot(15, 4.4, 1.4); P.dot(16.6, 10, 1); P.dot(9.6, 3.6, 1)
def puzzle(P): P.poly([(3, 7), (8, 7)]); P.arc(10, 6, 2.4, 160, 220); P.poly([(12, 7), (17, 7), (17, 11)]); P.arc(16, 13, 2.2, -110, 220); P.poly([(17, 15), (17, 17), (3, 17), (3, 7)])
def scope(P): P.circle(10, 10, 6); P.line(10, 1.8, 10, 6.4); P.line(10, 13.6, 10, 18.2); P.line(1.8, 10, 6.4, 10); P.line(13.6, 10, 18.2, 10)
def paragraph(P): P.dot(7.6, 6.6, 4); P.line(10, 3, 10, 17); P.line(14, 3, 14, 17); P.line(8, 3, 16, 3)


# ---- the editor's ruler, lists and text tools
def arrow_right_to_line(P): P.line(3, 10, 14, 10); _head(P, (14, 10), 0); P.line(17, 4.4, 17, 15.6)
def arrow_backward_to_line(P): P.line(17, 10, 6, 10); _head(P, (6, 10), 180); P.line(3, 4.4, 3, 15.6)
def bold_italic_underline(P):
    P.line(2.4, 4, 2.4, 13); P.arc(2.4, 6.2, 2.2, -90, 180); P.arc(2.4, 10.7, 2.3, -90, 180)
    P.line(11, 4, 9, 13); P.line(9.6, 4, 12.4, 4); P.line(7.6, 13, 10.4, 13)
    P.line(14, 4, 14, 10.4); P.arc(16, 10.4, 2, 0, 180); P.line(18, 4, 18, 10.4); P.line(2, 17, 18, 17)
def inset_filled_rectangle(P): P.rrect(2.2, 4, 15.6, 12, 2.2); P.fillrect(5, 6.8, 10, 6.4, 0.8)
def list_dash_header(P):
    P.rrect(2.4, 2.8, 15.2, 4.4, 1.2)
    for y in (10.6, 13.8, 17): P.line(3, y, 5, y); P.line(8, y, 17, y)
def photo_badge_search(P):
    P.rrect(2, 3.4, 13.4, 11, 1.8); P.poly([(2.6, 12.6), (6.6, 8.6), (10.6, 12.6)]); P.dot(11.6, 6.8, 1.2)
    P.dot(14.6, 14.2, 4.4); P.knock(); P.circle(14, 13.6, 2.6); P.line(15.9, 15.5, 18, 17.6)
def compress_vertical(P):
    P.rrect(3, 7.6, 14, 4.8, 1.2); P.line(10, 1.8, 10, 5.4); _head(P, (10, 5.4), 90, 2.2); P.line(10, 18.2, 10, 14.6); _head(P, (10, 14.6), -90, 2.2)
def expand_vertical(P):
    P.rrect(3, 7.6, 14, 4.8, 1.2); P.line(10, 5.6, 10, 2); _head(P, (10, 2), -90, 2.2); P.line(10, 14.4, 10, 18); _head(P, (10, 18), 90, 2.2)
def square_arrow_down_on_square(P):
    P.poly([(6, 6.4), (2.6, 6.4), (2.6, 17.4), (13.6, 17.4), (13.6, 14)]); P.rrect(6.4, 2.6, 11, 11, 1.6)
    P.line(11.9, 4.8, 11.9, 11); _head(P, (11.9, 11), 90, 2.4)
def text_page_search(P):
    P.rrect(3, 2.4, 11.6, 15, 1.8)
    for y in (6, 9): P.line(5.6, y, 12, y)
    P.dot(14.4, 14.4, 4.4); P.knock(); P.circle(13.8, 13.8, 2.6); P.line(15.7, 15.7, 17.8, 17.8)
def _a(P, x, y, w, h): P.poly([(x, y + h), (x + w / 2, y), (x + w, y + h)]); P.line(x + w * 0.22, y + h * 0.64, x + w * 0.78, y + h * 0.64)
def characters(P): _a(P, 1.8, 4, 8, 12); _a(P, 11.4, 8, 6.6, 8)
def characters_dotted_underline(P):
    _a(P, 1.8, 2.6, 8, 11); _a(P, 11.4, 6.2, 6.6, 7.4)
    for x in (2.6, 6.3, 10, 13.7, 17.4): P.dot(x, 17, 1.1)


NAMES = {
    "arrow.right.to.line": arrow_right_to_line, "arrow.forward.to.line": arrow_right_to_line, "arrow.backward.to.line": arrow_backward_to_line,
    "bold.italic.underline": bold_italic_underline, "inset.filled.rectangle": inset_filled_rectangle, "list.dash.header.rectangle": list_dash_header,
    "photo.badge.magnifyingglass": photo_badge_search, "rectangle.compress.vertical": compress_vertical, "rectangle.expand.vertical": expand_vertical,
    "square.and.arrow.down.on.square": square_arrow_down_on_square, "text.page.badge.magnifyingglass": text_page_search,
    "textformat.characters": characters, "textformat.characters.dottedunderline": characters_dotted_underline,
    "airplane.circle.fill": airplane_circle_fill, "app.badge": app_badge, "apple.intelligence": intelligence, "apple.writing.tools": writing_tools,
    "archivebox.fill": archivebox_fill, "arrow.trianglehead.2.clockwise": arrow_cycle, "arrow.trianglehead.2.clockwise.rotate.90": arrow_cycle,
    "arrow.trianglehead.counterclockwise": arrow_cycle_ccw, "arrow.up.bin": arrow_up_bin, "arrow.up.circle.badge.clock": clock_badge_up,
    "arrow.up.circle.fill": arrow_up_circle_fill, "arrow.uturn.backward.circle": arrow_uturn_circle,
    "arrowshape.turn.up.backward": reply, "arrowshape.turn.up.backward.2": reply_all, "arrowshape.turn.up.backward.fill": reply_fill,
    "arrowshape.turn.up.left.fill": reply_fill, "arrowshape.turn.up.forward": _mirrored(reply), "arrowshape.turn.up.forward.fill": _mirrored(reply_fill),
    "arrowshape.zigzag.forward.fill": arrow_zigzag_forward_fill, "arrowtriangle.down.fill": triangle_down_fill, "arrowtriangle.up.fill": triangle_up_fill,
    "bed.double.circle.fill": bed_circle_fill, "bell.slash": bell_slash, "bell.slash.fill": bell_slash_fill, "bolt.horizontal": bolt_horizontal_shape,
    "bolt.horizontal.circle.fill": bolt_horizontal_circle_fill, "bolt.horizontal.fill": bolt_horizontal_fill, "cart.badge.clock": cart_badge_clock,
    "cart.fill": cart_fill, "checkmark.seal.fill": checkmark_seal_fill, "chevron.down.circle": chevron_down_circle, "chevron.forward.2": forward_2,
    "chevron.forward.circle": chevron_forward_circle, "chevron.left.slash.chevron.right": code, "circlebadge": M.circle, "circlebadge.fill": circlebadge_fill,
    "clock.badge.checkmark.fill": clock_badge_check_fill, "clock.badge.xmark": clock_badge_x, "clock.badge.xmark.fill": clock_badge_x_fill,
    "decrease.quotelevel": quote_decrease, "increase.quotelevel": quote_increase, "quotelevel": quotelevel,
    "envelope.and.arrow.3.down": envelope_arrow_3_down, "envelope.arrow.triangle.branch": envelope_arrows,
    "envelope.and.arrow.trianglehead.branch": envelope_arrows, "envelope.badge": envelope_badge, "envelope.badge.fill": envelope_badge_fill,
    "envelope.badge.minus": envelope_badge_minus, "envelope.badge.shield.half.filled": envelope_badge_shield, "envelope.open": envelope_open,
    "envelope.open.badge.clock": envelope_open_badge_clock, "envelope.open.fill": envelope_open_fill, "envelope.stack": envelope_stack,
    "exclamationmark": exclamationmark, "exclamationmark.2": exclamationmark_2, "exclamationmark.bubble": exclamationmark_bubble,
    "exclamationmark.circle.fill": exclamationmark_circle_fill, "flag.slash.fill": flag_slash_fill, "hand.thumbsdown": thumbsdown, "hand.thumbsup": thumbsup,
    "icloud.and.arrow.down": cloud_arrow_down, "line.3.horizontal.decrease": filter_lines, "line.3.horizontal.decrease.circle.fill": filter_circle_fill,
    "line.horizontal.3.decrease.circle": A.line_3_decrease_circle, "line.horizontal.3.decrease.circle.fill": filter_circle_fill,
    "link.badge.plus": link_badge_plus, "link.icloud": link_cloud, "mail.and.text.magnifyingglass.rtl": mail_search,
    "mail.and.text.magnifyingglass": mail_search, "mail": mail_stack, "mail.stack": mail_stack, "mail.stack.fill": mail_stack_fill,
    "mappin.circle.fill": mappin_circle_fill, "megaphone": megaphone, "megaphone.fill": megaphone_fill, "moon.circle": moon_circle_fill,
    "moon.circle.fill": moon_circle_fill, "nosign": nosign, "nosign.badge.clock": nosign_badge_clock, "paperclip": paperclip,
    "paperclip.badge.ellipsis": paperclip, "paragraph": paragraph, "paperplane.fill": paperplane_fill, "person.badge.clock.fill": person_badge_clock_fill,
    "person.crop.circle.fill.badge.xmark": person_circle_fill_badge_xmark, "person.crop.rectangle": person_crop_rectangle,
    "person.fill.badge.minus": person_fill_badge_minus, "person.fill.badge.plus": person_fill_badge_plus, "person.fill.checkmark": person_fill_checkmark,
    "placeholdertext.fill": placeholder_fill, "puzzlepiece.extension": puzzle, "questionmark.circle.fill": questionmark_circle_fill,
    "rectangle.and.paperclip": paperclip_rect, "rectangle.dashed.and.paperclip": paperclip_rect_dashed, "richtext.page": richtext_page, "scope": scope,
    "text.bubble": text_bubble, "text.bubble.badge.clock": text_bubble_badge_clock, "text.bubble.fill": text_bubble_fill,
    "text.document": text_document, "text.line.2.summary": text_summary_2, "text.line.3.summary": text_summary_3, "tray.2": tray_2,
    "tray.and.arrow.up": tray_arrow_up, "xmark.bin.fill": xmark_bin_fill, "xmark.seal": xmark_seal, "xmark.seal.fill": xmark_seal_fill,
}
