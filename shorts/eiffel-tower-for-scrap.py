"""The Eiffel Tower as a blueprint: white lines on Prussian blue, red pencil for the lie, gold for the bribe that holds it up.

Units: metres for the tower (it stands at x = 0, 300 high). The other sheets are drawn about 100 wide: letter x = 1000, hotel 1200, magnifier 1400, palm 1600, gauge 1800,
tracing paper 2000, train 2200, cage 2400, police desk 2600.
"""
import functools
import math

import numpy as np

from studio.cut import C, WHITE, Art, cl, col, eo, mix, ss
from studio.mind import curve

ID = 'eiffel-tower-for-scrap'
TOPIC = 'Victor Lustig sells the Eiffel Tower'
KIND = 'case file'
OBJECT = 'the Eiffel Tower as a blueprint with a gold keystone'
TITLE = 'He Sold the Eiffel Tower. A Bribe Made It Believable'
ABOUT = ('In 1925 Victor Lustig posed as an official and sold the Eiffel Tower to a scrap dealer. As the story is usually told, the dealer grew wary, until the fake official '
         'asked for a bribe. That made him look real. The buyer was too embarrassed to report it, so Lustig tried again. The accounts differ on sums and details, so we name no price. '
         "The tower's 20-year permit had in truth been extended in 1910. The gold keystone is a picture.")
TAGS = ['Dark Psychology', 'Victor Lustig', 'Con Artist', 'Eiffel Tower', 'Scam Psychology']
SOURCES = [
    ('Fake official letters to scrap dealers, costly maintenance, a buyer too embarrassed to press charges, a second attempt with less luck', 'https://www.toureiffel.paris/en/news/history-and-culture/who-sold-eiffel-tower'),
    ('1925, meetings in the Hotel de Crillon, the bribe, the buyer who chose not to report it, and the return to Paris', 'https://www.smithsonianmag.com/history/the-smoothest-con-man-that-ever-lived-29861908/'),
    ('The buyer grew wary; the demand for a bribe made the official look real; the second time a buyer went to the police', 'https://fortune.com/2020/01/14/financial-scams-lessons-eiffel-tower-sale/'),
    ('Government stationery with an invented title, the plan was to stay hush-hush', 'https://www.mentalfloss.com/article/12809/smooth-operator-how-victor-lustig-sold-eiffel-tower'),
    ('The tower had a permit for 20 years, later extended', 'https://www.toureiffel.paris/en/news/130-years/how-did-radio-save-tower'),
]
LINES = [
    ('You know the *Eiffel Tower.*|A con man *sold* it. For scrap.', None, .28),
    ('Paris, *1925.* The tower costs|a *fortune* to keep up.', 'Paris, nineteen twenty-five. The tower costs a fortune to keep up.', .22),
    ('And it was only meant to stand|for *twenty years.*', None, .24),
    ('So Victor Lustig prints himself|a *government job.*', None, .24),
    ('He invites scrap dealers|to a *grand hotel.* Top secret, he says.', None, .26),
    ('One of them wants it *badly.*|But he smells a *rat.*', None, .28),
    ('Then the fake official|asks him for a *bribe.*', None, .30),
    ('And the dealer... *relaxes.*', None, .34),
    ('A crook behind a desk?|That, he *recognizes.*', None, .28),
    ('The dirty part made|the whole lie look *solid.*', None, .30),
    ('He *pays.* Lustig is gone.', None, .26),
    ('And the police? *Not a word.*|The buyer is too ashamed.', None, .30),
    ('So Lustig came back|and tried it *again.*', None, .24),
    ('That time, somebody *talked.*', None, .34),
    ('If you ever get fooled,|say it *out loud.*', None, .26),
    ('The con is counting|on your *silence.* After all...', None, .08),
]
BLUE, DEEP, LINE, RED, GOLD_, PALE = '#12479c', '#0a2a66', '#eaf3ff', '#ff5a4c', '#ffc93c', '#a9c6f2'


def cue(q, i, n=1):
    w = [len(p.replace('*', '')) + 3 for p in LINES[i][0].split('|')]
    return q[i][0] + (q[i][1] - q[i][0]) * sum(w[:n]) / sum(w)


def word(p, text, x, y, size, colour=LINE, a=1., turn=0., align='c', family='Anton'):
    c = p.c
    c.save()
    c.translate(x, y)
    c.rotate(math.radians(turn))
    c.scale(size / 100, -size / 100)
    c.select_font_face(family, C.FONT_SLANT_NORMAL, C.FONT_WEIGHT_NORMAL)
    c.set_font_size(100)
    w = c.text_extents(text)[4]
    c.move_to(-w / 2 if align == 'c' else -w if align == 'r' else 0, 0)
    c.set_source_rgba(*col(colour, a))
    c.show_text(text)
    c.restore()


# --- the paper ---------------------------------------------------------------------------
@functools.lru_cache(None)
def stain():
    """Folds and wear of an old sheet, in screen shape: 108 by 192 units."""
    def paint(p):
        for x in (36, 72):
            p.line([(x, 0), (x, 192)], '#ffffff', .5, .07)
            p.line([(x + .5, 0), (x + .5, 192)], '#001238', .6, .16)
        for y in (48, 96, 144):
            p.line([(0, y), (108, y)], '#ffffff', .5, .07)
            p.line([(0, y - .5), (108, y - .5)], '#001238', .6, .16)
        r = np.random.default_rng(3)
        for a, b, c in r.random((30, 3)):
            p.lamp(108 * a, 192 * b, 14 + 26 * c, (1, 1, 1) if c > .5 else (0, .05, .2), .07)
        for n in range(16):
            p.box(-1 + n * .7, -1 + n * .7, 109 - n * .7, 193 - n * .7, None, .055, edge='#001030', ew=1.6)
    return Art(0, 0, 108, 192, 10, paint)


def paper(f, step=10.):
    """Blue paper with its grid. The grid belongs to the drawing, so it moves with the camera."""
    f.sky([(f.cy - 1100 / f.z, '#0a2a66'), (f.cy + 80 / f.z, '#1550ad'), (f.cy + 1000 / f.z, '#0d3a86')])
    s = f.s.c
    for k, a in ((1, .13), (5, .26)):
        d = step * k
        for n in range(int((f.cx - 545 / f.z) // d), int((f.cx + 545 / f.z) // d) + 1):
            x, _ = f.px(n * d, 0)
            s.move_to(x, 0)
            s.line_to(x, 1920)
        for n in range(int((f.cy - 1000 / f.z) // d), int((f.cy + 940 / f.z) // d) + 1):
            _, y = f.px(0, n * d)
            s.move_to(0, y)
            s.line_to(1080, y)
        s.set_source_rgba(.75, .87, 1, a)
        s.set_line_width(1.2 if k == 1 else 2.)
        s.stroke()


def finish_(f, k=.35):
    """Wear on top of everything that is printed, then a little glow of the white ink."""
    z, cx, cy, mid = f.z, f.cx, f.cy, f.mid
    f.view(54, 96, 10, 960)
    f.art(stain())
    f.view(cx, cy, z, mid)
    f.bloom(k, 205)


def pencil(p, pts, t, w, tone=RED, a=1., seed=0, rough=.35, close=False):
    """Red pencil: drawn again and again, so that it never holds still."""
    r = np.random.default_rng(int(t * 9) * 7 + seed)
    for k in range(2):
        q = [(x + rough * r.normal(), y + rough * r.normal()) for x, y in pts]
        p.line(q + (q[:1] if close else []), tone, w * (1 - .3 * k), a * (1 - .35 * k))


def size_line(p, a, b, text, size, u=1., tone=PALE, off=1.):
    """An architect's dimension line."""
    x, y = mix(a[0], b[0], u), mix(a[1], b[1], u)
    n = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
    w = size * .07
    p.line([a, (x, y)], tone, w)
    for q in (a, (x, y)):
        with p.at(*q, n):
            p.line([(0, -size * .5), (0, size * .5)], tone, w)
            p.line([(-size * .22, -size * .22), (size * .22, size * .22)], tone, w * 1.6)
    if u > .6 and text:
        with p.at((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, n):
            word(p, text, 0, size * .30 * off - (size * 1.1 if off < 0 else 0), size, tone, (u - .6) / .4)


# --- the tower -------------------------------------------------------------------------------
OUTER = [(0, 62.5), (20, 50.5), (40, 40.6), (57.6, 34.6), (80, 27.0), (100, 21.6), (115.7, 18.6), (150, 13.0), (200, 8.0), (240, 5.9), (276, 4.8)]
INNER = [(0, 37.5), (20, 28.5), (40, 21.4), (57.6, 17.0), (80, 11.6), (100, 7.8), (115.7, 5.6), (150, 2.0), (182, 0), (276, 0)]
wide = lambda y, t=OUTER: float(np.interp(y, [a for a, _ in t], [b for _, b in t]))


@functools.lru_cache(None)
def iron():
    """All bars as (x0, y0, x1, y1, weight)."""
    out = []
    ys = [0, 8, 16, 24, 32, 40, 48.6]
    ys2 = [62, 71, 80, 89, 98, 107]
    ys3 = [121] + list(np.arange(130, 270, 8.4)) + [272]
    for s in (-1, 1):
        for rows, legs in ((ys, True), (ys2, True), (ys3, False)):
            for a, b in zip(rows, rows[1:]):
                o0, o1 = wide(a), wide(b)
                i0, i1 = (wide(a, INNER), wide(b, INNER))
                out.append((s * o0, a, s * o1, b, 2))
                if i0 > .1 or i1 > .1:
                    out.append((s * i0, a, s * i1, b, 2))
                m0, m1 = (o0 + i0) / 2, (o1 + i1) / 2
                if legs:
                    out += [(s * o0, a, s * m1, b, 0), (s * m0, a, s * o1, b, 0), (s * m0, a, s * i1, b, 0), (s * i0, a, s * m1, b, 0), (s * m0, a, s * m1, b, 1)]
                else:
                    out += [(s * o0, a, s * i1, b, 0), (s * i0, a, s * o1, b, 0)]
                out.append((s * o1, b, s * i1, b, 1))
    for y0, y1, w in ((48.6, 52, 37.5), (52, 57.6, 36.5), (57.6, 62, 35.0), (107, 111, 21), (111, 116, 20.4), (116, 121, 18.8), (272, 276, 7.6), (276, 281, 7), (281, 288, 4)):     # platforms
        out += [(-w, y0, w, y0, 2), (-w, y1, w, y1, 2), (-w, y0, -w, y1, 2), (w, y0, w, y1, 2)]
        n = max(3, int(w / 2.4))
        for k in range(1, 2 * n):
            x = -w + w * k / n
            out.append((x, y0, x, y1, 0))
    u = np.linspace(0, math.pi, 25)                                                 # the great arch
    for r, w in ((36.6, 2), (32.6, 1)):
        q = [(r * math.cos(v), 11 + (r + 1.0) * math.sin(v)) for v in u]
        out += [(*a, *b, w) for a, b in zip(q, q[1:])]
    for v in u[1:-1]:
        out.append((32.6 * math.cos(v), 11 + 33.6 * math.sin(v), 36.6 * math.cos(v), 11 + 37.6 * math.sin(v), 0))
    out += [(0, 288, 0, 304, 2), (-2.4, 288, 0, 294, 1), (2.4, 288, 0, 294, 1)]
    for s in (-1, 1):                                                                # feet
        out += [(s * 34, 0, s * 66, 0, 2), (s * 34, -5, s * 66, -5, 2), (s * 34, 0, s * 34, -5, 2), (s * 66, 0, s * 66, -5, 2)]
    return out


def tower(p, x=0., k=1., a=1., tone=LINE, burst=0., fill=True, shake=0., t=0., dash=None, below=1.):
    """k draws it from the ground up, burst throws its bars apart."""
    c = p.c
    if fill and burst <= 0 and k > .98:
        side = [(wide(y), y) for y in (0, 20, 40, 57.6, 80, 100, 115.7, 150, 200, 240, 276)]
        for s in (-1, 1):
            leg = [(x + s * w, y) for w, y in side] + [(x + s * wide(y, INNER), y) for y in (276, 182, 150, 115.7, 100, 80, 57.6, 40, 20, 0)]
            p.poly(leg, '#0a2a66', .55 * a)
    r = np.random.default_rng(5)
    rnd = r.random((len(iron()), 3)) if burst > 0 or shake > 0 else None
    c.set_line_cap(C.LINE_CAP_ROUND)
    c.set_dash(dash or [])
    for weight, w in ((0, .32), (1, .55), (2, 1.0)):
        c.new_path()
        for n, (x0, y0, x1, y1, g) in enumerate(iron()):
            if g != weight or min(y0, y1) > 304 * k:
                continue
            if burst > 0:
                q0, q1, q2 = rnd[n]
                m = ((x0 + x1) / 2, (y0 + y1) / 2)
                dx, dy = (q0 - .5) * 260 * burst + m[0] * burst * 1.4, (90 * q1 + 20) * burst - 330 * burst * burst * (.6 + .6 * q2)
                an = (q2 - .5) * 9 * burst
                ca, sa = math.cos(an), math.sin(an)
                e = [((u - m[0]) * ca - (v - m[1]) * sa + m[0] + dx, (u - m[0]) * sa + (v - m[1]) * ca + m[1] + dy) for u, v in ((x0, y0), (x1, y1))]
                (x0, y0), (x1, y1) = e
            elif shake > 0:
                o = shake * (y0 + 20) / 120 * math.sin(t * 23 + 7 * rnd[n][0])
                x0, x1 = x0 + o, x1 + o
            c.move_to(x + x0, y0)
            c.line_to(x + x1, y1)
        c.set_source_rgba(*col(tone, a * (.55 if weight == 0 else .85 if weight == 1 else 1)))
        c.set_line_width(max(w, 1.7 * p.unit * (1 + weight * .5)))
        c.stroke()
    c.set_dash([])


# --- people as line drawings -----------------------------------------------------------------------
def gent(p, x, y, h, hat='top', face=1, lean=0., arms=None, fill=DEEP, tone=LINE, w=.016, step=0., sit=False, a=1., scarf=None, head=0.):
    """A plain, faceless man of the twenties in a long coat. arms: two (elbow, hand) pairs in body units, the front one first."""
    arms = arms or (((.13, .60), (.12, .44)), ((-.12, .60), (-.11, .44)))
    with p.at(x, y, -lean * face, h, sx=h * face):
        def shape(pts, f_=fill, closed=True):
            p.poly(pts, f_, a, edge=tone, ew=w)

        def limb(q, r_):
            p.line(q, tone, r_ + 2 * w, a)
            p.line(q, fill, r_, a)
        e, k = arms[1]
        limb([(-.085, .755), e, k], .062)
        p.disc(*k, .032, '#dfeaff', a, edge=tone, ew=w * .7)
        if sit:
            for s in (-1, 1):
                limb([(0, .30), (.20, .31 + s * .012), (.21, .05)], .07)
                p.line([(.21, .03), (.29, .03)], tone, .05, a)
            base = .24
        else:
            for s in (-1, 1):
                v = s * (.045 + .13 * step)
                limb([(s * .03, .40), (v, .04)], .062)
                p.line([(v, .025), (v + .075, .025)], tone, .05, a)
            base = .24
        shape(curve([(-.10, .81), (.10, .81), (.135, .66), (.12, .50), (.155, base), (-.155, base), (-.12, .50), (-.135, .66)], 6))
        p.line([(.02, .79), (.055, .66), (.035, base + .01)], tone, w * .8, a)
        p.line([(.02, .79), (-.03, .66), (.035, .56)], tone, w * .8, a)
        p.poly([(-.03, .80), (.05, .80), (.03, .70)], '#dfeaff', a, edge=tone, ew=w * .6)
        for v in (.52, .43, .34):
            p.disc(.065, v, .010, tone, a)
        if scarf:
            p.line([(-.06, .81), (.07, .81)], scarf, .045, a)
        with p.at(.005, .83, head):
            p.box(-.03, -.02, .035, .04, '#dfeaff', a)
            p.disc(.005, .085, .072, '#dfeaff', a, edge=tone, ew=w * .8, squash=1.12)
            if hat == 'top':
                p.box(-.072, .13, .080, .285, fill, a, edge=tone, ew=w)
                p.box(-.072, .13, .080, .162, RED, a)
                p.line([(-.125, .128), (.135, .128)], tone, .030, a)
            elif hat == 'bowler':
                shape(curve([(-.085, .125), (-.075, .20), (.005, .235), (.085, .20), (.095, .125)], 7))
                p.line([(-.125, .122), (.135, .122)], tone, .028, a)
            elif hat == 'kepi':
                p.box(-.078, .12, .086, .20, fill, a, edge=tone, ew=w)
                p.line([(.05, .122), (.150, .108)], tone, .026, a)
        e, k = arms[0]
        limb([(.085, .755), e, k], .066)
        p.disc(*k, .034, '#dfeaff', a, edge=tone, ew=w * .7)


SHH = (((.17, .70), (.075, .885)), ((-.17, .62), (-.05, .58)))
GIVE = (((.18, .66), (.36, .64)), ((-.13, .60), (-.12, .44)))


def coin(p, x, y, r, turn=0., a=1.):
    s = max(.12, abs(math.cos(turn)))
    with p.at(x, y, 0, 1, sx=s):
        p.disc(0, 0, r, GOLD_, a, edge='#a86d08', ew=r * .14)
        p.disc(0, 0, r * .68, None, a, edge='#a86d08', ew=r * .09)


def red_stamp(p, x, y, w, text, size, k, turn=-9., tone=RED):
    """A rubber stamp that hits the paper: k over 1 is still in the air."""
    if k <= 0:
        return
    s = 1 + 1.3 * (1 - eo(k))
    with p.at(x, y, turn, s):
        a = eo(k) * .96
        p.box(-w / 2, -size * .72, w / 2, size * .72, DEEP, .55 * a, r=size * .12)
        p.box(-w / 2, -size * .72, w / 2, size * .72, None, a, edge=tone, ew=size * .10, r=size * .12)
        p.box(-w / 2 + size * .13, -size * .59, w / 2 - size * .13, size * .59, None, a, edge=tone, ew=size * .035, r=size * .08)
        word(p, text, 0, -size * .37, size, tone, a)


# --- the sheets ------------------------------------------------------------------------------------------
def city(p, a=.55):
    """Roofs of Paris behind the tower, only outlines."""
    r = np.random.default_rng(21)
    x = -210.
    while x < 210:
        w, h = 13 + 15 * r.random(), 15 + 20 * r.random()
        p.poly([(x, -4), (x, h), (x + 2.4, h + 6), (x + w - 2.4, h + 6), (x + w, h), (x + w, -4)], '#0d3a86', .9, edge=PALE, ew=.7)
        for k in range(int(w // 5)):
            for j in range(int(h // 8)):
                p.box(x + 2.2 + k * 5, 3 + j * 8, x + 4.4 + k * 5, 7 + j * 8, None, a, edge=PALE, ew=.4)
        x += w
    p.line([(-230, -5), (230, -5)], LINE, 1.0)


def letter(p, x, y, u, t, no='', w=56.):
    """The official paper: lines are typed one after the other."""
    p.box(x - w / 2 + 1.4, y - 40, x + w / 2 + 1.4, y + 34, '#001238', .5)
    p.box(x - w / 2, y - 38, x + w / 2, y + 36, '#f4f8ff', edge=BLUE, ew=.5)
    for k in range(12):                                                              # a seal, invented
        v = 2 * math.pi * k / 12
        p.line([(x + 4 * math.cos(v), y + 26 + 4 * math.sin(v)), (x + 6 * math.cos(v), y + 26 + 6 * math.sin(v))], BLUE, .8)
    p.disc(x, y + 26, 3.6, BLUE)
    p.disc(x, y + 26, 1.8, '#f4f8ff')
    rows = [('MINISTRY OF POSTS', 5.2), ('AND TELEGRAPHS', 5.2), ('', 0), ('DEPUTY DIRECTOR', 6.4), ('GENERAL', 6.4)]
    n = int(u * sum(len(r[0]) for r in rows))
    yy = y + 14.5
    for text, size in rows:
        if text:
            word(p, text[:n], x, yy, size, BLUE if size < 6 else RED)
        n = max(0, n - len(text))
        yy -= size * 1.32 if size else 2.6
    for k in range(4):
        v = cl(u * 2 - 1 - k * .12)
        if v > 0:
            p.line([(x - w / 2 + 6, y - 22 - k * 3.6), (x - w / 2 + 6 + (w - 12 - 9 * (k == 3)) * v, y - 22 - k * 3.6)], '#8aa8d8', .9)
    if no:
        word(p, no, x + w / 2 - 4, y + 28, 5.6, RED, align='r')


def hotel(p, t):
    p.box(1146, -26, 1254, 62, '#0d3a86', edge=LINE, ew=1.0)                              # the room in section
    for k in range(27):                                                                  # hatching: cut masonry
        for x in (1142, 1254):
            p.line([(x, -26 + k * 3.4), (x + 4, -22.6 + k * 3.4)], PALE, .3)
    p.box(1142, -30, 1258, -26, None, edge=LINE, ew=.8)
    p.box(1142, 62, 1258, 66, None, edge=LINE, ew=.8)
    for x in (1160, 1240):
        p.box(x - 8, 2, x + 8, 44, None, edge=PALE, ew=.6)
        p.disc(x, 44, 8, None, edge=PALE, ew=.6)
        p.line([(x, 2), (x, 52)], PALE, .5)
    p.line([(1200, 62), (1200, 52)], LINE, .6)
    for k in range(7):                                                                    # the chandelier
        x = 1200 + (k - 3) * 4.8
        y = 49 - 1.1 * abs(k - 3) ** 1.3 * -1
        p.line(curve([(1200, 52), ((1200 + x) / 2, 46), (x, y)], 6, False), LINE, .5)
        p.lamp(x, y + 2.4, 7, (1, .9, .55), .55)
        p.line([(x, y), (x, y + 2.6)], GOLD_, 1.1)


def rat(p, x, y, s, t, a=1.):
    tail = [(x - s * (1.0 + .28 * k), y + s * (.05 + .16 * math.sin(k * .9 + t * 7))) for k in range(8)]
    pencil(p, tail, t, s * .10, a=a, rough=s * .015)
    with p.at(x, y, 0, s):
        p.poly(curve([(-1.05, 0), (-.9, .42), (-.3, .62), (.3, .5), (.72, .30), (1.12, .10), (1.0, -.02), (.3, -.06), (-.6, -.08)], 7), RED, a)
        p.disc(.42, .55, .20, RED, a, edge=DEEP, ew=.05)
        p.disc(.78, .24, .055, '#ffffff', a)
        for k in (-.6, -.1, .4):
            p.line([(k, -.02), (k + .12 * math.sin(t * 12 + k * 9), -.24)], RED, .10, a)
        for k in (-1, 0, 1):
            p.line([(1.05, .08), (1.40, .10 + k * .12)], RED, .03, a)


def gauge(p, x, y, r, v, t):
    """v: 1 full suspicion, 0 none."""
    p.disc(x, y, r * 1.06, DEEP, edge=LINE, ew=r * .035)
    for k in range(41):
        u = math.radians(210 - 240 * k / 40)
        big = k % 5 == 0
        tone = '#7fe0b0' if k < 14 else GOLD_ if k < 27 else RED
        p.line([(x + r * .93 * math.cos(u), y + r * .93 * math.sin(u)), (x + r * (.76 if big else .84) * math.cos(u), y + r * (.76 if big else .84) * math.sin(u))], tone, r * (.045 if big else .02), round_=False)
    word(p, 'SUSPICION', x, y - r * .52, r * .20, LINE)
    u = math.radians(210 - 240 * cl(v + .014 * math.sin(t * 31) * (.3 + v)))
    with p.at(x, y, math.degrees(u)):
        p.poly([(-r * .16, -r * .045), (r * .70, 0), (-r * .16, r * .045)], RED, edge='#ffffff', ew=r * .012)
    p.disc(x, y, r * .09, LINE)


def cage(p, x, door, t, tone=LINE):
    """A piece of the tower as a cage, with its door on the right."""
    for s in (-1, 1):
        for k in range(8):
            y0, y1 = -30 + k * 9, -21 + k * 9
            w0, w1 = 40 - .010 * (y0 + 30) ** 2 * .72, 40 - .010 * (y1 + 30) ** 2 * .72
            i0, i1 = w0 - 7, w1 - 7
            p.line([(x + s * w0, y0), (x + s * w1, y1)], tone, 1.0)
            p.line([(x + s * i0, y0), (x + s * i1, y1)], tone, .8)
            p.line([(x + s * w0, y0), (x + s * i1, y1)], tone, .4, .7)
            p.line([(x + s * i0, y0), (x + s * w1, y1)], tone, .4, .7)
    for k in range(1, 12):
        v = -29 + 58 * k / 12
        if abs(v - 14.5) > 9:
            p.line([(x + v, -30), (x + v * .62, 42)], PALE, .7, .8)
    p.box(x - 21, 42, x + 21, 47, DEEP, edge=tone, ew=.9)
    p.line([(x - 46, -30), (x + 46, -30)], tone, 1.0)
    p.line([(x + 6, -30), (x + 6, 16), (x + 23, 16), (x + 23, -30)], GOLD_, 1.0)                  # the way out is open
    w = 17 * math.cos(math.radians(74 * door))
    d = 7 * math.sin(math.radians(74 * door))
    leaf = [(x + 23, -30), (x + 23 - w, -30 - d), (x + 23 - w, 16 + d), (x + 23, 16)] if door < .5 else [(x + 23, -30), (x + 23 + 13, -30 - d), (x + 23 + 13, 16 + d), (x + 23, 16)]
    p.poly(leaf, GOLD_, .16, edge=GOLD_, ew=.8)


def crowd_out(p, t, u):
    for n in range(5):
        v = u * 1.5 - n * .16
        if v > 0:
            gent(p, 2414 + 40 * v, -31 - 2 * (n % 2), 30, ('bowler', 'top', None)[n % 3], 1, 3, arms=(((.17, .70), (.24, .84 + .03 * math.sin(t * 9 + n))), ((-.12, .60), (-.16, .46))), step=math.sin(t * 9 + n), fill=(DEEP, '#1d58b8')[n % 2])


def waves(p, x, y, t, n=4, tone='#ffffff', span=.75, grow=30.):
    """Somebody speaks."""
    for k in range(n):
        u = (t * .9 + k / n) % 1
        r = 5 + grow * u
        p.line([(x + r * math.cos(v), y + r * math.sin(v)) for v in np.linspace(-span, span, 14)], tone, 1.7 * (1 - .5 * u), 1 - u)


# --- the film -----------------------------------------------------------------------------------------------------
def swindler(p, t, pose='sell', x=104., a=1.):
    """Lustig, as tall as the second platform, because he draws himself that big."""
    if pose == 'sell':
        arms = (((.19, .72), (.33, .80 + .012 * math.sin(t * 4))), ((-.17, .62), (-.05, .56)))
    else:
        arms = SHH
    gent(p, x, -5, 168, 'top', -1, 0, arms, a=a, w=.012, scarf=RED)


def draw(f):
    i, t, q = f.i, f.t, f.q
    if i in (0, 15):
        z = mix(2.92, 3.05, ss(t / 2.6)) if i == 0 else mix(3.5, 2.92, ss(f.since(15) / 1.6))
        f.view(mix(8, 14, .5), 133 if i == 0 else mix(110, 133, ss(f.since(15) / 1.6)), z)
        paper(f, 20)
        late = cue(q, 15) if i else 0
        with f.world() as p:
            city(p)
            p.lamp(0, 130, 190, (.45, .7, 1), .30)
            tower(p, 0, 1, shake=.0)
            size_line(p, (-84, 0), (-84, 300), '', 13, 1)
            swindler(p, t, 'sell' if i == 0 else 'shh', 98)
            if i == 0:
                k = cl((t + .30) / .3)
                red_stamp(p, -2, 92, 132, 'SOLD', 50, k, -10 + .6 * math.sin(t * 9))
            else:
                pencil(p, [(85 + 11 * math.cos(v), 144 + 11 * math.sin(v)) for v in np.linspace(0, 2 * math.pi, 14)], t, 1.6, a=ss((t - late) / .3), rough=.5)
        finish_(f)
        if i == 0:
            f.big(0, 'FOR SCRAP', 330, 200, WHITE, delay=-.3)
        elif t > late - .2:
            f.big(15, 'SHHH.', 330, 240, (1, .38, .32), delay=late - q[15][0] - .2)
    elif i == 1:
        late = cue(q, 1)
        k = ss((t - late + .35) / .6)
        f.view(mix(-14, 4, k), mix(94, 60, k), mix(5.6, 7.6, k))
        paper(f, 10)
        with f.world() as p:
            city(p, .4)
            tower(p)
            for n, (x, y) in enumerate(((-31, 78), (24, 71), (-49, 40), (47, 32))):                    # painters on ropes
                sw = 2.4 * math.sin(t * 1.6 + n)
                top = 57 if y < 57 else 111
                p.line([(x * .86, top), (x + sw, y + 7)], LINE, .35)
                p.line([(x + sw - 4, y - 5.6), (x + sw + 4, y - 5.6)], LINE, 1.0)
                gent(p, x + sw, y - 9.6, 17, 'bowler', 1 if x < 0 else -1, sit=True, arms=(((.17, .72), (.30, .80 + .06 * math.sin(t * 8 + n))), ((-.10, .60), (.08, .50))), w=.022)
                bx = x + sw + (5.6 if x < 0 else -5.6)
                p.line([(bx, y + 4 + math.sin(t * 8 + n)), (bx + (1.2 if x < 0 else -1.2), y + 6 + math.sin(t * 8 + n))], RED, 1.4)
            r = np.random.default_rng(4)
            for a, b, c in r.random((60, 3)):                                                             # money runs out of it
                u = (t * (.38 + .2 * c) + b) % 1
                v = u * k
                coin(p, (a - .5) * 46 * (.4 + u), 52 - 66 * u * u, 2.0, t * 7 + 9 * a, cl(k * 2) * (1 - cl(u * 3 - 2)))
        finish_(f)
        f.big(1, '1925', 330, 250, WHITE, delay=.05) if t < late - .2 else f.big(1, 'TOO EXPENSIVE', 320, 180, (1, .80, .25), delay=late - q[1][0] - .1)
    elif i == 2:
        late = cue(q, 2)
        k = ss((t - late + .4) / .9)
        f.view(4, mix(142, 132, k), mix(3.1, 2.75, k))
        paper(f, 20)
        with f.world() as p:
            city(p, .4)
            tower(p, 0, 1, 1 - .55 * k)
            if k > 0:
                pencil(p, [(-70, 8), (62, 296)], t, 3.4 * k, seed=1, rough=1.0)
                pencil(p, [(70, 8), (-62, 296)], t, 3.4 * k, seed=2, rough=1.0)
            for s in (-1, 1):                                                                             # cranes wait
                x = s * 128
                p.line([(x, -5), (x, 210)], LINE, 2.0)
                p.line([(x + s * 26, 200), (x - s * 92, 214)], LINE, 1.8)
                p.line([(x, 236), (x - s * 88, 214)], LINE, .8)
                p.line([(x, 210), (x, 236)], LINE, 1.6)
                for m in range(12):
                    p.line([(x - 3, 16 * m), (x + 3, 16 * m + 14)], PALE, .7)
                hx = x - s * (66 + 10 * math.sin(t * 1.4 + s))
                p.line([(hx, 209), (hx, 150 - 16 * k)], LINE, .8)
                p.line(curve([(hx, 150 - 16 * k), (hx + 7, 142 - 16 * k), (hx, 134 - 16 * k), (hx - 6, 140 - 16 * k)], 6, False), GOLD_, 2.4)
        finish_(f)
        f.big(2, '20 YEARS', 330, 235, (1, .80, .25), delay=late - q[2][0])
    elif i == 3:
        late = cue(q, 3)
        u = cl((t - q[3][0] - .1) / max(.6, q[3][1] - q[3][0] - .5))
        f.view(1000, mix(-10, -14, u), mix(10.6, 11.7, ss(u)))
        paper(f, 5)
        with f.world() as p:
            up = mix(-46, -2, eo(u * 1.4))
            with p.clip([(960, -30), (1040, -30), (1040, 80), (960, 80)]):
                letter(p, 1000, up, u, t)
            p.box(962, -44, 1038, -29, DEEP, edge=LINE, ew=.9, r=2)                                           # the machine that makes officials
            p.box(966, -31, 1034, -27.6, '#dfeaff', edge=LINE, ew=.5, r=1.6)
            for k in range(9):
                p.disc(972 + k * 7, -37, 2.5, None, edge=LINE, ew=.6)
                word(p, 'OFFICIAL!'[k], 972 + k * 7, -38.4, 3.6, RED if (int(t * 14) + k) % 5 == 0 else LINE)
        finish_(f, .25)
        f.big(3, 'A FAKE TITLE', 290, 190, WHITE, delay=late - q[3][0])
    elif i == 4:
        late = cue(q, 4)
        k = ss((t - late + .1) / .5)
        f.view(mix(1200, 1213, k), mix(14, 11, k), mix(9.9, 13.8, k))
        paper(f, 5)
        with f.world() as p:
            hotel(p, t)
            for n, (x, face) in enumerate(((1168, 1), (1182, 1), (1196, 1))):
                gent(p, x, -26, 40, 'bowler', face, 2 * math.sin(t * 2 + n), sit=True, arms=(((.14, .60), (.26, .50)), ((-.10, .60), (.10, .48))), fill=(DEEP, '#1d58b8', DEEP)[n])
            p.poly([(1172, -10), (1220, -10), (1217, -12.4), (1175, -12.4)], '#dfeaff', edge=LINE, ew=.6)
            p.poly([(1192, -12.4), (1200, -12.4), (1202, -26), (1190, -26)], DEEP, edge=LINE, ew=.6)
            with p.at(1196, -9.2, 0, .10):                                                                      # a small model on the table
                tower(p, 0, 1, fill=False)
            gent(p, 1231, -26, 62, 'top', -1, 0, SHH, scarf=RED)
            if k > 0:
                pencil(p, [(1209, 44), (1199, 47)], t, 1.2 * k, seed=4)
                pencil(p, [(1208, 38), (1197, 38)], t, 1.2 * k, seed=5)
                pencil(p, [(1209, 32), (1199, 28)], t, 1.2 * k, seed=6)
        finish_(f)
        f.big(4, 'TOP SECRET', 300, 210, (1, .38, .32), delay=late - q[4][0] + .25)
    elif i == 5:
        late = cue(q, 5)
        k = ss((t - late + .15) / .45)
        f.view(mix(1398, 1390, k), mix(6, 4, k), mix(10.2, 14.4, k))
        paper(f, 5)
        gx, gy = mix(1396, 1384, k) + 2 * math.sin(t * 1.7), mix(2, 10, k) + 1.5 * math.sin(t * 2.3)
        with f.world() as p:
            p.box(1346, -36, 1416, 58, '#1a5cc0', edge=LINE, ew=.8)                                                # the plan on the wall
            with p.clip([(1346, -36), (1416, -36), (1416, 58), (1346, 58)]):
                p.c.save()
                p.c.translate(1381, -44)
                p.c.scale(.34, .34)
                tower(p, 0, 1, .9)
                p.c.restore()
            rat(p, 1383, 6.5, 6.8, t, .25)
            r_ = mix(13, 17, k)
            with p.clip([(gx + r_ * math.cos(v), gy + r_ * math.sin(v)) for v in np.linspace(0, 2 * math.pi, 40)]):
                p.disc(gx, gy, r_, '#0f3f8c')
                p.c.save()
                p.c.translate(gx, gy)
                p.c.scale(2.3, 2.3)
                p.c.translate(-1383, -9.4)
                p.c.save()
                p.c.translate(1381, -44)
                p.c.scale(.34, .34)
                tower(p, 0, 1, .8, fill=False)
                p.c.restore()
                rat(p, 1383, 6.5, 6.8, t)
                p.c.restore()
            p.disc(gx, gy, r_, None, edge=GOLD_, ew=2.0)
            p.line(curve([(gx - r_ * .6, gy + r_ * .35), (gx - r_ * .3, gy + r_ * .66), (gx + .1 * r_, gy + r_ * .75)], 6, False), '#ffffff', 1.0, .8)
            hx, hy = gx + r_ * .74, gy - r_ * .74
            p.line([(hx, hy), (hx + 9, hy - 9)], GOLD_, 3.4)
            x0, y0, h = 1432, -52, 84
            gent(p, x0, y0, h, 'bowler', -1, 6, arms=((((x0 - hx - 9) / h * .55, .66), ((x0 - hx - 9) / h, (hy - 9 - y0) / h)), ((-.13, .60), (-.04, .50))))
        finish_(f)
        f.big(5, "HE'S IN" if t < late - .1 else 'WAIT...', 300, 220, WHITE if t < late - .1 else (1, .38, .32), delay=.1 if t < late - .1 else late - q[5][0])
    elif i == 6:
        late = cue(q, 6)
        k = eo(cl((t - q[6][0] + .22) / .5))
        g = ss((t - late + .1) / .4)
        f.view(1600, 4, mix(10.4, 12.2, ss(f.since(6) / 2.4)))
        paper(f, 5)
        with f.world() as p:
            p.lamp(1596, 8, 60 * g + 1, (1, .8, .3), .55 * g)
            x = mix(1680, 1612, k)
            with p.at(x, -12 + .8 * math.sin(t * 5), 10):                                                             # an open palm
                p.poly([(26, -16), (80, -20), (80, 18), (26, 13)], DEEP, edge=LINE, ew=1.0)
                p.poly([(18, -13), (30, -15), (30, 12), (18, 10)], '#dfeaff', edge=LINE, ew=1.0)
                p.disc(24, -8, 1.6, GOLD_, edge=LINE, ew=.4)
                palm = curve([(20, 8), (4, 10), (-10, 7.4), (-34, 7), (-37, 3.6), (-33, .6), (-15, .4), (-14, -1), (-34, -2.4), (-36.6, -5.6), (-32, -8.4), (-12, -7.6), (-4, -11.4), (20, -11)], 6)
                p.poly(palm, '#dfeaff', edge=LINE, ew=1.0)
                p.poly(palm, None, edge='#0a2a66', ew=.45)
                p.poly(curve([(8, 8), (-2, 14), (-9, 20.6), (-13, 19.6), (-10, 13), (-5, 6), (4, 2)], 6), '#dfeaff', edge='#0a2a66', ew=.7)
                p.line(curve([(-12, 3.8), (-24, 4.2), (-32, 3.8)], 5, False), '#8aa8d8', .5)
                p.line(curve([(2, 5), (6, -1), (4, -8)], 5, False), '#8aa8d8', .5)
            for n in range(6):                                                                                             # what it waits for
                v = (t * .7 + n / 6) % 1
                coin(p, 1590 + 6 * math.sin(n * 2.4), mix(56, 4, v * v), 4.6, t * 5 + n, g * (1 - cl(v * 5 - 4)))
        finish_(f, .5)
        f.big(6, 'PSST.' if t < late - .1 else 'A BRIBE', 310, 240, WHITE if t < late - .1 else (1, .80, .25), delay=.1 if t < late - .1 else late - q[6][0])
    elif i == 7:
        late = q[7][0] + .62 * (q[7][1] - q[7][0])
        v = 1 - ss((t - late + .1) / .55)
        f.view(1800, -1, mix(10.0, 10.6, f.k(7, 0, 1.4)) + .2 * f.since(7))
        f.shake(3 * v)
        paper(f, 5)
        with f.world() as p:
            p.lamp(1800, 22, 60, (1, .3, .25) if v > .5 else (.4, 1, .7), .28)
            gauge(p, 1800, 26, 27, .06 + .90 * v, t)
            for k in range(5):                                                                                                 # steam goes out of him
                u = (t * 1.4 + k / 5) % 1
                for s in (-1, 1):
                    p.disc(1800 + s * (9 + 17 * u), -12 + 8 * u, 1 + 4 * u, '#ffffff', (1 - v) * .5 * (1 - u))
            sag = (1 - v) * 1.0
            gent(p, 1800, -62 - 1.6 * sag, 58, 'bowler', 1, 0, arms=(((mix(.20, .13, sag), mix(.68, .58, sag)), (mix(.12, .15, sag), mix(.84, .42, sag))), ((mix(-.20, -.13, sag), mix(.68, .58, sag)), (mix(-.12, -.14, sag), mix(.84, .42, sag)))))
        finish_(f)
        f.big(7, 'PHEW', 300, 260, (.55, 1, .75), delay=late - q[7][0] + .15)
    elif i == 8:
        late = cue(q, 8)
        k = ss((t - late + .5) / .6)
        f.view(2003, 7, mix(10.4, 11.0, k))
        paper(f, 5)
        with f.world() as p:
            p.box(1955, -38, 2051, 61, '#dfeaff', .10, edge=PALE, ew=.5)
            gent(p, 2012, -34, 76, 'top', -1, 0, GIVE, scarf=RED)
            x = mix(1974, 2012, eo(k))                                                                                        # what he expects, on tracing paper
            p.box(x - 34, -39, x + 28, 62, '#ffffff', .10)
            gent(p, x, -34, 76, 'top', -1, 0, GIVE, fill='#ffffff', tone=GOLD_, a=mix(.62, .5, k), w=.02)
            word(p, 'WHAT HE EXPECTS', x - 3, 54.5, 6.2, GOLD_)
            if k > .95:
                p.lamp(2012, 10, 56, (1, .82, .3), .45)
        finish_(f, .4)
        f.big(8, 'IT FITS', 300, 240, (1, .80, .25), delay=late - q[8][0] + .15)
    elif i == 9:
        late = cue(q, 9)
        hit = late + .55
        k = cl((t - q[9][0] - .2) / (hit - q[9][0] - .2))
        calm = ss((t - hit) / .25)
        wide_ = ss((t - hit - .15) / .8)
        f.view(0, mix(46, 60, wide_), mix(12.4, 5.6, wide_))
        f.shake(11 * max(0, 1 - abs(t - hit) / .18))
        paper(f, 10)
        with f.world() as p:
            city(p, .35)
            if calm > 0:
                p.lamp(0, 49, 60 + 60 * wide_, (1, .8, .3), .5 * calm)
            tower(p, 0, 1, shake=1.0 * (1 - calm), t=t, tone=LINE)
            y = mix(112, 47.4, k ** 2)
            stone = [(-5.4, 6.2), (5.4, 6.2), (3.7, -6.2), (-3.7, -6.2)]
            p.poly([(u, y + v) for u, v in stone], p.shade(-5, y + 6, 5, y - 6, [(0, '#fff0a8'), (.5, GOLD_), (1, '#d98f12')]), edge='#ffffff', ew=.55)
            word(p, 'BRIBE', 0, y - 1.2, 3.1, DEEP)
            if k < 1:
                p.line([(0, y + 6), (0, 130)], LINE, .5)
        for n in range(3):
            f.burst(0, 47, hit + .03 * n, 26, 38, ('#ffe9a0', '#ffffff', GOLD_)[n], .7, .9, seed=n + 1, gravity=40, up=False)
        finish_(f, .5)
        if t > hit:
            f.big(9, 'IT HOLDS', 330, 220, (1, .80, .25), delay=hit - q[9][0] + .1)
    elif i == 10:
        late = q[10][0] + .32 * (q[10][1] - q[10][0])
        go = max(0., t - late)
        f.view(2200, 4, mix(9.8, 10.4, ss(f.since(10) / 1.5)))
        paper(f, 5)
        x = -22 + 26 * go + 34 * go * go
        with f.world() as p:
            p.line([(2130, -24), (2270, -24)], LINE, 1.0)
            for k in range(30):
                p.box(2131 + k * 5, -28, 2134 + k * 5, -25, None, edge=PALE, ew=.4)
            for n in range(3):                                                                                                    # line drawing of a train
                w = 2200 + x - 52 * n - (0 if n == 0 else 4)
                if n == 0:
                    p.box(w - 6, -16, w + 34, 2, DEEP, edge=LINE, ew=.9, r=3)
                    p.box(w - 16, -16, w - 5, 14, DEEP, edge=LINE, ew=.9)
                    p.box(w - 13.5, 2, w - 7.5, 10, '#ffe9a0', edge=LINE, ew=.6)
                    p.poly([(w + 23, 2), (w + 30, 2), (w + 31.4, 12), (w + 21.6, 12)], DEEP, edge=LINE, ew=.9)
                    p.disc(w + 8, 2.6, 4, DEEP, edge=LINE, ew=.8)
                    p.poly([(w + 34, -16), (w + 42, -23), (w + 30, -23)], DEEP, edge=LINE, ew=.8)
                    spots = ((-9, 5), (7, 6.6), (22, 6.6))
                else:
                    p.box(w - 24, -16, w + 24, 13, '#1a5cc0' if n == 1 else DEEP, edge=LINE, ew=.9, r=1.4)
                    p.box(w - 26, 13, w + 26, 15.6, DEEP, edge=LINE, ew=.7, r=1)
                    for k in range(3):
                        p.box(w - 20 + k * 14, -3, w - 9 + k * 14, 9, '#ffe9a0' if (n, k) == (1, 1) else '#0a2a66', edge=LINE, ew=.6)
                    if n == 1:
                        with p.clip([(w - 6, -3), (w + 5, -3), (w + 5, 9), (w - 6, 9)]):
                            gent(p, w - .6, -20.5, 30, 'top', 1, 0, w=.022, scarf=RED)
                    spots = ((-15, 5), (15, 5))
                for sx, r_ in spots:
                    p.disc(w + sx, -23.4 + r_ * .9, r_, DEEP, edge=LINE, ew=.8)
                    for k in range(3):
                        u = -x / r_ + k * 1.05
                        p.line([(w + sx - r_ * math.cos(u), -23.4 + r_ * .9 - r_ * math.sin(u)), (w + sx + r_ * math.cos(u), -23.4 + r_ * .9 + r_ * math.sin(u))], LINE, .5)
            gent(p, 2168, -24, 40, 'bowler', 1, 0, arms=(((.17, .64), (.32, .62 + .02 * math.sin(t * 9))), ((-.12, .60), (-.11, .44))))                      # he still holds the paper
            p.box(2179.5, -1, 2190, 7, '#f4f8ff', edge=RED, ew=.6)
            word(p, 'DEED', 2184.7, 1.0, 4.4, RED)
            for n in range(7):
                v = (t * .8 + n / 7) % 1
                coin(p, 2200 + x - 60 - 30 * v, -8 + 12 * math.sin(math.pi * v), 1.9, t * 8 + n, cl(go * 3) * (1 - v))
        f.puffs(2200 + x + 26, 14, 26, 38, 10, 6, '#ffffff', .30, .5, drift=-34 - 20 * go, seed=3)
        finish_(f)
        f.big(10, 'PAID' if t < late else 'GONE', 310, 250, (1, .80, .25) if t < late else WHITE, delay=0 if t < late else late - q[10][0] + .05)
    elif i == 11:
        late = cue(q, 11)
        k = ss((t - late + .3) / .6)
        if k < .02:
            f.view(2600, 6, mix(10.6, 11.6, f.k(11, 0, 1.4)))
            paper(f, 5)
            with f.world() as p:
                p.lamp(2604, 12, 50, (.8, .9, 1), .35)
                gent(p, 2628, -34, 70, 'kepi', -1, 0, arms=(((.17, .60), (.10, .72)), ((-.10, .58), (.06, .46))), head=-8 + 4 * math.sin(t * 1.5))
                p.box(2556, -36, 2652, -8, DEEP, edge=LINE, ew=.9)                                                       # the police desk, and nobody comes
                p.box(2552, -8, 2656, -4, '#1a5cc0', edge=LINE, ew=.8)
                word(p, 'POLICE', 2604, -29, 17, PALE)
                p.poly(curve([(2572, -4), (2574, 4), (2580, 7), (2592, 7), (2598, 4), (2600, -4)], 6), DEEP, edge=LINE, ew=.9)            # a telephone that stays quiet
                p.disc(2586, 1.4, 4, None, edge=LINE, ew=.7)
                p.line(curve([(2571, 12), (2574, 10), (2586, 12.4), (2598, 10), (2601, 12)], 6, False), LINE, 3.0)
                for m in range(3):                                                                                                       # a web grows on it
                    p.line([(2571 - 4 * m, 12 - 5.4 * m), (2566 - 2 * m, 4 - 4 * m)], PALE, .35)
            finish_(f)
            f.big(11, 'SILENCE', 300, 235, WHITE, delay=.1)
        else:
            f.view(2400, mix(12, 7, k), mix(9.6, 11.2, k))
            paper(f, 5)
            with f.world() as p:
                p.lamp(2414, -6, 50, (1, .8, .35), .35)
                p.box(2372, -30, 2390, -16, DEEP, edge=LINE, ew=.8)
                gent(p, 2381, -30, 54, 'bowler', 1, 12, sit=True, arms=(((.18, .60), (.12, .80 + .01 * math.sin(t * 5))), ((-.02, .56), (.06, .74))), head=-22)
                cage(p, 2400, 1, t)
                size_line(p, (2407, 21), (2422, 21), '', 4, 1, GOLD_)
                word(p, 'OPEN', 2414.5, 24.5, 6.6, GOLD_)
            finish_(f, .45)
            f.big(11, 'LOCKED BY SHAME', 300, 175, (1, .38, .32), delay=late - q[11][0])
    elif i == 12:
        late = cue(q, 12)
        k = cl((t - q[12][0] - .15) / 1.3)
        f.view(mix(0, 92, ss(k)), mix(136, 128, ss(k)), mix(3.0, 2.72, ss(k)))
        paper(f, 20)
        with f.world() as p:
            city(p, .4)
            tower(p, 0, 1, .55)
            tower(p, 176, eo(k), 1)
            if k < 1:
                y = 304 * eo(k)
                p.line([(176 - 70, y), (176 + 70, y)], GOLD_, 1.6)
                p.lamp(176, y, 60, (1, .85, .4), .6)
            red_stamp(p, 0, 92, 104, 'SOLD', 38, 1, -10)
            red_stamp(p, 176, 86, 118, 'FOR SALE', 34, cl((t - late - .12) / .2), 8, GOLD_)
            gent(p, mix(250, 88, ss((t - q[12][0]) / 1.5)), -5, 128, 'top', -1, 2, arms=(((.17, .62), (.27, .52)), ((-.14, .62), (-.18, .46))), step=math.sin(t * 7) * (1 - ss((t - q[12][0] - 1.2) / .3)), scarf=RED)
        finish_(f)
        f.big(12, 'TAKE TWO', 330, 220, WHITE, delay=late - q[12][0] - .1)
    elif i == 13:
        late = q[13][0] + .60 * (q[13][1] - q[13][0])
        b = max(0., t - late)
        f.view(0, 118, 3.3 - .25 * ss(b / .6))
        f.shake(12 * max(0, 1 - b / .4) if b > 0 else 0)
        paper(f, 20)
        with f.world() as p:
            city(p, .4)
            if b > 0:
                p.lamp(0, 120, 210, (1, .95, .8), .5 * max(0, 1 - b / .7))
            tower(p, 14, 1, 1 - .75 * cl(b - .5), burst=b * .95)
            gent(p, -106, -5, 128, 'bowler', 1, 4, arms=(((.17, .74), (.15, .90)), ((-.16, .62), (-.05, .56))))
            if b > 0:
                for k in range(5):
                    r = 40 + 250 * ((b * 1.0 + k * .17) % 1)
                    p.line([(-84 + r * math.cos(v), 112 + r * math.sin(v)) for v in np.linspace(-.62, .62, 18)], '#ffffff', 4.5 * (1 - r / 300) + .5, max(0, 1 - r / 280))
        finish_(f, .5)
        if b > 0:
            f.big(13, 'HE TALKED', 330, 215, WHITE, delay=late - q[13][0])
    else:
        late = cue(q, 14)
        k = cl((t - late + .05) / 1.0)
        f.view(mix(2398, 2408, ss(k)), 8, mix(11.4, 9.9, ss(k)))
        f.shake(4 * max(0, 1 - abs(t - late) / .2))
        paper(f, 5)
        with f.world() as p:
            p.lamp(2424, 0, 60, (1, .85, .45), .45 * ss(k * 2))
            if k > 0:
                crowd_out(p, t, k)
            cage(p, 2400, .1 + .9 * ss(k * 3), t)
            gent(p, 2388, -30, 54, 'bowler', 1, 0, arms=(((.18, .70), (.17, .87)), ((-.18, .70), (-.17, .87))) if k > 0 else (((.13, .60), (.12, .44)), ((-.12, .60), (-.11, .44))))
            if k > 0:
                waves(p, 2396, 18, t, 5, '#ffffff', .7, 46)
        finish_(f, .45)
        f.big(14, 'SAY IT', 300, 260, WHITE, delay=late - q[14][0])


def cover(f):
    f.t = .8
    f.view(5, 90, 5.5, 1230)
    paper(f, 10)
    with f.world() as p:
        city(p, .4)
        p.lamp(0, 52, 95, (1, .8, .3), .75)
        tower(p)
        stone = [(-21, 22), (21, 22), (14.4, -22), (-14.4, -22)]
        y = 49
        p.poly([(u + 1.4, y + v - 1.4) for u, v in stone], '#001238', .6)
        p.poly([(u, y + v) for u, v in stone], p.shade(-14, y + 16, 14, y - 16, [(0, '#fff3b8'), (.5, GOLD_), (1, '#d98f12')]), edge='#ffffff', ew=1.2)
        word(p, 'BRIBE', 0, y - 4.4, 13.0, DEEP)
        gent(p, 78, -5, 104, 'top', -1, 0, SHH, scarf=RED, w=.014)
    finish_(f, .4)
    f.s.text('SOLD', 540, 370, 270, (1, .38, .32), outline=.07, fit=960)
    f.s.text('FOR SCRAP', 540, 590, 215, WHITE, outline=.07, fit=960)


def sound(m):
    q, at = m.q, m.at
    m.score('lounge', energy=1.)
    scratch = lambda t, d=.25, g=.5: m.fx(m.rush(d, 2600, 9000), t, g)
    clink = lambda t, g=.35, k=0: m.fx(m.ping(88 + (k * 5) % 9, .5), t, g, (k % 3 - 1) * .5)
    m.fx(m.knock(75), .02, 1.)
    m.fx(m.boom(1.8, 44), .02, .9)
    for k in range(4):
        scratch(.4 + .5 * k, .18, .3)
    late = cue(q, 1)
    m.fx(m.whoosh(.4, 400, 3500), at(1) - .12, .4)
    for k in range(12):
        clink(late - .1 + .1 * k, .32, k)
    late = cue(q, 2)
    m.fx(m.groan(1.2, 100, 74), at(2) + .1, .6)
    scratch(late - .35, .3, .8)
    scratch(late - .02, .3, .8)
    m.fx(m.clank(180), late + .25, .7)
    for k in range(int((q[3][1] - at(3)) * 11)):                                      # typing
        m.fx(m.tick(1300 + 90 * (k * 7 % 5)), at(3) + .08 + k / 11, .5, (k % 5 - 2) * .2)
    m.fx(m.bell(.9, 1760), cue(q, 3) - .05, .5)
    m.fx(m.crowd(1.6), at(4), .6)
    late = cue(q, 4)
    m.fx(m.rush(.8, 3000, 10000), late + .3, .5)
    m.fx(m.boom(1.6, 40), late + .25, .6)
    m.fx(m.whoosh(.5, 300, 2600), at(5) - .1, .4)
    late = cue(q, 5)
    for k in range(7):
        m.fx(m.tick(2500), late + .05 + .09 * k, .35, .2)
    m.fx(m.groan(.8, 260, 200), late + .1, .5)
    late = cue(q, 6)
    m.fx(m.whoosh(.6, 200, 2000), at(6) + .1, .6, .5)
    m.fx(m.rush(.3, 3500, 10000), at(6) + .25, .5)
    for k in range(9):
        clink(late + .02 + .12 * k, .45, k)
    m.fx(m.boom(1.8, 40), late, .7)
    late = q[7][0] + .62 * (q[7][1] - q[7][0])
    m.fx(m.alarm(max(.4, late - at(7)), 520), at(7), .6)
    m.fx(m.rush(1.0, 600, 5000), late, .8)
    m.fx(m.whoosh(.7, 300, 3000, False), late, .5)
    m.fx(m.whoosh(.6, 400, 4000), cue(q, 8) - .5, .5, -.4)
    m.fx(m.knock(210), cue(q, 8) + .08, .9)
    m.fx(m.bell(1.4, 988), cue(q, 8) + .12, .5)
    hit = cue(q, 9) + .55
    m.fx(m.groan(max(.6, hit - at(9)), 84, 60), at(9), .9)
    for k in range(6):
        m.fx(m.clank(260 + 40 * (k * 3 % 5)), at(9) + .15 * k, .25, (-1) ** k * .5)
    m.fx(m.clank(130), hit, 1.)
    m.fx(m.boom(2.4, 36), hit, 1.)
    m.fx(m.bell(2., 784), hit + .05, .6)
    late = q[10][0] + .32 * (q[10][1] - q[10][0])
    m.fx(m.knock(130), at(10) + .1, .7)
    m.fx(m.horn(1.0, 294), late, .7)
    for k in range(9):
        m.fx(m.rush(.13, 300, 2400), late + .1 + .20 * k * (1 - .035 * k), .8, k * .1)
    late = cue(q, 11)
    m.fx(m.boom(2.6, 32), at(11) + .02, .7)
    m.fx(m.tick(900), at(11) + .5, .4)
    m.fx(m.tick(800), at(11) + 1.0, .4)
    m.fx(m.clank(150), late, .9)
    m.fx(m.groan(1.0, 130, 95), late + .1, .5)
    for k in range(9):
        scratch(at(12) + .15 + .14 * k, .1, .5)
    m.fx(m.whoosh(1.2, 250, 3000), at(12) + .1, .4)
    m.fx(m.knock(80), cue(q, 12) + .28, 1.)
    late = q[13][0] + .60 * (q[13][1] - q[13][0])
    m.fx(m.crack(), late, 1.)
    m.fx(m.explosion(2.2), late, .5)
    for k in range(12):
        m.fx(m.clank(300 + 70 * (k * 5 % 7)), late + .15 + .11 * k, .35, (k % 5 - 2) * .35)
    late = cue(q, 14)
    m.fx(m.clank(330), late, .8)
    m.fx(m.whoosh(.9, 300, 4500), late, .7)
    for k in range(4):
        m.fx(m.ping((69, 73, 76, 81)[k], 1.4), late + .1 * k, .4, k * .3 - .4)
    m.fx(m.crowd(1.4), late + .1, .5)
    m.fx(m.boom(1.6, 40), at(15), .5)
    m.fx(m.rush(.7, 3200, 10000), cue(q, 15) - .1, .5)
