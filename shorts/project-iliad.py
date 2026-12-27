"""A parcel on a craft table, cut open: a slide leads in, a siege leads out. Seen from above.

Units are inches of the model. x to the right, y away from us, z up; P() folds them into the picture.
"""
import functools
import math

import cv2
import numpy as np

from studio.cut import C, H, Art, cl, eo, mix, ss
from studio.mind import curve, figure, mix_hex

ID = 'project-iliad'
TOPIC = 'Cancellation built as an obstacle course'
KIND = 'everyday trap'
OBJECT = 'a parcel with a siege maze inside'
TITLE = 'The Cancel Process Amazon Named After a War Epic'
ABOUT = ('Joining took one or two clicks. Leaving was "labyrinthine", said the US Federal Trade Commission, and the process carried the name Iliad, after the epic of the Trojan War. '
         'Amazon settled the case in September 2025 for 2.5 billion dollars; the allegations were never decided by a court, and the pages we read do not say that Amazon admitted anything. '
         'The walls and gates in the picture stand for obstacles. They are not a count of pages or clicks.')
TAGS = ['Dark Psychology', 'Dark Patterns', 'Subscription Trap', 'Consumer Rights', 'Amazon Prime']
SOURCES = [
    ('Amazon named the process "Iliad", after the epic of the Trojan War; the FTC calls it labyrinthine; joining took one or two clicks (complaint, 2023)', 'https://www.ftc.gov/system/files/ftc_gov/pdf/amazon-rosca-public-redacted-complaint-to_be_filed.pdf'),
    ('First find the way out, then pages that offer a lower price, switching off auto-renewal, or not leaving; its primary purpose was to stop people, says the FTC', 'https://www.ftc.gov/news-events/news/press-releases/2023/06/ftc-takes-action-against-amazon-enrolling-consumers-amazon-prime-without-consent-sabotaging-their'),
    ('2.5 billion dollar settlement; cancelling must be easy and use the same method as signing up', 'https://www.ftc.gov/news-events/news/press-releases/2025/09/ftc-secures-historic-25-billion-settlement-against-amazon'),
]
LINES = [
    ('*Amazon* named its cancel process|after a *war epic.*', None, .24),
    ('The *Iliad.*|Homer, and the ten-year siege of *Troy.*', None, .28),
    ('Getting *in,* said the *FTC,*|took one click. Maybe two.', None, .24),
    ('Its word for the way *out?*|*Labyrinthine.*', None, .34),
    ('First, you had to *find* the gate.', None, .16),
    ('Then... stay for *less?*', None, .14),
    ('Or only stop the *auto-renewal?*', None, .14),
    ("Or simply... *don't go?*", None, .30),
    ('The main point, the *FTC* alleged,|was to *stop* you.', None, .34),
    ('In 2025, Amazon settled.|For *two and a half billion dollars.*', 'In twenty twenty-five, Amazon settled. For two and a half billion dollars.', .40),
    ('Now the exit has to be *easy,*|and work the way you came *in.*', None, .30),
    ('So before any *free trial,*|look for the way *out.*', None, .22),
    ('Set an alarm,|two days before it *renews.*', None, .28),
    ('And listen closely.|Some traps tell you their *name.*', None, .10),
]
KX, SY, CZ = .14, .74, .67
NAVY, YELLOW, PAPER = '#1c2c66', '#ffd21f', '#fbf6ea'
TOP, FACE, SIDE, FLUTE = '#ecc48d', '#cf9a5e', '#a87340', '#84552a'
LONG, WIDE_, TALL = 72., 40., 12.                                           # the parcel
ROWS = [(16., 5.0, (27.5, 32.5)), (27., 5.4, (6.5, 11.5)), (38., 5.8, (24., 29.)), (49., 6.2, (10., 15.)), (60., 6.6, (29.5, 34.5))]
EXIT = (16.5, 22.5)


def P(x, y, z=0.):
    return x + KX * y, SY * y + CZ * z


def quad(p, pts, colour, a=1., edge=None, ew=.12):
    p.poly([P(*q) for q in pts], colour, a, edge=edge, ew=ew)


def beat(t, fps=12):
    """Figures move like stop motion, twelve pictures a second."""
    return math.floor(t * fps) / fps


# --- cardboard ----------------------------------------------------------------------------
def flutes(p, a, b, c, d, n):
    """The cut edge of corrugated board: two liners and the wave between them. a-b is one liner, d-c the other."""
    p.poly([a, b, c, d], '#f0cf9d', edge=FLUTE, ew=.07)
    pts = []
    for k in range(2 * n + 1):
        u = k / (2 * n)
        q, r = (mix(a[0], b[0], u), mix(a[1], b[1], u)), (mix(d[0], c[0], u), mix(d[1], c[1], u))
        v = .16 if k % 2 else .84
        pts.append((mix(q[0], r[0], v), mix(q[1], r[1], v)))
    p.line(pts, FLUTE, .085)


def ribs(p, pts, x0, x1, step=.62, a=.10, up=(0, CZ * 14)):
    with p.clip(pts):
        for x in np.arange(x0, x1, step):
            y = min(q[1] for q in pts)
            p.line([(x, y - 1), (x + up[0], y + up[1])], '#5a3414', .10, a)


def block(p, x0, y0, x1, y1, z0, z1, face=FACE, side=SIDE, top=TOP, edge='#6b4320', ew=.10):
    """A solid box: front, right side and top."""
    quad(p, [(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)], side, edge=edge, ew=ew)
    quad(p, [(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], top, edge=edge, ew=ew)
    quad(p, [(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)], face, edge=edge, ew=ew)


def crown(x0, x1, h, merlon=1.7, gap=1.25, drop=1.0):
    """The outline of a battlement from left to right."""
    n = max(1, int(round((x1 - x0 + gap) / (merlon + gap))))
    m = (x1 - x0 - gap * (n - 1)) / n
    pts = []
    for k in range(n):
        a = x0 + k * (m + gap)
        pts += [(a, h - drop), (a, h), (a + m, h), (a + m, h - drop)]
    return pts[1:-1]


def arch(x0, x1, h, n=12):
    r, m = (x1 - x0) / 2, (x0 + x1) / 2
    return [(x0, 0)] + [(m + r * math.cos(u), h - r * .8 + r * .8 * math.sin(u)) for u in np.linspace(math.pi, 0, n)] + [(x1, 0)]


def rampart(p, y, x0, x1, h, gates=(), th=1.1, k=1., crest=True, shadow=True):
    """A cardboard wall across the parcel, with arched holes one can see through. k folds it down."""
    h_ = h * k
    if shadow:
        quad(p, [(x0, y, 0), (x1, y, 0), (x1 + .30 * h_, y - .62 * h_, 0), (x0 + .30 * h_, y - .62 * h_, 0)], '#3a2550', .20)
    line = crown(x0, x1, h_, drop=1.0 * k) if crest else [(x0, h_), (x1, h_)]
    for a, b in zip(line, line[1:]):                                          # thickness of the crest
        if abs(a[1] - b[1]) < 1e-6:
            flutes(p, P(a[0], y, a[1]), P(b[0], y, b[1]), P(b[0], y + th, b[1]), P(a[0], y + th, a[1]), max(1, int(abs(b[0] - a[0]) * 1.6)))
        elif a[1] > b[1]:
            quad(p, [(a[0], y, b[1]), (a[0], y + th, b[1]), (a[0], y + th, a[1]), (a[0], y, a[1])], SIDE, edge='#6b4320', ew=.06)
    quad(p, [(x1, y, 0), (x1, y + th, 0), (x1, y + th, h_), (x1, y, h_)], SIDE)
    for g0, g1, gh in gates:
        gh *= k
        quad(p, [(g0, y, 0), (g0, y + th, 0), (g0, y + th, gh * .72), (g0, y, gh * .72)], '#8d5c30')
        with p.clip([P(a, y, b) for a, b in arch(g0, g1, gh)]):
            top = [(a, b) for a, b in arch(g0, g1, gh)[1:-1]]
            for (a, b), (c, d) in zip(top, top[1:]):
                quad(p, [(a, y, b), (c, y, d), (c, y + th, d), (a, y + th, b)], '#7a4d26')
    c = p.c
    c.save()
    c.new_path()
    for q in [(x0, 0)] + line + [(x1, 0)]:
        c.line_to(*P(q[0], y, q[1]))
    c.close_path()
    for g in gates:
        pts = arch(g[0], g[1], g[2] * k)
        c.move_to(*P(pts[0][0], y, pts[0][1]))
        for q in pts[1:]:
            c.line_to(*P(q[0], y, q[1]))
        c.close_path()
    c.set_fill_rule(C.FILL_RULE_EVEN_ODD)
    a, b = P(0, y, h_), P(0, y, 0)
    c.set_source(p.shade(0, a[1], 0, b[1], [(0, '#dca96d'), (.55, FACE), (1, '#b9824a')]))
    c.fill_preserve()
    c.clip()
    for x in np.arange(x0, x1, .55):                                          # the wave shows through the liner
        q = P(x, y, 0)
        p.line([q, (q[0], q[1] + CZ * h_)], '#6b4320', .09, .16)
    c.restore()
    p.line([P(q[0], y, q[1]) for q in line], '#fbe3b8', .13, .9)
    for g in gates:                                                           # reinforced with yellow tape
        p.line([P(q[0], y, q[1]) for q in arch(g[0], g[1], g[2] * k)], YELLOW, .34)
        p.line([P(q[0], y, q[1]) for q in arch(g[0] - .2, g[1] + .2, g[2] * k + .2)], '#9a7a10', .06)


def partition(p, x, y0, y1, h, th=.8, k=1.):
    h *= k
    quad(p, [(x + th, y0, 0), (x + th, y1, 0), (x + th + .30 * h, y1 - .62 * h, 0), (x + th + .30 * h, y0 - .62 * h, 0)], '#3a2550', .18)
    quad(p, [(x + th, y0, 0), (x + th, y1, 0), (x + th, y1, h), (x + th, y0, h)], SIDE, edge='#6b4320', ew=.06)
    flutes(p, P(x, y0, h), P(x, y1, h), P(x + th, y1, h), P(x + th, y0, h), int((y1 - y0) * 1.1))
    quad(p, [(x, y0, 0), (x + th, y0, 0), (x + th, y0, h), (x, y0, h)], FACE, edge='#6b4320', ew=.06)


def tube(p, x, y, r, h, band=NAVY, k=1.):
    """A tower from the inside of a paper roll."""
    h *= k
    bx, by = P(x, y)
    tx, ty = P(x, y, h)
    p.poly([(bx - r * .7, by - r * .5), (bx + r, by), (bx + r + .45 * h, by - .46 * h), (bx - r * .4 + .45 * h, by - .46 * h - r * .7)], '#3a2550', .18)
    g = p.shade(bx - r, 0, bx + r, 0, [(0, '#e9bd83'), (.25, '#f3cf9c'), (.6, '#c08a50'), (1, '#8d5c30')])
    low = [(bx + r * math.cos(u), by + r * SY * math.sin(u)) for u in np.linspace(math.pi, 2 * math.pi, 24)]
    body = low + [(tx + r, ty), (tx - r, ty)]
    p.poly(body, g, edge='#6b4320', ew=.08)
    with p.clip(body):
        for z in np.arange(-r * 2, h + r, 2.6):                               # the spiral seam
            p.line([(bx - r + 2 * r * u, by + CZ * z + 1.5 * u - r * SY * .8 * math.sin(math.pi * u)) for u in np.linspace(0, 1, 14)], '#6b4320', .10, .55)
        if band:
            q = [(bx + r * math.cos(u), by + CZ * h * .62 + r * SY * math.sin(u)) for u in np.linspace(math.pi, 2 * math.pi, 24)]
            p.line(q, band, .95)
            p.line([(a, b + .62) for a, b in q], YELLOW, .16)
            p.line([(a, b - .62) for a, b in q], YELLOW, .16)
    n = 9
    teeth = [2 * math.pi * (m + .5) / n for m in range(n)]
    def tooth(u):
        a, b = u - .22, u + .22
        q = [(tx + r * math.cos(v), ty + r * SY * math.sin(v)) for v in (a, u, b)]
        shade_ = mix_hex('#8d5c30', '#f3cf9c', .5 - .5 * math.cos(u - .6 + math.pi) if math.sin(u) < 0 else .25)
        p.poly(q + [(a_, b_ + .75) for a_, b_ in q[::-1]], shade_, edge='#6b4320', ew=.06)
    for u in teeth:
        if math.sin(u) >= 0:
            tooth(u)
    p.disc(tx, ty, r, '#f0cf9d', edge='#6b4320', ew=.08, squash=SY)
    p.disc(tx, ty, r * .82, '#5a3414', squash=SY)
    p.disc(tx + r * .1, ty - r * .15, r * .62, '#40240c', squash=SY)
    for u in teeth:
        if math.sin(u) < 0:
            tooth(u)


def hoplite(p, x, y, h=4.6, turn=0., face=1, shield=YELLOW, raised=0., z=0., white=0.):
    """A paper soldier with a crested helmet, cut out with a white border and glued to a stand."""
    bx, by = P(x, y, z)
    p.disc(bx + .5, by - .15, h * .30, '#3a2550', .22, squash=.45)
    with p.at(bx, by, turn, h, sx=h * face):
        parts = [('l', [(-.07, .46), (-.13, .04)], .11), ('l', [(.07, .46), (.12, .04)], .11), ('p', [(-.15, .78), (.15, .78), (.19, .38), (-.19, .38)], 0),
                 ('d', (0, .88), .10), ('l', [(-.17, .86), (-.15, 1.0), (-.03, 1.09), (.10, 1.07)], .10)]
        for grow, dark in ((.065, False), (0, True)):
            for n, (kind, q, w) in enumerate(parts):
                tone = PAPER if not dark else YELLOW if n == 4 else '#e8b98c' if n < 2 else NAVY
                if kind == 'l':
                    p.line(q, tone, w + 2 * grow)
                elif kind == 'p':
                    p.poly(q, tone, edge=tone if not dark else None, ew=2 * grow)
                else:
                    p.disc(*q, w + grow, tone)
        for u in (-.12, -.04, .04, .12):                                       # skirt of leather strips
            p.line([(u, .48), (u * 1.3, .39)], YELLOW, .02)
        p.poly([(.03, .93), (.11, .93), (.11, .80), (.075, .80), (.075, .88), (.03, .88)], YELLOW)
        p.line([(.27, .02 + .1 * raised), (.27, 1.32 + .1 * raised)], '#e9d2a0', .026)      # a toothpick for a spear
        if white:                                                              # they have given up
            w = [(.28 + .62 * u, 1.30 + .1 * raised + .05 * math.sin(white * 9 - u * 6) * u) for u in np.linspace(0, 1, 7)]
            p.poly(w + [(a_, b_ - .40) for a_, b_ in w[::-1]], '#ffffff', edge=NAVY, ew=.02)
        else:
            p.poly([(.235, 1.30 + .1 * raised), (.305, 1.30 + .1 * raised), (.27, 1.42 + .1 * raised)], '#fff')
        p.line([(.10, .70), (.27, .62)], '#e8b98c', .06)
        p.disc(-.05, .60, .205, PAPER)
        p.disc(-.05, .60, .175, shield)
        p.disc(-.05, .60, .125, None, edge=NAVY, ew=.03)
        for u in np.linspace(0, math.pi, 4, endpoint=False):                   # a plain star
            p.line([(-.05 - .078 * math.cos(u), .60 - .078 * math.sin(u)), (-.05 + .078 * math.cos(u), .60 + .078 * math.sin(u))], NAVY, .022)
        p.disc(-.05, .60, .034, NAVY)


# --- the table --------------------------------------------------------------------------------
@functools.lru_cache(None)
def table():
    """A craft table in the morning: mat, tools, sun through a window."""
    def paint(p):
        r = np.random.default_rng(4)
        for n, x in enumerate(np.arange(-70, 165, 13)):                        # pale maple boards
            v = .975 + .05 * r.random()
            p.box(x, -80, x + 13, 150, (.965 * v, .905 * v, .80 * v))
            for m in range(7):                                                 # long, quiet grain
                a = x + 1.2 + 1.65 * m + .3 * r.normal()
                p.line(curve([(a, -80), (a + .5 * r.normal(), -20), (a + .5 * r.normal(), 40), (a + .5 * r.normal(), 100), (a, 150)], 8, False), '#e2cb9f', .22, .55)
            p.line([(x, -80), (x, 150)], '#c9ae7c', .14)
        mat = [P(-13, -16), P(56, -16), P(56, 92), P(-13, 92)]                    # cutting mat
        p.poly([(a + 1.3, b - 1.6) for a, b in mat], '#4a5a7a', .35)
        p.poly(mat, p.shade(0, 70, 30, -12, [(0, '#3454a8'), (1, '#24397f')]), edge='#16245a', ew=.4)
        with p.clip(mat):
            for n, x in enumerate(range(-12, 56, 2)):
                p.line([P(x, -15), P(x, 91)], '#9fb8f0' if n % 5 else YELLOW, .06 if n % 5 else .12, .42 if n % 5 else .7)
            for n, y in enumerate(range(-14, 92, 2)):
                p.line([P(-12, y), P(55, y)], '#9fb8f0' if n % 5 else YELLOW, .06 if n % 5 else .12, .42 if n % 5 else .7)
        for a in range(7):                                                      # the window on the table
            for b in (0, 1):
                x, y = -52 + 34 * a, (38 if a < 3 else -14) + 46 * b
                p.poly([(x, y), (x + 30, y + 7), (x + 48, y + 47), (x + 18, y + 40)], '#fffdf0', .55)
        # shadow of the parcel
        p.poly([P(0, 0), P(40, 0), P(58, -13), P(60, 66), P(42, 73)], '#10204a', .34)
        # tools
        tape_roll(p, 45, -24, 8.5)
        pencil(p, (-9, -27), (22, -20.5), 1.15, YELLOW)
        scissors(p, 12, -36, -28, 1.25)
        ruler(p, 60, -2, 88)
        for x, y, w, d, h in ((74, 58, 16, 10, 9), (92, 62, 13, 9, 14), (77, 60, 10, 7, 0), (112, 62, 20, 10, 8), (136, 58, 12, 10, 16)):      # parcels waiting at the back
            if h:
                a, b = P(x, y)
                p.poly([(a, b), (a + w, b), (a + w + h * .7, b - h * .6), (a + w + h * .7 + 1, b + d * .5)], '#10204a', .26)
                block(p, x, y, x + w, y + d, 0, h)
                m = x + w * .42
                quad(p, [(m, y, 0), (m + 2.2, y, 0), (m + 2.2, y, h), (m, y, h)], YELLOW, edge='#b88c00', ew=.06)
                quad(p, [(m, y, h), (m + 2.2, y, h), (m + 2.2, y + d, h), (m, y + d, h)], '#ffe060')
                a, b = P(x + w * .68, y, h * .3)
                p.box(a, b, a + w * .24, b + h * .26, PAPER, edge='#b9ad92', ew=.06)
        for x, y, r_ in ((134, 36, 7.0),):                                      # a mug of coffee
            p.poly([(x - r_, y - 2), (x + r_ * .6, y - r_ * .8), (x + r_ * 2.2, y - r_ * 1.6), (x + r_ * 1.4, y + .2)], '#10204a', .28)
            p.line(curve([(x + r_ * .8, y + 3.4), (x + r_ * 1.5, y + 3.8), (x + r_ * 1.5, y - .6), (x + r_ * .8, y - .8)], 8, False), NAVY, 1.5)
            for k in range(20):
                p.disc(x, y - 3 + .38 * k, r_ * (.88 + .006 * k), mix_hex('#16245a', '#2f4aa0', k / 19), squash=.72)
            p.disc(x, y + 4.7, r_, '#fbf6ea', squash=.72)
            p.disc(x, y + 4.5, r_ * .88, '#4a2410', squash=.72)
            p.disc(x - 1.5, y + 5.2, r_ * .5, '#6b3a1c', .8, squash=.6)
        pencil(p, (70, 13), (99, 8.5), 1.1, '#3c5cb8')
        pencil(p, (108, 9), (139, 14), 1.1, YELLOW)
        for x, y, u in ((48, 74, .3), (-4, 80, 1.1), (74, 40, .5), (99, 44, 1.4), (101, 20, 2.2), (124, 14, .2), (72, 22, 1.), (52, -12, 2.0), (-9, 40, .7), (-10, 12, 2.4), (30, -13, .4), (6, -13, 1.5)):      # snippets
            p.poly([(x + 1.6 * math.cos(u + v) * w, y + 1.1 * math.sin(u + v) * w) for v, w in ((0, 1), (1.7, .8), (3.2, 1.1), (4.8, .7))], '#d9a869', edge=FLUTE, ew=.08)
    return Art(-70, -80, 165, 150, 14, paint, grain=.010)


def tape_roll(p, x, y, r):
    p.disc(x + 1.6, y - 2.0, r * 1.03, '#1a2a5a', .30, squash=.8)
    for k in range(12):
        p.disc(x, y + k * .16, r, mix_hex('#c79a00', '#ffd21f', k / 11), squash=.78)
    p.disc(x, y + 1.9, r, '#ffe060', edge='#b88c00', ew=.12, squash=.78)
    for q in np.linspace(.62, .97, 7):
        p.disc(x, y + 1.9, r * q, None, edge='#d9a800', ew=.07, squash=.78)
    p.disc(x, y + 1.9, r * .58, '#d6a569', edge=FLUTE, ew=.14, squash=.78)
    p.disc(x, y + 1.6, r * .50, '#24397f', squash=.78)


def pencil(p, a, b, w, tone):
    (x0, y0), (x1, y1) = a, b
    n = math.hypot(x1 - x0, y1 - y0)
    with p.at(x0, y0, math.degrees(math.atan2(y1 - y0, x1 - x0))):
        p.box(.8, -w - 1.0, n - 1, w - 1.2, '#1a2a5a', .28)
        p.box(0, -w, 2.6, w, '#e88a8a', r=.6)
        p.box(2.2, -w, 4.2, w, '#c9d2d8')
        for q in (2.7, 3.2, 3.7):
            p.line([(q, -w), (q, w)], '#7d8a92', .12)
        p.box(4.2, -w, n - 4, w, tone)
        p.box(4.2, w * .3, n - 4, w, '#ffe780')
        p.box(4.2, -w, n - 4, -w * .4, '#d9a800')
        p.poly([(n - 4, -w), (n, 0), (n - 4, w)], '#ecc48d')
        p.poly([(n - 1.3, -w * .32), (n, 0), (n - 1.3, w * .32)], NAVY)


def scissors(p, x, y, turn, s):
    with p.at(x, y, turn, s):
        for q in (1, -1):
            p.line([(1.2, -1.2), (19, -1.2 + q * .2)], '#1a2a5a', 2.0, .16)
        for q in (1, -1):
            p.poly([(0, .3 * q), (17, 2.2 * q), (18.4, 1.5 * q), (1, -1.0 * q)], p.shade(0, 2, 0, -2, [(0, '#f4f8fa'), (1, '#a9b8c2')]), edge='#6d7d88', ew=.12)
            p.disc(-5.6, -3.2 * q, 3.3, None, edge=NAVY, ew=1.5, squash=.8)
            p.line([(-3, -2.0 * q), (1, .2 * q)], NAVY, 1.7)
        p.disc(1.2, 0, .6, '#dfe7ea', edge='#6d7d88', ew=.15)


def ruler(p, x, y0, y1):
    p.box(x + .9, y0 - 1.2, x + 7.2, y1 - 1.2, '#4a5a7a', .28)
    p.box(x, y0, x + 6, y1, '#fff3c0', edge='#c7a94a', ew=.12)
    for n, y in enumerate(np.arange(y0 + 1, y1 - .5, 1.)):
        p.line([(x, y), (x + (2.4 if n % 5 == 0 else 1.3), y)], NAVY, .12)


# --- the parcel ---------------------------------------------------------------------------------
@functools.lru_cache(None)
def shell():
    """Floor, left wall, back wall with the exit, and the flaps folded outwards."""
    def paint(p):
        # back flap, folded away from us
        quad(p, [(0, LONG, TALL), (WIDE_, LONG, TALL), (WIDE_ + 1.5, LONG + 9, TALL + 5), (-1.5, LONG + 9, TALL + 5)], p.shade(0, P(0, 82, 17)[1], 0, P(0, 72, 12)[1], [(0, '#f0cb96'), (1, '#d3a066')]), edge='#6b4320', ew=.12)
        flutes(p, P(-1.5, LONG + 9, TALL + 5), P(WIDE_ + 1.5, LONG + 9, TALL + 5), P(WIDE_ + 1.5, LONG + 9.8, TALL + 5), P(-1.5, LONG + 9.8, TALL + 5), 60)
        # left flap
        quad(p, [(0, 4, TALL), (0, LONG, TALL), (-9, LONG - 2, TALL + 1.5), (-9, 6, TALL + 1.5)], p.shade(-9, 0, 8, 0, [(0, '#f2cf9b'), (1, '#cf9a5e')]), edge='#6b4320', ew=.12)
        quad(p, [(-3.2, 5, TALL + .6), (-3.2, LONG - 1, TALL + .6), (-5.4, LONG - 1.4, TALL + 1), (-5.4, 5.4, TALL + 1)], YELLOW, .95, edge='#b88c00', ew=.08)
        for y in np.arange(8, LONG - 4, 7.):
            q = P(-4.3, y, TALL + .8)
            p.disc(*q, .55, NAVY)
            p.line([(q[0], q[1] + 1.2), (q[0], q[1] + 2.8)], NAVY, .35)
        flutes(p, P(-9, 6, TALL + 1.5), P(-9, LONG - 2, TALL + 1.5), P(-9.7, LONG - 2, TALL + 1.5), P(-9.7, 6, TALL + 1.5), 70)
        # floor
        floor = [P(0, 0), P(WIDE_, 0), P(WIDE_, LONG), P(0, LONG)]
        p.poly(floor, p.shade(0, 0, 44, 50, [(0, '#e3b67c'), (1, '#cb9559')]))
        with p.clip(floor):
            for x in np.arange(0, WIDE_, .7):
                p.line([P(x, 0), P(x, LONG)], '#8a5a2e', .07, .22)
            for y in (18.5, 44.):
                p.line([P(0, y), P(WIDE_, y)], '#8a5a2e', .16, .5)
            r = np.random.default_rng(5)
            for x, y, u in r.random((240, 3)):
                p.disc(*P(x * WIDE_, y * LONG), .10 + .08 * u, '#7a4d26', .35)
        # left wall, seen from inside
        left = [P(0, 0), P(0, LONG), P(0, LONG, TALL), P(0, 9, TALL), P(0, 5, 8.6), P(0, 2, 7.4), P(0, 0, 3)]
        p.poly(left, p.shade(0, 0, 9, 55, [(0, '#b07a44'), (1, '#bf8950')]), edge='#6b4320', ew=.10)
        quad(p, [(0, 0, 0), (0, LONG, 0), (4.4, LONG, 0), (4.4, 0, 0)], '#3a2550', .14)
        flutes(p, P(0, 9, TALL), P(0, LONG, TALL), P(-.9, LONG, TALL), P(-.9, 9, TALL), 74)
        # back wall and the exit
        with p.clip([P(EXIT[0], LONG, 0), P(EXIT[1], LONG, 0), P(EXIT[1], LONG, 7), P(EXIT[0], LONG, 7)]):
            quad(p, [(10, LONG, -1), (30, LONG, -1), (30, LONG, 9), (10, LONG, 9)], '#fffbe0')
            p.lamp(*P(19.5, LONG, 3), 6, '#fff', .9)
        rampart(p, LONG, 0, WIDE_, TALL, gates=[(*EXIT, 6.4)], crest=False)
        x, y = P(19.5, LONG, 8.7)
        p.box(x - 4.6, y - 1.35, x + 4.6, y + 1.35, NAVY, edge=YELLOW, ew=.2, r=.4)
        words(p, 'WAY OUT', x, y - .78, 2.1, YELLOW)
    return Art(-14, -3, 58, 74, 27, paint, grain=.045, seed=2)


def words(p, text, x, y, size, tone, align=.5, turn=0.):
    """Printed on the model itself, never a caption."""
    c = p.c
    c.save()
    c.translate(x, y)
    c.rotate(math.radians(turn))
    c.scale(1, -1)
    c.select_font_face('Anton')
    c.set_font_size(size)
    c.move_to(-c.text_extents(text)[4] * align, 0)
    c.set_source_rgba(*mix_hex(tone, tone, 0), 1)
    c.show_text(text)
    c.restore()


SPLIT = {0: [(18.5, 1, 9.5)], 1: [(20., 0, 8.), (34, 2.5, 11)], 2: [(17., 2.5, 11), (34.5, 0, 7.5)], 3: [(22.5, 0, 8), (5.5, 3, 11)], 4: [(12., 0, 8.), (25., 3, 12)]}
TOWERS = {0: [(3.2, 2.9, 9.5), (36.6, 2.6, 8.2)], 1: [(15.4, 2.2, 8.2)], 2: [(36.8, 2.7, 10.2)], 3: [(3.0, 2.6, 10.6)], 4: [(37.2, 2.4, 11.4), (21.5, 2.3, 9.6)]}
GUARDS = {0: [(24.2, -1), (35.0, 1)], 1: [(3.6, 1), (13.2, -1), (27, 1)], 2: [(21.2, -1), (31.2, 1), (8, 1)], 3: [(7.6, 1), (17.4, -1), (31, -1)], 4: [(27.2, 1), (33, -1), (6, 1)]}


def row(p, j, k=1.):
    """One line of the siege: wall, towers, soldiers on foot, and the dead ends behind it."""
    y, h, g = ROWS[j]
    for x, a, b in SPLIT[j]:
        partition(p, x, y + a, y + min(b, 11), h * .72, k=k)
    rampart(p, y, .2, WIDE_ - .2, h, gates=[(*g, h * .80)], k=k)
    for x, r, t in TOWERS[j]:
        tube(p, x, y + .4, r, t, band=NAVY if j % 2 else '#fbf6ea', k=k)


@functools.lru_cache(None)
def row_art(j):
    y, h, _ = ROWS[j]
    return Art(-3, P(0, y - 7)[1], 53, P(0, y + 12, 13)[1], 27, lambda p: row(p, j), grain=.045, seed=10 + j)


@functools.lru_cache(None)
def near_side():
    """What is left of the front and the right wall after the cut."""
    def paint(p):
        # right wall, cut down
        top = [(y, 3.4 + .5 * math.sin(y * .31) + .35 * math.sin(y * .83)) for y in np.linspace(0, LONG, 60)]
        top = [(y, h + 8.6 * ss((y - 64) / 7) + 3.0 * ss((6 - y) / 6)) for y, h in top]
        p.poly([P(WIDE_ + .9, 0), P(WIDE_ + .9, LONG)] + [P(WIDE_ + .9, y, h) for y, h in top[::-1]], p.shade(40, 0, 51, 55, [(0, '#a3703e'), (1, '#8d5c30')]), edge='#6b4320', ew=.10)
        for (a, h), (b, g) in zip(top, top[1:]):
            flutes(p, P(WIDE_, a, h), P(WIDE_, b, g), P(WIDE_ + .9, b, g), P(WIDE_ + .9, a, h), 1)
        # front wall, cut down, with the label still on it
        prof = [(0, 3.0), (2, 2.4), (6, 1.9), (12, 2.1), (18, 1.7), (23, 2.2), (25.5, 4.4), (27, 6.2), (33, 6.7), (38, 6.4), (WIDE_, 6.4)]
        prof = curve(prof, 6, False)
        prof[-1] = (WIDE_, 6.4)
        for (a, h), (b, g) in zip(prof, prof[1:]):
            flutes(p, P(a, -.9, h), P(b, -.9, g), P(b, 0, g), P(a, 0, h), 1)
        face = [P(0, -.9)] + [P(a, -.9, h) for a, h in prof] + [P(WIDE_, -.9)]
        p.poly(face, p.shade(0, P(0, 0, 6)[1], 0, P(0, 0, 0)[1], [(0, '#d8a469'), (1, '#b9824a')]), edge='#6b4320', ew=.10)
        ribs(p, face, 0, WIDE_, .62, .16)
        quad(p, [(WIDE_, -.9, 0), (WIDE_ + .9, 0, 0), (WIDE_ + .9, 0, 6.4), (WIDE_, -.9, 6.4)], '#8d5c30')
        x, y = P(28.4, -.9, 1.2)                                               # address label
        p.box(x, y, x + 9.6, y + 3.0, PAPER, edge='#b9ad92', ew=.08, r=.15)
        words(p, 'TO: YOU', x + .5, y + 1.75, 1.05, NAVY, 0)
        r = np.random.default_rng(3)
        q = x + 5.0
        while q < x + 9.0:
            w = r.uniform(.07, .26)
            p.box(q, y + .5, q + w, y + 2.6, NAVY)
            q += w + r.uniform(.08, .2)
        p.box(x + .5, y + .5, x + 4.2, y + .7, '#8a93b0')
        p.box(x + .5, y + 1.05, x + 3.2, y + 1.25, '#8a93b0')
        for n in (0, 1):                                                       # this side up
            a, b = 3.4 + 2.2 * n, P(0, -.9, .35)[1]
            if n < 2:
                p.line([(a, b), (a, b + .62)], NAVY, .26)
                p.poly([(a - .5, b + .55), (a + .5, b + .55), (a, b + 1.05)], NAVY)
    return Art(-3, -3, 54, 64, 27, paint, grain=.045, seed=6)


# --- the slide -------------------------------------------------------------------------------------
def chute(s):
    """The middle of the slide, s from the button to the floor."""
    return mix(-9, 13.5, s), mix(-5, 8.0, s), .7 + 33 * (1 - s) ** 1.35 + 1.5 * math.sin(s * 11.5) * (1 - s) * min(1, s * 5)


def lip(s, side, up=0., half=2.3):
    x, y, z = chute(s)
    return P(x - .50 * half * side, y + .866 * half * side, z + up)


@functools.lru_cache(None)
def slide():
    def paint(p):
        # the pile of parcels that carries the button
        block(p, -20, -12, -6.4, 2, 0, 12, side='#96632f')
        block(p, -18.6, -11, -7.4, 1, 12, 22.5, face='#d6a267', side='#9c6936')
        block(p, -17.6, -10, -8.2, 0, 22.5, 33.4, face='#cf9a5e')
        for x0, x1, y, z0, z1 in ((-14.6, -12.4, -12, 0, 12), (-14.4, -12.2, -11, 12, 22.5), (-14.2, -12.0, -10, 22.5, 33.4)):
            quad(p, [(x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)], YELLOW, edge='#b88c00', ew=.06)
        quad(p, [(-14.2, -10, 33.4), (-12, -10, 33.4), (-12, 0, 33.4), (-14.2, 0, 33.4)], '#ffe060')
        for z in (3.2, 15.6):
            x, y = P(-19.2, -12 if z < 10 else -11, z)
            p.box(x + .4, y, x + 3.8, y + 3.4, PAPER, edge='#b9ad92', ew=.08)
            for q in (.8, 1.5, 2.2):
                p.line([(x + .8, y + q), (x + 3.2, y + q)], NAVY, .22)
        # posts
        for s in (.20, .42, .66):
            x, y, z = chute(s)
            a, b = P(x + .5, y - 1.2, 0 if s > .4 else -.2), P(x + .5, y - 1.2, z - .6)
            p.line([a, b], '#0f1a44', 1.25)
            p.line([a, b], '#2f4aa0', .95)
            p.line([(a[0] - .25, a[1]), (b[0] - .25, b[1])], '#6f8ade', .22)
        ss_ = np.linspace(0, 1, 60)
        near, far = [lip(s, -1) for s in ss_], [lip(s, 1) for s in ss_]
        p.poly(far + [lip(s, 1, 1.5) for s in ss_][::-1], '#e0ad00', edge='#9a7a10', ew=.08)       # far rail
        p.poly(near + far[::-1], p.shade(-10, 22, 14, 4, [(0, '#fff0a0'), (.35, '#ffd21f'), (.7, '#ffdf55'), (1, '#f2bf00')]), edge='#b88c00', ew=.08)
        for u in (-.55, 0, .55):
            p.line([lip(s, u) for s in ss_], '#fff6c8', .16, .75)
        p.poly(near + [lip(s, -1, -1.3) for s in ss_][::-1], '#c79200', edge='#8a6500', ew=.08)
    return Art(-24, -12, 20, 28, 27, paint, grain=.02, seed=9)


@functools.lru_cache(None)
def rail():
    """The near rail, in front of whoever slides."""
    def paint(p):
        ss_ = np.linspace(0, 1, 60)
        near = [lip(s, -1) for s in ss_]
        p.poly(near + [lip(s, -1, 1.35) for s in ss_][::-1], p.shade(-10, 0, 14, 0, [(0, '#ffe060'), (1, '#f7c600')]), edge='#9a7a10', ew=.08)
        p.line([lip(s, -1, 1.35) for s in ss_], '#fff6c8', .28)
    return Art(-24, -12, 20, 28, 27, paint, grain=.02, seed=9)


def button(p, down=0.):
    """The big round JOIN button, and the pointer that presses it."""
    x, y = P(-11.2, -4.6, 33.4)
    for k in range(6):
        p.disc(x, y + .16 * k, 3.7, NAVY, squash=.72)
    h = 1.5 * (1 - .75 * down)
    for k in range(8):
        p.disc(x, y + .9 + h * k / 7, 3.05, mix_hex('#c79200', '#ffd21f', k / 7), squash=.72)
    p.disc(x, y + .9 + h, 3.05, '#ffe15a', edge='#b88c00', ew=.10, squash=.72)
    p.disc(x - .4, y + 1.2 + h, 2.2, '#fff0a0', .6, squash=.6)
    words(p, 'JOIN', x, y + .2 + h, 2.1, NAVY)


def pointer(p, x, y, s=1., turn=0.):
    with p.at(x, y, turn, s):
        pts = [(0, 0), (0, -6.2), (1.5, -4.9), (2.5, -7.2), (3.6, -6.7), (2.6, -4.5), (4.5, -4.4)]
        p.poly([(a + .5, b - .6) for a, b in pts], '#10204a', .35)
        p.poly(pts, PAPER, edge=NAVY, ew=.42)


# --- small people ---------------------------------------------------------------------------------------
TOPS = [('#24397f', '#10193c', '#3a2010'), ('#fbf6ea', '#2a3a7a', '#1c1230'), ('#5f86d8', '#1b2a5c', '#6b3a1c'), ('#8a93a8', '#2b3350', '#2a1a14'), ('#e8edf4', '#54607f', '#a8703a'), ('#3c5cb8', '#e8edf4', '#1c1230')]
YOU = dict(top=YELLOW, legs=NAVY, hair='#4a2410', coat=True)


def shopper(p, n, x, y, h=4.3, z=0., face=1, t=0., walk=0., bag=True, arms=None, lean=0., turn=0., you=False, shadow=True, sit=False):
    top, legs, hair = TOPS[n % len(TOPS)]
    look = dict(YOU) if you else dict(top=top, legs=legs, hair=hair, long_hair=n % 3 == 1, dress=n % 5 == 2)
    if shadow:
        a, b = P(x, y)
        p.poly([(a - .35, b), (a + .35, b), (a + .35 + h * .34, b - h * .36), (a - .1 + h * .34, b - h * .40)], '#3a2550', .26)
        p.disc(a, b, h * .16, '#3a2550', .28, squash=.5)
    a, b = P(x, y, z)
    step = walk * math.sin(beat(t) * 9 + n)
    if arms is None:
        q = 28 * step
        arms = ((-80 + q, -62 + q), (-98 - q, -80 - q))
    with p.at(a, b + abs(step) * .10, turn):
        figure(p, 0, 0, h, face=face, step=step * .8, arms=arms, lean=lean, skin='#e9bf9a', sit=sit, **look)
        if bag:
            u = face * h * .16
            p.box(u - h * .11, h * .16, u + h * .11, h * .38, '#fbf6ea' if you or n % 2 else YELLOW, edge=NAVY, ew=h * .012)
            p.line([(u - h * .05, h * .38), (u, h * .46), (u + h * .05, h * .38)], NAVY, h * .014)


def wander(f, p, band, n=5, seed=1, back=False, skip=None):
    """Shoppers looking for the next gate between two walls."""
    r = np.random.default_rng(seed * 31 + band)
    y0 = -0. if band == 0 else ROWS[band - 1][0]
    who = sorted(((y0 + (3.4 if band else 4) + r.random() * (6.6 if band else 9.5), r.random(), r.random(), k) for k in range(n)), reverse=True)
    for y, a, b, k in who:
        if skip and skip(y):
            continue
        lo, hi = 3 + 14 * a, 21 + 15 * b
        span = hi - lo
        v = 3.2 + 2 * b
        u = (a * 60 + beat(f.t) * v) % (2 * span)
        x, face = (lo + u, 1) if u < span else (lo + 2 * span - u, -1)
        lost = (beat(f.t) * .5 + a * 5) % 3 < .9
        shopper(p, k + band * 2, x, y, face=face, t=f.t, walk=0 if lost else 1, arms=((60, 110), (-100, -90)) if lost else None)


# --- live parts of the siege -------------------------------------------------------------------------------
def flag(p, x, y, z, t, tone=YELLOW, h=4.6, sign=None):
    a, b = P(x, y, z)
    p.line([(a, b), (a, b + h)], '#e9d2a0', .20)
    w = [(a + .1 + 3.4 * u, b + h - .1 - .35 * u + .28 * math.sin(beat(t) * 7 - u * 5 + x) * u) for u in np.linspace(0, 1, 8)]
    p.poly(w + [(q, r - 1.9 * (1 - .35 * i / 7)) for i, (q, r) in reversed(list(enumerate(w)))], tone, edge=NAVY if tone != NAVY else YELLOW, ew=.12)


def bars(p, j, k):
    """A portcullis that looks like a barcode; k 1 is up."""
    y, h, (a, b) = ROWS[j]
    top, r = h * .80, np.random.default_rng(j + 3)
    x = a + .15
    with p.clip([P(q, y + .5, z) for q, z in arch(a, b, top)]):
        lift = k * top * .86
        while x < b:
            w = r.uniform(.12, .42)
            quad(p, [(x, y + .5, lift), (x + w, y + .5, lift), (x + w, y + .5, top + 6), (x, y + .5, top + 6)], NAVY)
            x += w + r.uniform(.16, .32)
        for z in (1.2, 2.8):
            quad(p, [(a, y + .5, lift + z), (b, y + .5, lift + z), (b, y + .5, lift + z + .22), (a, y + .5, lift + z + .22)], YELLOW)


def board(p, j, text, k=1., tone=NAVY, ink=YELLOW, size=2.0):
    """A sign that swings over a gate."""
    y, h, (a, b) = ROWS[j]
    x, q = P((a + b) / 2, y, h)
    c = p.c
    c.save()
    c.select_font_face('Anton')
    c.set_font_size(size)
    w = c.text_extents(text)[4] + 1.6
    c.restore()
    x = cl(x, KX * y + w / 2 + .5, KX * y + WIDE_ - w / 2 - .5)
    with p.at(x, q + 2.6 + 9 * (1 - eo(k)), 3 * math.sin(k * 14) * (1 - k)):
        for s in (-1, 1):
            p.line([(s * w * .36, -3.0), (s * w * .36, -.2)], '#e9d2a0', .34)
        p.box(-w / 2 + .35, -size * .78 - .35, w / 2 + .35, size * .78 - .35, '#3a2550', .3, r=.3)
        p.box(-w / 2, -size * .78, w / 2, size * .78, tone, edge=ink, ew=.18, r=.3)
        words(p, text, 0, -size * .37, size, ink)


def catapult(p, x, y, t, face=1, load='%'):
    """Pencils, a rubber band and a bottle cap that throws discounts."""
    a, b = P(x, y)
    u = (beat(t, 24) * .75 + x) % 1
    swing = eo(u / .12) if u < .12 else 1 - ss((u - .3) / .6)
    p.disc(a + .8, b - .2, 3.0, '#3a2550', .25, squash=.42)
    with p.at(a, b, 0, 1, sx=face):
        for q in (0, .9):
            p.line([(-2.4, .4 + q * .7), (2.4, .4 + q * .7)], '#d9a800', .5)
        for q in (-1.9, 1.9):
            p.disc(q, .5, .72, NAVY, edge=YELLOW, ew=.14)
            p.disc(q, .5, .2, YELLOW)
        p.line([(-1.2, .6), (0, 2.6), (1.2, .6)], '#ffd21f', .42)
        an = math.radians(mix(168, 62, swing))
        p.line([(-.9 * math.cos(an), 2.0 - .9 * math.sin(an)), (4.0 * math.cos(an), 2.0 + 4.0 * math.sin(an))], '#ecc48d', .42)
        p.disc(4.1 * math.cos(an), 2.0 + 4.1 * math.sin(an), .72, '#c9d2d8', edge='#6d7d88', ew=.12)
    if .06 < u < .9:                                                          # a coupon in the air
        v = (u - .06) / .84
        coupon(p, a + face * (2.5 + 13 * v), b + 5.6 + 12 * v - 17 * v * v, 1.5, 500 * v * face, load)


def coupon(p, x, y, s, turn, text='%'):
    with p.at(x, y, turn, s):
        p.box(-.9, -.6, .9, .6, YELLOW, edge=NAVY, ew=.12)
        words(p, text, 0, -.38, 1.05, NAVY)


@functools.lru_cache(None)
def peanut_spots():
    r = np.random.default_rng(7)
    return [(mix(1.2, 26, a), mix(1.2, 14 - 6 * a, b), c, d) for a, b, c, d in r.random((130, 4))]


def peanuts(p, t, hit=0.):
    """Packing foam, so that the landing feels soft."""
    for x, y, c, d in sorted(peanut_spots(), key=lambda q: -q[1]):
        a, b = P(x, y)
        if math.hypot(x - 14, y - 8) < 3.5 + 3 * hit:
            b += 2.2 * hit * d
        with p.at(a, b + .2, 180 * c):
            p.line(curve([(-.55, -.12), (0, .16), (.55, -.12)], 4, False), '#c9d3da', .62)
            p.line(curve([(-.55, -.02), (0, .26), (.55, -.02)], 4, False), '#ffffff', .46)


def sliders(f, p, n=3, rate=.62, you=None):
    """Down they come. you: where your own ride is, 0 to 1, or None."""
    u0 = beat(f.t, 24) * rate
    rides = [((u0 + k / n) % 1, k, False) for k in range(n)] if you is None else [(you, 0, True)] if 0 < you < 1 else []
    for u, k, me in sorted(rides, reverse=True):
        s = u ** 1.5
        x, y, z = chute(s)
        shopper(p, k + int(u0 + k / n) * 3, x, y, 4.4, z=z + .1, face=1, sit=True, shadow=False, bag=False, you=me, lean=-16, arms=((66, 80), (112, 100)), turn=-24 * (1 - s))


def siege(f, crowd=4, flags=True, k=None, signs=None, before=None, lifts=None, slide_=True, ride=None, riders=3, seed=1, guards=True, skip=None):
    """The whole parcel, drawn from the far end to the near one. before[j](p) draws in front of wall j. k(j) folds wall j down."""
    lo, hi = f.cy - (H - f.mid) / f.z, f.cy + f.mid / f.z
    f.art(shell())
    before = before or {}
    for j in range(4, -1, -1):
        y, h, g = ROWS[j]
        if P(0, y - 9)[1] > hi or P(0, y + 11, 12)[1] < lo:
            continue
        up = 1. if k is None else k(j)
        with f.world() as p:
            wander(f, p, j + 1, crowd, seed, skip=skip)
            if j + 1 in before:
                before[j + 1](p)
            if up > .5:
                bars(p, j, lifts(j) if lifts else .5 + .5 * math.sin(f.t * 1.4 + j * 2))
        if up >= 1:
            f.art(row_art(j))
        elif up > .02:
            with f.world() as p:
                row(p, j, up)
        with f.world() as p:
            if up >= 1:
                if flags:
                    for n, (x, r, t) in enumerate(TOWERS[j]):
                        flag(p, x, y + .4, t, f.t, YELLOW if (j + n) % 2 else '#ffffff')
                if guards:
                    for n, (x, face) in enumerate(GUARDS[j]):
                        hop = .35 * max(0, math.sin(beat(f.t) * 6 + n * 2 + j))
                        hoplite(p, x, y - 1.7, 4.7, turn=3 * math.sin(beat(f.t) * 5 + n + j), face=face, raised=hop)
            if signs and j in signs:
                board(p, j, *signs[j])
    if lo < 24:
        with f.world() as p:
            peanuts(p, f.t, max(0, math.sin(f.t * 12)) * .3)
            wander(f, p, 0, crowd, seed)
            if 0 in before:
                before[0](p)
        if slide_:
            f.art(slide())
            with f.world() as p:
                button(p, max(0, 1 - ((f.t * .62) % (1 / 3)) * 9) if ride is None else ss((.12 - ride) / .1) if ride > 0 else 0)
                sliders(f, p, riders, you=ride)
            f.art(rail())
    f.art(near_side())


@functools.lru_cache(None)
def book():
    """The epic itself, standing behind the parcel."""
    def paint(p):
        p.poly([P(6, 88), P(32, 88), P(46, 78), P(20, 78)], '#10204a', .3)
        block(p, 6, 88, 31, 94, 0, 41, face='#22357c', side='#f4ecd8', top='#f4ecd8', edge='#0f1a44', ew=.16)
        x, y = P(6, 88)
        for n in range(16):                                                    # pages
            q = 88.4 + n * .34
            p.line([P(31, q), P(31, q, 41)], '#cdbf9c', .06)
        p.box(x + 1.2, y + 1.2, x + 23.8, y + 26.2, None, edge=YELLOW, ew=.35, r=.4)
        p.box(x + 2.0, y + 2.0, x + 23.0, y + 25.4, None, edge=YELLOW, ew=.12, r=.3)
        words(p, 'HOMER', x + 12.5, y + 22.4, 2.1, PAPER)
        words(p, 'ILIAD', x + 12.5, y + 15.2, 7.4, YELLOW)
        key = [(0, 0), (0, 1.5), (1.5, 1.5), (1.5, .5), (.8, .5), (.8, 1.0)]        # Greek key
        for n in range(9):
            for q in (12.6, 2.6):
                p.line([(x + 3.2 + 2.1 * n + a, y + q + b * .9) for a, b in key], YELLOW, .22)
    return Art(4, 56, 62, 106, 24, paint, grain=.03, seed=4)


# --- headlines on packing tape -------------------------------------------------------------------------------
def tape(f, text, y, size, k=1., tone='yellow', turn=-2.2, x=540, fit=900):
    """A strip of tape that is pulled across the picture, then torn off."""
    if f.clean or k <= 0:
        return
    s, c = f.s, f.s.c
    size = min(size, size * fit / max(1, s.width(text, size)))
    w, h = s.width(text, size) + size * .55, size * 1.26
    back_, ink = {'yellow': ((1, .824, .122), (.09, .14, .36)), 'navy': ((.10, .16, .40), (1, .85, .2)), 'white': ((.985, .965, .92), (.09, .14, .36))}[tone]
    show = eo(k)
    c.save()
    c.translate(x, y)
    c.rotate(math.radians(turn))
    r = np.random.default_rng(len(text))
    x0, x1 = -w / 2, -w / 2 + w * show
    n = 9
    left = [(x0 + (0 if q % 2 else 13), mix(-h / 2, h / 2, q / n)) for q in range(n + 1)]
    right = [(x1 - (0 if q % 2 else 13) + 3 * r.normal(), mix(h / 2, -h / 2, q / n)) for q in range(n + 1)]
    for dx, dy, colour, a in ((10, 14, (.05, .08, .2), .35), (0, 0, back_, 1)):
        c.new_path()
        for q in left + right:
            c.line_to(q[0] + dx, q[1] + dy)
        c.close_path()
        c.set_source_rgba(*colour, a)
        c.fill()
    c.rectangle(x0 + 14, -h / 2 + 5, max(0, x1 - x0 - 28), h * .09)
    c.set_source_rgba(1, 1, 1, .35)
    c.fill()
    c.rectangle(x0, -h, max(0, x1 - x0 - 10), 2 * h)
    c.clip()
    c.select_font_face('Anton')
    c.set_font_size(size)
    c.move_to(-s.width(text, size) / 2, size * .385)
    c.set_source_rgb(*ink)
    c.show_text(text)
    c.restore()


def strip(f, i, text, y, size, delay=.05, tone='yellow', turn=-2.2, until=None, x=540, end=None):
    """tape() timed on a line of narration."""
    j = i if until is None else until
    stop = f.q[j + 1][0] - .05 if j + 1 < len(f.q) else f.total + 1
    stop = min(stop, end) if end else stop
    if f.t < stop:
        tape(f, text, y, size, (f.t - f.q[i][0] - delay) / .20, tone, turn, x)


def base(f):
    f.art(table())
    if f.cy + f.mid / f.z > 60:
        f.art(book())


# --- props for the ending -------------------------------------------------------------------------------------
TRIAL = (78., 26.)                                                             # where the free trial stands
CLOCK = (104., 30.)


def trial(p, t, k):
    """A small, friendly parcel. The big door says IN; the other one is behind a flap."""
    x0, y0 = TRIAL
    a, b = P(x0, y0)
    p.poly([(a, b), (a + 18, b), (a + 25, b - 7), (a + 27, b + 2), (a + 20, b + 9)], '#10204a', .28)
    block(p, x0, y0, x0 + 18, y0 + 10, 0, 10.5, face='#f4ead2', side='#cdbf9c', top='#fffaf0', edge='#8a7a55', ew=.12)
    quad(p, [(x0 + 7.4, y0, 10.5), (x0 + 10.6, y0, 10.5), (x0 + 10.6, y0 + 10, 10.5), (x0 + 7.4, y0 + 10, 10.5)], YELLOW, edge='#b88c00', ew=.08)
    q = P(x0 + 9, y0 + 3.4, 10.5)
    p.box(q[0] - 7.6, q[1] - .8, q[0] + 7.6, q[1] + 3.3, NAVY, edge=YELLOW, ew=.2, r=.4)
    words(p, 'FREE TRIAL', q[0], q[1] - .05, 3.4, YELLOW)
    pts = [P(u, y0, v) for u, v in arch(x0 + 1.6, x0 + 6.8, 7.4)]                 # IN
    p.poly(pts, '#2f4aa0', edge=YELLOW, ew=.4)
    words(p, 'IN', (pts[0][0] + pts[-1][0]) / 2, pts[0][1] + 1.3, 2.6, PAPER)
    pts = [P(u, y0, v) for u, v in arch(x0 + 12.2, x0 + 15.8, 5.6)]                # OUT, under the flap
    p.poly(pts, '#10193c', edge=NAVY, ew=.2)
    p.lamp((pts[0][0] + pts[-1][0]) / 2, pts[0][1] + 1.8, 3.4, '#ffe780', .8 * k)
    words(p, 'OUT', (pts[0][0] + pts[-1][0]) / 2, pts[0][1] + 1.0, 1.7, YELLOW)
    h = 6.0
    an = 125 * eo(k)
    l0, l1 = P(x0 + 11.7, y0 - .1, h), P(x0 + 16.3, y0 - .1, h)
    dy = -CZ * h * math.cos(math.radians(an))
    p.poly([l0, l1, (l1[0] + .5 * math.sin(math.radians(an)), l1[1] + dy), (l0[0] + .5 * math.sin(math.radians(an)), l0[1] + dy)], '#e9dcbc' if an < 90 else '#d3c39c', edge='#8a7a55', ew=.14)


def cover_flap(p, k):
    """The first gate was hidden behind a piece of plain board."""
    y, h, (a, b) = ROWS[0]
    a, b, y, hinge = a - .8, b + .8, y - .15, h * .92
    an = math.radians(150 * k)
    top = [P(a, y, hinge), P(b, y, hinge)]
    low = [P(b, y - .4 - 2.0 * math.sin(an), hinge - hinge * math.cos(an)), P(a, y - .4 - 2.0 * math.sin(an), hinge - hinge * math.cos(an))]
    p.poly(top + low, FACE if k < .55 else TOP, edge='#6b4320', ew=.10)
    if k < .5:
        for u in np.linspace(0, 1, 14):
            p.line([(mix(top[0][0], top[1][0], u), top[0][1]), (mix(low[1][0], low[0][0], u), low[0][1])], '#6b4320', .08, .2)
    if k < .4:
        m = ((top[0][0] + top[1][0]) / 2, (top[0][1] + low[0][1]) / 2)
        words(p, 'NOTHING', m[0], m[1] + .15, 1.25, '#7a4d26')
        words(p, 'HERE', m[0], m[1] - 1.15, 1.25, '#7a4d26')


def lens(p, x, y, r):
    p.line([(x + r * .7, y - r * .7), (x + r * 2.0, y - r * 2.0)], NAVY, r * .42)
    p.disc(x, y, r, '#d8f0ff', .35, edge=NAVY, ew=r * .24)
    p.line([(x - r * .55, y + .1 * r), (x - r * .1, y + r * .58)], '#ffffff', r * .13)


def alarm_clock(p, x, y, r, t, ring):
    """Two bells and a hammer, yellow tin."""
    j = ring * .35 * math.sin(t * 70)
    p.poly([(x - r * .8, y - r * 1.15), (x + r * .9, y - r * 1.15), (x + r * 2.0, y - r * 2.0), (x + r * .3, y - r * 2.0)], '#10204a', .28)
    with p.at(x + j, y + abs(j) * .6, 4 * j):
        for s in (-1, 1):
            p.line([(s * r * .55, -r * .8), (s * r * .85, -r * 1.22)], NAVY, r * .16)
            with p.at(s * r * .62, r * 1.02, -s * 34):
                p.disc(0, 0, r * .42, '#c9d2d8', edge=NAVY, ew=r * .05)
                p.box(-r * .5, -r * .5, r * .5, -r * .02, '#ffd21f', .0)
                p.disc(-r * .12, r * .14, r * .12, '#ffffff', .9)
            p.line([(s * r * .50, r * .84), (s * r * .60, r * 1.0)], NAVY, r * .10)
        p.line([(0, r * .98), (r * .22 * math.sin(t * 60) * ring, r * 1.32)], NAVY, r * .08)
        p.disc(r * .22 * math.sin(t * 60) * ring, r * 1.36, r * .11, NAVY)
        for k in range(8):
            p.disc(0, 0, r * (1.02 - .02 * k), mix_hex('#c79200', '#ffdf55', k / 7))
        p.disc(0, 0, r * .80, PAPER, edge='#b88c00', ew=r * .03)
        for k in range(12):
            u = k * math.pi / 6
            p.line([(r * .64 * math.cos(u), r * .64 * math.sin(u)), (r * .73 * math.cos(u), r * .73 * math.sin(u))], NAVY, r * (.07 if k % 3 == 0 else .035))
        for q, n, w in ((math.pi / 2 - .52, .62, .055), (math.pi / 2 + 2.1, .42, .08)):
            p.line([(0, 0), (r * n * math.cos(q), r * n * math.sin(q))], NAVY, r * w)
        p.disc(0, 0, r * .07, YELLOW, edge=NAVY, ew=r * .03)
    if ring > 0:
        for s in (-1, 1):
            for k in range(3):
                u = .55 + .16 * k
                q = r * (1.55 + .10 * math.sin(t * 40 + k))
                p.line([(x + s * q * math.sin(u), y + q * math.cos(u)), (x + s * (q + r * .28) * math.sin(u), y + (q + r * .28) * math.cos(u))], NAVY, r * .06, ring)


def pad(p, x, y, k, m):
    """A tear-off calendar: the day it renews, and two days before."""
    p.poly([(x + .8, y - 1), (x + 14.8, y - 1), (x + 18, y - 3.4), (x + 4, y - 3.4)], '#10204a', .25)
    p.box(x, y, x + 14, y + 13, PAPER, edge='#b9ad92', ew=.12, r=.3)
    p.box(x, y + 10.4, x + 14, y + 13, NAVY, r=.3)
    for q in range(5):
        p.disc(x + 1.8 + 2.6 * q, y + 13, .42, '#c9d2d8', edge='#54607f', ew=.12)
    for n in range(28):
        a, b = x + 1.25 + 1.92 * (n % 7), y + 9.1 - 2.4 * (n // 7)
        renew, early = n == 18, n == 16
        p.box(a - .78, b - .95, a + .78, b + .95, '#2f4aa0' if renew else mix_hex('#e8e1cf', '#ffd21f', k) if early else '#e8e1cf', r=.2)
        if renew:
            words(p, '$', a, b - .62, 1.6, PAPER)
    if k > 0:
        p.disc(x + 1.25 + 1.92 * 2, y + 9.1 - 2.4 * 2, 1.6 * (1.6 - .6 * k), None, k, edge='#d9480f', ew=.30)
    if m > 0:                                                                 # two hops back
        a, b = x + 1.25 + 1.92 * 4, y + 9.1 - 2.4 * 2
        for n in range(2):
            u = cl(m * 2 - n)
            pts = [(a - 1.92 * n - 1.92 * v, b + 1.0 + 1.5 * math.sin(math.pi * v)) for v in np.linspace(0, u, 10)]
            if u > 0:
                p.line(pts, NAVY, .26)


def receipt(p, t, k):
    """The bill, printed across the whole siege."""
    if k <= 0:
        return
    x0, x1, top = 5.4, 45.4, 78.
    low = mix(top, 3.5, k)
    p.poly([(x0 + 1.4, top), (x1 + 1.4, top), (x1 + 2.6, low - 2.0), (x0 + 2.6, low - 2.0)], '#10204a', .35)
    teeth = [(mix(x1, x0, n / 26), low + (.9 if n % 2 else 0)) for n in range(27)]
    p.poly([(x0, top), (x1, top)] + teeth, p.shade(x0, 0, x1, 0, [(0, '#efe9da'), (.12, '#ffffff'), (.85, '#ffffff'), (1, '#dfd7c3')]), edge='#b9ad92', ew=.14)
    with p.clip([(x0, top), (x1, top)] + teeth):
        m = (x0 + x1) / 2
        r = np.random.default_rng(5)
        s = 67 - 0
        words(p, 'SETTLEMENT 2025', m, s, 3.6, NAVY)
        p.line([(x0 + 3, s - 2), (x1 - 3, s - 2)], NAVY, .2, dash=[1, .8])
        for n in range(4):                                                    # rows nobody reads
            y = s - 5.2 - 2.6 * n
            p.box(x0 + 3, y, x0 + 3 + r.uniform(9, 17), y + .9, '#aab2cc')
            p.box(x1 - 3 - r.uniform(4, 7), y, x1 - 3, y + .9, '#aab2cc')
        p.line([(x0 + 3, s - 15.4), (x1 - 3, s - 15.4)], NAVY, .2, dash=[1, .8])
        words(p, '$2.5', m, s - 29.6, 15.5, NAVY)
        words(p, 'BILLION', m, s - 40.6, 10.4, NAVY)
        p.line([(x0 + 3, s - 43.4), (x1 - 3, s - 43.4)], NAVY, .2, dash=[1, .8])
        q = x0 + 5
        while q < x1 - 5:
            w = r.uniform(.2, .8)
            p.box(q, s - 60, q + w, s - 53.4, NAVY)
            q += w + r.uniform(.25, .6)


def label(p, k, press_):
    """The address label, close up. The last thing the stamp leaves on it is the name."""
    x, y = 25.2, -.1
    p.box(x + .15, y - .2, x + 13.35, y + 6.25, '#5a3414', .35, r=.2)
    p.box(x, y, x + 13.2, y + 6.4, PAPER, edge='#b9ad92', ew=.07, r=.2)
    words(p, 'TO: YOU', x + .6, y + 4.75, 1.25, NAVY, 0)
    r = np.random.default_rng(3)
    q = x + 7.6
    while q < x + 12.5:
        w = r.uniform(.07, .26)
        p.box(q, y + 4.45, q + w, y + 5.9, NAVY)
        q += w + r.uniform(.08, .2)
    p.line([(x + .5, y + 4.1), (x + 12.7, y + 4.1)], NAVY, .07)
    words(p, 'CONTENTS', x + .6, y + 3.3, .62, '#5a6488', 0)
    if k > 0:
        with p.at(x + 6.7, y + 1.75, 5):
            p.box(-5.0, -1.45, 5.0, 1.5, None, k, edge='#d9480f', ew=.20, r=.25)
            words(p, 'THE ILIAD', 0, -.86, 2.35, '#d9480f')
    if press_ is not None and press_ < 1.6:                                   # the rubber stamp
        yy = y + 1.75 + 15 * abs(press_) ** 1.3
        with p.at(x + 6.7 + 1.2 * press_, yy, 5):
            p.box(-4.8, -1.2, 5.6, .9, '#5a3414', .3 * (1 - cl(abs(press_))))
            p.box(-5.2, -.9, 5.2, 1.5, '#3a2010', edge='#1c0f06', ew=.1, r=.2)
            p.box(-5.2, 1.0, 5.2, 3.0, p.shade(-5, 0, 5, 0, [(0, '#ffe060'), (1, '#d9a800')]), edge='#9a7a10', ew=.1, r=.4)
            p.poly(curve([(-1.1, 3.0), (-.8, 5.0), (-1.9, 7.4), (0, 9.2), (1.9, 7.4), (.8, 5.0), (1.1, 3.0)], 8), p.shade(-2, 0, 2, 0, [(0, '#3c5cb8'), (1, '#16245a')]), edge='#0f1a44', ew=.1)


# --- the story ---------------------------------------------------------------------------------------------------
ROUTE = [(14, 7.5), (24, 9), (30, 12), (30, 17), (29, 22.5), (21, 25.6), (14, 25.2), (9, 25), (9, 28), (9, 32), (15, 36), (22, 36.6), (26.5, 35.6), (26.5, 39), (25, 42.5), (19, 39.7),
         (14, 41.5), (12.5, 46), (12.5, 50), (12.5, 54), (18, 58.2), (25, 58.4), (32, 57.6), (32, 61), (30.5, 64.5), (24, 61.8), (19.5, 65.5), (19.5, 72)]


def split_at(q, i, n=1):
    """When the n-th caption of a line begins."""
    parts = [len(c.replace('*', '')) + 3 for c in LINES[i][0].split('|')]
    return q[i][0] + (q[i][1] - q[i][0]) * sum(parts[:n]) / sum(parts)


def trail(p, k):
    pts = [P(*q) for q in curve(ROUTE, 8, False)]
    n = max(2, int(len(pts) * k))
    p.line(pts[:n], '#10204a', 1.15, .45)
    p.line(pts[:n], '#ffffff', .78)
    p.line(pts[:n], '#e23b1e', .46, dash=[1.1, 1.0])
    (a, b), (c, d) = pts[n - 2], pts[n - 1]
    with p.at(c, d, math.degrees(math.atan2(d - b, c - a))):
        p.poly([(2.4, 0), (-.9, 1.7), (-.2, 0), (-.9, -1.7)], '#e23b1e', edge='#ffffff', ew=.3)


def tint_(f, rgb_):
    """The light of another hour."""
    f._bake()
    lut = np.stack([(np.arange(256) * v).clip(0, 255) for v in rgb_[::-1]], 1).astype(np.uint8)[None]
    f.img = cv2.LUT(f.img, lut)


def throwers(where):
    """Catapults in front of given walls, as before= for siege()."""
    def one(spots, f):
        return lambda p: [catapult(p, x, y, f.t, face) for x, y, face in spots]
    return lambda f: {j: one(s, f) for j, s in where.items()}


ENGINES = throwers({1: [(35, 20.5, -1)], 3: [(8, 41.6, 1)], 4: [(30.5, 52.4, -1)]})


def opening(f, zoom):
    f.view(24.2, mix(34.6, 35.6, cl(zoom)), 16.0 + 1.0 * zoom)
    base(f)
    siege(f, crowd=5, before=ENGINES(f), lifts=lambda j: .5 + .5 * math.sin(f.t * 2.2 + j * 2))
    f.bloom(.22, 226)


def draw(f):
    i, t, q = f.i, f.t, f.q
    snap = lambda a, b, line, delay=0., span=.28: mix(a, b, eo((t - q[line][0] - delay) / span))
    if i == 0:
        opening(f, .5 * eo(t / .35) + .22 * t / 3)
        strip(f, 0, 'TO CANCEL,', 165, 150, delay=-.6, tone='white', turn=-2.5)
        strip(f, 0, 'GO TO WAR', 350, 200, delay=-.55, turn=1.5)
    elif i == 1:
        late = split_at(q, 1)
        z = snap(20, 25.5, 1)
        f.view(31.2, 74.2 + .5 * f.since(1), z + .8 * f.since(1))
        base(f)
        siege(f, crowd=3, slide_=False)
        with f.world() as p:
            for n in range(10):                                                # the army, on the edge of the flap
                come = f.since(1) - .10 * n + .1
                if come > 0:
                    hop = abs(math.sin(beat(t) * 6 + n * .9))
                    hoplite(p, 2.2 + 4.0 * n, 81.4, 6.2, turn=4 * math.sin(beat(t) * 6 + n), z=17 + 9 * (1 - eo(come / .22)) + .5 * hop, shield=YELLOW if n % 2 else '#ffffff', raised=hop)
        f.bloom(.2, 228)
        strip(f, 1, 'A 10-YEAR SIEGE', 330, 170, delay=late - q[1][0] + .55, turn=-2.5)
    elif i == 2:
        a, late = q[2][0], split_at(q, 2)
        two = q[2][1] - .62
        ride = cl((t - late + .15) / 1.0)
        cx, cy, z = f.track([(2, (-6.5, 21.5, 30)), ((2, late - a - .1), (3.5, 13.5, 31))], .9)
        f.view(cx, cy, z)
        base(f)
        siege(f, crowd=3, ride=ride if ride > 0 else -.01)
        with f.world() as p:
            u = f.since(2)
            down = ss((u - .15) / (late - a - .35)) if late - a > .5 else 1
            up = ss((t - late - .25) / .35)
            x, y = P(-10.6, -4.6, 35.4)
            pointer(p, x + 9 * (1 - down) - 26 * up, y - 6 * (1 - down) + 16 * up, 1.25 - .14 * max(0, 1 - abs(t - late + .02) / .10))
            if ride == 0:
                shopper(p, 0, -16.4, -6.6, 5.4, z=33.4, you=True, bag=False, face=1, walk=0, arms=((30 + 20 * math.sin(beat(t) * 9), 60), (-80, -70)), shadow=False)
            elif ride >= 1:
                shopper(p, 0, 15.5, 8.6, 4.6, you=True, bag=True, face=1, arms=((70, 85), (110, 95)))
        f.bloom(.2, 228)
        if t < two:
            strip(f, 2, 'IN: 1 CLICK', 400, 180, delay=late - a + .10, turn=2.5)
        else:
            strip(f, 2, 'OR 2', 400, 220, delay=two - a, tone='white', turn=-3)
    elif i == 3:
        late = split_at(q, 3)
        k = cl((t - q[3][0] - .1) / (q[4][0] - q[3][0] - .35))
        f.view(mix(25.5, 24.5, k), mix(30, 35.5, k), snap(24, 19.6, 3, 0, .5))
        base(f)
        siege(f, crowd=2, guards=False, lifts=lambda j: 1.)
        with f.world() as p:
            trail(p, k)
        f.bloom(.2, 228)
        strip(f, 3, 'THE WAY OUT', 360, 150, delay=.1, tone='white', turn=-2.5, end=late)
        strip(f, 3, 'LABYRINTHINE', 360, 190, delay=late - q[3][0], turn=2)
    elif i in (4, 5, 6, 7):
        stops = {4: (26.4, 12.6), 5: (14.6, 22.8), 6: (31.6, 30.8), 7: (20.6, 39.4)}
        prev = stops.get(i - 1, (20, 10))
        go = eo((f.since(i) + .12) / .42)
        cx, cy = mix(prev[0], stops[i][0], go), mix(prev[1], stops[i][1], go)
        f.view(cx, cy, 45 + 1.2 * f.since(i) - 9 * math.sin(math.pi * go))
        open_ = f.k(4, .72, .35)
        signs = {1: ('PAY LESS?', f.k(5, .28, .3), YELLOW, NAVY, 2.4), 2: ('AUTO-RENEW OFF?', f.k(6, .35, .3), NAVY, YELLOW, 2.0), 3: ('OR STAY?', f.k(7, .45, .3), YELLOW, NAVY, 2.5)}
        here = i - 4
        signs = {j: s for j, s in signs.items() if s[1] > 0 and (j == here or go < .6)}

        def me(p):
            y, h, (a, b) = ROWS[here]
            m = (a + b) / 2
            side = 1 if here % 2 == 0 else -1
            walk = cl((f.since(i) + .05) / .75)
            x = m - side * mix(9.5, 3.6 if here else 4.4, walk)
            if here == 0:
                look = math.sin(beat(t) * 7)
                cover_flap(p, open_)
                shopper(p, 0, x, y - 4.6, 5.0, you=True, walk=1 if walk < 1 else 0, face=side, arms=((20, 62), (-85, -75)) if walk >= 1 else None)
                if walk >= 1:
                    q_ = P(x + 1.6, y - 4.6, 5.6)
                    lens(p, q_[0] + .5 + .25 * look, q_[1] + .3, .85)
            else:
                flinch = walk >= 1
                shopper(p, 0, x, y - 4.2, 5.0, you=True, walk=0 if flinch else 1, face=side, lean=-9 * flinch, arms=((48, 100), (62, 110)) if flinch and here == 1 else ((70, 118), (-95, -80)) if flinch else None)
        before = {here: me}
        if here == 1:
            before = {1: lambda p: (catapult(p, 22.5, 22.0, t, -1), me(p))}
        base(f)
        shut = {0: 0., 1: 1 - f.k(5, .5, .15), 2: 1 - f.k(6, .55, .15), 3: 1 - f.k(7, .7, .12)}
        siege(f, crowd=4, before=before, signs=signs, lifts=lambda j: shut.get(j, .5), slide_=i == 4, skip=lambda y: ROWS[here][0] - 7.6 < y < ROWS[here][0] and here > 0)
        if i == 5:                                                             # discounts rain down
            r = np.random.default_rng(6)
            with f.world() as p:
                for a, b, c, d in r.random((16, 4)):
                    u = (b + beat(t, 24) * .75) % 1
                    coupon(p, cx - 13 + 26 * a + 2 * math.sin(u * 7 + d * 6), cy + 22 - 40 * u, 1.0 + .7 * c, 360 * d + 160 * u)
        f.bloom(.2, 228)
        if i == 4:
            strip(f, 4, 'FIND IT FIRST', 380, 170, delay=.12, turn=-3)
    elif i == 8:
        late = split_at(q, 8)
        k = eo((f.since(8) + .1) / 1.0)
        f.view(mix(20.6, 25, k), mix(39.4, 34.0, k), mix(46, 21.5, k) + .5 * f.since(8))
        dusk = ss((f.since(8) - .2) / 1.6)

        def tired(p):
            shopper(p, 0, 19.0, 45.0, 5.0, you=True, sit=True, bag=False, face=1, lean=12, arms=((-62, -20), (-70, -30)))

        def turned(band):
            def go(p):                                                         # they walk back to the front
                r = np.random.default_rng(band + 40)
                for n, (a, b) in enumerate(sorted(r.random((7, 2)), key=lambda v: v[1])):
                    y0 = ROWS[band - 1][0] if band else 0
                    u = (b - beat(t) * .16) % 1
                    if t > late - .8 or n % 2:
                        shopper(p, n + band, 3 + 33 * a, y0 + 2.6 + 7.0 * u, 4.3, face=-1 if a > .5 else 1, walk=1, lean=9)
            return go
        before = {j: turned(j) for j in (0, 1, 2, 4, 5)}
        before[3] = lambda p: (turned(3)(p), tired(p))
        base(f)
        siege(f, crowd=0, before=before, lifts=lambda j: 0., slide_=True, riders=3)
        tint_(f, (mix(1, .44, dusk), mix(1, .42, dusk), mix(1, .74, dusk)))
        with f.world() as p:
            p.lamp(*P(19.5, LONG, 3), 26, '#ffe9a0', .75 * dusk)
        f.bloom(.3, 205)
        strip(f, 8, 'BUILT TO STOP YOU', 350, 160, delay=.55, turn=-2)
        strip(f, 8, 'the FTC alleged', 480, 74, delay=.75, tone='white', turn=1.5, x=700)
    elif i == 9:
        late = split_at(q, 9)
        u = cl((t - q[9][0] - .15) / (late + .55 - q[9][0] - .15))
        k = math.floor(u * 22) / 22
        hit = max(0, 1 - (t - late - .55) / .35) if t > late + .55 else 0
        f.view(25.4, mix(44, 40, u), snap(18, 21, 9, 0, .5) + 1.2 * hit)
        f.shake(5 * hit + 2.5 * (0 < u < 1))
        base(f)
        siege(f, crowd=3)
        with f.world() as p:
            receipt(p, t, eo(k) * .55 + k * .45)
        f.bloom(.12, 240)
    elif i == 10:
        late = split_at(q, 10)
        a = q[10][0]
        fold = lambda j: 1 - eo((t - a - .10 - .16 * j) / .38)
        road = eo((t - a - .55) / 1.0)
        run = cl((t - late + .35) / 1.5)
        cx, cy, z = f.track([(10, (24.5, 33.5, 19)), ((10, late - a), (24.0, 48, 27))], 1.2)
        f.view(cx, cy, z)
        base(f)

        def carpet(p):
            x0, x1 = EXIT[0] + .6, EXIT[1] - .6
            y1 = mix(9, LONG + 6, road)
            quad(p, [(x0, 9, .05), (x1, 9, .05), (x1, y1, .05), (x0, y1, .05)], YELLOW, edge='#b88c00', ew=.12)
            for y in np.arange(12, y1 - 2, 5.):                                # arrows printed on the tape
                m = (x0 + x1) / 2
                p.poly([P(m - 1.1, y), P(m, y + 2.0), P(m + 1.1, y), P(m, y + .8)], NAVY)
            if road < 1:
                q_ = P((x0 + x1) / 2, y1, 1.4)
                p.disc(q_[0], q_[1], 2.9, '#e0ad00', edge='#9a7a10', ew=.12, squash=.62)
                p.disc(q_[0], q_[1] + .35, 2.7, '#ffe060', edge='#b88c00', ew=.1, squash=.62)
                p.disc(q_[0], q_[1] + .35, 1.2, '#d6a569', edge=FLUTE, ew=.1, squash=.62)

        def runners(band):
            def go(p):
                y0 = ROWS[band - 1][0] if band else 0
                y2 = ROWS[band][0] if band < 5 else LONG
                rows = []
                for n in range(16):
                    y = 11 + (beat(t, 24) * 17 + n * 4.1) % 66
                    if y0 <= y < y2:
                        rows.append((y, n))
                y = mix(12, LONG - 1, ss(run))
                if y0 <= y < y2 and run > 0:
                    rows.append((y, -1))
                for y, n in sorted(rows, reverse=True):
                    if n < 0:
                        shopper(p, 0, 19.5, y, 6.0, you=True, walk=1, arms=((60, 80), (120, 100)))
                    elif road > (y - 9) / (LONG - 3):
                        shopper(p, n, 19.5 + (1.5 if n % 2 else -1.5), y, 4.3, walk=1, arms=((50 + 30 * math.sin(beat(t) * 9 + n), 80), (-100, -80)))
            return go
        before = {j: runners(j) for j in range(6)}
        first = before[5]
        before[5] = lambda p: (carpet(p), first(p))
        siege(f, crowd=0, before=before, k=fold, guards=False, flags=False, lifts=lambda j: 1., slide_=True)
        with f.world() as p:
            if road > .3:
                r = np.random.default_rng(8)
                who = [(8.5 if n % 2 else 30.0, 12 + 7.4 * n + (3.5 if n % 2 else 0), n) for n in range(8)]
                for x, y, n in sorted(who, key=lambda v: -v[1]):
                    k_ = cl((f.since(10) - .5 - .09 * n) / .25)
                    if k_ > 0:
                        hoplite(p, x, y, 6.0 * eo(k_), turn=4 * math.sin(beat(t) * 7 + n), shield='#ffffff' if n % 2 else YELLOW, raised=abs(math.sin(beat(t) * 7 + n)), white=t + n)
                for a_, b_, c_, d_ in r.random((90, 4)):                       # confetti
                    v = f.since(10) - .45 - .9 * d_
                    if v > 0:
                        with p.at(4 + 42 * a_ + 1.5 * math.sin(v * 4 + 9 * c_), mix(18, 86, b_) + 14 - 15 * v, 360 * c_ + 300 * v):
                            p.box(-.45, -.3 * abs(math.cos(v * 8 + 9 * d_)) - .06, .45, .3 * abs(math.cos(v * 8 + 9 * d_)) + .06, (YELLOW, '#ffffff', '#3c5cb8')[int(3 * c_)])
        f.bloom(.3, 222)
        strip(f, 10, 'OUT, LIKE IN', 350, 190, delay=late - a + .1, turn=-2.5)
    elif i == 11:
        a, b = P(TRIAL[0] + 9, TRIAL[1])
        k = f.k(11, max(.5, split_at(q, 11) - q[11][0] - .1), .4)
        f.view(a + 1.0 + .3 * f.since(11), b + 2.6, snap(26, 40, 11, -.1, .4) + 1.2 * f.since(11))
        base(f)
        walk = cl((f.since(11) + .1) / .9)
        with f.world() as p:
            trial(p, t, k)
            x = TRIAL[0] + mix(2, 10.2, walk)
            y = TRIAL[1] - 3.6
            shopper(p, 0, x, y, 6.6, you=True, walk=walk < 1, bag=False, arms=((10, 48), (-85, -75)))
            q_ = P(x + 2.4, y, 6.8)
            lens(p, q_[0] + .5, q_[1] + .2 + .2 * math.sin(beat(t) * 6), 1.25)
            for n, (dx, dy) in enumerate(((-7.5, -6), (24, -4.5), (27, 3))):
                shopper(p, n + 1, TRIAL[0] + dx + 1.2 * math.sin(t + n), TRIAL[1] + dy, 5.6, walk=1, face=1 if n == 0 else -1)
        f.bloom(.2, 228)
        strip(f, 11, 'WHERE IS THE EXIT?', 320, 150, delay=split_at(q, 11) - q[11][0], turn=2.2)
    elif i == 12:
        a, b = P(*CLOCK)
        late = split_at(q, 12)
        ring = ss((f.since(12) - .15) / .1) * (.55 + .45 * (math.sin(t * 9) > -.4))
        f.view(a + 10 + 1.2 * f.since(12), b + 4.5, snap(22, 31, 12, -.1, .4) + 1.2 * f.since(12))
        f.shake(2.2 * ring)
        base(f)
        with f.world() as p:
            pad(p, a + 11.2, b - .5, ss((t - late - .45) / .2), cl((t - late - .1) / .45))
            alarm_clock(p, a + 3.4, b + 6.6, 5.7, t, ring)
            shopper(p, 0, CLOCK[0] + 11.2, CLOCK[1] - 6, 5.4, you=True, bag=False, face=1, arms=((60, 110), (118, 80)), lean=-6)
        f.bloom(.15, 232)
        strip(f, 12, '2 DAYS EARLY', 400, 180, delay=late - q[12][0] + .1, turn=-2.5)
    else:
        late = split_at(q, 13)
        hit = q[13][1] - .42
        u = t - hit
        f.view(31.7 + .25 * math.sin(t * .8), 6.2 - .4 * f.since(13) * .5, snap(44, 60, 13, -.1, .45) + 1.5 * f.since(13))
        if 0 < u < .3:
            f.shake(14 * (1 - u / .3))
        base(f)
        siege(f, crowd=4)
        with f.world() as p:
            label(p, 1. if u > 0 else 0., (cl(-u / .22) * 1.3 if u < 0 else u / .13) if -.6 < u < .5 else 1.3 if u < 0 else None)
        f.bloom(.15, 235)


def cover(f):
    f.t = 1.05
    f.view(23.4, 28.6, 19.2, 1316)
    base(f)
    siege(f, crowd=5, before=ENGINES(f), lifts=lambda j: .15)
    with f.world() as p:
        p.lamp(*P(19.5, LONG, 3), 13, '#fff3b0', .8)
    f.bloom(.25, 222)
    tape(f, 'EASY IN.', 296, 225, 1, 'white', -2.5, 540, 960)
    tape(f, 'WAR OUT.', 574, 245, 1, 'yellow', 1.5, 540, 1000)


def sound(m):
    m.score('clock')
    at, q = m.at, m.q
    rip = lambda t, g=.6: m.fx(m.rush(.16, 1800, 9000), t, g)
    thud = lambda t, g=.7, f=120: m.fx(m.knock(f), t, g)
    m.fx(m.horn(1.3, 146), .0, .55)
    m.fx(m.boom(1.6, 48), .02, .7)
    rip(.02)
    for k in range(int((at(1) - .2) * 6)):                                     # little feet
        m.fx(m.tick(700 + 90 * (k % 3)), .1 + k / 6, .12, (k % 3 - 1) * .5)
    m.fx(m.whoosh(.35, 400, 4000), at(1) - .12, .6)
    for k in range(9):
        thud(at(1) + .12 * k + .05, .5, 150 + 8 * k)
    rip(split_at(q, 1) + .55)
    m.fx(m.horn(1.0, 110), split_at(q, 1) + .5, .4)
    late = split_at(q, 2)
    m.fx(m.whoosh(.3, 500, 5000), at(2) - .1, .5)
    m.fx(m.tick(1900), late - .03, .9)
    m.fx(m.ping(84, .8), late, .5)
    m.fx(m.whoosh(1.0, 250, 4200, False), late + .05, .8)
    m.fx(m.rush(.3, 2500, 9000), late + 1.0, .5)
    m.fx(m.tick(1900), q[2][1] - .62, .9)
    span = at(4) - at(3) - .4
    for k in range(14):
        m.fx(m.ping(60 + (k * 5) % 12 + k // 2, .4), at(3) + .1 + span * k / 14, .22, (-1) ** k * .5)
    rip(split_at(q, 3))
    thud(split_at(q, 3), .9, 90)
    for n in (4, 5, 6, 7):
        m.fx(m.whoosh(.32, 500, 5500), at(n) - .14, .6, (-1) ** n * .4)
    m.fx(m.groan(.5, 190, 260), at(4) + .7, .4)
    for n, d in ((5, .28), (6, .35), (7, .45)):
        thud(at(n) + d + .2, .8, 105)
        m.fx(m.clank(330), at(n) + d + .24, .7)
    for k in range(4):
        m.fx(m.whoosh(.2, 900, 5000), at(5) + .1 + .3 * k, .3, .5 - .3 * k)
    m.fx(m.boom(2.0, 38), at(8) + .02, .9)
    m.fx(m.groan(1.8, 80, 58), at(8) + .2, .5)
    for k in range(8):
        thud(at(8) + .5 + k * .3, .3, 95)
    rip(at(8) + .55)
    late = split_at(q, 9)
    n = 22
    for k in range(n):
        m.fx(m.rush(.05, 1500, 7000), at(9) + .15 + (late + .4 - at(9)) * k / n, .5, .2)
        m.fx(m.tick(1200), at(9) + .15 + (late + .4 - at(9)) * k / n, .22, .2)
    m.fx(m.boom(2.2, 42), late + .55, 1.)
    m.fx(m.bell(1.6, 1175), late + .55, .5)
    m.fx(m.bell(1.6, 1568), late + .63, .4)
    for j in range(5):
        thud(at(10) + .10 + .16 * j + .2, .75, 150 - 12 * j)
    rip(at(10) + .55, .5)
    m.fx(m.whoosh(1.1, 300, 5000), at(10) + .5, .5)
    for k in range(4):
        m.fx(m.ping((72, 76, 79, 84)[k], .8), split_at(q, 10) + k * .11, .34, k * .3 - .4)
    m.fx(m.whoosh(.35, 500, 5000), at(11) - .12, .5)
    m.fx(m.groan(.4, 260, 340), split_at(q, 11) - .1, .4)
    m.fx(m.ping(88, 1.0), split_at(q, 11) + .2, .4)
    k = 0
    while at(12) + .15 + k * .055 < q[12][1] + .1:                              # the bells
        if math.sin((at(12) + .15 + k * .055) * 9) > -.4:
            m.fx(m.bell(.35, 1760 if k % 2 else 1480), at(12) + .15 + k * .055, .20, (-1) ** k * .3)
        k += 1
    m.fx(m.whoosh(.35, 500, 5000), at(13) - .12, .5)
    hit = q[13][1] - .42
    m.fx(m.whoosh(.25, 300, 3000, False), hit - .22, .6)
    m.fx(m.knock(80), hit, 1.)
    m.fx(m.boom(1.4, 46), hit, 1.)
