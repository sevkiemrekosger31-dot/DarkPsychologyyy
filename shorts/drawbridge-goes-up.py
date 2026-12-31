"""A painted page from an old book. One person asks across a moat, and every question turns the winch that lifts the bridge.

Units: ten pixels in the opening view. The bank ends at x = -31, the castle wall stands at x = -2 to 4, both grounds lie on y = 0, water at y = -11.
Flat colours, brown ink, gold leaf, a painted border: no light source, no glow, no shadows on the wall.
"""
import functools
import math

import cv2
import numpy as np

from studio.cut import C, H, W, Art, Frame, cl, cloud_plate, col, eo, mix, over, ss
from studio.mind import curve, mix_hex

ID = 'drawbridge-goes-up'
TOPIC = 'Demand and withdraw'
KIND = 'why you do this'
OBJECT = 'a castle drawbridge with a winch that turns at every knock'
TITLE = 'The More You Push, the Quieter They Get'
ABOUT = ('One partner presses for an answer, the other goes silent, and each is the reason for the other. Researchers call it demand and withdraw. A 2014 review by Paul Schrodt, '
         'Paul Witt and Jenna Shimkowski pooled 74 studies and linked it to lower relationship satisfaction, whichever partner played which role. These are links, not proof of a '
         'cause. The castle is a picture. If you go quiet because you are afraid of someone, that is a different matter, and help exists.')
TAGS = ['Dark Psychology', 'Silent Treatment', 'Relationship Psychology', 'Communication', 'Psychology Facts']
SOURCES = [
    ('Review of 74 studies with 14,255 participants: demand and withdraw goes with lower relationship satisfaction', 'https://magazine.tcu.edu/2019/fall/understanding-the-silent-treatment/'),
    ('It made no difference which partner played which role: the harm was the same', 'https://magazine.tcu.edu/2019/fall/understanding-the-silent-treatment/'),
    ('Partners get locked in the pattern because each sees the other as the cause (Paul Schrodt)', 'https://www.sciencedaily.com/releases/2014/08/140804122903.htm'),
]
LINES = [
    ("You ask what's *wrong.*|They go quiet.|You ask *louder.*", None, .30),
    ('But every knock|turns a *winch.*', None, .24),
    ('And the winch|pulls up their *bridge.*', None, .34),
    ('You see someone|shutting you *out.*', None, .24),
    ('They see someone|breaking *in.*', None, .34),
    ("So you push. They pull up.|Each of you is the other's *reason.*", None, .32),
    ("It's called|*demand and withdraw.*", None, .28),
    ('A review of *seventy-four* studies|tied it to unhappier couples.', None, .28),
    ('And it was just as harmful,|*whoever* did the pushing.', None, .34),
    ('Stop *knocking,*|and the winch stops turning.', None, .30),
    ("Then say: 'Can we talk at *eight?*|We're doing it *again.*'", "Then say: Can we talk at eight? We're doing it again.", .10),
]

INK, SKYB, SKYL, GOLD, GOLDD, STONE, STONED = '#38221a', '#1d47ab', '#7fb2e6', '#eab438', '#c08a1e', '#f2e2c0', '#cdb48a'
VERM, VERMD, SAGE, SAGED, SKIN, PARCH, WOOD, WOODD = '#d93d24', '#a32616', '#2e9a86', '#1d6b5e', '#f3cfa6', '#f6e8c6', '#a9672f', '#7a451c'
SEA, SEAL, GRASS, GRASSD, BLUE = '#2a7f9c', '#bfe6e2', '#7fa63c', '#55802c', '#24479e'
DX = -6.                                                                         # where the prepared castle is placed
LEAF = 30.                                                                       # length of the bridge
HINGE, PULLEY, WINCH, WR = (4. + DX, -.6), (7. + DX, 47.), (27. + DX, 14.), 10.6
A0 = 27.                                                                         # its angle in the first and in the last picture


# --- ink -----------------------------------------------------------------------------
def ink(p, pts, w=.34, colour=INK, a=1., close=False):
    """A pen line: thin and thick by turns, never quite straight."""
    q = list(pts) + ([pts[0]] if close else [])
    p.line(q, colour, w, a)
    n = len(q)
    if n > 8:
        for k in range(0, n - 4, 7):
            p.line(q[k:k + 5], colour, w * 1.55, a)


def shape(p, pts, fill, w=.34, a=1., edge=INK):
    p.poly(pts, fill, a)
    if edge:
        ink(p, pts, w, edge, a, True)


def hatch(p, pts, gap, colour, w=.12, a=.5, lean=1.):
    xs, ys = [q[0] for q in pts], [q[1] for q in pts]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    d = (y1 - y0) * lean
    with p.clip(pts):
        for x in np.arange(x0 - abs(d), x1 + abs(d), gap):
            p.line([(x, y0), (x + d, y1)], colour, w, a)


def glyph(p, text, x, y, size, colour, a=1., turn=0., edge=INK, ew=.10):
    """A painted letter in world units, y is its middle."""
    if a <= 0 or size <= 0:
        return
    c = p.c
    c.save()
    c.translate(x, y)
    c.rotate(math.radians(turn))
    c.scale(1, -1)
    c.select_font_face('Anton', C.FONT_SLANT_NORMAL, C.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)
    w = c.text_extents(text)[4]
    c.move_to(-w / 2, size * .42)
    c.text_path(text)
    c.set_line_join(C.LINE_JOIN_ROUND)
    if edge:
        c.set_source_rgba(*col(edge, a))
        c.set_line_width(size * ew * 2)
        c.stroke_preserve()
    c.set_source_rgba(*col(colour, a))
    c.fill()
    c.restore()


def stones(p, x0, y0, x1, y1, seed=1, size=4.4, tone=STONE, dark=STONED):
    """Cut stone in rows with a few darker blocks."""
    r = np.random.default_rng(seed)
    p.box(x0, y0, x1, y1, tone)
    y, row = y0, 0
    while y < y1:
        h = size * .62
        x = x0 - (row % 2) * size * .5
        while x < x1:
            w = size * (.85 + .4 * r.random())
            if r.random() < .30:
                p.box(max(x, x0), y, min(x + w, x1), min(y + h, y1), mix_hex(tone, dark, .3 + .6 * r.random()))
            if x > x0:
                p.line([(x, y), (x, min(y + h, y1))], INK, .13, .75)
            x += w
        p.line([(x0, y), (x1, y)], INK, .13, .75)
        y, row = y + h, row + 1


# --- people --------------------------------------------------------------------------
def folk(p, x, y, h, robe=VERM, hair='#5a2a12', face=1, arms=((60, 80), (40, 70)), lean=0., step=0., long=True, back=False, cap=None, a=1.):
    """A plain, faceless person in a long robe, inked. Angles: 0 forward, 90 up, -90 down; each arm is (upper, lower)."""
    dark = mix_hex(robe, INK, .35)
    with p.at(x, y, lean * face, h, sx=h * face):
        w = .016
        def arm(pair, tone):
            r = lambda x0, y0, deg, n: (x0 + n * math.cos(math.radians(deg)), y0 + n * math.sin(math.radians(deg)))
            s = (.02, .755)
            e = r(*s, pair[0], .15)
            t = r(*e, pair[1], .13)
            p.line([s, e, t], INK, .112, a)
            p.line([s, e, t], tone, .084, a)
            m = r(*t, pair[1], .012)                                               # wide cuff
            p.line([r(*t, pair[1] + 90, .036), r(*t, pair[1] - 90, .036)], INK, .040, a)
            p.line([r(*t, pair[1] + 90, .034), r(*t, pair[1] - 90, .034)], GOLD, .018, a)
            p.disc(*r(*m, pair[1], .040), .036, SKIN, a, edge=INK, ew=.013)
        arm(arms[1], dark)
        for s in (-1, 1):                                                         # pointed shoes
            k = s * (.05 + .10 * step)
            q = curve([(k - .035, .0), (k + .05, .0), (k + .115, .012), (k + .03, .045), (k - .035, .05)], 5)
            p.poly(q, '#4a2a1c', a, edge=INK, ew=w * .8)
        body = curve([(-.075, .80), (.065, .80), (.100, .70), (.082, .56), (.125 + .05 * step, .28), (.165 + .06 * step, .045), (.0, .025), (-.17 - .06 * step, .045), (-.12, .30), (-.082, .56), (-.105, .70)], 7)
        p.poly(body, robe, a)
        with p.clip(body):
            p.poly([(-.3, 0), (-.035, 0), (-.05, .5), (-.06, .9), (-.3, .9)], dark, .55 * a)
            for u in (-.09, -.02, .05, .11):                                        # folds
                p.line([(u * .55, .54), (u * .9, .3), (u * 1.25, .05)], dark, .013, .9 * a)
            p.line([(-.3, .075), (.3, .075)], GOLD, .030, a)
        p.poly(body, None, a, edge=INK, ew=w)
        p.line([(-.084, .555), (.084, .555)], INK, .034, a)
        p.line([(-.082, .555), (.082, .555)], GOLD, .018, a)
        p.line([(0, .80), (0, .85)], INK, .078, a)
        p.line([(0, .80), (0, .85)], SKIN, .052, a)
        if long:
            q = curve([(-.09, .94), (-.02, 1.01), (.07, .97), (.04, .88), (-.02, .80), (-.05, .62), (-.12, .60), (-.135, .78)], 7)
            p.poly(q, hair, a, edge=INK, ew=w * .8)
        p.disc(.008, .905, .080, hair if back else SKIN, a, edge=INK, ew=w, squash=1.1)
        if back and long:
            q = curve([(-.085, .92), (0, 1.0), (.09, .92), (.10, .75), (.05, .60), (-.05, .60), (-.10, .75)], 7)
            p.poly(q, hair, a, edge=INK, ew=w * .8)
            for u in (-.05, 0, .05):
                p.line([(u * .7, .96), (u, .8), (u * .8, .63)], INK, .007, .6 * a)
        if not back:
            q = curve([(-.086, .90), (-.078, .975), (0, 1.0), (.082, .965), (.075, .93), (.0, .948), (-.045, .90), (-.055, .85)], 7)
            p.poly(q, hair, a, edge=INK, ew=w * .8)
        if cap:
            q = curve([(-.095, .945), (-.07, 1.02), (.02, 1.035), (.095, .955)], 6, False)
            p.poly(q, cap, a, edge=INK, ew=w * .8)
            p.line([(-.10, .948), (.10, .952)], INK, .034, a)
            p.line([(-.098, .948), (.098, .952)], GOLD, .018, a)
        arm(arms[0], robe)


# --- the castle, prepared once -------------------------------------------------------
@functools.lru_cache(None)
def castle():
    def paint(p):
        # the room: gold leaf with a red lattice, as painters filled a wall in 1400
        room = [(10, 0), (72, 0), (72, 56), (10, 56)]
        p.poly(room, p.shade(10, 56, 60, 0, [(0, '#f6d06a'), (.35, '#e2a52e'), (.6, '#f9dc86'), (1, '#c98f24')]))
        with p.clip(room):
            for k in np.arange(-60, 80, 5.2):
                p.line([(10 + k, 0), (10 + k + 56, 56)], '#a35a18', .16, .55)
                p.line([(10 + k + 56, 0), (10 + k, 56)], '#a35a18', .16, .55)
            for i in range(26):
                for j in range(24):
                    x, y = 10 + i * 2.6, j * 2.6
                    if (i + j) % 2 == 0:
                        p.disc(x + .1, y + 1.9, .34, VERM, .8)
        for x in (25, 55):                                                        # two vaults on a column
            pts = [(x - 15 + 30 * u, 41 + 11 * math.sin(math.pi * u) ** .7) for u in np.linspace(0, 1, 30)]
            q = pts + [(x + 15, 57), (x - 15, 57)]
            p.poly(q, STONE)
            ink(p, pts, .4)
            ink(p, [(a, b + 1.4) for a, b in pts], .16)
        # floor tiles
        for k in range(26):
            p.box(10 + k * 3, -3.4, 13 + k * 3, 0, (VERM, PARCH)[k % 2], edge=INK, ew=.16)
        # foundation down to the river bed
        stones(p, 4, -88, 76, -3.4, 5, 6.2, '#d9c39a', '#a98c62')
        ink(p, [(4, -88), (4, -3.4)], .4)
        # the front wall, sawn through: rubble between two skins of cut stone
        r = np.random.default_rng(4)
        p.box(4, 30, 10, 62, '#b7925c')
        for _ in range(170):
            x, y = 5.4 + 3.2 * r.random(), 30.6 + 27 * r.random()
            p.disc(x, y, .45 + .5 * r.random(), mix_hex('#e3cfa2', '#8d6b41', r.random()), edge=INK, ew=.1, squash=.8)
        for x0, x1 in ((4, 5.3), (8.7, 10)):
            stones(p, x0, 30, x1, 58, 7, 3.4)
        p.box(4, 45, 10, 49, '#e2a52e', edge=INK, ew=.25)                            # the slot of the chain
        for q in ([(4, 30), (4, 45)], [(4, 49), (4, 62)], [(10, 30), (10, 45)], [(10, 49), (10, 62)], [(4, 30), (10, 30)]):
            ink(p, q, .45)
        # roof walk and battlements
        stones(p, 2, 56, 76, 61, 9, 4.6)
        ink(p, [(76, 61), (2, 61), (2, 56), (76, 56)], .42)
        for k in range(9):
            x = 2 + k * 8.6
            stones(p, x, 61, x + 5, 67.6, 20 + k, 2.9)
            ink(p, [(x, 61), (x, 67.6), (x + 5, 67.6), (x + 5, 61)], .42)
            p.box(x - .5, 67.4, x + 5.5, 68.6, VERM, edge=INK, ew=.25)
    return Art(1, -88, 74, 69.4, 16, paint, grain=.035)


@functools.lru_cache(None)
def bank():
    """The near bank, its flowers, and the far hills with a small painted town."""
    def paint(p):
        q = curve([(-90, 0), (-60, .5), (-40, .2), (-32, 0), (-30.6, -2.2), (-32.4, -10), (-31, -22), (-32.4, -48), (-31, -70), (-33, -88), (-90, -88)], 8)
        p.poly(q, '#c99f62')
        with p.clip(q):
            r = np.random.default_rng(2)
            for _ in range(300):
                x, y = -90 + 60 * r.random(), -88 + 86 * r.random()
                p.disc(x, y, .5 + 1.3 * r.random(), mix_hex('#e8cf9c', '#8a6236', r.random()), edge=INK, ew=.13, squash=.7)
            for k in range(140):
                x = -90 + k * .44
                p.poly([(x, 1.4), (x + .5, 1.4), (x + .2 + .4 * r.normal(), -3.4 - 2.4 * r.random())], GRASSD if k % 3 else GRASS)
            p.box(-90, -1.6, -30, 3, GRASS)
        ink(p, q[:72], .42)
        for k in range(34):                                                       # flowers in the grass
            x, c = -58 + k * .8 + .3 * r.normal(), (VERM, PARCH, BLUE, GOLD)[k % 4]
            h = 1.2 + 2.0 * r.random()
            p.line([(x, 0), (x + .2, h)], GRASSD, .2)
            for a in range(5):
                p.disc(x + .2 + .42 * math.cos(a * 1.257), h + .42 * math.sin(a * 1.257), .30, c, edge=INK, ew=.06)
            p.disc(x + .2, h, .2, GOLD)
    return Art(-62, -88, -29, 4, 16, paint, grain=.03)


@functools.lru_cache(None)
def hills():
    def paint(p):
        for y, c, s in ((8, '#8fbf9a', 3), (3, '#6fa65a', 5), (-2, '#5b8f3a', 8)):
            r = np.random.default_rng(s)
            q = [(-80, -14)] + curve([(-80 + k * 16, y + 5 * r.random() + (3 if k % 2 else -2)) for k in range(12)], 8, False) + [(100, -14)]
            p.poly(q, c)
            ink(p, q[1:-1], .22)
            for _ in range(22):
                k = int(3 + r.random() * (len(q) - 6))
                x, yy = q[k]
                yy -= .6 + 3 * r.random()
                p.line([(x, yy - .3), (x, yy + 1)], INK, .2)
                p.poly(curve([(x - .9, yy + .8), (x, yy + 3.4), (x + .9, yy + .8)], 6), GRASSD, edge=INK, ew=.1)
    return Art(-70, -14, 80, 24, 11, paint, grain=.03)


@functools.lru_cache(None)
def border():
    """The painted frame of the page: gold bar, red and blue fields, vine leaves in the corners. Pixels."""
    def paint(p):
        def band(x0, y0, x1, y1, d):
            for a, c in ((0, PARCH), (13, INK), (16, GOLD), (25, INK), (27, VERM), (36, INK)):
                p.box(x0 + a, y0 + a, x1 - a, y1 - a, c)
        band(0, 0, 1080, 1920, 0)
        for k in range(16):                                                       # blue fields between the red
            y = 40 + k * 116
            for x in (27, 1044):
                p.box(x, y, x + 9, y + 58, BLUE, edge=INK, ew=2)
        p.c.save()
        p.c.set_operator(C.OPERATOR_CLEAR)
        p.box(39, 39, 1041, 1881, INK, r=8)
        p.c.restore()
        for sx, sy, x, y in ((1, 1, 26, 26), (-1, 1, 1054, 26), (1, -1, 26, 1894), (-1, -1, 1054, 1894)):
            for (dx, dy, t), c in zip(((26, 92, 80), (92, 26, 10), (58, 58, 45), (20, 160, 95), (160, 20, -5)), (VERM, BLUE, GOLD, BLUE, VERM)):
                with p.at(x + sx * dx, y + sy * dy, 0, 1):
                    a = math.atan2(sy * math.sin(math.radians(t)), sx * math.cos(math.radians(t)))
                    n = 34 if c == GOLD else 27
                    q = curve([(n * u * math.cos(a) - n * v * math.sin(a), n * u * math.sin(a) + n * v * math.cos(a)) for u, v in ((-1, 0), (-.3, .5), (.1, .34), (.45, .6), (1.1, 0), (.45, -.6), (.1, -.34), (-.3, -.5))], 5)
                    p.poly(q, c, edge=INK, ew=3)
                    p.line([(-n * math.cos(a), -n * math.sin(a)), (n * .7 * math.cos(a), n * .7 * math.sin(a))], PARCH, 2.6)
    return Art(0, 0, 1080, 1920, 1, paint)


@functools.lru_cache(None)
def vellum():
    """The skin of the page: soft stains and pores, multiplied over everything."""
    r = np.random.default_rng(6)
    fine = cv2.GaussianBlur(r.normal(size=(H, W)).astype(np.float32), (0, 0), .8) * .055
    a = .955 + (cloud_plate(8, 4) - .5) * .13 + fine
    return cv2.merge([np.clip(a * k * 255, 0, 255).astype(np.uint8) for k in (.95, .985, 1.)])


def page(f):
    """The last touches on every picture: vellum and border."""
    f._bake()
    f.img = cv2.multiply(f.img, vellum(), scale=1 / 255)
    save = f.cx, f.cy, f.z, f.mid
    f.view(540, 0, 1, 1920)
    f.art(border())
    f.view(*save)


# --- moving parts ---------------------------------------------------------------------
def heaven(f, k=0.):
    """A flat painted sky: bands of blue, gold stars, curled clouds. k turns it to dusk or anger."""
    low, high = mix_hex(SKYL, '#f0a54a', k), mix_hex(SKYB, '#6a1f2e', k)
    f.sky([(-20, low), (14, low), (58, mix_hex(low, high, .7)), (104, high)])
    with f.world() as p:
        r = np.random.default_rng(12)
        for a, b, c in r.random((46, 3)):
            x, y, n = -58 + 118 * a, 40 + 78 * b, .5 + .5 * c + .12 * math.sin(f.t * 3 + a * 40)
            for t in range(4):
                u = t * math.pi / 4
                p.line([(x - n * math.cos(u), y - n * math.sin(u)), (x + n * math.cos(u), y + n * math.sin(u))], GOLD, .17, .9)
        for x, y, s in ((-34, 58, 1.), (24, 92, 1.25), (-20, 100, .8))[:3 if f.i in (4, 5, 6) else 1]:             # clouds as rolled scrolls, not behind a headline
            x += 1.6 * math.sin(f.t * .5 + s * 9)
            for dx, dy, q in ((-6, 0, 3), (-2, 1.6, 4), (3.4, .8, 3.4), (7.4, -.4, 2.4)):
                p.disc(x + dx * s, y + dy * s, q * s, '#e9f1f4', edge=INK, ew=.28)
            for dx, dy, q in ((-6, 0, 3), (-2, 1.6, 4), (3.4, .8, 3.4), (7.4, -.4, 2.4)):
                p.disc(x + dx * s, y + dy * s, q * s * .93, '#e9f1f4')
                a = np.linspace(.4, 5.4, 16)
                p.line([(x + dx * s + q * s * (.72 - .1 * u) * math.cos(u), y + dy * s + q * s * (.72 - .1 * u) * math.sin(u)) for u in a], '#7ba0cc', .24)
    f.art(hills(), f.cx * .25, 0)


def water(f, splash=None):
    t = f.t
    with f.world() as p:
        p.box(-70, -80, 70, -11, SEA)
        for row in range(11):
            y, d = -11.2 - row * 4.6, (1 if row % 2 else -1)
            c = SEAL if row % 2 == 0 else '#7cc3c6'
            for k in range(26):
                x = -66 + k * 5.4 + (row % 2) * 2.7 + d * ((t * 1.7) % 5.4)
                p.line([(x + 2.7 + 2.5 * math.cos(u), y + 1.15 * math.sin(u)) for u in np.linspace(2.9, .25, 8)], c, .34, .85 - .05 * row)
        r = np.random.default_rng(3)
        for k in range(4):                                                        # painted fish
            x = ((t * (2.2 + k * .5) + k * 21) % 74) - 40
            y = -34 - 7.5 * (k % 2) - k * .8 + .5 * math.sin(t * 2 + k)
            if -30 < x < 2:
                shape(p, curve([(x - 3, y), (x, y + 1.3), (x + 3, y + .1), (x, y - 1.2)], 6), (GOLD, VERM, PARCH, GOLD)[k], .16)
                shape(p, [(x - 2.7, y), (x - 4.6, y + 1.3), (x - 4.4, y - 1.3)], (GOLD, VERM, PARCH, GOLD)[k], .16)
                p.disc(x + 1.8, y + .3, .22, INK)
        if splash:
            x, u = splash
            if 0 < u < 1.1:
                for k in range(3):
                    p.disc(x, -11, 2 + 9 * max(0, u - k * .16), None, edge=SEAL, ew=.4 * (1 - u / 1.1) + .02, squash=.22)
                for k in range(9):
                    a = .5 + k * .27
                    p.disc(x + 9 * u * math.cos(a), -11 + 15 * u * math.sin(a) - 20 * u * u, .55 * (1 - u / 1.2), SEAL, edge=INK, ew=.1)


def tip(angle):
    a = math.radians(angle)
    return HINGE[0] - LEAF * math.cos(a), HINGE[1] + LEAF * math.sin(a)


def bridge(p, angle, hit=0.):
    """The leaf in section: thick planks, iron bands, a ring at the end. hit makes its skin flash."""
    with p.at(*HINGE, 180 - angle):
        with p.at(0, 0, 0, 1):
            p.box(0, -2.9, LEAF, .2, WOOD, edge=INK, ew=.42)
            for k in range(12):
                x = k * 3
                p.box(x, -2.9, x + 3, .2, (WOOD, '#bd7a3c', '#96571f')[k % 3], edge=INK, ew=.26)
                p.line([(x + .8, -2.3), (x + 1.9, -2.1)], WOODD, .16)
                p.line([(x + .6, -1.1), (x + 2.2, -.9)], WOODD, .16)
            for x in (5, 18, 31):
                p.box(x, -3.5, x + 2, .8, '#4b5568', edge=INK, ew=.28)
                p.disc(x + 1, -1.3, .42, GOLD, edge=INK, ew=.12)
            if hit > 0:
                p.box(0, -3.6, LEAF, .9, VERM, .55 * hit)
            p.disc(LEAF - .4, .6, 1.5, None, edge=INK, ew=1.1)
            p.disc(LEAF - .4, .6, 1.5, None, edge=GOLD, ew=.6)
    p.disc(*HINGE, 1.9, '#4b5568', edge=INK, ew=.35)
    p.disc(*HINGE, .7, GOLD, edge=INK, ew=.2)


def links(p, a, b, phase=0., heat=None):
    """A chain between two points. heat (0..1) is where a red pulse travels."""
    d = math.dist(a, b)
    n = max(2, int(d / 1.9))
    turn = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
    for k in range(n + 1):
        u = (k + phase % 1) / n
        if u > 1:
            continue
        x, y = mix(a[0], b[0], u), mix(a[1], b[1], u)
        glow = 0 if heat is None else cl(1 - abs(u - heat) / .13)
        tone = mix_hex('#5d6880', '#ff4a26', glow)
        s = 1 + .45 * glow
        with p.at(x, y, turn, s):
            if k % 2:
                p.line([(-.95, 0), (.95, 0)], INK, .95)
                p.line([(-.9, 0), (.9, 0)], tone, .48)
            else:
                p.box(-1.25, -.75, 1.25, .75, None, edge=INK, ew=.85, r=.7)
                p.box(-1.25, -.75, 1.25, .75, None, edge=tone, ew=.42, r=.7)


def winch(p, turn, heat=0., pawl=0.):
    """A great wooden wheel with iron teeth. heat paints it red: this is the part that is wrong."""
    x, y = WINCH
    for s in (-1, 1):                                                             # its trestle
        shape(p, [(x + s * 1.2, y + 1), (x + s * 9.8, 0), (x + s * 6.6, 0), (x - s * 1.2, y - 1)], WOODD, .34)
    if heat > 0:
        for k in range(16):                                                       # a painted sun behind it, no glow in this book
            a = k * math.pi / 8 + turn * .3
            n = WR + 3 + 3.4 * heat * (1 if k % 2 else .55)
            p.poly([(x + (WR + .6) * math.cos(a - .1), y + (WR + .6) * math.sin(a - .1)), (x + n * math.cos(a), y + n * math.sin(a)), (x + (WR + .6) * math.cos(a + .1), y + (WR + .6) * math.sin(a + .1))],
                   VERM, heat, edge=INK, ew=.2)
    n = 18
    q = []
    for k in range(n):
        a = -turn + k * 2 * math.pi / n
        q += [(x + WR * math.cos(a), y + WR * math.sin(a)), (x + (WR + 1.7) * math.cos(a + .06), y + (WR + 1.7) * math.sin(a + .06)), (x + WR * math.cos(a + .28), y + WR * math.sin(a + .28))]
    p.poly(q, mix_hex('#4b5568', VERM, heat), edge=INK, ew=.36)
    p.disc(x, y, WR - .7, mix_hex(WOOD, '#e8662e', heat * .7), edge=INK, ew=.36)
    p.disc(x, y, WR - 3, '#f4cf72', edge=INK, ew=.34)
    for k in range(8):
        a = -turn + k * math.pi / 4
        e = (x + (WR - 1.6) * math.cos(a), y + (WR - 1.6) * math.sin(a))
        p.line([(x, y), e], INK, 1.75)
        p.line([(x, y), e], mix_hex(WOOD, VERM, heat * .5), 1.1)
    p.disc(x, y, 3.6, WOODD, edge=INK, ew=.36)
    for k in range(3):
        p.disc(x, y, 3.0 - k * .8, None, edge='#5d6880', ew=.4)
    p.disc(x, y, 1.0, GOLD, edge=INK, ew=.25)
    with p.at(x - WR - 5.2, y + 9.4, -40 + 34 * pawl):                             # the pawl that lets it turn one way only
        shape(p, [(-1, -.9), (5.6, -1.3), (7.2, -2.6), (6.2, .3), (-1, .9)], GOLD, .3)
        p.disc(0, 0, 1.2, '#4b5568', edge=INK, ew=.3)


def ask(p, u, start, end, size, arch=9., turn=0.):
    """A question thrown over the water: a letter on a scroll."""
    x, y = mix(start[0], end[0], u), mix(start[1], end[1], u) + arch * 4 * u * (1 - u)
    s = size * (.55 + .45 * cl(u * 3))
    for k in range(3):                                                            # strokes of its flight
        d = .06 + .05 * k
        v = max(0, u - d)
        a, b = mix(start[0], end[0], v), mix(start[1], end[1], v) + arch * 4 * v * (1 - v)
        p.line([(a, b + (k - 1) * s * .28), (mix(a, x, .5), mix(b, y, .5) + (k - 1) * s * .28)], PARCH, .5, .9)
    glyph(p, '?', x, y, s, VERM, 1, turn - 12 + 24 * u, PARCH, .13)
    glyph(p, '?', x, y, s, VERM, 1, turn - 12 + 24 * u, INK, .035)


def star(p, x, y, r, u, colour=VERM):
    """The painted flash of a hit."""
    if not 0 <= u < 1:
        return
    n = r * (.5 + .7 * eo(u))
    q = [(x + n * (1 if k % 2 else .5) * math.cos(k * math.pi / 9), y + n * (1 if k % 2 else .5) * math.sin(k * math.pi / 9)) for k in range(18)]
    p.poly(q, colour, 1 - u * u, edge=INK, ew=.3)
    p.poly([(mix(x, a, .55), mix(y, b, .55)) for a, b in q], GOLD, 1 - u * u, edge=INK, ew=.2)


EARS, CRANK = ((62, 128), (48, 118)), ((8, 20), (-14, 4))
DOWN = ((-80, -68), (-98, -92))


def scene(f, angle, turn, heat=0., pulse=None, hit=0., you=None, them=None, asks=(), dusk=0., pawl=0., splash=None, flash=None, swap=False):
    """The whole painting seen from the side."""
    heaven(f, dusk)
    water(f, splash)
    f.art(bank())
    f.art(castle(), DX, 0)
    tx, ty = tip(angle)
    with f.world() as p:
        for s, (x, y) in ((0, WINCH),):
            top = (PULLEY[0] + 1.5, PULLEY[1] + .4)
            rim = (WINCH[0] - 3.0, WINCH[1] + 2.2)
            links(p, top, rim, turn * 1.6, None if pulse is None or pulse < .5 else (pulse - .5) * 2)
        them = dict(dict(x=44.2, y=0, h=29.5, robe=SAGE, hair='#2c1a12', face=-1, arms=EARS, long=False, cap=BLUE), **(them or {}))
        you = dict(dict(x=-42.5, y=0, h=30.5, robe=VERM, hair='#7a3a14', face=1, arms=((34, 58), (20, 44))), **(you or {}))
        if swap:
            for k in ('robe', 'hair', 'long', 'cap'):
                a, b = you.get(k, True if k == 'long' else None), them.get(k, True if k == 'long' else None)
                you[k], them[k] = b, a
        if them['x'] > 8:
            winch(p, turn, heat, pawl)
            folk(p, **them)
        bridge(p, angle, hit)
        if them['x'] <= 8:
            winch(p, turn, heat, pawl)
            folk(p, **them)
        links(p, (tx + .3, ty + .8), (PULLEY[0] - 2.6, PULLEY[1] + .4), turn * 1.6, None if pulse is None or pulse > .5 else pulse * 2)
        p.disc(*PULLEY, 2.3, WOOD, edge=INK, ew=.4)
        with p.at(*PULLEY, -math.degrees(turn) * 2):
            p.line([(-1.6, 0), (1.6, 0)], INK, .3)
            p.line([(0, -1.6), (0, 1.6)], INK, .3)
        folk(p, **you)
        for a in asks:
            ask(p, **a)
        if flash:
            star(p, *flash)


# --- the other views ------------------------------------------------------------------
@functools.lru_cache(None)
def front():
    """The castle seen from the bank: a wall without an end, and one gate."""
    def paint(p):
        stones(p, -56, -14, 56, 112, 31, 8.2)
        hatch(p, [(-56, -14), (56, -14), (56, 112), (-56, 112)], 2.4, '#9a7a4e', .16, .28, .5)
        for y in (74, 77):
            p.box(-56, y, 56, y + 1.6, VERM if y == 74 else GOLD, edge=INK, ew=.3)
        arch = [(-27, -2), (-27, 40)] + [(27 * math.cos(u), 40 + 17 * math.sin(u)) for u in np.linspace(math.pi, 0, 30)] + [(27, 40), (27, -2)]
        for k in range(17):                                                       # wedge stones round the arch
            a = math.pi * (k + .5) / 17
            with p.at(29.6 * math.cos(a), 40 + 19.6 * math.sin(a), math.degrees(a) - 90):
                p.box(-2.6, -2.6, 2.6, 3, (VERM, PARCH)[k % 2], edge=INK, ew=.34)
        p.poly(arch, p.shade(0, 56, 0, 0, [(0, '#f9dc86'), (1, '#e2a52e')]), edge=INK, ew=.6)
        for s in (-1, 1):
            p.box(s * 21 - 2.2, 62, s * 21 + 2.2, 68, '#241a24', edge=INK, ew=.5)
            q = curve([(s * 42 - 4, 24), (s * 42 - 4, 40), (s * 42, 46), (s * 42 + 4, 40), (s * 42 + 4, 24)], 6, False)
            p.poly(q, BLUE, edge=INK, ew=.6)
            for k in range(6):
                p.line([(s * 42 - 4, 25 + k * 3.6), (s * 42 + 4, 28 + k * 3.6)], PARCH, .22, .8)
    return Art(-56, -14, 56, 112, 11, paint, grain=.035)


def outside(f, shut):
    """Your side: the leaf fills the gate and the light behind it gets thinner."""
    f.sky([(-90, SEA), (112, SEA)])
    with f.world() as p:
        for row in range(6):
            for k in range(24):
                x = -66 + k * 5.6 + (row % 2) * 2.8 + (1 if row % 2 else -1) * ((f.t * 1.7) % 5.6)
                p.line([(x + 2.8 + 2.6 * math.cos(u), -16 - row * 3.4 + 1.1 * math.sin(u)) for u in np.linspace(2.9, .25, 8)], SEAL, .36, .85)
    f.art(front())
    a = math.radians(mix(38, 90, shut))
    with f.world() as p:
        top, w = 58 * math.sin(a), 27 * (1 + .30 * math.cos(a))
        folk(p, 8, 24, 27, SAGE, '#2c1a12', -1, EARS, long=False, cap=BLUE)
        n = 9
        for k in range(n):
            u, v = k / n, (k + 1) / n
            q = [(-27 + 54 * u, -1), (-27 + 54 * v, -1), (-w + 2 * w * v, top), (-w + 2 * w * u, top)]
            shape(p, q, (WOOD, '#bd7a3c', '#96571f')[k % 3], .42)
            for g in (.2, .45, .7):
                x = mix(mix(q[0][0], q[3][0], g), mix(q[1][0], q[2][0], g), .5)
                p.line([(x - .9, top * g), (x + .4, top * (g + .09))], WOODD, .3)
        for g in (.14, .5, .86):
            y, ww = top * g, mix(27, w, g)
            p.box(-ww, y - 2, ww, y + 2, '#4b5568', edge=INK, ew=.45)
            for k in range(8):
                p.disc(-ww + 2 * ww * (k + .5) / 8, y, .95, GOLD, edge=INK, ew=.25)
        for s in (-1, 1):
            links(p, (s * w * .86, top - 1), (s * 21, 65), f.t * 1.2)
        jolt = .5 * math.sin(f.t * 30) * cl(1 - abs(f.t * 2 % 1 - .5) * 4)
        folk(p, 0, -30, 47, VERM, '#7a3a14', 1, ((74 + 6 * jolt, 96), (104, 84)), back=True)
        q = [(-60, -31.5)] + [(-60 + k * 1.5, -30 + (1.8 if k % 2 else 0)) for k in range(81)] + [(60, -90), (-60, -90)]
        shape(p, q, GRASS, .3)                                                    # the bank at your feet
        r = np.random.default_rng(5)
        for k in range(46):
            x, y = -56 + 112 * r.random(), -34 - 40 * r.random()
            p.line([(x, y - 2.4), (x + .3, y)], GRASSD, .3)
            for a_ in range(5):
                p.disc(x + .3 + .7 * math.cos(a_ * 1.257), y + .7 * math.sin(a_ * 1.257), .5, (VERM, PARCH, BLUE, GOLD)[k % 4], edge=INK, ew=.1)


def inside(f, fist, rise):
    """Their side: the same person, as large as fear paints them."""
    heaven(f, .85)
    with f.world() as p:
        p.box(-70, -80, 70, -11, mix_hex(SEA, '#7a1f1a', .45))
        for row in range(8):
            y = -12 - row * 5
            for k in range(24):
                x = -66 + k * 5.8 + (row % 2) * 2.9
                p.line([(x + 2.7 + 2.5 * math.cos(u), y + 1.2 * math.sin(u)) for u in np.linspace(2.9, .25, 7)], '#e8a06a', .34, .7)
        folk(p, -28, mix(-104, -86, rise), 186, VERM, '#7a3a14', 1, ((mix(98, 34, fist), mix(80, 6, fist)), (30, 60)), lean=-6)
    f.art(castle(), DX, 0)
    with f.world() as p:
        links(p, (PULLEY[0] + 1.5, PULLEY[1] + .4), (WINCH[0] - 3.0, WINCH[1] + 2.2), f.t)
        winch(p, f.t * .8, .9)
        bridge(p, 88)
        links(p, (HINGE[0] - .8, LEAF), (PULLEY[0] - 2.6, PULLEY[1] + .4), f.t)
        p.disc(*PULLEY, 2.3, WOOD, edge=INK, ew=.4)
        folk(p, 43 + .3 * math.sin(f.t * 40), 0, 24, SAGE, '#2c1a12', -1, ((58, 120), (70, 132)), long=False, cap=BLUE, lean=-12)


def tiny(p, x, y, s, up, k=1.):
    """One study in the review: a small gate, its bridge, and a couple with a gap."""
    if k <= 0:
        return
    with p.at(x, y, 0, s * (.6 + .4 * eo(k))):
        shape(p, [(1, 0), (6.4, 0), (6.4, 8), (5.2, 8), (5.2, 7), (4.2, 7), (4.2, 8), (3.2, 8), (3.2, 7), (2.2, 7), (2.2, 8), (1, 8)], STONE, .34, k)
        p.box(2.6, 0, 4.8, 3.6, GOLD, k, edge=INK, ew=.28, r=1)
        a = math.radians(mix(4, 82, up))
        p.line([(1, .2), (1 - 5.6 * math.cos(a), .2 + 5.6 * math.sin(a))], INK, 1.5, k)
        p.line([(1, .2), (1 - 5.6 * math.cos(a), .2 + 5.6 * math.sin(a))], WOOD, .85, k)
        for q, c in ((-5.4, VERM), (3.7, SAGE)):
            p.poly([(q - .9, 0), (q + .9, 0), (q + .35, 2.1), (q - .35, 2.1)], c, k, edge=INK, ew=.22)
            p.disc(q, 2.6, .62, SKIN, k, edge=INK, ew=.2)


def catalogue(f, i):
    """A page of the book with seventy-four small castles."""
    f.view(0, 0, 10)
    with f.world() as p:
        p.box(-60, -110, 60, 110, PARCH)
        for k in range(40):
            p.line([(-46, 62 - k * 3.2), (46, 62 - k * 3.2)], '#d9bf8c', .12, .7)
        span = f.q[i][1] - f.q[i][0]
        go = cl((f.t - f.q[i][0] + .1) / (span * .42)) * 76
        late = ss((f.t - f.q[i][0] - span * .50) / .8)
        for n in range(74):
            r, c = n // 8, n % 8
            x = -42.4 + c * 12.1 + (.0 if r < 9 else 36.6)
            y = 49.0 - r * 9.2
            tiny(p, x, y - 4, .93, cl(late * 1.6 - ((n * 37) % 74) / 74 * .6), cl(go - n))
        # the painted initial that a chapter begins with
        with p.at(0, 71):
            shape(p, [(-24, -13), (24, -13), (24, 13), (-24, 13)], BLUE, .5)
            shape(p, [(-22.6, -11.6), (22.6, -11.6), (22.6, 11.6), (-22.6, 11.6)], VERM, .3)
            for k in range(11):
                for j in (-1, 1):
                    p.disc(-20 + k * 4, j * 10.2, .55, GOLD, edge=INK, ew=.1)
            glyph(p, str(int(min(74, go))), 0, 0, 21, GOLD, 1, 0, INK, .06)


def ribbon(p, text, x, y, w, h, colour, k=1., sway=0., ground=PARCH, size=None, turn=0.):
    """A speech scroll as painters drew it, with curled ends."""
    if k <= 0:
        return
    with p.at(x, y, turn, .5 + .5 * eo(k)):
        wave = lambda u: 1.0 * math.sin(u * 3.1 + sway)
        for s in (-1, 1):
            q = [(s * w / 2, -h / 2 + wave(s)), (s * (w / 2 + 5), -h / 2 - 2.6 + wave(s)), (s * (w / 2 + 3.2), -1.6 + wave(s)), (s * (w / 2 + 5.6), h / 2 - 2.4 + wave(s)), (s * w / 2, h / 2 + wave(s))]
            shape(p, q, mix_hex(ground, INK, .22), .34)
        us = np.linspace(-1, 1, 24)
        q = [(u * w / 2, -h / 2 + wave(u)) for u in us] + [(u * w / 2, h / 2 + wave(u)) for u in us[::-1]]
        shape(p, q, ground, .42)
        c = p.c
        c.save()
        c.select_font_face('Anton', C.FONT_SLANT_NORMAL, C.FONT_WEIGHT_NORMAL)
        n = size or h * .66
        c.set_font_size(n)
        total = c.text_extents(text)[4]
        n *= min(1, (w - 3) / total)
        c.restore()
        glyph(p, text, 0, wave(0) * .4, n, colour, 1, 0, None)


def title(f, i, rows, y, size, delay=.05, until=None, gap=1.12):
    """Headlines painted on the sky: parchment letters with an ink edge and a red drop."""
    if f.clean:
        return
    t0, j = f.q[i][0] + delay, i if until is None else until
    t1 = f.q[j + 1][0] - .08 if j + 1 < len(f.q) else f.total + 1
    a = ss((f.t - t0) / .14) if t0 > .2 else 1.
    a *= 1 - ss((f.t - t1 + .12) / .12)
    if a <= 0:
        return
    s = f.s
    for k, (text, colour) in enumerate(rows):
        n = min(size, size * 900 / s.width(text, size)) * (1.12 - .12 * a)
        yy = y + k * size * gap
        s.text(text, 540 + n * .035, yy + n * .045, n, col(INK)[:3], a, outline=.13, shadow=False)
        s.text(text, 540, yy, n, col(colour)[:3], a, outline=.055, shadow=False)


# --- time ------------------------------------------------------------------------------
def knocks(q):
    """(time of the throw, time of the hit, size, degrees the bridge gains)."""
    a, b = q[0]
    d = b - a
    out = [(-.14, .20, 11, 7), (a + d * .30, a + d * .30 + .34, 10, 4), (a + d * .74, a + d * .74 + .40, 16, 9)]
    a, b = q[1]
    out += [(a + .02, a + .30, 12, 5), (a + (b - a) * .55, a + (b - a) * .55 + .30, 14, 5)]
    a, b = q[2]
    out += [(a - .05, a + .25, 14, 7), (a + (b - a) * .5, a + (b - a) * .5 + .3, 16, 10)]
    a, b = q[5]
    out += [(a + .05, a + .38, 16, 6), (a + (b - a) * .42, a + (b - a) * .42 + .34, 16, 6), (a + (b - a) * .78, a + (b - a) * .78 + .34, 16, 5)]
    return out


def lifted(t, rows, start=A0):
    """Angle of the bridge: each hit lifts it with a jerk, after the pulse has run along the chain."""
    a = start
    for _, hit, _, gain in rows:
        u = t - hit - .10
        if u > 0:
            a += gain * (eo(u / .22) + .22 * math.exp(-u * 9) * math.sin(u * 40))
    return a


def spin(t, rows):
    return sum(.62 * eo((t - hit - .06) / .26) for _, hit, _, _ in rows)


def cue(q, i, n):
    w = [len(x.replace('*', '')) + 3 for x in LINES[i][0].split('|')]
    return q[i][0] + (q[i][1] - q[i][0]) * sum(w[:n]) / sum(w)


START = (0., 25.4, 9.9)


def draw(f):
    i, t, q = f.i, f.t, f.q
    rows = knocks(q)
    last = max([r for r in rows if t >= r[0]], key=lambda r: r[0], default=rows[0])
    u = (t - last[0]) / (last[1] - last[0])
    after = t - last[1]
    live = i in (0, 1, 2, 5)
    angle, turn = lifted(t, rows), spin(t, rows)
    heat = cl(1 - (after - .06) / .5) if live and after > .06 else 0
    pulse = after / .32 if live and 0 < after < .32 else None
    tx, ty = tip(angle)
    mx, my = mix(HINGE[0], tx, .80), mix(HINGE[1], ty, .80)
    spot = (mx - 2.2 * math.sin(math.radians(angle)), my - 2.2 * math.cos(math.radians(angle)))
    lift = ss(u * 1.6) * (1 - ss((u - .8) / .6)) if live else 0
    you = dict(arms=((mix(18, 72, lift), mix(40, 98, lift)), (mix(8, 60, lift), mix(30, 84, lift))), lean=-5 * lift)
    asks = [dict(u=cl(u), start=(-37, 27), end=spot, size=last[2], arch=5)] if live and 0 <= u < 1 else []
    flash = (*spot, last[2] * .42, after / .35) if live and after >= 0 else None
    hit = cl(1 - after / .3) if live and after >= 0 else 0

    if i in (0, 1, 2, 5, 6):
        cx, cy, z = f.track([(0, START), ((1, -.1), (24, 19, 17.5)), ((2, -.1), (-9, 26, 14.6)), ((2, .9), (-9, 31, 12.6)),
                             (5, START), ((5, 1.2), (0, 27, 9.7)), ((6, -.1), (11.5, 43, 14.5))], .7)
        f.view(cx, cy, z + (.10 * f.since(i) if i != 6 else 0))
        f.shake(7 * cl(1 - after / .16) if live and after > 0 else 0)
        them = {}
        if i == 0:
            heat = max(heat, .7)
            k = ss((t - cue(q, 0, 1) + .1) / .22)                                   # they go quiet
            them = dict(arms=tuple((mix(a, c, k), mix(b, d, k)) for (a, b), (c, d) in zip(DOWN, EARS)), lean=5 * k)
        elif i == 5:                                                              # now they turn it themselves
            k = .5 + .5 * math.sin(t * 9)
            them = dict(x=40.5, arms=((mix(-6, 26, k), mix(6, 22, k)), (mix(-22, 8, k), mix(-6, 8, k))), lean=6 + 5 * k)
            turn += 1.4 * (t - q[5][0])
            heat = max(heat, .55)
        if i == 6:
            angle, asks, flash = 88, [], None
        scene(f, angle, turn, heat, pulse, hit, you, them, asks, flash=flash)
        if i == 5:
            ring(f, ss((t - cue(q, 5, 1) + .15) / .8))
        if i == 6:
            banners(f)
        page(f)
        if i == 0:
            title(f, 0, [('SHUT OUT', '#fff3d2')], 372, 290)
    elif i == 3:
        k = ss((t - q[3][0] + .1) / (q[3][1] - q[3][0] - .1))
        f.view(0, mix(22, 26, k), mix(9.7, 10.4, k))
        f.shake(8 * cl(1 - (t - q[3][1] + .12) / .3) if t > q[3][1] - .12 else 0)
        outside(f, k)
        page(f)
    elif i == 4:
        k = cl((t - q[4][0] + .1) / (q[4][1] - q[4][0]))
        beat = (t - q[4][0]) * 2.1
        fist = max(0, math.sin(beat * math.pi)) ** 3
        f.view(mix(6, 10, k), mix(33, 30, k), mix(9.6, 10.6, k))
        f.shake(8 * cl((fist - .9) * 9))
        inside(f, fist, ss(k * 1.6))
        page(f)
    elif i == 7:
        catalogue(f, 7)
        page(f)
    elif i == 8:                                                                  # the page is turned: the same castle, the other way round
        k = ss((t - cue(q, 8, 1) + .15) / .55)
        beat = ((t - q[8][0]) * 1.5) % 1
        lift = ss(beat * 2.4) * (1 - ss((beat - .5) / .3))
        side = math.cos(math.pi * k)
        ang = 62 + 5 * math.sin(t * 5) + 6 * eo(cl(k * 1.5))
        f.view(*START)
        tx, ty = tip(ang)
        spot = (mix(HINGE[0], tx, .8) - 2, mix(HINGE[1], ty, .8) - 1)
        scene(f, ang, t * 1.8, .7, None, 0, dict(arms=((mix(18, 72, lift), mix(40, 98, lift)), (mix(8, 60, lift), mix(30, 84, lift)))), {},
              [dict(u=cl(beat * 2 - .3), start=(-37, 27), end=spot, size=13, arch=5)] if .15 < beat < .65 else (), swap=k > .5)
        f._bake()
        if k > .5:
            f.img = f.img[:, ::-1].copy()
        w = max(2, int(W * abs(side)))
        if w < W - 2:
            leaf = cv2.resize(f.img, (w, H), interpolation=cv2.INTER_AREA)
            base = np.full_like(f.img, 0)
            base[:] = [int(v * 255) for v in col('#6b4a2c')[2::-1]]
            x0 = (W - w) // 2
            base[:, x0:x0 + w] = cv2.convertScaleAbs(leaf, alpha=.55 + .45 * abs(side))
            f.img = base
        page(f)
        title(f, 8, [('EITHER WAY', '#fff3d2')], 360, 250, delay=cue(q, 8, 1) - q[8][0] + .3)
    else:
        peace(f, i, t, q)
        page(f)
        if i == 10:
            back = ss((t - cue(q, 10, 1) - .45) / .3)
            if back > 0:
                f.s.c.push_group()
                title(f, 10, [('SHUT OUT', '#fff3d2')], 372, 290, delay=-9)
                f.s.c.pop_group_to_source()
                f.s.c.paint_with_alpha(back)
            else:
                title(f, 10, [('TALK AT EIGHT?', '#fff3d2')], 350, 210, delay=.55)


def ring(f, k):
    """Push and pull as one endless chain: over the top to them, under the water back to you."""
    if k <= 0:
        return
    with f.world() as p:
        cx, cy, rx, ry = 1.0, 15, 47, 40
        n = 34
        for j in range(n):
            u = ((j + (f.t * 2.4) % 1) / n) % 1
            if u > k:
                continue
            a = math.pi - 2 * math.pi * u
            x, y = cx + rx * math.cos(a), cy + (ry if math.sin(a) > 0 else 24) * math.sin(a)
            if abs(math.sin(a)) < .42:                                            # the two people are the ends of it
                continue
            tone = VERM if math.sin(a) > 0 else SAGE
            with p.at(x, y, math.degrees(math.atan2(-ry * math.cos(a), rx * math.sin(a))), 1.55):
                q = [(-1.7, 1.7), (1.9, 0), (-1.7, -1.7), (-.8, 0)]
                p.poly(q, None, edge=INK, ew=1.3)
                p.poly(q, None, edge=PARCH, ew=.8)
                p.poly(q, tone)


def banners(f):
    t = f.t
    for n, (x, text, tone, dark) in enumerate(((-1.5, 'DEMAND', VERM, VERMD), (24.5, 'WITHDRAW', SAGED, '#114a40'))):
        k = eo((t - f.q[6][0] - .15 - n * .42) / .5)
        if k <= 0:
            continue
        with f.world() as p:
            w, h = 11.4, 38 * k
            sway = lambda v: .8 * math.sin(t * 2.6 + v * .16 + n * 2) * v / 38
            left = [(x - w + sway(v), 66 - v) for v in np.linspace(0, h, 14)]
            right = [(x + w + sway(v), 66 - v) for v in np.linspace(0, h, 14)]
            q = left + [(x - w * .5 + sway(h), 66 - h - 5 * k), (x + sway(h), 66 - h), (x + w * .5 + sway(h), 66 - h - 5 * k)] + right[::-1]
            shape(p, q, tone, .5)
            with p.clip(q):
                hatch(p, q, 1.6, dark, .3, .5)
                p.line([(a + 1.2, b) for a, b in left], GOLD, .7)
                p.line([(a - 1.2, b) for a, b in right], GOLD, .7)
                s = sway(20)
                p.disc(x + s, 47, 8.2, PARCH, edge=INK, ew=.4)
                if n == 0:                                                        # a fist
                    p.box(x - 3.4 + s, 38, x + 3.4 + s, 45, VERM, edge=INK, ew=.4)
                    p.box(x - 4.6 + s, 44, x + 4.6 + s, 52, SKIN, edge=INK, ew=.4, r=2)
                    for d in (-2.4, 0, 2.4):
                        p.line([(x + d + s, 47.5), (x + d + s, 51.6)], INK, .3)
                    p.box(x - 4.9 + s, 45.2, x + 1.2 + s, 47.8, SKIN, edge=INK, ew=.36, r=1.2)
                else:                                                             # a closed gate
                    p.box(x - 5 + s, 41.5, x + 5 + s, 52, STONE, edge=INK, ew=.4)
                    for d in (-5, -1.4, 2.2):
                        p.box(x + d + s, 51.6, x + d + 2.8 + s, 54, STONE, edge=INK, ew=.36)
                    p.box(x - 3 + s, 41.5, x + 3 + s, 49.4, WOOD, edge=INK, ew=.4)
                    for d in (-1, 1):
                        p.line([(x + d + s, 41.6), (x + d + s, 49.2)], INK, .3)
                glyph(p, text, x + sway(31), 34.2, 7.2 if n == 0 else 5.6, PARCH, 1, 0, INK, .06)
            p.line([(x - w - 1.6, 66.4), (x + w + 1.6, 66.4)], INK, 1.9)
            p.line([(x - w - 1.4, 66.4), (x + w + 1.4, 66.4)], GOLD, 1.1)


def peace(f, i, t, q):
    """The hand goes down, the winch goes still, the bridge comes down by itself."""
    a, b = q[9]
    calm = ss((t - a - .1) / .9)
    if i == 9:
        f.view(*f.track([(9, (14, 18, 13.5)), ((9, (b - a) * .45), START)], .9))
        drop = ss((t - a - (b - a) * .35) / ((b - a) * .75))
        ang = mix(88, 46, drop)
        turn = 3 - 1.6 * drop + .5 * (1 - calm)
        fall = cl((t - a - (b - a) * .42) / .8)
        arm = mix(1, 0, calm)
        lost = [dict(u=0, start=(mix(-33, -21, fall), mix(30, -13, fall * fall)), end=(0, 0), size=12 * (1 - .3 * fall), turn=-160 * fall)] if fall < 1 else []
        scene(f, ang, turn, .8 * (1 - calm), None, 0, dict(arms=((mix(-74, 66, arm), mix(-60, 90, arm)), (mix(-96, 52, arm), mix(-90, 80, arm)))),
              dict(arms=tuple((mix(u, x, drop), mix(v, y, drop)) for (u, v), (x, y) in zip(EARS, DOWN)), lean=5 * (1 - drop)), lost, pawl=calm, splash=(-21, t - a - (b - a) * .42 - .78))
        return
    half = cue(q, 10, 1)
    f.view(*START)
    if t < half + .30:
        go = ss((t - q[10][0] + .15) / (half - q[10][0]))
        ang = mix(46, 0, ss(go * 1.5))
        walk = cl((t - q[10][0] - .35) / (half - q[10][0]))
        step = .8 * math.sin(t * 9) * (0 < walk < 1)
        x = mix(44.2, -14, ss(walk))
        scene(f, ang, 1.4 - 1.2 * go, 0, None, 0, dict(x=mix(-42.5, -38, go), arms=((-14, 14), (-60, -40))),
              dict(x=x, y=mix(0, .6, cl((HINGE[0] + 2 - x) / 2)), arms=((-30, 4), (-100, -80)), step=step), dusk=.0, pawl=1)
    else:                                                                         # and again: the hand goes up, the bridge with it
        k = eo((t - half - .30) / .35)
        rise = mix(0, A0, k)
        x = mix(-14, 44.2, eo((t - half - .30) / .5))
        scene(f, rise, .2 - .2 * k, .7 * (1 - ss((t - half - .7) / .6)), None, 0, dict(arms=((mix(-14, 18, k), mix(14, 40, k)), (mix(-60, 8, k), mix(-40, 30, k)))),
              dict(x=x, y=0, arms=DOWN, step=.8 * math.sin(t * 24) * (k < 1)))


def cover(f):
    f.view(0, 34.6, 9.9, 1010)
    a = 52
    tx, ty = tip(a)
    spot = (mix(HINGE[0], tx, .8) - 1.6, mix(HINGE[1], ty, .8) - 1.2)
    scene(f, a, .5, 1., None, .0, dict(arms=((66, 92), (52, 80)), lean=-4), dict(lean=5), [dict(u=.70, start=(-37, 27), end=spot, size=19, arch=6)])
    page(f)
    title(f, 0, [('THEY', '#fff3d2'), ('PULL UP', '#ffc93f')], 360, 250, delay=-1, gap=1.0)


# --- sound -------------------------------------------------------------------------------
def lute(m, a, b, notes, step, gain=.13):
    """A plucked tune of our own in an old mode, with a drone under it."""
    k = 0
    while a + k * step < b - .05:
        n = notes[k % len(notes)]
        if n:
            m.put(m.music, m.note('harp', n, 1.3), a + k * step, gain * (1.15 if k % 6 == 0 else .8), (-1) ** k * .25)
        k += 1


def sound(m):
    m.score('time', energy=0.)
    tune = (62, 0, 69, 65, 0, 69, 60, 0, 67, 64, 0, 67, 62, 0, 65, 69, 72, 69, 67, 0, 64, 62, 0, 0)
    step = m.seconds / (24 * max(1, round(m.seconds / (24 * .205))))
    lute(m, 0, m.at(3) - .1, tune, step)
    lute(m, m.at(5), m.at(7) - .1, tune[6:] + tune[:6], step)
    lute(m, m.at(7), m.at(9) - .1, tuple(n + 5 if n else 0 for n in tune), step, .10)
    lute(m, m.at(9) + .6, m.seconds, tuple(n + 12 if n and k % 2 == 0 else n for k, n in enumerate(tune)), step, .12)
    for k in range(int(m.seconds / (step * 6))):                                    # a small drum
        if not m.at(3) - .2 < k * step * 6 < m.at(5) - .2:
            m.put(m.music, m.knock(96), k * step * 6, .30)
            m.put(m.music, m.knock(150), k * step * 6 + step * 4, .16)
    for go, hit, size, _ in knocks(m.q):
        m.fx(m.whoosh(.34, 300, 2200), max(0, go), .22, -.4)
        m.fx(m.knock(120 - size), hit, .55 + size * .03, -.1)
        m.fx(m.boom(.9, 58), hit, .22 + size * .015, -.1)
        for k in range(4):                                                        # the chain, then the ratchet
            m.fx(m.clank(700 + 90 * k), hit + .05 + k * .035, .10, .1 + k * .1)
        m.fx(m.clank(240), hit + .12, .34, .5)
        m.fx(m.groan(.5, 120, 170), hit + .12, .30, 0)
    m.fx(m.groan(m.q[3][1] - m.q[3][0], 70, 110), m.at(3), .6)
    m.fx(m.boom(2.2, 38), m.q[3][1] - .08, .95)
    m.fx(m.rumble(m.q[4][1] - m.q[4][0] + .3, 70), m.at(4) - .1, .6)
    for k in range(4):
        m.fx(m.boom(1.2, 40), m.at(4) + (k + .5) / 2.1, .75, -.5)
        m.fx(m.knock(70), m.at(4) + (k + .5) / 2.1, .6, -.5)
    for k in range(int((m.q[5][1] - m.q[5][0]) * 5)):
        m.fx(m.clank(300 + 40 * (k % 2)), m.at(5) + .1 + k / 5, .14, .5)
    for n in range(2):
        m.fx(m.whoosh(.5, 200, 1600, False), m.at(6) + .15 + n * .42, .4, n - .5)
        m.fx(m.boom(1., 60), m.at(6) + .55 + n * .42, .35, n - .5)
    d = (m.q[7][1] - m.q[7][0]) * .42
    for k in range(37):
        m.fx(m.tick(900 + 14 * k), m.at(7) + d * k / 37, .16, (k % 8) / 5 - .7)
    m.fx(m.groan(1.2, 90, 130), m.at(7) + (m.q[7][1] - m.q[7][0]) * .55, .4)
    m.fx(m.whoosh(.7, 300, 3800), m.at(8) + (m.q[8][1] - m.q[8][0]) * .44, .55)
    m.fx(m.knock(110), m.at(8) + .25, .5, -.4)
    m.fx(m.knock(110), m.at(8) + (m.q[8][1] - m.q[8][0]) * .85, .5, .4)
    m.fx(m.rush(.6, 500, 2600), m.at(9) + (m.q[9][1] - m.q[9][0]) * .42 + .75, .32, -.4)
    m.fx(m.groan(1.8, 90, 60), m.at(9) + .8, .35)
    m.fx(m.clank(200), m.at(9) + .25, .3, .5)
    m.fx(m.boom(1.4, 52), m.at(10) + .9, .5)
    for k in range(6):
        m.fx(m.knock(210 + 20 * (k % 2)), m.at(10) + .5 + k * .24, .18, .5 - k * .15)
    m.fx(m.clank(240), m.at(10) + (m.q[10][1] - m.q[10][0]) * .68, .4, .4)
