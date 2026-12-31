"""A pitcher plant whose nectar is compliments, cut open: sweet drops on the lid, a slippery rim, and a cash register at the bottom.

Units: the pitcher is about 100 high, its foot is at y = 0, its mouth at y = 72. Drawn like a hand-coloured engraving in an old botanical atlas: paper, ink hatching, few colours.
The customers are flies with coats.
"""
import functools
import math

import numpy as np

from studio.cut import C, Art, cl, col, eo, mix, ss
from studio.mind import curve, mix_hex

ID = 'compliment-pitcher-plant'
TOPIC = 'Flattery that works although you see through it'
KIND = 'inside the trick'
OBJECT = 'a pitcher plant that feeds on compliments'
TITLE = 'You Can Spot Fake Flattery. It Works Anyway.'
ABOUT = ('Elaine Chan and Jaideep Sengupta (2010) gave students a store flyer that praised their fashion sense. Almost all saw the sales motive, yet their quick, gut-level view of the store '
         'got warmer, and after three days more of them picked its coupon (80 percent against 54). These were small lab studies at one university in Hong Kong. '
         'The plant is a picture, not a model of the brain.')
TAGS = ['Dark Psychology', 'Flattery', 'Persuasion', 'Marketing Psychology', 'Psychology Facts']
SOURCES = [
    ('Flattering store leaflet; five seconds per answer against unlimited time; 54 percent chose the flattering store at once, 80 percent after three days; writing about a good trait of your own weakened it', 'https://bm.hkust.edu.hk/bizinsight/2010/03/insincere-flattery-works'),
    ('Readers overwhelmingly recognised the flattery and its sales motive, and gut attitudes were still more positive', 'https://www.scientificamerican.com/article/flattery-will-get-you-far/'),
    ('Pitcher plants secrete nectar at the rim, and the wet rim is slippery for insects', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC521129'),
]
LINES = [
    ('*Fake* compliments work on you.|Even when you *catch* them.', None, .28),
    ('Meet the *pitcher plant.*|Sweet on top. *Slippery* at the rim.', None, .26),
    ('The fly thinks it found|a free *restaurant.*', None, .28),
    ('In an experiment, a store flyer gushed|about its readers\' great *taste.*', None, .26),
    ('Nearly everyone saw through it.|They just want to *sell* me something.', None, .30),
    ('Given time to think,|people stayed *cool.*', None, .24),
    ('Given *five seconds,*|the answers came out much *warmer.*', None, .32),
    ('So there are two of you in there.|One *judges.* One just likes the *nectar.*', None, .30),
    ('Then, two coupons. The *flatterer,*|or some other store?', None, .26),
    ('Right away, *fifty-four* percent|took the flatterer.', None, .26),
    ('Three days later?|*Eighty.*', None, .36),
    ('The doubt dried up.|The sweetness *stuck.*', None, .32),
    ('One thing helped: first, write down|something *good* about yourself.', None, .30),
    ("A full fly|doesn't *land.*", None, .34),
    ("But you're far too *smart*|for any of this. *Right?*", None, .08),
]
PAPER, PAPER2, INK, LEAF, MOSS, DEEP, LIME, CRIM, WINE, HONEY, AMBER, ROSE, PLUM, FROST = '#eef0dc', '#d5dcbb', '#22301f', '#8fb04a', '#55792f', '#26472a', '#cfdc7a', '#bf2440', '#7a1430', '#f5b32a', '#c9780e', '#f0b7a8', '#5c3a78', '#9cc4d0'


def cue(q, i, n=1):
    w = [len(p.replace('*', '')) + 3 for p in LINES[i][0].split('|')]
    return q[i][0] + (q[i][1] - q[i][0]) * sum(w[:n]) / sum(w)


def word(p, text, x, y, size, colour=INK, a=1., turn=0., fit=None, slant=0., family='Anton'):
    if not text or a <= 0:
        return
    c = p.c
    c.save()
    c.translate(x, y)
    c.rotate(math.radians(turn))
    c.transform(C.Matrix(1, 0, slant, 1, 0, 0))
    c.select_font_face(family, C.FONT_SLANT_NORMAL, C.FONT_WEIGHT_NORMAL)
    c.scale(1, -1)
    c.set_font_size(size)
    w = c.text_extents(text)[4]
    if fit and w > fit:
        c.set_font_size(size * fit / w)
        w = fit
    c.move_to(-w / 2, 0)
    c.set_source_rgba(*col(colour, a))
    c.show_text(text)
    c.restore()


def hatch(p, pts, step, turn=45, tone=INK, w=.16, a=.55, x=None):
    """Engraver's lines inside an outline; x(u) from 0 to 1 across the lines sets how strong they are."""
    xs, ys = [q[0] for q in pts], [q[1] for q in pts]
    mx, my, r = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2, math.hypot(max(xs) - min(xs), max(ys) - min(ys)) / 2
    ca, sa = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    with p.clip(pts):
        n = int(r / step) + 1
        for k in range(-n, n + 1):
            v = 1 if x is None else x((k / n + 1) / 2)
            if v <= .03:
                continue
            ox, oy = mx - k * step * sa, my + k * step * ca
            p.line([(ox - r * ca, oy - r * sa), (ox + r * ca, oy + r * sa)], tone, w * (.5 + .8 * v), a * v)


# --- growing lettering: engraved letters on a tendril ------------------------------------------------------------------
def tendril(f, i, text, y=320, size=190, tone=CRIM, delay=.05, end=None, still=False):
    if f.clean and not still:
        return
    t0 = f.q[i][0] + delay
    t1 = end if end else f.q[i + 1][0] - .06 if i + 1 < len(f.q) else f.total + 1
    if not still and not t0 <= f.t < t1:
        return
    s, c = f.s, f.s.c
    size = min(size, size * 930 / s.width(text, size))
    u = 9 if t0 < .1 or still else (f.t - t0) / .34
    w = s.width(text, size)
    k = eo(min(1, u))
    c.save()
    c.translate(540, y)
    c.rotate(.012 * math.sin(f.t * 1.7))
    pts = [(mix(-w / 2 - 30, w / 2 + 34, v), size * .20 + size * .05 * math.sin(v * 9 + f.t * 1.5)) for v in np.linspace(0, k, 40)]
    for tone_, lw in ((PAPER, 26), (INK, 13), (LEAF, 7)):                       # the stem under the words
        c.set_line_cap(C.LINE_CAP_ROUND)
        c.set_line_width(lw)
        c.set_source_rgba(*col(tone_))
        c.new_path()
        for q in pts:
            c.line_to(*q)
        c.stroke()
    for n, v in enumerate((.10, .36, .63, .90)):                                # leaves
        g = eo(cl((k - v) * 5)) if k < 1 else 1
        if g <= 0:
            continue
        x, yy = mix(-w / 2 - 30, w / 2 + 34, v), size * .20 + size * .05 * math.sin(v * 9 + f.t * 1.5)
        c.save()
        c.translate(x, yy)
        c.rotate((.75 if n % 2 else 2.3) + .08 * math.sin(f.t * 3 + n))
        c.scale(g * size / 190, g * size / 190)
        for grow, tone_ in ((9, PAPER), (4, INK), (0, LEAF)):
            c.new_path()
            c.move_to(0, 0)
            c.curve_to(14, -17 - grow, 38, -15 - grow, 54 + grow, 0)
            c.curve_to(38, 15 + grow, 14, 17 + grow, 0, 0)
            c.set_source_rgba(*col(tone_))
            c.fill()
        c.restore()
    s.font(size)
    c.save()
    c.rectangle(-w / 2 - 60, -size * 1.3, (w + 120) * k, size * 1.65)
    c.clip()
    c.set_line_join(C.LINE_JOIN_ROUND)
    for tone_, lw in ((PAPER, size * .16), (INK, size * .055)):
        c.move_to(-w / 2, 0)
        c.text_path(text)
        c.set_source_rgba(*col(tone_))
        c.set_line_width(lw)
        c.stroke()
    c.move_to(-w / 2, 0)
    c.text_path(text)
    c.set_source_rgba(*col(tone))
    c.fill_preserve()
    c.clip()
    c.set_source_rgba(*col(INK, .38))
    c.set_line_width(size * .011)
    for v in np.arange(0, size * .5, size * .034):                               # engraved shade at the foot of the letters
        c.move_to(-w / 2 - 20, -v)
        c.line_to(w / 2 + 20, -v)
        c.stroke()
    c.restore()
    c.restore()


# --- paper -------------------------------------------------------------------------------------------------------------------
@functools.lru_cache(None)
def sheet_():
    def paint(p):
        p.box(-90, -190, 90, 210, '#c3cf98')
        p.lamp(0, 40, 118, (.99, .99, .93), 1.)
        r = np.random.default_rng(3)
        for a, b, c in r.random((90, 3)):                                         # foxing
            p.disc(-90 + 180 * a, -190 + 400 * b, .4 + 1.8 * c ** 3, '#a8873f', .15)
    return Art(-90, -190, 90, 210, 7, paint, grain=.05)


@functools.lru_cache(None)
def garden():
    """Pale leaves behind everything, only in outline."""
    def paint(p):
        r = np.random.default_rng(12)
        for n in range(26):
            x, y, s, turn = -66 + 132 * r.random(), -100 + 230 * r.random(), 16 + 16 * r.random(), 360 * r.random()
            with p.at(x, y, turn, s):
                q = curve([(0, 0), (.35, .20), (.8, .16), (1.2, 0), (.8, -.16), (.35, -.20)], 8)
                p.poly(q, LEAF, .24, edge=MOSS, ew=.016)
                p.line([(0, 0), (1.15, 0)], MOSS, .014, .5)
                for k in range(1, 7):
                    for s_ in (-1, 1):
                        p.line([(k * .15, 0), (k * .15 + .12, s_ * .13)], MOSS, .009, .45)
    return Art(-90, -125, 90, 150, 7, paint)


def plate(f, fig='', dark=0., x=0., a=1.):
    """The page. dark turns it into a night plate."""
    f.sky([(f.cy - 1000 / f.z, '#c3cf98'), (f.cy + 960 / f.z, '#c3cf98')])
    f.art(sheet_(), x, 0)
    f.art(garden(), x + .8 * math.sin(f.t * .7), .8 * math.cos(f.t * .6), a=a)
    if dark > 0:
        with f.world() as p:
            p.box(-400, -400, 400, 400, '#12261c', .93 * dark)
            r = np.random.default_rng(12)
            for a_, b_, c_ in r.random((46, 3)):
                p.disc(f.cx - 70 + 140 * a_, f.cy - 120 + 250 * b_, .3 + .5 * c_, LIME, .5 * dark * (.5 + .5 * math.sin(f.t * 3 + 20 * c_)))
    with f.world() as p:                                                            # the printed frame stays at the edge of the page
        for d, w in ((26, 5), (40, 2)):
            x0, x1, y0, y1 = f.cx - (540 - d) / f.z, f.cx + (540 - d) / f.z, f.cy + (f.mid - 1920 + d) / f.z, f.cy + (f.mid - d) / f.z
            p.box(x0, y0, x1, y1, None, .7, edge=INK if dark < .5 else LIME, ew=w / f.z)
    if fig:
        with f.world() as p:
            word(p, fig, f.cx, f.cy - 880 / f.z, 44 / f.z, INK if dark < .5 else LIME, .75, slant=.22, family='Fira Sans SemiBold')


# --- the plant ------------------------------------------------------------------------------------------------------------------
LEFT = [(-19, 70), (-17.5, 60), (-19, 46), (-24, 32), (-25.5, 20), (-21, 7), (-11, -1.5)]
RIGHT = [(1, -4), (12, -1), (21, 8), (25, 21), (23, 34), (18.5, 48), (18, 60), (20, 70)]
BODY = curve(LEFT, 10, False)[:-1] + curve(RIGHT, 10, False)
OPEN = curve([(-13.5, 62), (-14.5, 48), (-19.5, 33), (-20.6, 21), (-16, 9), (-6, 3), (6, 2.6), (16, 8.4), (20, 21), (18.4, 34), (14, 48), (13.6, 62), (0, 58)], 8)
LID = [(17, 77), (20, 84), (12, 94), (-6, 99), (-24, 95), (-30, 87), (-22, 83), (-4, 85), (10, 82)]


@functools.lru_cache(None)
def pitcher():
    """Body, wings, back of the mouth and the opening; rim and lid are separate because flies walk behind and in front of them."""
    def paint(p):
        stem = curve([(2, -3), (4, -12), (-8, -20), (-26, -17), (-40, -4), (-46, 16), (-44, 40)], 10, False)
        for w, tone in ((5.4, INK), (4.2, MOSS), (1.6, LIME)):
            p.line(stem, tone, w)
        leaf = curve([(-44, 38), (-54, 56), (-56, 82), (-48, 104), (-41, 84), (-39, 58)], 8)
        p.poly(leaf, p.shade(-56, 0, -38, 0, [(0, LIME), (.5, LEAF), (1, MOSS)]), edge=INK, ew=.9)
        hatch(p, leaf, 1.2, 60, a=.45, x=lambda u: 1 - u)
        p.line(curve([(-44, 40), (-48, 72), (-48, 102)], 8, False), INK, .5)
        p.poly(BODY, p.shade(-26, 0, 26, 0, [(0, '#dbe58c'), (.35, LEAF), (.75, MOSS), (1, DEEP)]), edge=INK, ew=1.3)
        with p.clip(BODY):
            for k in range(-9, 10):                                                  # ribs that follow the belly
                p.line([(x_ * k / 10., y_) for x_, y_ in [(17, 70), (17, 60), (19, 46), (24, 30), (25, 18), (19, 4), (8, -4)]], INK, .22, .5)
            r = np.random.default_rng(8)
            for a, b, c in r.random((150, 3)):                                       # crimson freckles
                p.disc(-26 + 52 * a, -4 + 76 * b, .35 + 1.1 * c ** 2, CRIM, .65)
        hatch(p, BODY, 1.0, 32, a=.6, x=lambda u: max(0, .9 - 2.2 * u))
        for s in (-1, 1):                                                            # two frilled wings
            w = curve([(s * 20, 60), (s * 27, 50), (s * 32, 34), (s * 31, 18), (s * 24, 4), (s * 23, 18), (s * 24, 34), (s * 19, 50)], 7)
            p.poly(w, p.shade(s * 18, 0, s * 32, 0, [(0, MOSS), (1, CRIM)]), .95, edge=INK, ew=.7)
            for k in range(11):
                y = 9 + k * 4.4
                p.line([(s * 25, y), (s * (30.5 - .02 * (y - 28) ** 2 / 2), y + 2.4)], INK, .3, .7)
        p.poly(OPEN, p.shade(-20, 0, 20, 0, [(0, '#f7f0c0'), (.5, '#e9dd98'), (1, '#b9b45e')]), edge=INK, ew=1.0)
        with p.clip(OPEN):
            for k in range(26):                                                      # the waxy wall
                x = -20 + k * 1.6
                p.line([(x, 64), (x * 1.12, 2)], '#a89a3e', .18, .55)
            for k in range(5):
                p.line(curve([(-12 + k * 6, 60), (-13 + k * 6.6, 40), (-15 + k * 7.4, 22)], 6, False), '#fffbe0', 1.0, .55)
            p.box(-30, 0, 30, 9.5, p.shade(0, 9, 0, 0, [(0, '#8a5a1c'), (1, '#4a2a10')]))
            p.line([(-30, 9.5), (30, 9.5)], INK, .6)
        hatch(p, OPEN, .8, -38, a=.5, x=lambda u: max(0, u * 1.8 - 1.05))
        p.poly(OPEN, None, edge=CRIM, ew=1.7)
        p.poly(OPEN, None, edge=INK, ew=.6)
        p.disc(.3, 71, 21.5, INK, squash=.34)                                         # the mouth, dark
        p.disc(.3, 71, 20.4, '#6d1a2a', squash=.33)
    return Art(-60, -24, 36, 108, 13, paint, grain=.03)


@functools.lru_cache(None)
def rim_(front):
    """The slippery collar: ribbed, striped, glossy."""
    def paint(p):
        a0, a1 = (math.pi, 2 * math.pi) if front else (0, math.pi)
        n = 46
        for k in range(n):
            u, v = mix(a0, a1, k / n), mix(a0, a1, (k + 1) / n)
            rx, ry, ix, iy = 24.4, 9.4, 17.6, 5.4
            low = -2.4 * abs(math.sin(u)) if front else 1.2
            q = [(.3 + rx * math.cos(u), 71 + ry * math.sin(u) + low), (.3 + rx * math.cos(v), 71 + ry * math.sin(v) + low), (.3 + ix * math.cos(v), 71 + iy * math.sin(v)), (.3 + ix * math.cos(u), 71 + iy * math.sin(u))]
            p.poly(q, mix_hex(CRIM, '#ff7a5a', .5 + .5 * math.sin(k * 1.5)) if k % 2 else mix_hex(HONEY, '#ffe9a0', .4), edge=INK, ew=.12)
        outer = [(.3 + 24.4 * math.cos(u), 71 + 9.4 * math.sin(u) + (-2.4 * abs(math.sin(u)) if front else 1.2)) for u in np.linspace(a0, a1, 50)]
        inner = [(.3 + 17.6 * math.cos(u), 71 + 5.4 * math.sin(u)) for u in np.linspace(a0, a1, 50)]
        p.line(outer, INK, 1.0)
        p.line(inner, INK, .7)
        mid = [(.3 + 21.4 * math.cos(u), 71 + 7.8 * math.sin(u) + (-1.4 * abs(math.sin(u)) if front else 1.0)) for u in np.linspace(mix(a0, a1, .12), mix(a0, a1, .55), 26)]
        p.line(mid, '#ffffff', 1.3, .85)
    return Art(-27, 56, 28, 84, 14, paint)


@functools.lru_cache(None)
def lid():
    def paint(p):
        p.line(curve([(20, 68), (22, 76), (18, 84)], 6, False), INK, 4.4)
        p.line(curve([(20, 68), (22, 76), (18, 84)], 6, False), MOSS, 3.2)
        q = curve(LID, 9)
        p.poly(q, p.shade(-10, 100, 0, 82, [(0, LIME), (.5, LEAF), (1, '#a8443a')]), edge=INK, ew=1.1)
        with p.clip(q):
            for k in range(9):
                p.line(curve([(17, 82), (mix(6, -10, k / 8), mix(94, 86, k / 8)), (mix(6, -32, k / 8), mix(100, 84, k / 8))], 6, False), CRIM, .5, .8)
        hatch(p, q, .9, 20, a=.55, x=lambda u: max(0, 1 - 2.4 * u))
        p.poly(q, None, edge=INK, ew=1.1)
    return Art(-34, 66, 26, 102, 13, paint, grain=.03)


def drop(p, x, y, r, text='', a=1., turn=0.):
    """One compliment."""
    with p.at(x, y, turn):
        pts = curve([(0, r * 1.75), (r * .52, r * .72), (r * .96, -.05 * r), (r * .62, -r * .80), (0, -r), (-r * .62, -r * .80), (-r * .96, -.05 * r), (-r * .52, r * .72)], 8)
        p.poly(pts, p.shade(-r, r, r, -r, [(0, '#fff0a8', a), (.45, HONEY, a), (1, AMBER, a)]), edge=(*mix_hex(INK, INK, 0), a), ew=r * .09)
        p.line(curve([(-r * .62, r * .1), (-r * .52, r * .5), (-r * .22, r * .9)], 5, False), '#ffffff', r * .15, .9 * a)
        if text:
            word(p, text, 0, -r * .42, r * .66, INK, a, fit=r * 1.55)


def till(p, x, y, s, t, ring=0.):
    """The cash register at the bottom of every compliment."""
    with p.at(x, y, 0, s):
        o = 3.4 * ss(ring)
        p.box(-6.8 - o * .1, 0, 6.8 + o * .1, 2.6, WINE, edge=INK, ew=.35)
        if o > 0:
            p.box(-6 - o * .3, -1.4 * ring, 6 + o * .3, 1.4, '#f3d27a', edge=INK, ew=.3)
            for k in range(5):
                p.disc(-4.4 + k * 2.2, 1.2, .9, HONEY, edge=INK, ew=.2)
        p.poly([(-6.2, 2.6), (6.2, 2.6), (4.8, 8.4), (-4.8, 8.4)], p.shade(0, 8, 0, 2, [(0, '#e8546a'), (1, CRIM)]), edge=INK, ew=.4)
        for a in range(4):
            for b in range(2):
                p.disc(-3 + a * 2, 4 + b * 1.9, .62, PAPER, edge=INK, ew=.18)
        p.box(-4.2, 8.4, 4.2, 12.6, WINE, edge=INK, ew=.4, r=.6)
        p.box(-3.4, 9.1, 3.4, 11.9, '#fff6d0', edge=INK, ew=.2)
        word(p, '$', 0, 9.4, 2.9, CRIM)
        a = 40 - 60 * ring
        p.line([(6, 5), (6 + 3.4 * math.cos(math.radians(a)), 5 + 3.4 * math.sin(math.radians(a)))], INK, .8)
        p.disc(6 + 3.4 * math.cos(math.radians(a)), 5 + 3.4 * math.sin(math.radians(a)), .8, HONEY, edge=INK, ew=.2)


COATS = (PLUM, '#3f6a7a', CRIM, '#7a5a2a', '#2f5a48')


def fly(p, x, y, h, t, n=0, face=1, arms=((.26, .46), (-.22, .40)), flap=0., turn=0., sit=False, a=1., tone=None, wide=1., straw=False):
    """A customer: a fly in a coat, no face, two feelers. arms are the hands, measured in heights from the feet."""
    tone = tone or COATS[n % 5]
    dark = mix_hex(tone, INK, .45)
    with p.at(x, y, turn, h, sx=h * face):
        beat = .5 + .5 * math.sin(t * 38 + n) if flap else .25 + .08 * math.sin(t * 3 + n)
        for s, r_ in ((-1, 0.), (-1, .5)):                                             # wings on the back
            with p.at(-.08, .62, mix(150, 105, beat) - 28 * r_):
                q = curve([(0, 0), (.20, .13), (.48, .15), (.62, .02), (.46, -.09), (.18, -.07)], 6)
                p.poly(q, '#dfeef0', .72 * a, edge=INK, ew=.016)
                for v in (-.02, .04, .09):
                    p.line([(.03, 0), (.5, v)], INK, .008, .7 * a)
        if sit:
            p.line([(0, .34), (.24, .34), (.27, .06)], INK, .085, a)
            p.line([(0, .34), (.24, .34), (.27, .06)], '#3a4a3a', .055, a)
        else:
            for k in (-1, 1):
                p.line([(.04 * k, .36), (.09 * k, .16), (.07 * k + .03, .02)], INK, .075, a)
                p.line([(.04 * k, .36), (.09 * k, .16), (.07 * k + .03, .02)], '#3a4a3a', .045, a)
        hx, hy = arms[1]
        p.line([(-.08, .66), (hx * .7 - .06, (hy + .62) / 2), (hx, hy)], INK, .085, a)
        p.line([(-.08, .66), (hx * .7 - .06, (hy + .62) / 2), (hx, hy)], dark, .052, a)
        body = curve([(-.09, .74), (.09, .74), (.15 * wide, .60), (.17 * wide, .42), (.12 * wide, .29), (-.12 * wide, .29), (-.17 * wide, .42), (-.15 * wide, .60)], 6)
        p.poly(body, p.shade(-.17, 0, .17, 0, [(0, mix_hex(tone, '#ffffff', .35), a), (.5, tone, a), (1, dark, a)]), edge=(*mix_hex(INK, INK, 0), a), ew=.022)
        for k in range(5):
            p.line([(.05 + .02 * k, .31 + .03 * k), (.15 * wide, .40 + .055 * k)], INK, .009, .7 * a)
        p.line([(.0, .73), (.01, .31)], '#f7f0c0', .016, a)
        p.disc(.02, .87, .125, p.shade(-.1, .97, .14, .78, [(0, '#f8e3c4', a), (1, '#d9a878', a)]), edge=(*mix_hex(INK, INK, 0), a), ew=.022, squash=1.04)
        p.poly(curve([(-.11, .86), (-.09, .99), (.04, 1.02), (.13, .95), (.03, .95), (-.04, .90), (-.05, .79)], 5), '#3a2a1c', a)
        for s in (.0, .07):                                                             # feelers
            wig = .02 * math.sin(t * 6 + s * 40 + n)
            p.line(curve([(s, .99), (s + .04, 1.10), (s + .12 + wig, 1.16)], 5, False), INK, .02, a)
            p.disc(s + .12 + wig, 1.16, .024, tone, a, edge=INK, ew=.01)
        hx, hy = arms[0]
        p.line([(.07, .66), (hx * .6 + .08, (hy + .62) / 2 - .02), (hx, hy)], INK, .088, a)
        p.line([(.07, .66), (hx * .6 + .08, (hy + .62) / 2 - .02), (hx, hy)], tone, .055, a)
        p.disc(hx, hy, .034, '#f0cda0', a, edge=INK, ew=.012)
        if straw:
            p.line([(.11, .83), (.42, .52)], INK, .034)
            p.line([(.11, .83), (.42, .52)], '#ffffff', .018)


WORDS = ('GENIUS', 'WOW', 'ICON', 'SO CHIC', 'YES!', 'SMART')


def plant(f, t, folk=True, slide=True, ring=None, sway=1., words_=True):
    """The whole trap at work."""
    turn = 1.1 * math.sin(t * 1.3) * sway
    f.art(pitcher(), 0, 0, turn=turn)
    f.art(rim_(False), 0, 0, turn=turn)
    f.art(lid(), 0, 0, turn=turn)
    with f.world() as p:
        with p.at(0, 0, turn):
            p.lamp(0, 30, 26, (1, .85, .4), .35)
            with p.clip(OPEN):
                beat = (t * .55) % 1
                till(p, 0, 9.5, 1.18, t, max(0, 1 - abs(beat - .06) / .10) if ring is None else ring)
                if slide:                                                                # down the waxy wall, one after another
                    for n in range(3):
                        v = (t * .275 + n / 3) % 1
                        fly(p, 9 * math.sin(v * 9 + n * 2), mix(66, 12, v ** 1.5), 12.5, t, n, 1 if n % 2 else -1, ((.30, .95), (-.28, .92)), flap=1, turn=70 * math.sin(v * 7 + n) + 20, a=cl((1 - v) * 9))
    f.art(rim_(True), 0, 0, turn=turn)
    with f.world() as p:
        with p.at(0, 0, turn):
            for n, (x, y, r) in enumerate(((-8.5, 78.2, 5.8), (4.0, 78.4, 6.4), (15.4, 76.0, 4.8))):   # sweet words hang from the lid
                g = .94 + .06 * math.sin(t * 2.4 + n * 2)
                p.line([(x, y + r * 1.6), (x, y + r * 1.6 + 3)], HONEY, .7)
                drop(p, x, y + .6 * math.sin(t * 1.9 + n), r * g, WORDS[n] if words_ else '', turn=3 * math.sin(t * 1.5 + n))
            for n in range(5):                                                            # small ones on the rim
                u = math.pi * (1.10 + .19 * n)
                v = (t * .5 + n * .37) % 1
                p.disc(.3 + 24.4 * math.cos(u), 71 + 9.4 * math.sin(u) - 4 - 6 * v ** 2, 1.1 * (1 - .4 * v), HONEY, 1 - v ** 4, edge=INK, ew=.16)
            if folk:
                fly(p, -21.5, 70.4, 21, t, 0, 1, ((.36, .60 + .05 * math.sin(t * 6)), (.26, .50)), turn=-7)


# --- pictures of their own ----------------------------------------------------------------------------------------------------------
def leafcard(p, x, y, w, h, title, lines=(), turn=0., tone='#fbf8e6', flip=1., ink=CRIM):
    """A flyer."""
    with p.at(x, y, turn, 1, sx=max(.03, abs(flip))):
        p.box(-w / 2 + 1.4, -h / 2 - 1.6, w / 2 + 1.4, h / 2 - 1.6, INK, .28)
        p.box(-w / 2, -h / 2, w / 2, h / 2, tone, edge=INK, ew=.8)
        p.box(-w / 2 + 1.8, -h / 2 + 1.8, w / 2 - 1.8, h / 2 - 1.8, None, edge=ink, ew=.45)
        word(p, title, 0, h * .30, h * .115, ink, fit=w * .84)
        for n, text in enumerate(lines):
            word(p, text, 0, h * (.155 - .125 * n), h * .115, INK, fit=w * .84)


def blouse(p, x, y, s, tone=ROSE, tag=0.):
    with p.at(x, y, 0, s):
        q = curve([(-.28, .5), (-.62, .30), (-.80, -.05), (-.58, -.12), (-.42, .08), (-.40, -.55), (.40, -.55), (.42, .08), (.58, -.12), (.80, -.05), (.62, .30), (.28, .5), (0, .36)], 6)
        p.poly(q, p.shade(-.5, 0, .6, 0, [(0, '#fbe0d6'), (.5, tone), (1, '#c97a6a')]), edge=INK, ew=.035)
        hatch(p, q, .055, 60, w=.012, a=.5, x=lambda u: max(0, 1 - 2 * u))
        for k in range(4):
            p.disc(0, .24 - k * .2, .035, PAPER, edge=INK, ew=.015)
        p.line([(0, .36), (0, -.55)], INK, .015)
        if tag > 0:
            p.line(curve([(.36, .1), (.6, .0), (.72, -.22)], 5, False), INK, .02)
            with p.at(.76, -.5, 8, tag):
                p.poly([(-.26, .10), (0, .30), (.26, .10), (.26, -.30), (-.26, -.30)], HONEY, edge=INK, ew=.03)
                word(p, '$$', 0, -.22, .34, CRIM)


def thermo(p, x, y, h, level, t):
    """A thermometer grown like a stem."""
    w = h * .085
    warm = mix_hex('#5c9ab0', CRIM, level)
    p.line([(x, y), (x, y + h)], INK, w * 2.9)
    p.line([(x, y), (x, y + h)], '#fbf8e6', w * 2.3)
    p.disc(x, y, w * 2.7, INK)
    p.disc(x, y, w * 2.35, warm)
    p.line([(x, y), (x, y + h * (.10 + .84 * level) + .4 * math.sin(t * 5))], warm, w * 1.2)
    p.disc(x - w * .9, y + w * .9, w * .5, '#ffffff', .8)
    for k in range(9):
        yy = y + h * (.18 + .095 * k)
        p.line([(x + w * 1.6, yy), (x + w * (3.2 if k % 4 == 0 else 2.4), yy)], INK, w * .22)


def swarm(f, share, t, u, x0=33., n=100, size=9.8, seed=4):
    """One hundred flies choose between two leaves; share of them go left."""
    r = np.random.default_rng(seed)
    order = r.permutation(n)
    with f.world() as p:
        left = right = 0
        for m in range(n):
            go = order[m] < share
            k = left if go else right
            left, right = left + go, right + (not go)
            row, c = divmod(k, 9)
            x, y = (-1 if go else 1) * x0 + (c - 4) * 6.0, 49 - row * 7.9
            v = cl(u * 1.8 - .8 * m / n)
            if v <= 0:
                continue
            a = r.random()
            sx, sy = 70 * math.cos(m * 2.4), 40 + 90 * math.sin(m * 1.7)
            fly(p, mix(sx, x, eo(v)), mix(sy, y, eo(v)) + 7 * math.sin(math.pi * v) + .3 * math.sin(t * 5 + m), size, t, m % 5, 1 if go else -1, flap=v < 1)
        return left


def coupon(p, x, y, w, sweet, t, n=0):
    h = w * .56
    with p.at(x, y, 2.4 * math.sin(t * 1.7 + n)):
        p.line(curve([(0, h * .5), (3, h * .5 + 9), (0, h * .5 + 40)], 6, False), INK, 1.6)
        p.line(curve([(0, h * .5), (3, h * .5 + 9), (0, h * .5 + 40)], 6, False), MOSS, 1.0)
        q = curve([(-w * .5, 0), (-w * .40, h * .42), (0, h * .52), (w * .40, h * .42), (w * .5, 0), (w * .40, -h * .42), (0, -h * .52), (-w * .40, -h * .42)], 7)
        p.poly([(a + 1, b - 1.4) for a, b in q], INK, .3)
        p.poly(q, p.shade(-w / 2, h / 2, w / 2, -h / 2, [(0, '#fff0a8' if sweet else '#e6efd0'), (.6, HONEY if sweet else '#b9cf8a'), (1, AMBER if sweet else MOSS)]), edge=INK, ew=.8)
        hatch(p, q, 1.1, 40, a=.45, x=lambda u: max(0, 1 - 2.2 * u))
        word(p, 'YOU ICON!' if sweet else 'COUPON', 0, h * .06, h * .25, CRIM if sweet else DEEP, fit=w * .74)
        word(p, '10% OFF', 0, -h * .27, h * .25, INK, fit=w * .74)


def draw(f):
    i, t, q = f.i, f.t, f.q
    late = cue(q, i) if '|' in LINES[i][0] else q[i][0]
    if i in (0, 14):
        s = f.since(i)
        tt = t if i == 0 else t - f.total
        if i == 0:
            f.view(mix(-6, -5, ss(t / 3)), 46, mix(8.5, 9.1, ss(t / 3)))
        else:
            k = ss(s / 1.7)
            f.view(mix(-20, -6, k), mix(72, 46, k), mix(16, 8.5, k))
        plate(f, 'PLATE I.  THE COMPLIMENT')
        plant(f, tt)
        f.bloom(.22, 238)
        if i == 0:
            tendril(f, 0, 'SWEET TRAP', 295, 200, delay=-1)
        else:
            tendril(f, 14, 'TOO SMART?', 295, 200, delay=.15)
    elif i == 1:
        k = ss((t - late + .15) / .7)
        f.view(mix(-6, 0, k), mix(82, 66, k), mix(15.5, 18.5, k))
        plate(f)
        plant(f, t, folk=False)
        with f.world() as p:
            slip = cl((t - q[1][1] + .75) / .7)                                            # feet go first
            x = mix(-20, -5, slip)
            fly(p, x, mix(71, 58, slip ** 2), 17, t, 0, 1, ((.36, mix(.6, 1.0, slip)), (-.30, mix(.5, .95, slip))), flap=slip > 0, turn=-75 * slip)
        f.bloom(.22, 238)
        tendril(f, 1, 'SWEET', 270, 210, tone=AMBER, delay=.15, end=late - .05)
        tendril(f, 1, 'SLIPPERY', 270, 200, delay=late - q[1][0] + .1)
    elif i == 2:
        k = f.k(2, 0, 2.2)
        f.view(mix(-3, 0, k), mix(64, 66, k), mix(11.4, 12.6, k))
        plate(f)
        plant(f, t, folk=False, words_=False)
        with f.world() as p:
            p.line([(0, 72), (0, 66)], INK, 1.6)                                               # a table for one, on the collar
            p.disc(0, 73.4, 10.5, INK, squash=.30)
            p.disc(0, 74, 10, '#fbf8e6', edge=INK, ew=.5, squash=.30)
            for n in range(8):
                p.line([(-9 + n * 2.6, 72.8 - .1 * (n - 3.5) ** 2 * .3), (-9 + n * 2.6, 69 + .5 * (n % 2))], CRIM, 1.2, .8)
            p.disc(2.4, 75, 4.2, '#ffffff', edge=INK, ew=.4, squash=.34)
            drop(p, 2.4, 77.6 + .4 * math.sin(t * 4), 2.6)
            fork = .06 * math.sin(t * 9)
            fly(p, -15, 63.4, 24, t, 0, 1, ((.40, .66 + fork), (.24, .52)), sit=False)
            p.line([(-15 + .40 * 24, 63.4 + (.66 + fork) * 24), (-15 + .40 * 24 + 3.4, 63.4 + (.66 + fork) * 24 + 2.6)], INK, .8)
            p.poly([(-13.4, 81), (-10.4, 81), (-11, 74), (-13.2, 74)], '#fffdf0', edge=INK, ew=.35)
            with p.at(15.5, 78, -6):
                p.box(-6.4, -8, 6.4, 8, '#fbf8e6', edge=INK, ew=.6)
                word(p, 'MENU', 0, 3.6, 3.8, CRIM)
                word(p, 'FREE', 0, -1.2, 4.0, INK)
                word(p, 'FREE', 0, -6, 4.0, INK)
        f.bloom(.22, 238)
        tendril(f, 2, 'FREE DINNER', 270, 190, tone=AMBER, delay=.12)
    elif i == 3:
        k = ss((t - late + .15) / .6)
        f.view(0, mix(34, 40, k), mix(8.8, 10.4, k))
        plate(f, 'PLATE II.  THE FLYER')
        with f.world() as p:
            for s in (-1, 1):                                                                       # the plant holds it out to you
                q_ = curve([(s * 70, -60), (s * 44, -30), (s * 48, 10), (s * 34, 20 + 2 * math.sin(t * 2)), (s * 24, 12), (s * 31, 6)], 9, False)
                for w, tone in ((4.6, INK), (3.4, MOSS), (1.2, LIME)):
                    p.line(q_, tone, w)
            leafcard(p, 0, 38, 62, 82, 'HELLO, YOU', ('YOU HAVE', 'SUCH TASTE'), 2 * math.sin(t * 1.6))
            with p.at(0, 38, 2 * math.sin(t * 1.6)):
                blouse(p, 0, -22, 24)
                for n in range(8):
                    u = 2 * math.pi * n / 8 + t * .8
                    r_ = 17 + 2 * math.sin(t * 6 + n)
                    p.line([(r_ * math.cos(u), -22 + r_ * math.sin(u) * .9), ((r_ + 3.4) * math.cos(u), -22 + (r_ + 3.4) * math.sin(u) * .9)], HONEY, 1.1, k)
            for n, (x, y) in enumerate(((-38, 62), (40, 54), (-36, 22), (38, 86))):
                drop(p, x, y + math.sin(t * 2 + n), 6.4 * k, WORDS[(n + 1) % 6], turn=8 * math.sin(t + n)) if k > 0 else None
        f.bloom(.22, 238)
        tendril(f, 3, 'GREAT TASTE', 270, 190, tone=AMBER, delay=late - q[3][0])
    elif i == 4:
        k = ss((t - late + .28) / .45)
        f.view(0, mix(32, 36, k), mix(9.4, 10.0, k))
        plate(f, 'PLATE II.  VERSO')
        with f.world() as p:
            flip = math.cos(math.pi * k)
            y = 46
            if flip > 0:
                leafcard(p, 0, y, 58, 66, 'HELLO, YOU', ('YOU HAVE', 'SUCH TASTE'), 0, flip=flip)
                with p.at(0, y, 0, 1, sx=max(.03, flip)):
                    blouse(p, 0, -17, 20)
            else:
                leafcard(p, 0, y, 58, 66, 'NOW BUY ME', (), 0, HONEY, flip=flip)
                with p.at(0, y, 0, 1, sx=max(.03, -flip)):
                    blouse(p, -5, -1, 25, tag=.9)
            for n in range(6):                                                                         # a row of readers, all of them see it
                x = -50 + n * 20
                fly(p, x, -4 - 2 * (n % 2), 27, t, n, 1 if x < 0 else -1, ((.20, .44), (-.18, .42)) if k < .5 else ((.36, .96 + .02 * math.sin(t * 9 + n)), (-.18, .42)))
        f.bloom(.22, 238)
        tendril(f, 4, 'CAUGHT IT', 265, 190, tone=MOSS, delay=.2, end=late - .05)
        tendril(f, 4, 'NICE TRY', 265, 200, delay=late - q[4][0] + .15)
    elif i in (5, 6):
        warm = 0 if i == 5 else ss((t - late + .1) / .8)
        f.view(0, 38, mix(8.8, 9.4, f.k(i, 0, 2.4)))
        plate(f, 'PLATE III.  TWO ANSWERS')
        with f.world() as p:
            if warm > 0:
                p.lamp(0, 40, 90 * warm, (1, .45, .25), .55 * warm)
            thermo(p, 33, 6, 74, mix(.12, .92, warm) if i == 6 else mix(.30, .12, f.k(5, .1, 1.2)), t)
            x, y, r_ = -20, 65, 20                                                                       # the clock
            p.box(x - 3.4, y + r_, x + 3.4, y + r_ + 6, HONEY, edge=INK, ew=.7)
            p.disc(x + 1.2, y - 1.6, r_ + 1.4, INK, .3)
            p.disc(x, y, r_ + 1.2, INK)
            p.disc(x, y, r_ - .4, '#fbf8e6')
            for n in range(12):
                a = math.pi * n / 6
                p.line([(x + (r_ - 5) * math.cos(a), y + (r_ - 5) * math.sin(a)), (x + (r_ - 2.2) * math.cos(a), y + (r_ - 2.2) * math.sin(a))], INK, 1.0 if n % 3 == 0 else .5)
            if i == 5:
                a = math.radians(90 - 14 * f.since(5))
                p.line([(x, y), (x + 13 * math.cos(a), y + 13 * math.sin(a))], INK, 1.6)
                a = math.radians(20 - 3 * f.since(5))
                p.line([(x, y), (x + 9 * math.cos(a), y + 9 * math.sin(a))], INK, 2.2)
            else:
                left = max(0., 5 - (t - q[6][0]) * 5 / max(.5, late + .4 - q[6][0]))
                sweep = 2 * math.pi * left / 12 * 2.4
                p.poly([(x, y)] + [(x + 15.4 * math.cos(math.pi / 2 - v), y + 15.4 * math.sin(math.pi / 2 - v)) for v in np.linspace(0, sweep, 20)], CRIM, .75)
                word(p, str(int(math.ceil(left))), x, y - 7, 19, INK if left > 0 else CRIM)
            p.disc(x, y, 1.6, INK)
            if i == 5:                                                                                     # chin in hand
                fly(p, -20, 0, 38, t, 0, 1, ((.16, .74), (.20, .50)))
                for n in range(3):
                    p.disc(-6 + n * 4.4, 36 + n * 2.6 + .5 * math.sin(t * 3 + n), 1.2 + .7 * n, '#fbf8e6', edge=INK, ew=.4)
            else:
                hop = 5 * abs(math.sin(t * 9)) * warm
                fly(p, -20, 0 + hop, 38, t, 0, 1, ((.34, mix(.60, 1.02, warm)), (-.28, mix(.5, .98, warm))), flap=warm > .3)
                for n in range(5):
                    v = (t * .7 + n / 5) % 1
                    drop(p, -20 + 22 * math.sin(n * 2.5), 8 + 44 * v, 3.0 * (1 - .5 * v), a=warm * (1 - v))
        f.bloom(.22, 238)
        if i == 5:
            tendril(f, 5, 'MEH.', 265, 220, tone='#3f7f96', delay=late - q[5][0])
        else:
            tendril(f, 6, '5 SECONDS', 265, 200, delay=.1, end=late - .05)
            tendril(f, 6, 'I LOVE IT', 265, 200, tone=AMBER, delay=late - q[6][0] + .15)
    elif i == 7:
        judge, late = late, late + .36 * (q[7][1] - late)
        k = ss((t - late + .2) / .8)
        f.view(0, mix(47, 38, k), mix(10.2, 10.8, k))
        plate(f, dark=1)
        with f.world() as p:                                                                                # a bulb, two chambers
            bulb = curve([(0, 92), (9, 78), (30, 62), (39, 38), (34, 12), (14, -5), (-14, -5), (-34, 12), (-39, 38), (-30, 62), (-9, 78)], 9)
            for n in range(9):                                                                                  # roots and shoot
                x = -16 + n * 4
                p.line(curve([(x, -4), (x * 1.3 + 2 * math.sin(n * 2), -20), (x * 1.9, -42 - 5 * (n % 3))], 6, False), LIME, .8, .8)
            for s in (-1, 1):
                p.poly(curve([(0, 86), (s * 6, 104), (s * 20, 122), (s * 9, 104)], 6), LEAF, edge=INK, ew=.8)
            p.poly(bulb, p.shade(-38, 0, 38, 0, [(0, '#d9a05a'), (.4, '#b8683a'), (1, '#6d2f2a')]), edge=PAPER, ew=1.0)
            for n in range(1, 4):
                p.poly([(x * (1 - .045 * n), 42 + (y - 42) * (1 - .045 * n)) for x, y in bulb], None, .55, edge='#fbe3c0', ew=.4)
            top = curve([(-24, 48), (-22, 58), (-10, 68), (0, 72), (10, 68), (22, 58), (24, 48), (26, 43), (-26, 43)], 6)
            low = curve([(-31, 37), (31, 37), (30, 18), (18, 4), (-18, 4), (-30, 18)], 6)
            p.poly(top, p.shade(0, 72, 0, 42, [(0, '#dfeef0'), (1, FROST)]), edge=INK, ew=1.1)
            p.poly(low, p.shade(0, 38, 0, 4, [(0, '#ffe9a0'), (1, HONEY)]), edge=INK, ew=1.1)
            with p.clip(top):
                p.box(-24, 43, 24, 45, '#7a5a2a', edge=INK, ew=.4)
                fly(p, 1.6, 45, 21, t, 1, 1, ((.34, .62 + .10 * abs(math.sin(t * 7)) * (1 - k)), (-.26, .56)))
                p.poly(curve([(-1.6, 62), (-1.2, 67), (2.4, 68), (5.6, 66.4), (5.8, 61.4), (4.4, 64), (.4, 64)], 5), PAPER, edge=INK, ew=.35)          # a judge's wig
                gx, gy = 1.6 + .34 * 21 + 1.6, 45 + 21 * (.62 + .10 * abs(math.sin(t * 7)) * (1 - k))
                with p.at(gx, gy, -20 + 40 * abs(math.sin(t * 7)) * (1 - k)):
                    p.line([(0, 0), (5, 0)], INK, .9)
                    p.box(4, -2, 7.4, 2, '#7a4a1c', edge=INK, ew=.4)
                p.box(9, 45, 21, 53.6, '#a86a2c', edge=INK, ew=.6)
            with p.clip(low):
                lev = 15 + .5 * math.sin(t * 3)
                fly(p, -9, 9, 23, t, 0, 1, ((.30, .56), (.22, .48)), sit=False, straw=True)
                p.poly([(-34, 0)] + [(x, lev + .7 * math.sin(x * .5 + t * 4)) for x in np.linspace(-34, 34, 26)] + [(34, 0)], AMBER, .72)
                p.line([(x, lev + .7 * math.sin(x * .5 + t * 4)) for x in np.linspace(-34, 34, 26)], '#fff0a8', .7)
                for n in range(3):
                    v = (t * .5 + n / 3) % 1
                    drop(p, 6 + n * 7, 34 - 17 * v, 1.9, a=1 - v ** 6)
                word(p, 'MMM', 14, 21, 7.5, CRIM, k)
        f.bloom(.35, 225)
        tendril(f, 7, 'THE JUDGE', 270, 185, tone='#3f7f96', delay=judge - q[7][0] - .35, end=late - .05)
        tendril(f, 7, 'THE GUEST', 270, 185, tone=AMBER, delay=late - q[7][0] + .1)
    elif i == 8:
        f.view(0, 36, mix(8.6, 9.2, f.k(8, 0, 2.6)))
        plate(f, 'PLATE IV.  THE CHOICE')
        with f.world() as p:
            p.line(curve([(-70, 92), (-30, 88), (0, 91), (34, 88), (70, 93)], 8, False), INK, 4.6)
            p.line(curve([(-70, 92), (-30, 88), (0, 91), (34, 88), (70, 93)], 8, False), MOSS, 3.4)
            a, b = eo(cl(f.since(8, .1) / .5)), eo(cl((t - late + .2) / .5))
            coupon(p, -29, 54 + 60 * (1 - a), 52, True, t)
            coupon(p, 30, 54 + 60 * (1 - b), 52, False, t, 2)
            look = -1 if t < late else 1
            fly(p, 0, -6, 38, t, 0, look, ((.36, .86), (-.24, .44)))
            for n in range(4):
                v = (t * .6 + n / 4) % 1
                p.disc(-29 + 12 * math.sin(n * 2.3), 38 - 22 * v, 1.3 * (1 - v), HONEY, a, edge=INK, ew=.2)
        f.bloom(.22, 238)
        tendril(f, 8, 'YOU ICON!', 265, 190, tone=AMBER, delay=.25, end=late - .05)
        tendril(f, 8, 'OR PLAIN?', 265, 190, tone=MOSS, delay=late - q[8][0])
    elif i in (9, 10):
        share = 54 if i == 9 else 80
        u = cl(f.since(i, .0) / (1.8 if i == 9 else 1.1))
        f.view(0, 28, mix(8.6, 9.0, f.k(i, 0, 2.2)))
        plate(f, 'ONE HUNDRED FLIES')
        with f.world() as p:
            for x, tone, name, sub in ((-31, HONEY, share, 'FLATTERER'), (31, '#b9cf8a', 100 - share, 'OTHER')):
                p.box(x - 29.4, -17, x + 29.4, 60, tone, .55, edge=INK, ew=.7, r=4)
                p.box(x - 19, 61, x + 19, 71, tone, edge=INK, ew=.7, r=2)
                word(p, sub, x, 63.2, 7.0, INK, fit=33)
        if i == 9:
            swarm(f, 54, t, u, 31)
        else:                                                                                                       # those who were in doubt move over
            r = np.random.default_rng(4)
            order = r.permutation(100)
            rows = [[], []]
            for m in range(100):
                rows[0 if order[m] < 54 else 1].append(m)
            after = [[], []]
            for m in range(100):
                after[0 if order[m] < 80 else 1].append(m)
            with f.world() as p:
                for m in range(100):
                    a, b = 0 if order[m] < 54 else 1, 0 if order[m] < 80 else 1
                    row, c = divmod(rows[a].index(m), 9)
                    x0, y0 = (-31, 31)[a] + (c - 4) * 6.0, 49 - row * 7.9
                    row, c = divmod(after[b].index(m), 9)
                    x1, y1 = (-31, 31)[b] + (c - 4) * 6.0, 49 - row * 7.9
                    v = ss(cl(u * 1.7 - .7 * (m * 37 % 100) / 100))
                    fly(p, mix(x0, x1, v), mix(y0, y1, v) + (16 * math.sin(math.pi * v) if a != b else 0) + .3 * math.sin(t * 5 + m), 9.8, t, m % 5, 1 if b == 0 else -1, flap=0 < v < 1)
        f.bloom(.22, 238)
        n = int(round(share * eo(u))) if i == 9 else int(round(mix(54, 80, eo(u))))
        tendril(f, i, f'{n}%', 270, 235, tone=AMBER if i == 9 else CRIM, delay=.05)
    elif i == 11:
        dry = cl(f.since(11, .1) / max(.5, late - q[11][0]))
        k = ss((t - late + .1) / .4)
        f.view(0, mix(30, 28, k), mix(9.4, 10.6, k))
        plate(f, 'PLATE V.  DAY THREE')
        with f.world() as p:
            p.disc(-30, 62, 11, HONEY, edge=INK, ew=.8)
            for n in range(12):
                a = 2 * math.pi * n / 12 + t * .5
                p.line([(-30 + 14 * math.cos(a), 62 + 14 * math.sin(a)), (-30 + 19 * math.cos(a), 62 + 19 * math.sin(a))], AMBER, 1.6)
            p.poly(curve([(-58, 2), (-40, 12), (0, 15), (40, 12), (58, 2), (40, -16), (0, -21), (-40, -16)], 8), p.shade(0, 14, 0, -20, [(0, LEAF), (1, MOSS)]), edge=INK, ew=1.0)
            p.line([(-56, 0), (56, 0)], INK, .6)
            for n in range(-4, 5):
                p.line([(n * 11, 0), (n * 11 + 7, 11 - .1 * n * n)], INK, .35, .7)
                p.line([(n * 11, 0), (n * 11 + 7, -15 + .3 * n * n)], INK, .35, .7)
            w = 21 * (1 - dry)
            if w > .6:                                                                                               # the blue puddle of doubt
                p.disc(-28, 0, w, '#5c9ab0', edge=INK, ew=.7, squash=.36)
                p.disc(-28 - w * .3, 1.6, w * .3, '#ffffff', .6, squash=.3)
            if w > 6:
                word(p, 'DOUBT', -28, -2.4, 5.4 * w / 21, '#ffffff', fit=w * 1.5)
            for n in range(6):
                v = (t * .8 + n / 6) % 1
                p.line(curve([(-38 + n * 4, 5 + 26 * v), (-36 + n * 4, 10 + 26 * v), (-39 + n * 4, 15 + 26 * v)], 5, False), '#5c9ab0', .9, (1 - v) * (dry < 1) * .8)
            p.poly(curve([(4, -2), (8, 5), (22, 7.4), (38, 5), (44, -2), (36, -8), (20, -10), (8, -7)], 7), p.shade(0, 7, 0, -9, [(0, '#ffe58a'), (1, AMBER)]), edge=INK, ew=.8)
            p.line(curve([(11, 2.4), (20, 4.4), (30, 3.8)], 6, False), '#ffffff', 1.0, .8)
            pull = 3.2 * abs(math.sin(t * 6)) * k
            fly(p, 23, 0 + pull, 40, t, 0, -1, ((.32, .70), (-.26, .74)), flap=k > .3, turn=5 * math.sin(t * 6) * k)
            for d in (-3, 2, 6):                                                                                       # threads of honey hold the shoes
                p.line([(23 + d, 0), (23 + d * .7, 1.4 + pull)], HONEY, 2.2)
                p.line([(23 + d, 0), (23 + d * .7, 1.4 + pull)], '#fff0a8', .7)
        f.bloom(.25, 236)
        tendril(f, 11, 'DOUBT: DRY', 265, 180, tone='#3f7f96', delay=.15, end=late - .05)
        tendril(f, 11, 'STUCK', 265, 220, tone=AMBER, delay=late - q[11][0])
    elif i == 12:
        k = ss((t - late + .1) / .5)
        f.view(0, mix(36, 38, k), mix(9.4, 10.2, k))
        plate(f, 'PLATE VI.  THE ANTIDOTE')
        with f.world() as p:
            with p.at(4, 42, -3):
                p.box(-31, -40, 35, 37, INK, .3)
                p.box(-33, -38, 33, 39, '#fbf8e6', edge=INK, ew=1.0)
                for n in range(8):
                    p.line([(-33, 26 - n * 8.4), (33, 26 - n * 8.4)], '#8fb0a0', .3)
                p.line([(-25, -38), (-25, 39)], CRIM, .4)
                for n in range(9):
                    p.disc(-29.4, 34 - n * 8.4, 1.3, PAPER2, edge=INK, ew=.3)
                rows = ('I SHOW UP', 'I MAKE THEM', 'LAUGH')
                u = cl((t - q[12][0] - .5) / max(.6, q[12][1] - q[12][0] - .8)) * 3
                for n, text in enumerate(rows):
                    v = cl(u - n)
                    if v > 0:
                        with p.clip([(-24, 60), (mix(-24, 32, v), 60), (mix(-24, 32, v), -40), (-24, -40)]):
                            word(p, text, 4, 13.6 - n * 16.8, 13.6, (DEEP, CRIM, CRIM)[n], slant=.12, fit=50)
                n = min(2, int(u))
                px, py = mix(-22, 30, u - n if u < 3 else 1), 15 - n * 16.8 + 2.4 * math.sin(t * 21) * (u < 3)
                p.line([(px, py), (px + 9, py + 15)], INK, 3.0)
                p.line([(px + 1.2, py + 2), (px + 9, py + 15)], HONEY, 1.9)
            fly(p, -34, -16, 41, t, 0, 1, ((.40, .74 + .03 * math.sin(t * 9)), (-.20, .42)))
            for n in range(3):
                v = (t * .5 + n / 3) % 1
                drop(p, -34 + 9 * math.sin(n * 2.6), 32 + 22 * v, 2.6, a=math.sin(math.pi * v) * k)
        f.bloom(.22, 238)
        tendril(f, 12, 'WRITE FIRST', 265, 185, tone=MOSS, delay=.2, end=late - .05)
        tendril(f, 12, 'FILL UP', 265, 210, tone=AMBER, delay=late - q[12][0])
    else:
        k = cl(f.since(13) / max(1.2, q[14][0] - q[13][0]))
        f.view(mix(-10, 2, k), 44, 8.4)
        plate(f, 'PLATE VII.  PASSING BY')
        plant(f, t, folk=False, slide=False, ring=0)
        with f.world() as p:
            x, y = mix(-52, 40, ss(k)), 44 + 7 * math.sin(k * 7)
            for n in range(9):                                                                                             # its path
                v = k - .05 * n
                if v > 0:
                    p.disc(mix(-52, 40, ss(v)) - 9, 44 + 7 * math.sin(v * 7) + 15, .9, INK, .7 * (1 - n / 9))
            p.lamp(x, y + 18, 34, (1, .95, .6), .6)
            fly(p, x, y, 40, t, 0, 1, ((.34, 1.02 + .04 * math.sin(t * 11)), (-.10, .44)), flap=1, wide=1.45, turn=-8)
            word(p, 'FULL', x + 1, y + 17, 5.4, '#fff6d0', turn=-8)
        f.bloom(.25, 236)
        tendril(f, 13, 'NO, THANKS', 285, 195, tone=MOSS, delay=.1)


def cover(f):
    f.t = 1.05
    f.view(-3, 42, 9.6, 1210)
    plate(f)
    plant(f, 1.05)
    f.bloom(.22, 238)
    tendril(f, 0, 'DINNER IS YOU', 390, 230, still=True)


def sound(m):
    q, at = m.q, m.at
    m.score('dream', energy=.9)

    def buzz(t, d=.5, g=.25, h=205, pan=0.):
        s = np.arange(int(d * 48000)) / 48000
        m.fx(np.tanh(2.2 * np.sin(2 * np.pi * h * s + 1.5 * np.sin(s * 60))) * np.hanning(len(s)) ** .5 * .22, t, g, pan)
    plip = lambda t, n=84, g=.35, pan=0.: (m.fx(m.ping(n, .5), t, g, pan), m.fx(m.tick(1100), t, g * .5, pan))
    m.fx(m.boom(1.8, 46), 0, .5)
    for k in range(4):
        plip(.05 + .42 * k, (84, 88, 91, 86)[k], .5, (k % 3 - 1) * .3)
    buzz(.3, .9, .4, 205, -.3)
    late = cue(q, 1)
    plip(at(1) + .5, 91, .5)
    end = q[1][1] - .75
    m.fx(m.whoosh(.7, 300, 5000, False), end, .8)
    buzz(end, .7, .6, 240)
    m.fx(m.bell(1.4, 1046), at(2) + .1, .45)
    for k in range(4):
        m.fx(m.clank(900), at(2) + .5 + .3 * k, .14)
    m.fx(m.rush(.5, 1200, 7000), at(3) - .05, .6)
    late = cue(q, 3)
    for k in range(5):
        plip(late + .1 * k, 79 + 3 * k, .4, k * .2 - .4)
    late = cue(q, 4)
    m.fx(m.rush(.35, 900, 7000), late - .25, .9)
    m.fx(m.knock(140), late + .05, .8)
    m.fx(m.clank(700), late + .1, .4)
    for k in range(5):
        m.fx(m.tick(900), at(5) + .1 + .45 * k, .5)
    m.fx(m.groan(.8, 140, 100), cue(q, 5), .4)
    late = cue(q, 6)
    for k in range(5):
        m.fx(m.tick(1700), at(6) + (late + .3 - at(6)) * k / 5, .7)
    m.fx(m.whoosh(.8, 200, 5000), late - .1, .7)
    for k in range(4):
        plip(late + .15 + .1 * k, 72 + 4 * k, .45)
    m.fx(m.knock(120), at(7) + .8, .9)
    m.fx(m.knock(120), at(7) + 1.25, .9)
    late = cue(q, 7) + .36 * (q[7][1] - cue(q, 7))
    m.fx(m.whoosh(.8, 150, 1500, False), late - .2, .6)
    m.fx(m.rush(1.2, 300, 1400), late + .2, .5)
    m.fx(m.whoosh(.4, 400, 3000), at(8) + .05, .5, -.4)
    plip(at(8) + .5, 86, .5, -.4)
    m.fx(m.whoosh(.4, 400, 3000), cue(q, 8) - .2, .5, .4)
    m.fx(m.knock(200), cue(q, 8) + .2, .5, .4)
    buzz(at(9), 1.8, .6, 190, -.4)
    buzz(at(9) + .1, 1.7, .5, 215, .4)
    for k in range(18):
        m.fx(m.tick(1500 + 30 * (k % 5)), at(9) + .2 + .09 * k, .3, (k % 5 - 2) * .2)
    buzz(at(10), 1.1, .8, 230, 0)
    m.fx(m.boom(2., 42), cue(q, 10), .8)
    m.fx(m.rush(1.2, 2500, 8000), at(11) + .1, .5, -.3)
    late = cue(q, 11)
    for k in range(5):
        m.fx(m.groan(.25, 200, 280), late + .1 + .26 * k, .5, .3)
    for k in range(int((q[12][1] - at(12) - .6) / .1)):
        m.fx(m.rush(.08, 2600, 7000), at(12) + .5 + .1 * k, .26)
    plip(cue(q, 12), 84, .4)
    plip(cue(q, 12) + .15, 88, .4)
    buzz(at(13), 1.6, .8, 165, -.2)
    m.fx(m.bell(1.6, 784), cue(q, 13), .5)
    m.fx(m.whoosh(.9, 250, 3500), at(14), .5)
    for k in range(3):
        plip(at(14) + .5 + .3 * k, 84 + 3 * k, .4)
