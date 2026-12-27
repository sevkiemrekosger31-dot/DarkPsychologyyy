"""A copier as big as a building, with a mail room inside that checks envelopes and never opens them. Units are feet, the floor is y = 0.

Seventies colours, flat light, hard cuts and whip pans: a comedy with a conveyor belt.
"""
import functools
import math

import cv2
import numpy as np

from studio.cut import C, GOLD, H, RED, W, WHITE, Art, cl, col, eo, mix, ss
from studio.mind import curve, mix_hex

ID = 'because-copier'
TOPIC = 'Empty reasons and the word because'
KIND = 'why you do this'
OBJECT = 'a mail room that only checks envelopes'
TITLE = "93% Said Yes to a Reason That Wasn't One"
ABOUT = ('In a small study at one New York copier, published in 1978, an empty reason worked almost as well as a real one, but only for a small favor. '
         'The groups had 15 to 25 people, and later partial repeats did not find the same pattern, so take it as a warning, not as a law. '
         'The mail room is a picture, not anatomy. Use it to notice reasons that are not there.')
TAGS = ['Persuasion', 'Critical Thinking', 'Dark Psychology', 'Psychology Experiment', 'Social Psychology', 'Psychology Facts']
SOURCES = [
    ('Five pages: 60 percent agreed without a reason, 93 with an empty one, 94 with a real one; groups of 15 to 16', 'https://jamesclear.com/wp-content/uploads/2015/03/copy-machine-study-ellen-langer.pdf'),
    ('Twenty pages: 24 percent without a reason, 24 with an empty one, 42 with a real one; groups of 24 to 25', 'https://jamesclear.com/wp-content/uploads/2015/03/copy-machine-study-ellen-langer.pdf'),
    ('The study is small and noisy, and is often misreported as proof that the word because works by itself', 'https://statmodeling.stat.columbia.edu/2024/03/06/mindlessness-in-the-interpretation-of-a-study-on-mindlessness/'),
    ('A later partial replication did not find the same pattern in its first three studies', 'https://sources.mandala.library.virginia.edu/node/108551'),
]
LINES = [
    ("You'd probably let a stranger|cut ahead for one *empty word.*", None, .24),
    ('New York, the seventies.|One *small* study, one copier.', None, .22),
    ('Five pages, no reason given?|*Sixty* percent said yes.', None, .22),
    ("Because *I'm in a rush?*|*Ninety-four.*", None, .22),
    ("Because *I have to make copies?*|That's not a reason. That's an *echo.*", None, .26),
    ('And *ninety-three* percent|still said yes.', None, .30),
    ('Picture a *mail room* in your head.|It checks that a reason *came.*', None, .16),
    ('It never *opens* it.', None, .66),
    ("The inspector's asleep.|It's only *five pages.*", None, .26),
    ('So they asked for *twenty.*', None, .48),
    ('He woke *up.*|The empty reason fell to *twenty-four.*', None, .22),
    ('Same as no reason.|A real one got *forty-two.*', None, .30),
    ("It was never a *magic* word.|You just weren't *checking.*", None, .30),
    ('So when you hear it,|say the reason back *in your head.*', None, .24),
    ('If it only repeats the request,|the envelope is *empty.*', None, .32),
    ('Skip that, and...', None, .06),
]

BEIGE, CREAM, AVO, RUST, MUST, BROWN, INKY = '#e3cf9f', '#f8edcf', '#7d8b3a', '#d2571f', '#e6a52c', '#6b3f22', '#3a2314'
FLOOR_Y = 1320                                                             # screen height of the floor in the wide pictures
BELT, STACKS = 19.6, (-12., 0., 12.)
SMALL, LARGE = (60, 94, 93), (24, 42, 24)                                   # no reason, real reason, empty reason


# --- letters inside the drawing --------------------------------------------------------
def words(p, s, x, y, size, colour, a=1., turn=0., edge=None, ew=.1, align='c', fit=None, family='Anton', deep=None):
    c = p.c
    c.save()
    c.translate(x, y)
    c.rotate(math.radians(turn))
    c.scale(1, -1)
    c.select_font_face(family, C.FONT_SLANT_NORMAL, C.FONT_WEIGHT_NORMAL)
    c.set_font_size(100)
    w = c.text_extents(s)[4] / 100
    if fit and w * size > fit:
        size = fit / w
    c.scale(size / 100, size / 100)
    x0 = -w * 50 if align == 'c' else 0 if align == 'l' else -w * 100
    c.set_line_join(C.LINE_JOIN_ROUND)
    if deep:
        for k in range(10, 0, -1):
            c.move_to(x0 + k * deep[0] * 10 / size, k * deep[1] * 10 / size)
            c.text_path(s)
        c.set_source_rgba(*col(deep[2], a))
        c.fill()
    c.move_to(x0, 0)
    c.text_path(s)
    if edge:
        c.set_source_rgba(*col(edge, a))
        c.set_line_width(ew / size * 200)
        c.stroke_preserve()
    c.set_source_rgba(*col(colour, a))
    c.fill()
    c.restore()
    return w * size


# --- people of 1977, no faces -------------------------------------------------------------
def person(p, x, y, h=5.7, face=1, top=RUST, pants=CREAM, skin='#e0aa82', hair='#4a2a16', style='long', arms=((-80, -70), (-100, -95)), step=0., lean=0., look=0.,
           collar=CREAM, vest=None, tash=False, a=1.):
    """Bell-bottoms and wide collars. Returns the front hand in world units."""
    dark = lambda c, k=.25: mix_hex(c, '#2a1408', k)
    if a < 1:
        p.c.push_group()

    def arm(pair, tone, sx=0.):
        u, v = math.radians(pair[0]), math.radians(pair[1])
        ex, ey = sx + .15 * math.cos(u), .755 + .15 * math.sin(u)
        hx, hy = ex + .15 * math.cos(v), ey + .15 * math.sin(v)
        p.line([(sx, .755), (ex, ey), (hx, hy)], INKY, .074)
        p.line([(sx, .755), (ex, ey), (hx, hy)], tone, .060)
        p.disc(hx + .02 * math.cos(v), hy + .02 * math.sin(v), .028, skin)
        return hx + .02 * math.cos(v), hy + .02 * math.sin(v)

    with p.at(x, y, lean * face, h, sx=h * face):
        arm(arms[1], dark(top), -.02)
        for s in (-1, 1):
            q = s * (.045 + .17 * step)
            k = q * .55 + .02 * abs(step)
            tone = pants if s > 0 else dark(pants, .18)
            p.poly([(s * .012 - .052, .49), (s * .012 + .052, .49), (k + .038, .26), (q + .082, .035), (q - .070, .035), (k - .042, .26)], tone, edge=INKY, ew=.008)
            p.poly([(q - .055, 0), (q + .098, 0), (q + .095, .022), (q + .03, .045), (q - .055, .042)], dark(BROWN, .4))
        if style == 'long':
            p.poly(curve([(-.09, .99), (-.115, .84), (-.12, .66), (-.03, .64), (.02, .80), (.02, .98)], 8), dark(hair))
        p.poly(curve([(-.066, .815), (.058, .815), (.092, .755), (.078, .62), (.072, .465), (-.078, .465), (-.076, .62), (-.096, .755)], 8), top, edge=INKY, ew=.008)
        if vest:
            p.poly(curve([(-.07, .80), (.0, .81), (.03, .66), (.03, .47), (-.078, .465), (-.076, .62), (-.09, .755)], 8), vest, edge=INKY, ew=.006)
        p.line([(-.074, .482), (.070, .482)], dark(BROWN, .2), .026)
        p.box(.022, .468, .052, .496, MUST)
        p.poly([(.0, .82), (.066, .815), (.098, .735), (.048, .765)], collar, edge=INKY, ew=.006)
        p.line([(.004, .80), (.008, .86)], skin, .046)
        with p.at(.006, .85, look):
            if style == 'afro':
                p.disc(-.005, .072, .122, hair, edge=INKY, ew=.007)
            p.disc(.018, .052, .058, skin, squash=1.18)
            p.poly([(.066, .064), (.094, .040), (.068, .030)], skin)
            if style == 'long':
                p.poly(curve([(.074, .092), (.03, .135), (-.045, .125), (-.082, .06), (-.09, -.06), (-.035, -.05), (-.022, .05), (.02, .092)], 8), hair, edge=INKY, ew=.005)
            elif style == 'short':
                p.poly(curve([(.074, .085), (.055, .13), (-.02, .138), (-.062, .10), (-.064, .03), (-.03, -.005), (-.015, .045), (.012, .08)], 8), hair, edge=INKY, ew=.005)
                p.line([(-.010, .055), (-.004, .005)], hair, .024)
            elif style == 'bun':
                p.poly(curve([(.074, .09), (.03, .13), (-.035, .125), (-.062, .08), (-.052, .03), (-.02, .03), (.02, .09)], 8), hair)
                p.disc(.0, .155, .042, hair, edge=INKY, ew=.005)
            else:
                p.poly(curve([(.07, .115), (.03, .135), (-.03, .12), (-.05, .05), (-.02, .04), (.0, .09)], 6), hair)
            if tash:
                p.line([(.050, .022), (.084, .018)], hair, .020)
        hx, hy = arm(arms[0], top)
    if a < 1:
        p.c.pop_group_to_source()
        p.c.paint_with_alpha(a)
    q = math.radians(lean * face)
    u, v = hx * h * face, hy * h
    return x + u * math.cos(q) - v * math.sin(q), y + u * math.sin(q) + v * math.cos(q)


def stranger(p, x, y, **kw):
    return person(p, x, y, **{**dict(h=5.9, top=MUST, pants='#8a4a24', hair='#24140c', style='afro', tash=True, skin='#a86f48', collar='#f8edcf', vest='#5c6a2c'), **kw})


def you(p, x, y, **kw):
    return person(p, x, y, **{**dict(h=5.6, top=RUST, pants='#4f6f78', hair='#5a2e16', style='long', skin='#eebf98'), **kw})


def inspector(p, x, y, face=-1, **kw):
    return person(p, x, y, **{**dict(h=5.5, face=face, top='#f1e3bd', pants='#4c5626', vest='#5c6a2c', hair='#8a8274', style='bald', tash=True, skin='#e6b48e', collar=RUST), **kw})


def pages(p, x, y, n=5, turn=0., s=1.):
    with p.at(x, y, turn, s):
        for k in range(n):
            q = (k - n / 2) * .09
            p.poly([(-.42 + q, -.55 + q * .6), (.42 + q, -.55 + q * .6), (.42 + q, .55 + q * .6), (-.42 + q, .55 + q * .6)], '#fffaf0', edge=INKY, ew=.03)
        for k in range(4):
            p.line([(-.05, .35 - .2 * k), (.42, .35 - .2 * k)], '#a8926a', .035)


# --- envelopes and parcels -----------------------------------------------------------------
def envelope(p, x, y, w=5., turn=0., flap=0., mark='', a=1., xray=0., label='REASON'):
    """flap: 0 shut, 1 wide open. mark: a rubber stamp across the front."""
    b = w * .32
    with p.at(x, y, turn):
        q = w / 2
        lift = mix(-1, 1, ss(flap))
        if flap > .5:                                                     # the flap stands up behind
            p.poly([(-q, b), (q, b), (0, b + b * 1.05 * lift)], '#ead9ac', edge=INKY, ew=w * .012)
            p.poly([(-q * .82, b), (q * .82, b), (0, b + b * .85 * lift)], '#c98d4a')
        p.box(-q, -b, q, b, CREAM, a, edge=INKY, ew=w * .014, r=w * .015)
        n = 14
        for k in range(n):                                                # striped border
            u = -q + 2 * q * k / n
            tone = RUST if k % 2 else AVO
            for s in (-1, 1):
                p.poly([(u, s * b), (u + 2 * q / n * .62, s * b), (u + 2 * q / n * .62 + w * .012, s * (b - w * .035)), (u + w * .012, s * (b - w * .035))], tone, a)
        if flap > .5:
            hole = [(-q * .93, b * .98), (q * .93, b * .98), (0, b * .10)]
            p.poly(hole, p.shade(0, b, 0, 0, [(0, '#5a3218'), (1, '#1d0f08')]), edge=INKY, ew=w * .012)
        else:
            p.line([(-q, b), (0, mix(-.02, .5, ss(flap * 2)) * b), (q, b)], INKY, w * .014, a)
            p.line([(-q, -b), (-q * .32, -b * .12)], INKY, w * .006, .45 * a)
            p.line([(q, -b), (q * .32, -b * .12)], INKY, w * .006, .45 * a)
        if xray > 0:
            p.box(-q * .9, -b * .82, q * .9, b * .8, '#2f4a4c', .92 * xray, r=w * .02)
            p.box(-q * .78, -b * .62, q * .78, b * .6, None, xray, edge='#9fe0d2', ew=w * .008, r=w * .02)
            words(p, 'NOTHING', 0, -b * .26, w * .20, '#9fe0d2', xray)
        else:
            words(p, label, 0, -b * .72, w * (.21 if flap <= .5 else .17), BROWN, a)
        if mark and xray < .3:
            words(p, mark, q * .42, b * .02, w * .19, '#2f8f4a' if mark == 'YES' else '#c0301a', .92, 14, edge=None)
            p.c.save()
            p.c.translate(q * .42, b * .16)
            p.c.rotate(math.radians(14))
            p.box(-w * .2, -w * .075, w * .2, w * .12, None, .92, edge='#2f8f4a' if mark == 'YES' else '#c0301a', ew=w * .014, r=w * .02)
            p.c.restore()


def parcel(p, x, y, s=1., turn=0.):
    with p.at(x, y, turn, s):
        p.box(-4.2, 0, 4.2, 6.2, p.shade(0, 6.2, 0, 0, [(0, '#c98a4c'), (1, '#9a5f2e')]), edge=INKY, ew=.12, r=.12)
        p.poly([(-4.2, 6.2), (4.2, 6.2), (3.6, 6.8), (-3.6, 6.8)], '#dca468', edge=INKY, ew=.10)
        for q in (-2.6, 2.6):
            p.line([(q, 0), (q, 6.2), (q * .9, 6.8)], '#f1e3bd', .20)
            p.line([(q, 0), (q, 6.2), (q * .9, 6.8)], '#8a6a3c', .05)
        p.line([(-4.2, 1.2), (4.2, 1.2)], '#f1e3bd', .20)
        p.box(-3.0, 1.9, 3.0, 5.4, CREAM, edge=INKY, ew=.09)
        words(p, '20', 0, 3.05, 2.5, RUST)
        words(p, 'PAGES', 0, 2.12, .95, BROWN)


def moth(p, x, y, t, s=.3):
    k = .35 + .65 * abs(math.sin(t * 16))
    for q in (-1, 1):
        p.poly(curve([(x, y + .1 * s), (x + q * 1.1 * s * k, y + .85 * s), (x + q * 1.25 * s * k, y + .1 * s), (x + q * .5 * s * k, y - .5 * s)], 6), '#b8a078', edge=INKY, ew=s * .07)
        p.disc(x + q * .75 * s * k, y + .35 * s, .13 * s, BROWN)
    p.line([(x, y + .45 * s), (x, y - .45 * s)], INKY, .16 * s)


# --- the machine ----------------------------------------------------------------------------
@functools.lru_cache(None)
def shell():
    """The copier, its front cut away. The mail room and the optics bay are holes."""
    def hole(p, x0, y0, x1, y1):
        for k, (e, c) in enumerate(((1.15, INKY), (1.05, CREAM), (.72, '#b04416'), (.60, RUST), (.22, INKY), (.14, '#cfd2c4'))):
            p.box(x0 - e, y0 - e, x1 + e, y1 + e, c, r=.9 if k < 2 else .5)
        r = np.random.default_rng(4)                                       # foam in the wall
        for a, b in r.random((420, 2)):
            u = a * 2 * (x1 - x0 + y1 - y0)
            d = .28 + .26 * b
            if u < x1 - x0:
                q = (x0 + u, y0 - d)
            elif u < x1 - x0 + y1 - y0:
                q = (x1 + d, y0 + u - (x1 - x0))
            elif u < 2 * (x1 - x0) + y1 - y0:
                q = (x0 + u - (x1 - x0) - (y1 - y0), y1 + d)
            else:
                q = (x0 - d, y0 + u - 2 * (x1 - x0) - (y1 - y0))
            p.disc(*q, .05 + .06 * b, '#f0905a' if b > .5 else '#9a3a12')
        p.c.save()
        p.c.set_operator(C.OPERATOR_CLEAR)
        p.c.rectangle(x0, y0, x1 - x0, y1 - y0)
        p.c.fill()
        p.c.restore()

    def paint(p):
        for x in (-17, 17):                                               # castors
            p.box(x - 1.3, .7, x + 1.3, 1.6, '#4a4034')
            p.disc(x, .72, .72, '#241a12', edge='#8a7a60', ew=.18)
        p.box(-20, 1.4, 20, 36.2, p.shade(-20, 0, 20, 0, [(0, '#f0dfb2'), (.5, '#e6d2a0'), (1, '#c4a970')]), edge=INKY, ew=.16, r=1.5)
        p.box(-19.5, 1.9, 19.5, 13.7, p.shade(0, 13.7, 0, 1.9, [(0, '#94a24a'), (1, '#66732c')]), edge=INKY, ew=.12, r=.7)      # avocado doors
        for x0, x1 in ((-19, -6.4), (-5.9, 5.9), (6.4, 19)):
            p.box(x0, 2.4, x1, 13.2, None, edge='#54601f', ew=.12, r=.6)
            p.box(x0 + .12, 2.52, x1 - .12, 13.3, None, edge='#b0bd68', ew=.05, r=.6)
            for k in range(1, 5):                                          # a ruler for the piles: a quarter each
                p.line([(x0 + .5, k * 3.5), (x0 + 1.5, k * 3.5)], '#e8dfae', .07, .8)
        p.box(-20, 13.7, 20, 15.0, '#8a4f28', edge=INKY, ew=.10)              # wood grain
        r = np.random.default_rng(1)
        for y in np.arange(13.85, 14.95, .13):
            p.line(curve([(x, y + .04 * math.sin(x * .7 + y * 9) + .02 * r.normal()) for x in range(-20, 21, 4)], 5, False), '#5e3216' if r.random() < .6 else '#a8683a', .045, .8)
        for x, s in zip(STACKS, ('NO REASON', 'IN A RUSH', 'TO MAKE COPIES')):
            p.box(x - 3.9, 13.35, x + 3.9, 14.05, '#1c120a', edge='#d8d2bc', ew=.14, r=.3)
            words(p, s, x, 14.28, .62, CREAM)
        hole(p, -18.4, 16.4, 18.4, 28.8)
        hole(p, -18.4, 31.0, 18.4, 34.9)
        p.box(-20.6, 35.6, 20.6, 36.6, '#efe0b6', edge=INKY, ew=.12, r=.3)      # the deck
        p.box(-17.4, 36.35, 9.2, 36.75, '#8fc4b4', edge=INKY, ew=.10)
        p.poly([(10.6, 36.6), (20.4, 36.6), (20.4, 40.4), (12.0, 39.2)], '#8a4f28', edge=INKY, ew=.12)     # the console
        p.poly([(11.3, 37.0), (19.9, 37.0), (19.9, 39.9), (12.4, 38.85)], '#3b2a1c')
        for k in range(3):
            p.disc(12.8 + k * .95, 37.75, .34, (CREAM, MUST, RUST)[k], edge=INKY, ew=.06)
        for q in (-18.9, 18.9):
            for y in (17, 22.6, 28, 32.9):
                p.disc(q + (.45 if q > 0 else -.45), y, .16, '#a08a5a', edge=INKY, ew=.05)
        p.poly([(-23.6, 27.6), (-19.6, 26.2), (-19.6, 22.6), (-23.6, 22.2)], '#cfd2c4', edge=INKY, ew=.12)         # the chute
        p.poly([(-23.2, 27.0), (-19.6, 25.8), (-19.6, 23.0), (-23.2, 22.7)], '#3b2a1c')
    return Art(-24, 0, 21, 41, 60, paint, grain=.045, seed=3)


@functools.lru_cache(None)
def office():
    """The mail room itself, without its moving parts."""
    def paint(p):
        x0, y0, x1, y1 = -18.5, 16.3, 18.5, 28.9
        p.box(x0, y0, x1, y1, p.shade(0, y1, 0, y0, [(0, '#8a5228'), (.5, '#b06a34'), (1, '#8f5228')]))
        for x in np.arange(x0, x1, 1.15):                                   # wood panelling
            p.line([(x, y0), (x, y1)], '#6a3a1a', .07)
            p.line([(x + .08, y0), (x + .08, y1)], '#cf8a4e', .035)
        p.box(x0, y0, x1, y0 + .7, '#d9b980', edge=INKY, ew=.08)               # floor
        for n, x in enumerate(np.arange(x0, x1, 1.6)):
            p.box(x, y0 + .45, x + .8, y0 + .7, '#8a9640' if n % 2 else '#f1e3bd')
        r = np.random.default_rng(9)
        for i in range(7):                                                  # pigeonholes
            for j in range(4):
                x, y = 4.6 + i * 1.45, 21.9 + j * 1.35
                if x > 14.5:
                    continue
                p.box(x, y, x + 1.35, y + 1.25, '#4a2812', edge='#d99a58', ew=.10)
                for k in range(int(r.integers(0, 4))):
                    p.box(x + .15, y + .08 + k * .17, x + 1.15 + .1 * r.random(), y + .2 + k * .17, (CREAM, '#f0c987', '#e8ddc0')[k % 3], edge='#7a5a34', ew=.02)
        p.box(4.3, 21.55, 14.9, 21.85, '#d99a58', edge=INKY, ew=.06)
        p.box(-17.4, 22.6, -12.6, 27.4, CREAM, edge=INKY, ew=.12)              # a notice
        p.box(-17.1, 22.9, -12.9, 27.1, RUST)
        for k, s in enumerate(('EVERY', 'REASON', 'WELCOME')):
            words(p, s, -15, 25.75 - k * 1.25, 1.12, CREAM, fit=3.7)
        p.disc(-9.6, 25.9, 1.35, '#f8edcf', edge=INKY, ew=.24)                 # clock
        for k in range(12):
            u = k * math.pi / 6
            p.line([(-9.6 + 1.0 * math.sin(u), 25.9 + 1.0 * math.cos(u)), (-9.6 + 1.18 * math.sin(u), 25.9 + 1.18 * math.cos(u))], INKY, .09)
        for y, c in ((28.35, '#cfd2c4'), (27.95, '#a3ad58')):                   # pipes
            p.line([(x0, y), (x1, y)], INKY, .34)
            p.line([(x0, y), (x1, y)], c, .24)
        p.box(10.4, y0 + .7, 18.4, y0 + 1.5, '#9a6a3a', edge=INKY, ew=.08)      # his platform
        for x in np.arange(10.6, 18.4, .7):
            p.line([(x, y0 + .7), (x, y0 + 1.5)], '#5e3216', .05)
        p.box(15.4, 22.0, 18.0, 27.0, '#cfd2c4', edge=INKY, ew=.10, r=.15)       # filing cabinet on the wall, calendar
        p.box(15.6, 25.4, 17.8, 26.8, RUST)
        for i in range(5):
            for j in range(4):
                p.box(15.72 + i * .43, 22.3 + j * .72, 16.02 + i * .43, 22.8 + j * .72, CREAM)
    return Art(-18.6, 16.2, 18.6, 29, 88, paint, grain=.05, seed=6)


def lampshade(p, x, y, t, k=1.):
    s = 2.4 * math.sin(t * 1.3 + x)
    with p.at(x, 28.8, s):
        p.line([(0, 0), (0, y - 28.8 + .9)], INKY, .09)
        p.poly(curve([(-1.25, y - 28.8), (-.9, y - 28.1), (0, y - 27.8), (.9, y - 28.1), (1.25, y - 28.8)], 6, True), RUST, edge=INKY, ew=.08)
        if k > 0:
            p.poly([(-1.2, y - 28.8), (1.2, y - 28.8), (4.6, -11.8), (-4.6, -11.8)], p.shade(0, y - 28.8, 0, -11.8, [(0, '#ffe9a8', .42 * k), (1, '#ffe9a8', 0.)]))
            p.disc(0, y - 28.85, .42, '#fff4c8')


def belt(p, t, sag=0., x0=-18.4, x1=8.6, speed=3.2):
    drop = lambda x: -sag * math.exp(-((x + 9) / 4.2) ** 2)
    for x in (-15, -9, -3, 3, 8):
        p.line([(x, 17.0), (x, BELT - .9)], INKY, .42)
        p.line([(x, 17.0), (x, BELT - .9)], '#7a8a3a', .28)
    top = [(x, BELT + drop(x)) for x in np.linspace(x0, x1, 40)]
    p.poly(top + [(x, BELT - 1.05 + drop(x)) for x in np.linspace(x1, x0, 40)], '#4a3a2c', edge=INKY, ew=.12)
    for x in np.arange(x0 + .7, x1, 1.25):
        y = BELT - .52 + drop(x)
        p.disc(x, y, .42, '#cfd2c4', edge=INKY, ew=.06)
        u = -t * speed / .42
        p.line([(x - .3 * math.cos(u), y - .3 * math.sin(u)), (x + .3 * math.cos(u), y + .3 * math.sin(u))], '#6a6a5c', .08)
    p.line(top, '#2a1c12', .20)
    for k in np.arange((t * speed) % 1.6, x1 - x0, 1.6):                     # cleats on the belt
        x = x0 + k
        p.line([(x, BELT + drop(x)), (x + .35, BELT + drop(x))], '#d9b980', .12)


GATE = -2.2


def gate(p, ok=0., t=0.):
    """A steel plate with a hole in the shape of an envelope, and nothing else to check with."""
    x, w, b = GATE, 5.4, 5.4 * .33
    y = BELT + b + .12
    p.c.save()
    p.c.set_fill_rule(C.FILL_RULE_EVEN_ODD)
    p.c.new_path()
    p.c.rectangle(x - 4.0, 17.0, 8.0, 10.6)
    p.c.rectangle(x - w / 2, y - b, w, 2 * b)
    p.c.set_source(p.shade(x - 4, 27, x + 4, 17, [(0, '#a3ad58'), (.5, '#7d8b3a'), (1, '#5c6a2c')]))
    p.c.fill_preserve()
    p.c.set_source_rgba(*col(INKY))
    p.c.set_line_width(.14)
    p.c.stroke()
    p.c.restore()
    p.box(x - w / 2 - .16, y - b - .16, x + w / 2 + .16, y + b + .16, None, edge=MUST if ok < .5 else '#7dff8a', ew=.22, r=.1)
    p.line([(x - w / 2, y + b), (x, y), (x + w / 2, y + b)], MUST if ok < .5 else '#7dff8a', .08, .8)
    for qx in (-3.6, 3.6):
        for qy in (17.5, 22, 27.1):
            p.disc(x + qx, qy, .17, '#d8dcae', edge=INKY, ew=.05)
    p.box(x - 3.2, y + b + .55, x + 3.2, y + b + 1.95, INKY, r=.15)
    words(p, 'SHAPE CHECK', x, y + b + .82, 1.0, CREAM, fit=5.9)
    for q, c, on in ((-1.3, '#ff5a3a', ok < .5), (1.3, '#6dff7a', ok >= .5)):
        cx, cy = x + q, y + b + 2.75
        p.disc(cx, cy, .55, c if on else mix_hex(c, '#2a1408', .72), edge=INKY, ew=.12)
        if on:
            p.lamp(cx, cy, 2.6, c, .55)
            p.disc(cx - .15, cy + .17, .15, '#ffffff', .8)


def press(p, k):
    """The stamp that says YES. k: 0 up, 1 on the envelope."""
    x, y = 5.4, mix(25.6, 21.9, k)
    p.box(x - .45, y + 1.2, x + .45, 28.6, '#cfd2c4', edge=INKY, ew=.10)
    p.box(x - 1.1, 27.2, x + 1.1, 28.6, '#6a6a5c', edge=INKY, ew=.10)
    p.box(x - 1.5, y, x + 1.5, y + 1.3, RUST, edge=INKY, ew=.12, r=.2)
    p.box(x - 1.3, y - .35, x + 1.3, y, '#2f8f4a', edge=INKY, ew=.08)
    words(p, 'YES', x, y + .22, .95, CREAM)


def chute(p):
    """Where the stamped ones go."""
    p.box(8.3, 17.0, 10.5, 23.5, p.shade(8.3, 0, 10.5, 0, [(0, '#e0622a'), (1, '#a83e12')]), edge=INKY, ew=.12, r=.2)
    p.box(8.3, 18.9, 8.75, 23.1, '#1c0d06', edge=INKY, ew=.06)
    words(p, 'OUT', 9.6, 21.5, .95, CREAM)
    p.poly([(9.1, 20.9), (10.1, 20.9), (9.6, 20.0)], CREAM)


def desk(p, t, awake=0., weight=0.):
    """The inspector's corner. awake: 0 asleep, 1 on his feet."""
    y = 17.8
    p.line([(13.1, 26.4), (13.1, 28.4)], INKY, .10)                            # the alarm bell
    ring = 7 * math.sin(t * 60) * (awake > .95)
    with p.at(13.1, 26.6, ring):
        p.poly(curve([(-.85, -.9), (-.6, .0), (0, .35), (.6, .0), (.85, -.9)], 6), MUST, edge=INKY, ew=.10)
        p.disc(0, -1.0, .2, INKY)
    if awake > .95:
        for s in (-1, 1):
            for k in range(3):
                u = 1.3 + .35 * k + .2 * math.sin(t * 30)
                p.line([(13.1 + s * u * math.cos(v), 26.2 + u * math.sin(v)) for v in np.linspace(-.5, .5, 7)], '#fff4c8', .10, .9 - .22 * k)
    p.line([(16.0, y), (15.4, y + 1.9), (17.2, y + 1.9), (17.6, y)], INKY, .20)          # chair, tipped back
    p.line([(16.6, y + 1.9), (17.7, y + 4.6)], INKY, .34)
    p.line([(16.6, y + 1.9), (17.7, y + 4.6)], RUST, .22)
    if awake < .5:
        nap = math.sin(t * 2.2)
        hip, chest = (16.2, y + 2.25), (17.05, y + 4.15 + .06 * nap)
        for q, c in ((-.10, '#3b431c'), (.14, '#4c5626')):                      # legs up on the desk
            p.line([hip, (14.3, y + 3.75 + q), (12.7, y + 3.42 + q)], INKY, .62)
            p.line([hip, (14.3, y + 3.75 + q), (12.7, y + 3.42 + q)], c, .52)
            p.poly([(12.9, y + 3.1 + q), (12.4, y + 3.1 + q), (12.3, y + 4.15 + q), (12.65, y + 4.2 + q)], '#3a2010', edge=INKY, ew=.05)
        p.poly(curve([(15.75, y + 2.0), (16.6, y + 1.95), (17.55, y + 4.3), (17.05, y + 4.75), (16.25, y + 4.0 + .16 * nap), (15.65, y + 3.0 + .12 * nap)], 8), '#5c6a2c', edge=INKY, ew=.07)
        p.line([chest, (15.6, y + 3.35 + .1 * nap), (15.0, y + 3.1 + .1 * nap)], INKY, .44)
        p.line([chest, (15.6, y + 3.35 + .1 * nap), (15.0, y + 3.1 + .1 * nap)], '#f1e3bd', .34)
        p.disc(14.95, y + 3.1 + .1 * nap, .17, '#e6b48e')
        with p.at(17.45, y + 5.15, 24 + 2 * nap):
            p.disc(0, .0, .45, '#e6b48e', edge=INKY, ew=.05, squash=1.12)
            p.line([(-.38, -.22), (-.08, -.26)], '#8a8274', .16)
            p.poly(curve([(-.62, .12), (-.45, .52), (.05, .62), (.36, .42), (.32, .08)], 6), RUST, edge=INKY, ew=.05)       # cap over his eyes
            p.poly([(-.55, .16), (-1.05, -.06), (-.98, -.16), (-.34, .04)], INKY)
        for k in range(3):                                                   # Z
            u = (t * .42 + k / 3) % 1
            words(p, 'Z', 16.3 - 1.6 * u + .2 * math.sin(u * 9), y + 5.9 + 2.3 * u, .55 + .75 * u, CREAM, min(1, 4 * u) * (1 - u) ** .5, 8, edge=INKY, ew=.07)
    p.box(11.0, y + 2.75, 15.1, y + 3.05, '#c98a4c', edge=INKY, ew=.08)            # desk in front
    p.box(11.3, y, 12.6, y + 2.75, '#a5672e', edge=INKY, ew=.08)
    for k in range(3):
        p.box(11.45, y + .2 + k * .84, 12.45, y + .9 + k * .84, '#b97a3c', edge='#5e3216', ew=.05)
        p.disc(11.95, y + .55 + k * .84, .08, MUST)
    p.line([(14.8, y), (14.8, y + 2.75)], '#a5672e', .26)
    p.box(13.0, y + 1.5, 14.75, y + 2.35, CREAM, edge=INKY, ew=.06)
    words(p, 'INSPECTOR', 13.88, y + 1.74, .46, BROWN, fit=1.6)
    x = 11.35                                                               # a letter scale with its needle
    p.box(x - .1, y + 3.05, x + .9, y + 3.75, RUST, edge=INKY, ew=.06, r=.1)
    p.disc(x + .4, y + 3.4, .27, CREAM, edge=INKY, ew=.04)
    u = math.radians(mix(130, -40, weight) + 3 * math.sin(t * 5))
    p.line([(x + .4, y + 3.4), (x + .4 + .22 * math.cos(u), y + 3.4 + .22 * math.sin(u))], '#c0301a', .05)
    p.box(x - .25, y + 3.75, x + 1.05, y + 3.87, '#cfd2c4', edge=INKY, ew=.05)


def optics(p, t, on=1.):
    p.box(-18.5, 30.9, 18.5, 35, p.shade(0, 35, 0, 31, [(0, '#1f3b3a'), (1, '#12201f')]))
    x = -3.8 + 11.2 * math.sin(t * 2.1)
    p.line([(-17.6, 33.6), (9, 33.6)], '#8a8f80', .16)
    for c, w, a in (('#6dffc0', 5.2, .16), ('#a8ffd8', 2.6, .3), ('#f0fff4', .9, .95)):
        p.poly([(x - w * .3, 33.9), (x + w * .3, 33.9), (x + w * .75, 35.4), (x - w * .75, 35.4)], c, a * on)
    p.box(x - 1.2, 33.3, x + 1.2, 34.0, '#cfd2c4', edge=INKY, ew=.10, r=.1)
    p.box(x - .9, 33.85, x + .9, 34.1, '#eafff2')
    p.poly([(x, 33.4), (-15.4, 31.9), (-15.4, 32.5)], '#7dffc8', .30 * on)
    p.poly([(-15.4, 31.8), (-15.4, 32.6), (11.6, 33.4), (11.6, 31.8)], '#7dffc8', .22 * on)
    with p.at(-15.6, 32.2, -45):
        p.box(-1.0, -.13, 1.0, .13, '#dff6ea', edge=INKY, ew=.06)
    for k in (-.55, 0, .55):
        p.disc(-3 + k, 32.3, .85, '#bfeee0', .35, edge='#eafff2', ew=.07, squash=1.2)
    p.disc(13.3, 32.95, 1.75, '#6a7a86', edge=INKY, ew=.14)
    p.disc(13.3, 32.95, 1.35, '#3f8f86')
    for k in range(6):
        u = k * math.pi / 3 - t * 3
        p.line([(13.3 + .4 * math.cos(u), 32.95 + .4 * math.sin(u)), (13.3 + 1.2 * math.cos(u), 32.95 + 1.2 * math.sin(u))], '#8fd8cc', .16)
    for q in (10.6, 16.0):
        p.disc(q, 32.2, .7, '#cfd2c4', edge=INKY, ew=.10)


def lid(p, t, k=1.):
    """The cover, a crack open, green light leaking out."""
    a = 9 + .6 * math.sin(t * 2.1)
    x = -3.8 + 11.2 * math.sin(t * 2.1)
    p.lamp(x, 37, 9, '#8fffd0', .40)
    p.poly([(-16, 36.8), (9, 36.8), (13, 41.4)], '#a8ffd8', .34)
    p.poly([(-9, 36.75), (1, 36.75), (1.4, 37.0), (-8.6, 37.0)], '#fffaf0', edge=INKY, ew=.05)
    with p.at(-17.6, 36.8, a):
        p.box(0, 0, 27.6, 1.5, p.shade(0, 1.5, 0, 0, [(0, '#f6e6b8'), (1, '#cdb47c')]), edge=INKY, ew=.14, r=.4)
        p.box(.3, -.35, 27.2, 0, '#fffaf0', edge=INKY, ew=.08)
        p.box(11.5, 1.5, 16, 2.0, BROWN, edge=INKY, ew=.10, r=.2)
        p.box(26.6, .2, 28.3, 1.2, RUST, edge=INKY, ew=.10, r=.2)


def console(p, t):
    k = .5 + .5 * math.sin(t * 6)
    p.lamp(17.4, 38.3, 3.0, '#6dff7a', .30 + .25 * k)
    p.disc(17.4, 38.3, 1.0, mix_hex('#2f9f4a', '#8dff9a', k), edge=INKY, ew=.12)
    p.disc(17.1, 38.6, .25, '#ffffff', .6)
    p.box(12.7, 38.15, 15.6, 38.85, '#120c08', edge='#a08a5a', ew=.07)
    words(p, f'{int(t * 7) % 1000:03d}', 14.15, 38.28, .55, '#ff7a4a')


LETTERS = 'BECAUSE'


@functools.lru_cache(None)
def spread():
    c = C.Context(C.ImageSurface(C.FORMAT_ARGB32, 8, 8))
    c.select_font_face('Anton')
    c.set_font_size(100)
    w = [c.text_extents(k)[4] / 100 for k in LETTERS]
    return w


def sign(p, t, lit=(1,) * 7, tilt=0., y=43.4, size=9.4):
    """The word itself, as a fairground sign on top of the machine."""
    w = [k * size * 1.09 for k in spread()]
    x0 = -sum(w) / 2
    with p.at(x0 - 1.2, y + 8.6, tilt):
        ox, oy = x0 - 1.2, y + 8.6
        for q in np.arange(x0, -x0 + .1, 5.2):                               # scaffold
            if tilt == 0:
                p.line([(q - ox, y - .6 - oy), (q - ox, 40.6 - oy + (q + 18) * .10)], INKY, .30)
                p.line([(q - ox, y - .6 - oy), (q + 5.2 - ox if q < -x0 - 3 else q - ox, 41 - oy + (q + 18) * .10)], INKY, .16)
        p.box(x0 - .9 - ox, y - .9 - oy, -x0 + .9 - ox, y - .2 - oy, BROWN, edge=INKY, ew=.14)
        p.box(x0 - .9 - ox, y + 8.25 - oy, -x0 + .9 - ox, y + 8.95 - oy, BROWN, edge=INKY, ew=.14)
        p.box(x0 - .7 - ox, y - .3 - oy, -x0 + .7 - ox, y + 8.4 - oy, '#4a1f10', edge=INKY, ew=.12)
        for q in np.arange(x0 - .2, -x0 + .4, 1.05):
            p.line([(q - ox, y - .2 - oy), (q - ox, y + 8.3 - oy)], '#5e2a16', .10)
        x = x0
        for k, (ch, n) in enumerate(zip(LETTERS, w)):
            on = lit[k]
            face = mix_hex('#7a664c', '#ff7a2a', on)
            if on > .1:
                p.lamp(x + n / 2 - ox, y + 4 - oy, 6.5, '#ffb04a', .30 * on)
            words(p, ch, x + n / 2 - ox, y - oy, size, face, edge=CREAM if on > .5 else '#c9b68c', ew=.20, deep=(.050, .045, '#1f0b05'))
            words(p, ch, x + n / 2 - ox, y - oy, size, mix_hex('#8a7458', '#ffb02e', on))
            x += n
        for s, yy in ((0, y - .55), (1, y + 8.6)):                           # chasing bulbs
            for n, q in enumerate(np.arange(x0 - .3, -x0 + .4, 1.12)):
                on = (int(t * 10) + n * (1 if s else -1)) % 3 == 0 and lit[min(6, int((q - x0 + .4) / (-2 * x0 + .8) * 7))] > .5
                if on:
                    p.lamp(q - ox, yy - oy, 1.2, '#fff0a8', .7)
                p.disc(q - ox, yy - oy, .28, '#fff6cc' if on else '#c98a4c', edge=INKY, ew=.05)


def pile(p, n, pct, t, start, flash=0., dim=0.):
    """A pile of copies that say yes: 14 feet are 100 percent."""
    x, h = STACKS[n], pct * .14
    r = np.random.default_rng(n + 3)
    y, k = 0., 0
    while y < h - .02:
        d = min(.7, h - y)
        s = r.normal() * .10
        p.box(x - 3.2 + s, y, x + 3.2 + s, y + d, CREAM if k % 2 else '#fdf6e0', edge='#8a6a3c', ew=.05)
        for q in np.arange(y + .14, y + d - .02, .14):
            p.line([(x - 3.15 + s, q), (x + 3.15 + s, q)], '#cdb98c', .035)
        p.box(x + 2.5 + s, y, x + 3.2 + s, y + d, '#c9b07a', .55)
        y, k = y + d, k + 1
    if h > .4:
        p.poly([(x - 3.2, h), (x + 3.2, h), (x + 2.75, h + .32), (x - 2.75, h + .32)], '#fffdf4', edge='#8a6a3c', ew=.05)
        size = min(3.1, h * .84)
        words(p, f'{round(pct)}%', x - .1, max(.15, (h - size * .86) / 2), size, (AVO, RUST, '#a83a14')[n] if dim < .5 else '#b8a478', edge='#fffdf4', ew=.10)
    if flash > 0:
        p.box(x - 3.5, -.1, x + 3.5, h + .5, None, flash, edge='#ff4a2a', ew=.22, r=.2)


def flutter(p, n, t, t0, t1, top, up=False):
    """Sheets on their way from the slot to the pile, or blown away from it."""
    r = np.random.default_rng(n + 11)
    x = STACKS[n]
    for k in range(18):
        b, d, e = r.random(3)
        s = t0 + (t1 - t0) * k / 18
        u = (t - s) / (.55 if not up else .95)
        if not 0 < u < 1:
            continue
        if up:
            q, y = x + (d - .5) * 26 * u, top + 9 * u * (.4 + e) - 14 * u * u + 3
        else:
            q, y = x + (d - .5) * 1.6 * math.sin(u * 7), mix(13.7, top, u * u)
        with p.at(q, y, (b - .5) * 60 * math.sin(u * 9 + e * 6)):
            p.box(-1.5, -.12, 1.5, .12 + .5 * e, '#fffdf4', edge='#8a6a3c', ew=.05)


# --- the room ----------------------------------------------------------------------------------
STRIPES = ((RUST, 0.), (MUST, 2.6), ('#f3dfae', 5.2), (AVO, 6.4), (BROWN, 9.0))


def copy_room(f, window=False):
    f.sky([(-30, '#c9a566'), (0, '#ecd9a8'), (30, '#f1e2b6'), (75, '#dcc288')])
    with f.world() as p:
        for c, d in STRIPES:                                                # one long painted wave
            pts = curve([(-80, 9 + d), (-52, 9 + d), (-34, 16 + d), (-24 - d * .5, 34 + d * .3), (-14, 50 + d), (10, 53.5 + d), (22 + d * .6, 40 + d * .2), (30 + d * .4, 22 + d), (46, 14 + d), (80, 12 + d)], 14, False)
            p.line(pts, c, 2.65)
        p.box(-90, 60.5, 90, 90, '#d8c08a')                                    # ceiling with tubes
        p.box(-90, 60.2, 90, 60.8, BROWN)
        for x in np.arange(-60, 61, 24):
            p.box(x - 7, 58.6, x + 7, 60.2, '#fffbe6', edge=INKY, ew=.12)
            p.poly([(x - 7, 58.6), (x + 7, 58.6), (x + 14, 40), (x - 14, 40)], p.shade(0, 58.6, 0, 40, [(0, '#fffbe0', .35), (1, '#fffbe0', 0.)]))
        p.box(-90, 0, 90, 1.1, BROWN)                                          # skirting
        p.box(-90, -40, 90, 0, '#c98f4e')
        for n in range(9):                                                   # lino, seen flat into the depth
            y0, y1 = -n * n * .30 - n * 1.2, -(n + 1) ** 2 * .30 - (n + 1) * 1.2
            s0, s1 = 1 + n * .13, 1 + (n + 1) * .13
            for k in range(-16, 16):
                if (k + n) % 2:
                    p.poly([(k * 4 * s0, y0), ((k + 1) * 4 * s0, y0), ((k + 1) * 4 * s1, y1), (k * 4 * s1, y1)], '#efdcae')
        p.box(-90, -.35, 90, 0, INKY, .22)
    if window:
        new_york(f)


def new_york(f):
    x0, y0, x1, y1 = -46, 6.4, -25.2, 15.6
    with f.world() as p:
        p.box(x0 - .7, y0 - .7, x1 + .7, y1 + .7, BROWN, edge=INKY, ew=.12)
        q = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
        p.poly(q, p.shade(0, y1, 0, y0, [(0, '#f7b04a'), (.6, '#f58a3a'), (1, '#e8683a')]))
        with p.clip(q):
            p.disc(-33.2, 9.6, 1.9, '#fff0b0')
            p.lamp(-33.2, 9.6, 7, '#ffe08a', .5)
            r = np.random.default_rng(5)
            for lay, c in enumerate(('#c9603a', '#8a3d2a', '#4f241c')):
                x = x0 - 1
                while x < x1:
                    w, h = .9 + 1.3 * r.random(), (4.6 - lay * 1.05) * (.45 + .8 * r.random())
                    p.box(x, y0, x + w, y0 + h, c)
                    if r.random() < .45:
                        p.box(x + w * .28, y0 + h, x + w * .72, y0 + h + .5, c)
                        p.line([(x + w / 2, y0 + h), (x + w / 2, y0 + h + 1.4)], c, .10)
                    elif lay == 2 and r.random() < .7:                          # water tank
                        p.box(x + .2, y0 + h + .3, x + .8, y0 + h + .95, c)
                        p.poly([(x + .1, y0 + h + .95), (x + .9, y0 + h + .95), (x + .5, y0 + h + 1.3)], c)
                        p.line([(x + .25, y0 + h), (x + .25, y0 + h + .3)], c, .06)
                        p.line([(x + .75, y0 + h), (x + .75, y0 + h + .3)], c, .06)
                    for _ in range(int(5 + 6 * lay)):
                        p.box(*(lambda u, v: (u, v, u + .13, v + .18))(x + w * r.random() * .85, y0 + h * r.random() * .92), '#ffd98a', .75)
                    x += w + .06
            for k in range(3):                                                 # birds
                bx, by = -44 + ((f.t * 1.5 + k * 1.7) % 20), 13 + .5 * k + .2 * math.sin(f.t * 3 + k)
                w = .25 * math.sin(f.t * 12 + k)
                p.line([(bx - .35, by + w), (bx, by), (bx + .35, by + w)], '#4f241c', .07)
        for x in (-39.1, -32.2):
            p.line([(x, y0), (x, y1)], BROWN, .34)
        p.line([(x0, 12.6), (x1, 12.6)], BROWN, .24)
        for k in range(5):                                                    # blinds pulled up
            p.box(x0, y1 - .28 * (k + 1), x1, y1 - .28 * k - .05, CREAM, edge='#a5672e', ew=.03)


def plant(p, x, y, s, t):
    p.poly([(x - 1.3 * s, y + 2.6 * s), (x + 1.3 * s, y + 2.6 * s), (x + .95 * s, y), (x - .95 * s, y)], RUST, edge=INKY, ew=.12 * s)
    p.box(x - 1.45 * s, y + 2.3 * s, x + 1.45 * s, y + 2.8 * s, '#e8743a', edge=INKY, ew=.10 * s)
    for k, (a, n) in enumerate(((150, 4.6), (122, 6.2), (95, 7.2), (66, 6.4), (38, 4.8), (108, 4.4), (78, 4.9))):
        u = math.radians(a + 2.5 * math.sin(t * 1.4 + k))
        tip = (x + n * s * math.cos(u), y + 2.7 * s + n * s * math.sin(u))
        mid = (mix(x, tip[0], .6), mix(y + 2.7 * s, tip[1], .7))
        nx, ny = -math.sin(u) * .95 * s, math.cos(u) * .95 * s
        p.poly(curve([(x, y + 2.7 * s), (mid[0] + nx, mid[1] + ny), tip, (mid[0] - nx, mid[1] - ny)], 8), '#5f7a2c' if k % 2 else '#7d963a', edge=INKY, ew=.09 * s)
        p.line([(x, y + 2.7 * s), tip], '#3f5220', .08 * s)


def machine(f, t, letters=(), stamp=0., ok=0., awake=0., weight=0., sag=0., lit=(1,) * 7, tilt=0., on_desk=True, front=None, roof=True):
    """Everything that is always there. letters: envelopes on the belt as (x, y, turn, mark, xray)."""
    with f.world() as p:
        optics(p, t)
    f.art(office())
    with f.world() as p:
        u = t * .5
        p.line([(-9.6, 25.9), (-9.6 + .62 * math.sin(u), 25.9 + .62 * math.cos(u))], INKY, .13)
        p.line([(-9.6, 25.9), (-9.6 + .95 * math.sin(u * 12), 25.9 + .95 * math.cos(u * 12))], INKY, .08)
        for x in (-13, 1.4):
            lampshade(p, x, 26.4, t)
        lampshade(p, 9.4, 26.8, t, .25 + .75 * awake)
        belt(p, t, sag)
        with p.clip([(-19, 16), (9.4, 16), (9.4, 30), (-19, 30)]):
            for x, y, a, mark, xray in letters:
                envelope(p, x, y, 5., a, 0., mark, 1., xray)
        chute(p)
        press(p, stamp)
        gate(p, ok, t)
        if on_desk:
            desk(p, t, awake, weight)
        if front:
            front(p)
    f.art(shell())
    with f.world() as p:
        console(p, t)
        if roof:
            sign(p, t, lit, tilt)
        lid(p, t)


def flow(t, speed=3.2, gap=8.2):
    """Envelopes riding the belt for ever, checked in the gate and stamped behind it."""
    out, best = [], 9.
    for k in range(5):
        x = -21 + (t * speed + k * gap) % (5 * gap)
        if x < 8.6:
            y = BELT + 1.72
            out.append((x, y, 1.2 * math.sin(t * 9 + k), 'YES' if x > 5.3 else '', 0.))
        elif x < 12.4:
            out.append((x, BELT + 1.72, 0., 'YES', 0.))
        best = min(best, abs(x - GATE))
        if 4.2 < x < 6.2:
            best = min(best, 9)
    near = min([abs(x - 5.2) for x, *_ in out] + [9])
    return out, float(best < 1.3), cl(1 - near / .7)


QUEUE = ((-7.4, dict(top='#8a9a42', pants='#6b3f22', style='short', hair='#8a5a2a', skin='#eebf98', tash=True)),
         (-11.6, dict(top='#f1e3bd', pants='#a83a14', style='bun', hair='#1f120c', skin='#c08a5e')),
         (-15.6, dict(top='#6b3f22', pants='#d9b980', style='afro', hair='#3a1f10', skin='#7a4a2e')),
         (-19.6, dict(top='#e6a52c', pants='#5c6a2c', style='long', hair='#c98a3c', skin='#f0c8a4')))


def line_up(p, t, look=0.):
    for n, (x, kw) in enumerate(QUEUE):
        tap = .05 * abs(math.sin(t * 5 + n * 2))
        person(p, x, 0, 5.4 + .25 * (n % 2), 1, arms=((-62 + 6 * math.sin(t * 2 + n), -12), (-100, -92)), look=look + 4 * math.sin(t * 1.7 + n * 2), step=tap, **kw)
        pages(p, x + 1.35, 3.5, 3, 8, .8)


def wide(f, t, u, awake=0.):
    """The picture that opens and closes the film; u runs from 0 to 1 while the stranger walks to the front."""
    copy_room(f)
    letters, ok, k = flow(t)
    machine(f, t, letters, k, ok, awake)
    with f.world() as p:
        plant(p, 20.8, -1.2, 1.05, t)
        line_up(p, t, 0)
        you(p, -2.6, 0, arms=((-62, -10), (-95, -90)), look=10 * ss(u * 3 - 1), step=.05)
        pages(p, -1.2, 3.4, 3, 8, .8)
        x = mix(-13, 3.4, u)
        go = u < 1
        hx, hy = stranger(p, x, -2.3, h=6.9, step=(.85 * math.sin(t * 10)) if go else .1, lean=5 if go else 0, arms=((-34, 14), (-120 - 25 * math.sin(t * 10) * go, -100)))
        pages(p, hx + .2, hy + .3, 5, 10, 1.05)


# --- cameras: hard cuts and whips ----------------------------------------------------------------
def floor_view(cx, z, y=FLOOR_Y):
    return cx, (y - 930) / z, z


def look_at(f, a, b=None, at=0., push=.03):
    """Hold on a, then whip to b `at` seconds into the line. A slow push keeps every shot alive."""
    s = f.since(f.i)
    k = ss((s - at) / .20) if b else 0.
    now = [mix(u, v, k) for u, v in zip(a, b)] if b else list(a)
    z = now[2] * (1 + push * cl((s - (at + .2 if b and s > at + .2 else 0)) / 2.5))
    f.view(now[0], now[1], z)
    if b and 0 < k < 1:
        e = ss((s + 1 / 60 - at) / .20)
        f.smear = abs(e - k) * abs(b[0] - a[0]) * z, abs(e - k) * abs(b[1] - a[1]) * z
    return k


def finish(f):
    sm = getattr(f, 'smear', None)
    f._bake()
    if sm:
        x, y = (int(min(150, v * 1.1)) | 1 for v in sm)
        if x > 5 or y > 5:
            f.img = cv2.blur(f.img, (x, y))
    f.bloom(.30, 236)
    f.img = cv2.multiply(f.img, corners(), scale=1 / 255)


@functools.lru_cache(None)
def corners():
    y, x = np.mgrid[0:H:8, 0:W:8].astype(np.float32)
    d = np.hypot((x - W / 2) / (W * .86), (y - 880) / (H * .66))
    k = cv2.resize(np.clip(1.08 - .42 * d ** 2.4, .45, 1), (W, H))
    warm = [np.clip(k ** p_ * 255, 0, 255).astype(np.uint8) for p_ in (1.5, 1.15, 1.)]
    return cv2.merge(warm)


HOME = floor_view(0, 23.3)


# --- the two inserts --------------------------------------------------------------------------------
def echo(f, t):
    """On the glass: the request, the reason, and then the same sentence for ever. Units are inches."""
    s, n = f.since(4), f.q[4][1] - f.q[4][0]
    cut = .46 * n
    if s < cut:
        f.view(0, 0, 60 * (1 + .05 * s))
        f.sky([(-20, '#8a7a4a'), (20, '#c9b67c')])
        with f.world() as p:
            p.box(-9.6, -17, 9.6, 17, '#dcc79a', edge=INKY, ew=.2, r=.8)
            for k in range(-15, 16):
                p.line([(-9.4, k), (-9.4 + (.7 if k % 5 else 1.1), k)], INKY, .06)
            p.box(-8.2, -15.6, 8.2, 13.8, '#17403c', edge=INKY, ew=.25, r=.3)
            y = 12.5 - 28 * ((s * .95 + .10) % 1)
            for q, (gx, gy, gr) in enumerate(((-4.6, -9.2, 3.0), (.7, -11.2, 2.4), (4.9, -7.7, 2.9))):      # wheels under the glass
                p.disc(gx, gy, gr, '#1f5a53', edge='#0e2f2b', ew=.2)
                for k in range(12):
                    u = k * math.pi / 6 + s * 2.4 * (-1) ** q
                    p.line([(gx + gr * .9 * math.cos(u), gy + gr * .9 * math.sin(u)), (gx + gr * 1.13 * math.cos(u), gy + gr * 1.13 * math.sin(u))], '#1f5a53', .75)
                p.disc(gx, gy, gr * .35, '#0e2f2b')
            for w, a in ((7, .10), (4.4, .16), (2.4, .28), (1.0, .6)):
                p.box(-8.2, y - w / 2, 8.2, y + w / 2, '#7dffc0', a)
            for (px, py, tn, a, b, c) in ((-.6, 8.3, -4, 'MAY I USE THE', 'COPY MACHINE?', 'THE REQUEST'), (.5, .3, 3, 'BECAUSE I HAVE', 'TO MAKE COPIES.', 'THE REASON')):
                if c == 'THE REASON':
                    py = mix(-24, py, eo(s / .28))
                with p.at(px, py, tn):
                    p.box(-6.5, -3.5, 6.9, 3.2, '#08201d', .45)
                    p.box(-6.7, -3.3, 6.7, 3.4, '#fffaf0', edge=INKY, ew=.10)
                    p.box(-6.7, 2.3, 6.7, 3.4, AVO if c == 'THE REQUEST' else RUST)
                    words(p, c, 0, 2.50, .85, CREAM)
                    words(p, a, 0, .55, 1.55, BROWN, fit=12)
                    q = ss((s - .52 * cut) / .15)
                    if q > 0:
                        p.box(-6.0, -2.55, mix(-6.0, 6.0, q), -.10, '#ffc83a')
                    words(p, b, 0, -2.25, 2.1, '#a83a14', fit=11.6)
            p.box(-8.2, y - .28, 8.2, y + .28, '#f0fff6', .95)
        finish(f)
        return
    s -= cut
    f.view(0, 0, 60)
    f.sky([(-20, '#7a2c0e'), (20, '#a8441a')])
    go = s * 1.9
    with f.world() as p:
        for k in range(-3, 13):                                               # the same sheet inside the same sheet
            z = .66 ** (k - go % 1 - 1)
            if z > 6.5 or z < .02:
                continue
            m = k - math.floor(go)
            tone = ('#fffaf0', '#ffe3a4', '#f7c25a', '#f09a3a')[m % 4]
            with p.at(0, 1.6 - .8 * z, 3.5 * math.sin(m * 2.1), z):
                p.box(-6.9, -9.6, 7.3, 9.4, '#3a1206', .35)
                p.box(-7.1, -9.3, 7.1, 9.7, tone, edge=INKY, ew=.13)
                a = cl((z - .05) * 6)
                words(p, 'TO MAKE COPIES', 0, 7.15, 2.2, '#a83a14' if m % 4 < 2 else '#6b2408', a, fit=13)
                for q in range(5):                                            # the rest of the page is only lines
                    p.line([(-5.6, 5.4 - q * 1.1), (5.6 - 2.2 * (q == 4), 5.4 - q * 1.1)], '#c98a4c', .22, .55 * a)
    finish(f)


def opened(f, t):
    """The envelope, as big as a table, and what is in it."""
    s, n = f.since(14), f.q[14][1] - f.q[14][0]
    at = .52 * n
    flap = ss((s - .12) / .35)
    f.view(8.0, 21.9, 88 * (1 + .03 * s))
    f.shake(7 * max(0, 1 - (s - at) / .3) if s > at else 0)
    machine(f, t, [], 0, 0, .9, on_desk=False)
    tip = 26 * ss((s - .62) / .3) * (1 - ss((s - at + .1) / .15))
    with f.world() as p:
        p.box(-20, 15, 36, 30, '#3a1a08', .42)
        p.lamp(7.4, 23, 9, '#ffe9a8', .42)
        p.box(2.8, 17.0, 13.6, 18.4, '#c98a4c', edge=INKY, ew=.10)                 # a table
        p.box(2.4, 18.4, 14.0, 18.8, '#e0a868', edge=INKY, ew=.10)
        x = 6.3 + .10 * math.sin(t * 34) * (tip > 8)
        inspector(p, 11.6, 18.0, face=-1, h=6.0, arms=((mix(2, 30, flap) + tip * .5, mix(10, 48, flap)), (-46, -6)), look=-12, lean=3)
        envelope(p, x, 20.9 + .045 * tip, 6.6, -tip * .5, .02 + .98 * flap)
        if flap > .6:
            for k in range(2):
                u = s - .55 - .22 * k
                if u > 0:
                    moth(p, x - .4 + 1.5 * u * (1 if k else -1) + .4 * math.sin(u * 7 + k), 21.6 + 2.1 * u + .3 * math.sin(u * 9), t + k, .42)
            r = np.random.default_rng(3)
            for a, b, c in r.random((26, 3)):                                  # dust
                u = (t * (.25 + .3 * c) + a) % 1
                p.disc(x - 3 + 6 * b, 21.4 + 3.2 * u, .05 + .05 * c, '#ffeec0', .7 * (1 - u))
        if s > at:
            k = ss((s - at) / .10)
            z = mix(2.2, 1, k)
            with p.at(6.2, 19.85, 9, z):
                p.box(-2.6, -.72, 2.6, .98, '#fff4dc', .94 * k, edge='#c0301a', ew=.18, r=.2)
                words(p, 'EMPTY', 0, -.45, 1.55, '#c0301a', k)
    finish(f)


# --- the film --------------------------------------------------------------------------------------------
def draw(f):
    i, t = f.i, f.t
    s, n = f.since(i), f.q[i][1] - f.q[i][0]
    late = lambda k: ss((s - k * n) / .16)
    if i in (0, 15):
        look_at(f, HOME, push=.05 if i == 0 else 0)
        wide(f, t, .30 + .70 * eo(s / (n * .95)) if i == 0 else .30 * cl(s / (n + .3)))
        return finish(f)
    if i == 4:
        return echo(f, t)
    if i == 14:
        return opened(f, t)
    if i == 1:
        look_at(f, floor_view(-31.0, 86), floor_view(-27.0, 74), at=.52 * n, push=.03)
        copy_room(f, True)
        letters, ok, k = flow(t)
        machine(f, t, letters, k, ok)
        with f.world() as p:
            p.box(-41, 0, -36.2, 3.0, '#a5672e', edge=INKY, ew=.10)                # a table with a phone and a plant
            p.box(-41.4, 3.0, -35.8, 3.3, '#c98a4c', edge=INKY, ew=.10)
            plant(p, -39.6, 3.3, .42, t)
            x = mix(-37.5, -30.4, eo(s / (n * .7)))
            go = s < n * .6
            hx, hy = stranger(p, x, 0, step=.8 * math.sin(t * 9) if go else .1, arms=((-22, 24 + 5 * math.sin(t * 5)), (-105, -95)), lean=3 if go else 0)
            pages(p, hx + .25, hy + .35, 5, 6, 1.1)
            you(p, -25.6, 0, face=-1, arms=((-70, -30 + 4 * math.sin(t * 3)), (-110, -100)), look=4 * math.sin(t * 2.2))
        finish(f)
        if s < .50 * n:
            f.big(1, 'NEW YORK, 1970s', 400, 150, WHITE, delay=.0)
        else:
            f.big(1, '1 SMALL STUDY', 400, 160, GOLD, delay=.52 * n)
        return
    if i in (2, 3, 5, 10, 11) and not (i == 10 and s < .42 * n):
        return piles(f, i, s, n, t)
    if i == 6:
        at = .50 * n
        x = mix(-16.5, GATE, ss((s - at - .05) / (n * .40)))
        look_at(f, (0, 21.9, 28.2), (x + .6, 22.2, 62), at=at, push=.02)
        copy_room(f)
        letters = flow(t)[0] if s < at else [(x, BELT + 1.76, 0, '', 0.), (x - 8.4, BELT + 1.76, 0, '', 0.)]
        machine(f, t, letters, 0, float(abs(x - GATE) < .3 and s > at), 0.)
        finish(f)
        if s < at:
            f.big(6, 'THE MAIL ROOM', 625, 165, WHITE, delay=.02)
        return
    if i == 7:
        x = mix(GATE, 5.4, ss((s - .05) / .28))
        k = ss((s - .36) / .07) * (1 - ss((s - .55) / .12))
        look_at(f, (1.4, 22.0, 84), (5.0, 21.6, 104), at=.06, push=.05)
        f.shake(8 * max(0, 1 - (s - .42) / .22) if s > .42 else 0)
        copy_room(f)
        machine(f, t, [(x, BELT + 1.76, 0, 'YES' if s > .43 else '', ss((s - .62) / .16)), (x - 8.6, BELT + 1.76, 0, '', 0.)], k, float(s < .2), 0.)
        finish(f)
        f.big(7, 'APPROVED', 340, 180, '#7dff8a', delay=.40)
        return
    if i == 8:
        look_at(f, (14.4, 21.4, 118), (13.2, 21.1, 96), at=.52 * n)
        copy_room(f)
        letters, ok, k = flow(t)

        def bundle(p):
            if s > .50 * n:
                y = 21.72 + 3.2 * (1 - eo((s - .50 * n) / .16))
                for q in range(5):
                    p.box(11.18 + .02 * (q % 2), y + q * .075, 12.34 + .02 * (q % 2), y + .065 + q * .075, '#fffaf0', edge=INKY, ew=.018)
        machine(f, t, letters, k, ok, 0., .06 * late(.52), front=bundle)
        finish(f)
        if s > .50 * n:
            f.big(8, 'STILL ASLEEP', 400, 180, WHITE, delay=.54 * n)
        return
    if i == 9:
        hit = .56 * n
        look_at(f, (-9.4, 24.2, 54), push=.02)
        f.shake(26 * max(0, 1 - (s - hit) / .45) if s > hit else 0)
        copy_room(f)
        u = cl(s / hit)
        y = mix(33, BELT, u * u)
        bounce = 1.1 * abs(math.sin((s - hit) * 13)) * math.exp(-(s - hit) * 7) if s > hit else 0
        sag = 1.0 * math.exp(-(s - hit) * 1.2) * ss((s - hit) / .05) + .35 if s > hit else 0
        crowd = [(-16 + ((k * 8.2 + t * 3.2) % 24), BELT + 1.76 + (5 * abs(math.sin((s - hit) * 4 + k)) * math.exp(-(s - hit) * 3) if s > hit else 0), (40 * (s - hit) * (-1) ** k if s > hit else 0), '', 0.) for k in range(3)]
        machine(f, t, crowd, 0, 0., 0., sag=sag, front=lambda p: parcel(p, -9, y - sag + bounce, 1.0, 9 * (1 - u) - 3 * math.sin((s - hit) * 13) * math.exp(-(s - hit) * 5) * (s > hit)))
        if s > hit:
            for k in range(2):
                f.burst(-9 + 7 * (k - .5), BELT, f.q[9][0] + hit, 26, 17, '#fff0c8', .16, .8, seed=k, gravity=26)
        finish(f)
        return
    if i == 10:
        look_at(f, (13.0, 21.7, 74), push=.05)
        f.shake(9 * max(0, 1 - s / .5))
        copy_room(f)
        jump = 1.3 * abs(math.sin(cl(s / .42) * math.pi))

        def alarm(p):
            a = 40 * math.sin(t * 22) * (s < .5)
            k = ss((s - .52) / .15)
            hx, hy = inspector(p, 14.9, 17.8 + jump, face=-1, h=5.8, arms=((mix(38 + a, 10, k), mix(78 + a, 40, k)), (mix(142 - a, 0, k), mix(104 - a, 50, k))), look=mix(10, -10, k), step=.4 * (1 - k))
            if s < .7:                                                          # his cap flies off
                with p.at(15.4 + 2.4 * s, 24 + 7 * s - 9 * s * s, 400 * s):
                    p.poly(curve([(-.62, -.1), (-.45, .4), (.05, .5), (.4, .3), (.4, -.1)], 6), RUST, edge=INKY, ew=.05)
            if k > 0:
                envelope(p, hx - .7, hy - .25 + .08 * math.sin(t * 40), 3.6, 180 + 8 * math.sin(t * 30), 1.)
                moth(p, hx - 1.4 + .5 * math.sin(t * 5), hy - 2.0 + 1.0 * s, t, .30)
        machine(f, t, [], 0, 0, 1., 1., front=alarm)
        if s < .5:
            f.veil('#ff5a2a', .16 * (1 - s / .5))
        finish(f)
        return
    if i == 12:
        half = .50 * n
        look_at(f, (.7, 43.2, 29.4), push=.03)
        copy_room(f)
        dead = [1 - ss((s - .18 - (half - .25) * k / 7) / .07) for k in range(7)]
        drop = s - half - .05
        tilt = -11 * (1 - math.exp(-drop * 5) * math.cos(drop * 15)) if drop > 0 else 0
        f.shake(10 * max(0, 1 - drop / .3) if drop > 0 else 0)
        machine(f, t, flow(t)[0], 0, 0, .9, lit=dead, tilt=tilt)
        with f.world() as p:                                                    # he has pulled the plug
            hx, hy = inspector(p, 15.4, 40.0, face=-1, h=6.2, arms=((24 + 6 * math.sin(t * 6), 50), (-60, -20)), look=8, step=.1)
            p.line(curve([(hx, hy), (hx + 1.0, hy - 2.6), (19.5, 40.0), (21.5, 44.0)], 10, False), INKY, .22)
            p.box(hx - .35, hy - .1, hx + .35, hy + .75, MUST, edge=INKY, ew=.08, r=.1)
            for q in (-.15, .15):
                p.line([(hx + q, hy + .75), (hx + q, hy + 1.15)], '#cfd2c4', .10)
            if s < half and int(t * 14) % 3 == 0:
                p.lamp(hx, hy + 1.2, 1.4, '#fff4a8', .9)
        finish(f)
        f.big(12, 'JUST A WORD', 330, 180, WHITE, delay=half + .05)
        return
    if i == 13:
        half = .42 * n
        look_at(f, (-28.9, 3.85, 122), push=.05)
        copy_room(f, True)
        machine(f, t, flow(t)[0], 0, 0, 0.)
        k = ss((s - .10) / .30)
        o = ss((s - half) / .25)
        with f.world() as p:
            p.box(-60, -20, 40, 40, '#f1dfae', .30)
            hx, hy = stranger(p, -26.3, 0, face=-1, arms=((mix(-50, 18, k * (1 - o)), mix(-20, 40, k * (1 - o))), (-105, -95)), look=3 * math.sin(t * 8), h=6.0)
            gx, gy = you(p, -31.7, 0, arms=((mix(-60, -6, k), mix(-20, 34, k)), (mix(-95, -26, o), mix(-90, 40, o))), look=-10 * o + 2 * math.sin(t * 3), h=5.8)
            envelope(p, mix(hx - .4, gx + .95, k), mix(hy + .3, gy + .32, k) + .5 * math.sin(k * math.pi), 2.5, mix(12, -4, k), .02 + .98 * o)
        finish(f)
        if s > half:
            f.big(13, 'SAY IT BACK', 350, 180, GOLD, delay=half)
            thought(f, 'to make copies?', ss((s - half - .22) / .18))


def thought(f, text, k):
    if k <= 0 or f.clean:
        return
    x, y = f.px(-31.2, 7.15)
    q = f.s
    for dx, dy, r in ((-70, 128, 15), (-40, 88, 24)):
        q.dot(x + dx, y + dy, r + 6, (.23, .14, .08), k)
        q.dot(x + dx, y + dy, r, (1, .98, .92), k)
    w, h = 640 * (.8 + .2 * k), 150
    for e, c in ((7, (.23, .14, .08)), (0, (1, .98, .92))):
        q.pill(x - 90 - e, y - 90 - e, w + 2 * e, h + 2 * e, c, k, 75)
    q.text(text.upper(), x - 90 + w / 2, y + 22, 92, (.66, .23, .08), k, outline=0, shadow=False, fit=w - 70)


def piles(f, i, s, n, t):
    """The answers as paper: three piles in front of the machine."""
    grow = lambda t0, d=.55: eo((s - t0) / d)
    now, view, to, at, big = [0, 0, 0], None, None, 0., None
    if i == 2:
        at = .50 * n
        view, to = floor_view(-12.1, 84), floor_view(STACKS[0] - 1.6, 52)
        now[0] = SMALL[0] * grow(at)
    elif i == 3:
        at = .46 * n
        view, to = floor_view(STACKS[0] - 1.6, 52), floor_view(STACKS[1] + .4, 50)
        now[:2] = SMALL[0], SMALL[1] * grow(at, .4)
    elif i == 5:
        view, to = floor_view(STACKS[2] - .6, 50), floor_view(0, 29.5)
        now = [SMALL[0], SMALL[1], SMALL[2] * grow(.05, .5)]
        at = .10
    elif i == 10:
        at = .56 * n
        view = floor_view(STACKS[2] - .6, 50)
        now = [SMALL[0], SMALL[1], mix(SMALL[2], LARGE[2], grow(at, .5))]
    else:
        view, to = floor_view(STACKS[2] - .6, 50), floor_view(0, 29.5)
        now = [mix(SMALL[0], LARGE[0], grow(0., .35)), mix(SMALL[1], LARGE[1], grow(.46 * n, .5)), LARGE[2]]
    look_at(f, view, to, at={2: .40 * n, 3: 0., 5: .52 * n, 11: 0.}.get(i, 0.) if to else 0.)
    if i == 10:
        f.shake(8 * max(0, 1 - (s - at) / .4) if s > at else 0)
    copy_room(f)
    letters, ok, k = flow(t)
    awake = i in (10, 11)
    machine(f, t, letters if not awake else [], k if not awake else 0, ok if not awake else 0, .9 * awake, float(awake))
    with f.world() as p:
        second = i == 11 and s > .46 * n
        for m in range(3):
            if now[m] > 0 or i in (5, 10, 11):
                pile(p, m, now[m], t, 0, dim=float(second and m != 1), flash=(.5 + .5 * math.sin(t * 16)) * (i == 11 and not second and m != 1 and s > .3))
        if i == 2:
            flutter(p, 0, t, f.q[2][0] + at - .4, f.q[2][0] + at + .35, now[0] * .14)
        elif i == 3:
            flutter(p, 1, t, f.q[3][0] + at - .4, f.q[3][0] + at + .3, now[1] * .14)
        elif i == 5:
            flutter(p, 2, t, f.q[5][0] - .3, f.q[5][0] + .3, now[2] * .14)
        elif i == 10:
            flutter(p, 2, t, f.q[10][0] + at - .02, f.q[10][0] + at + .22, 10, up=True)
        elif i == 11:
            flutter(p, 0, t, f.q[11][0], f.q[11][0] + .15, 7, up=True)
            flutter(p, 1, t, f.q[11][0] + .46 * n, f.q[11][0] + .46 * n + .2, 11, up=True)
        if i == 2:                                                             # who asks, who answers
            q = ss((s - .40 * n) / .20)
            hx, hy = stranger(p, mix(-14.8, -18.2, q), -.4, arms=((-24, 18), (-105, -95)), look=2 * math.sin(t * 6))
            pages(p, hx + .25, hy + .3, 5, 6)
            you(p, mix(-9.0, -6.2, q), -.4, face=-1, arms=((-60, -20), (-110, -100)), look=6 * math.sin(t * 5) * (s > at))
        elif i == 3:
            run = s < at + .1
            x = mix(-9.5, -5.2, cl(s / (at + .1)))
            hx, hy = stranger(p, x, -.4, step=.95 * math.sin(t * 15) if run else .1, lean=12 if run else 0, arms=((20 + 30 * math.sin(t * 15) * run, 70), (-150, -60)))
            pages(p, hx, hy + .4, 5, 14)
            you(p, 6.0, -.4, face=-1, arms=((40, 80), (-100, -95)), look=8)
        elif i == 5:
            stranger(p, 6.4, -.4, arms=((-70, -50), (-110, -110)), look=22)
            you(p, 17.7, -.4, face=-1, arms=((-60, -30), (-110, -100)), look=20)
        elif i in (10, 11):
            stranger(p, 6.2, -.4, arms=((120, 60), (60, 120)), look=14, face=1)
            inspector(p, 17.9, -.4, arms=((-30, 60), (-110, -100)), look=-4 + 3 * math.sin(t * 6))
        if i == 11 and not second and s > .3:                                      # the same height
            y = LARGE[0] * .14
            p.line([(STACKS[0] - 4, y + .32), (STACKS[2] + 4, y + .32)], '#fffbe0', .16, 1, dash=[.7, .5])
    finish(f)
    if i == 2 and s < at:
        f.big(2, 'NO REASON', 400, 190, WHITE, delay=.35)
    elif i == 2:
        f.big(2, '60% YES', 400, 210, GOLD, delay=at)
    elif i == 3:
        f.big(3, '94% YES', 400, 210, GOLD, delay=at)
    elif i == 5:
        f.big(5, '93% YES', 400, 210, RED, delay=.12)
    elif i == 10:
        f.big(10, '20 PAGES: 24%', 400, 180, RED, delay=at)
    elif i == 11:
        f.big(11, 'NO MAGIC', 400, 200, WHITE, delay=.12) if not second else f.big(11, 'REAL REASON: 42%', 400, 170, GOLD, delay=.46 * n)
    if (i == 5 and s > .52 * n + .22) or (i == 11 and s > .22):
        for m, w in enumerate(('NO REASON', 'IN A RUSH', 'COPIES')):
            f.tag(w, STACKS[m], 15.4, CREAM, 1, 50, align='c')


def cover(f):
    t = .62
    f.view(8.7, 20.6, 47.5, 1090)
    copy_room(f)
    machine(f, t, [], 0, 0, 0., roof=False)
    f.veil('#2a1206', .34)
    with f.world() as p:
        p.lamp(14.6, 20.6, 8.5, '#ffe9a8', .42)
        desk(p, t)
        p.lamp(4.0, 16.5, 12, '#ffe9a8', .40)
        envelope(p, 4.9, 13.4, 14.6, -5, 1.)
        moth(p, 1.6, 21.6, .1, 1.0)
        moth(p, 7.9, 22.6, .16, .7)
    f.bloom(.4, 225)
    f.img = cv2.multiply(f.img, corners(), scale=1 / 255)
    f.s.text('READ IT', 540, 250, 220, WHITE, outline=.07, fit=980)
    f.s.text('AGAIN', 540, 470, 235, GOLD, outline=.07, fit=980)


def sound(m):
    m.score('office')
    n = lambda i, k: m.at(i) + k * (m.q[i][1] - m.q[i][0])
    whip = lambda t, g=.55: m.fx(m.whoosh(.32, 500, 6500), t - .08, g)
    m.fx(m.boom(1.4, 52), 0, .6)
    m.fx(m.rumble(2.6, 140), 0, .35)
    for k in range(7):
        m.fx(m.knock(230), .10 + k * .21, .26, -.6 + .15 * k)
    m.fx(m.bell(1.2, 1175), .25, .28)
    m.fx(m.tick(1200), m.at(1), .5)
    m.fx(m.rush(1.6, 300, 1400), m.at(1), .22)
    whip(n(1, .52), .4)
    for i, k in ((2, .50), (3, .46), (5, .02)):
        t0 = n(i, k)
        for q in range(12):
            m.fx(m.rush(.05, 1800, 6500), t0 + q * .042, .42, (q % 3 - 1) * .4)
        m.fx(m.ping(76 + (0, 5, 4)[(2, 3, 5).index(i)], 1.0), t0 + .50, .42)
        m.fx(m.knock(110), t0 + .52, .7)
    whip(m.at(3))
    for q in range(6):
        m.fx(m.knock(260), m.at(3) + .05 + q * .10, .32)
    m.fx(m.groan(.9, 190, 260), m.at(4), .35)
    m.fx(m.rush(1.0, 700, 2600), m.at(4) + .05, .30)
    for q in range(6):
        m.fx(m.ping(79, .7), n(4, .70) + q * .17, .34 * .72 ** q, (-1) ** q * .6)
    whip(n(5, .52))
    m.fx(m.clank(330), m.at(6), .35)
    for q in range(8):
        m.fx(m.knock(320), m.at(6) + q * .19, .18, .4 * (-1) ** q)
    whip(n(6, .50))
    m.fx(m.bell(.9, 1568), n(6, .94), .35)
    m.fx(m.clank(150), m.at(7) + .42, .9)
    m.fx(m.boom(1.0, 60), m.at(7) + .42, .7)
    for q in range(2):                                                       # snoring
        m.fx(m.groan(.9, 95, 70), m.at(8) + .15 + q * 1.05, .55, .3)
    m.fx(m.rush(.12, 1500, 5000), n(8, .52), .5, -.2)
    m.fx(m.tick(1500), n(8, .56), .6)
    m.fx(m.whoosh(.5, 300, 2600, False), m.at(9) + .02, .6)
    m.fx(m.boom(2.4, 34), n(9, .56), 1.2)
    m.fx(m.crack(), n(9, .56), .35)
    m.fx(m.groan(1.0, 110, 80), n(9, .62), .6)
    for q in range(9):
        m.fx(m.bell(.35, 1318 if q % 2 else 1175), m.at(10) + q * .075, .42, .3)
    for q in range(4):
        m.fx(m.rush(.06, 1200, 4000), m.at(10) + .75 + q * .1, .4)
    whip(n(10, .42))
    m.fx(m.whoosh(.7, 250, 3200, False), n(10, .56), .7)
    m.fx(m.boom(1.6, 40), n(10, .56) + .3, .8)
    whip(m.at(11))
    m.fx(m.knock(90), m.at(11) + .32, .9)
    m.fx(m.whoosh(.6, 250, 3000, False), n(11, .46), .55)
    m.fx(m.ping(72, 1.3), n(11, .46) + .45, .42)
    half = .5 * (m.q[12][1] - m.at(12))
    for q in range(7):
        m.fx(m.tick(700 - 50 * q), m.at(12) + .18 + (half - .25) * q / 7, .7, -.6 + .2 * q)
        m.fx(m.ping(76 - 2 * q, .4), m.at(12) + .18 + (half - .25) * q / 7, .22, -.6 + .2 * q)
    m.fx(m.crack(), m.at(12) + half + .05, .45)
    m.fx(m.groan(1.2, 150, 90), m.at(12) + half + .10, .7)
    m.fx(m.whoosh(.35, 400, 3500), m.at(13) + .08, .4)
    m.fx(m.rush(.25, 1500, 6000), n(13, .42), .5)
    m.fx(m.ping(81, 1.2), n(13, .42) + .22, .35)
    m.fx(m.rush(.35, 1200, 6000), m.at(14) + .15, .5)
    for q in range(9):
        m.fx(m.rush(.05, 900, 2600), m.at(14) + .55 + q * .06, .30)
    m.fx(m.clank(170), n(14, .52), .9)
    m.fx(m.boom(1.4, 48), n(14, .52), .9)
    whip(m.at(15), .6)
