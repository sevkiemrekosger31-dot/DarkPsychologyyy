"""A price tag sails on a bright sea, and the crossed-out price hangs below it as an anchor. The water is cut open like an aquarium.

Units are feet. The surface is y = 0, the sand lies at y = -62. The tag boat floats at x = 0, the rigged wheel at x = 300, the ruler of guesses at x = 600, the outlet pier at x = 900.
"""
import functools
import math

import numpy as np

from studio.cut import C, GOLD, WHITE, Art, cl, col, eo, mix, ss
from studio.mind import curve, figure, mix_hex

ID = 'crossed-out-price'
TOPIC = 'Anchoring and the crossed-out price'
KIND = 'everyday trap'
OBJECT = 'a price tag with an anchor under it'
TITLE = "The Crossed-Out Price Isn't There for You to Pay"
ABOUT = ('A number you see first drags your next guess along, even when it is random. In the famous wheel study of Tversky and Kahneman (1974), a 10 or a 65 moved the median '
         'answer from 25 to 45. Anchoring held up when 36 labs repeated other anchoring questions. The store numbers come from one US brand in a 2018 working paper. '
         'The sea is a picture of the idea, and $200 and $80 are only an example.')
TAGS = ['Dark Psychology', 'Pricing Tricks', 'Anchoring Effect', 'Shopping Psychology', 'Consumer Tips']
SOURCES = [
    ('Wheel of fortune, starting numbers 10 and 65, median estimates 25 and 45, payoffs for accuracy did not reduce the effect (Tversky and Kahneman, Science, 1974)', 'https://sites.stat.washington.edu/peter/498.Sp16/Tversky.pdf'),
    ('The wheel was rigged to stop only at 10 or 65', 'https://www.litcharts.com/lit/thinking-fast-and-slow/part-2-chapter-11'),
    ('All four anchoring questions replicated in every one of 36 samples, larger than in the original study', 'https://research.unipd.it/bitstream/11577/2688304/1/ManyLabs.2014.SP.fulltext.pdf'),
    ('Outlet goods with an original price that was never real; about 77 cents more paid for every extra dollar of posted original price (Donald Ngwe, working paper)', 'https://www.library.hbs.edu/working-knowledge/bargain-hunters-beware-a-store-s-original-price-might-not-be-after-all'),
    ('A former price must be real: the federal guide on fictitious former prices', 'https://www.law.cornell.edu/cfr/text/16/233.1'),
]
LINES = [
    ('The price that gets you|is the one *crossed out.*', None, .26),
    ('Was $200. Now *$80.*|You feel *lucky.*', 'Was two hundred. Now eighty. You feel lucky.', .26),
    ('Now look *under* the tag.', None, .46),
    ('The old price is an *anchor.*|Your guess is the *boat.*', None, .28),
    ('Two psychologists showed it|with a *rigged* wheel.', None, .24),
    ('It could only stop on *ten,*|or on *sixty-five.*', None, .28),
    ('Next question: what percent|of the UN is *African* nations?', None, .28),
    ('After a ten, the middle answer was *twenty-five.*|After sixty-five? *Forty-five.*', None, .32),
    ('That wheel knew *nothing.*|It pulled them *anyway.*', None, .28),
    ('Even *money* for good answers|did not cut the *chain.*', None, .28),
    ("Now one brand's *outlet* stores.|Some old prices were *made up.*", None, .24),
    ('For each extra dollar on them,|shoppers paid *77 cents* more.', 'For each extra dollar on them, shoppers paid seventy-seven cents more.', .34),
    ('So cover it with your *thumb.*', None, .24),
    ('Would you still pay *$80*|if that was the *only* number?', 'Would you still pay eighty if that was the only number?', .30),
    ('If not, cut the *chain.*|And on the *next* tag...', None, .08),
]
CORAL, NAVY, FOAM, SUN, SAND, INK = '#ff5a4a', '#14264f', '#f4fffb', '#ffd23f', '#f6dca2', '#0d1a3a'


def cue(q, i, n=1):
    w = [len(p.replace('*', '')) + 3 for p in LINES[i][0].split('|')]
    return q[i][0] + (q[i][1] - q[i][0]) * sum(w[:n]) / sum(w)


def word(p, text, x, y, size, colour, a=1., turn=0., align='c'):
    c = p.c
    c.save()
    c.translate(x, y)
    c.rotate(math.radians(turn))
    c.scale(size / 100, -size / 100)
    c.select_font_face('Anton', C.FONT_SLANT_NORMAL, C.FONT_WEIGHT_NORMAL)
    c.set_font_size(100)
    w = c.text_extents(text)[4]
    c.move_to(-w / 2 if align == 'c' else -w if align == 'r' else 0, 0)
    c.set_source_rgba(*col(colour, a))
    c.show_text(text)
    c.restore()
    return w * size / 100


# --- the sea -------------------------------------------------------------------------
def swell(x, t):
    return .55 * math.sin(x * .13 + t * 1.6) + .35 * math.sin(x * .29 - t * 2.1)


@functools.lru_cache(None)
def reef():
    """Sand, corals and weed, repeated along the whole sea floor."""
    def paint(p):
        p.poly(curve([(-70, -62), (-40, -58.5), (-12, -61), (18, -57.5), (46, -60.5), (70, -62)], 9, False) + [(70, -130), (-70, -130)], p.shade(0, -56, 0, -110, [(0, SAND), (.35, '#d9a869'), (1, '#4a4a78')]))
        r = np.random.default_rng(6)
        for a, b in r.random((90, 2)):
            p.disc(-68 + 136 * a, -64 - 40 * b, .3 + .5 * b, '#c08f55', .5)
        for x, y, h, tone in ((-52, -60, 17, '#ff7a6b'), (-34, -59, 10, '#ffb13f'), (31, -58.5, 13, '#ff7a6b'), (55, -60, 20, '#d85fa0')):
            for k in range(9):
                u = math.radians(35 + 110 * k / 8)
                e = (x + h * .62 * math.cos(u), y + h * (.55 + .45 * math.sin(u)))
                p.line(curve([(x, y - 2), (x + .3 * (e[0] - x), y + h * .4), e], 6, False), mix_hex(tone, '#5a1f5a', .25 * (k % 2)), h * .085)
                p.disc(*e, h * .07, mix_hex(tone, '#ffffff', .35))
        for x, y, r_ in ((-18, -60, 5), (12, -58, 3.4), (44, -60, 6.4), (-64, -61, 6)):
            p.disc(x, y, r_, p.shade(x, y + r_, x, y - r_, [(0, '#9bb0c9'), (1, '#4a5d86')]), squash=.72)
        for x, h in ((-44, 24), (-41, 17), (22, 22), (25, 30), (64, 26)):
            p.poly(curve([(x - 1.2, -61), (x + 1.4, -61 + h * .3), (x - 1.0, -61 + h * .6), (x + .6, -61 + h), (x + 1.4, -61 + h * .6), (x + 3.2, -61 + h * .3), (x + 1.6, -61)], 8), '#1f9e74', .92)
    return Art(-70, -130, 70, -28, 9, paint, grain=.03)


def fish(p, x, y, s, tone, face=1, t=0.):
    with p.at(x, y, 0, s, sx=s * face):
        w = .22 * math.sin(t * 11 + x)
        p.poly([(-.85, 0), (-1.65, .62 + w), (-1.4, 0), (-1.65, -.62 + w)], tone)
        p.poly(curve([(-1, 0), (-.2, .55), (.75, .3), (1.05, 0), (.75, -.3), (-.2, -.5)], 6), tone)
        p.disc(.62, .12, .11, INK)
        p.line([(.1, .38), (.1, -.36)], '#ffffff', .12, .6)


def ocean(f, x0=0., day=1.):
    """Sky, sun, water and floor. day 1 is noon, 0 a dim evening."""
    t = f.t
    mixd = lambda a, b: mix_hex(a, b, 1 - day)
    f.sky([(-120, mixd('#0a2c66', '#050f2c')), (-55, mixd('#0f5fa8', '#0a2350')), (-20, mixd('#16a5c4', '#0f4273')), (-.02, mixd('#5fe3d6', '#2a6d94')),
           (0, mixd('#fff4cf', '#f0a070')), (22, mixd('#b9ecff', '#8a5a94')), (90, mixd('#4db7f5', '#2a2560'))])
    with f.world() as p:
        sx = f.cx + 24
        p.lamp(sx, 38, 46, (1, .93, .62), .75 * day)
        for n, (dx, y, s) in enumerate(((-40, 44, 1.), (-6, 58, .7), (36, 50, .85), (70, 40, .8))):      # flat clouds
            x = f.cx + ((dx + t * .7 * s + 90 - f.cx * .3) % 180) - 90
            for a, b, r in ((-8, 0, 5), (0, 2.4, 7.4), (9, .4, 5.6), (3, -1, 6)):
                p.disc(x + a * s, y + b * s, r * s, '#ffffff', .80 * (.35 + .65 * day), squash=.6)
        for n in range(7):                                                     # light falling into the water
            x = f.cx - 60 + n * 19 + 6 * math.sin(t * .5 + n)
            p.poly([(x, -.4), (x + 7, -.4), (x - 14, -70), (x - 34, -70)], '#d8fff2', (.05 + .035 * math.sin(t * 1.3 + n * 2)) * (.3 + .7 * day))
    k = round((f.cx - x0) / 140)
    for j in (k - 1, k, k + 1):
        f.art(reef(), x0 + j * 140, 0, tone=None if day > .8 else (.55, .6, .8))
    with f.world() as p:
        r = np.random.default_rng(int(x0) + 3)
        for n, (a, b, c, d) in enumerate(r.random((9, 4))):
            face = 1 if n % 3 else -1
            x = f.cx + ((a * 150 + face * t * (4 + 5 * c)) % 150) - 75
            fish(p, x, -14 - 40 * b, 1.5 + 1.6 * d, ('#ffd23f', '#ff8a5c', '#ffffff')[n % 3], face, t)
        for a, b, c in r.random((26, 3)):
            u = (a + t * (.05 + .08 * c)) % 1
            p.disc(f.cx - 60 + 120 * b + math.sin(t * 2 + 9 * a), -62 + 61 * u, .25 + .55 * c, None, .55, edge='#e8fffb', ew=.16)


def surface(f, a=.42):
    """The front of the water, drawn over everything that dips into it."""
    t = f.t
    half = 620 / f.z
    xs = np.linspace(f.cx - half, f.cx + half, 60)
    top = [(x, swell(x, t)) for x in xs]
    with f.world() as p:
        p.poly(top + [(xs[-1], -4), (xs[0], -4)], p.shade(0, .5, 0, -4, [(0, '#8ff2e4', a), (1, '#2fc4c9', 0)]))
        p.line(top, FOAM, .55, .95)
        p.line([(x, y - 1.3) for x, y in top], FOAM, .22, .5)


# --- things ------------------------------------------------------------------------------
def anchor(p, x, y, s, text='$200', strike=1., turn=0., tone=NAVY, a=1., plate=CORAL, size=8.6):
    """Hangs from its ring at (x, y); about 36 high at scale 1."""
    with p.at(x, y, turn, s):
        lite = '#4a68b0'
        p.disc(0, -2.8, 3.1, None, a, edge=tone, ew=1.9)
        p.box(-1.9, -32, 1.9, -5.4, p.shade(-2, 0, 2, 0, [(0, lite), (.4, tone), (1, '#0a1430')]), a, r=.6)
        p.box(-11, -10.4, 11, -7.4, p.shade(0, -7, 0, -10.6, [(0, lite), (.5, tone), (1, '#0a1430')]), a, r=1.4)
        for k in (-1, 1):
            p.disc(k * 11.4, -8.9, 2.1, tone, a)
            arm = curve([(0, -36.6), (k * 8.4, -34.0), (k * 15.0, -27.0), (k * 17.2, -20.0), (k * 13.6, -22.0), (k * 11.0, -27.4), (k * 6.2, -30.6), (0, -31.6)], 9)
            p.poly(arm, p.shade(0, -20, 0, -36, [(0, lite), (.4, tone), (1, '#0a1430')]), a)
            p.poly([(k * 18.2, -14.6), (k * 20.6, -23.2), (k * 11.2, -21.0)], tone, a, edge=lite, ew=.35)
        if text:
            w = 4.6 + size * .56 * len(text)
            p.box(-w / 2 + .5, -25.4, w / 2 + .5, -13.2, '#0a1430', .5 * a, r=1.4)
            p.box(-w / 2, -24.8, w / 2, -12.6, plate, a, edge='#ffffff', ew=.55, r=1.4)
            for u in (-1, 1):
                for v in (-23.5, -13.9):
                    p.disc(u * (w / 2 - 1.4), v, .45, '#ffffff', a)
            word(p, text, 0, -18.7 - size * .37, size, '#ffffff', a)
            if strike > 0:
                p.line([(-w / 2 + 1.6, -21.4), (mix(-w / 2 + 1.6, w / 2 - 1.6, strike), mix(-21.4, -16.0, strike))], INK, 1.5, a)


def chain(p, a, b, slack=0., w=1.15, tone='#2c4080', n=None):
    """Links from a to b."""
    mid = ((a[0] + b[0]) / 2 - slack, (a[1] + b[1]) / 2)
    path = np.array(curve([a, mid, b], 30, False))
    d = np.r_[0, np.hypot(*np.diff(path, axis=0).T).cumsum()]
    n = n or max(3, int(d[-1] / (w * 1.9)))
    at = np.linspace(0, d[-1], n + 1)
    pts = np.c_[np.interp(at, d, path[:, 0]), np.interp(at, d, path[:, 1])]
    for k, (u, v) in enumerate(zip(pts, pts[1:])):
        m, g = (u + v) / 2, math.degrees(math.atan2(v[1] - u[1], v[0] - u[0]))
        with p.at(m[0], m[1], g):
            if k % 2:
                p.line([(-w * 1.0, 0), (w * 1.0, 0)], '#0d1a3a', w * .95)
                p.line([(-w * 1.0, w * .1), (w * 1.0, w * .1)], '#6f8fd8', w * .45)
            else:
                p.disc(0, 0, w * 1.05, None, edge='#0d1a3a', ew=w * .78, squash=.72)
                p.disc(0, 0, w * 1.05, None, edge=tone, ew=w * .45, squash=.72)


def tag(p, x, y, s, turn=0., was=1., now='NOW $80', price='$200', cover_=0.):
    """The price tag: it is the sail. (x, y) is the middle."""
    with p.at(x, y, turn, s):
        shape = [(-9.4, -12), (9.4, -12), (9.4, 8), (4.4, 13.6), (-4.4, 13.6), (-9.4, 8)]
        p.poly([(u + .6, v - .6) for u, v in shape], INK, .35)
        p.poly(shape, p.shade(-9, 12, 9, -12, [(0, '#ff7a63'), (1, '#ef3f3a')]), edge='#ffffff', ew=.8)
        p.disc(0, 10.4, 1.5, '#ffffff')
        p.disc(0, 10.4, .8, INK)
        if was > 0:
            word(p, 'WAS ' + price, 0, 3.0, 4.1, '#ffffff', was)
            p.line([(-8.0, 3.4), (8.0, 6.2)], INK, .95, was)
        big = now.split()
        word(p, big[0], 0, -2.6, 4.4, '#ffffff')
        word(p, big[1], 0, -10.4, 9.0, SUN)


def boat(p, x, t, s=1., tilt=0., sail=True, glad=0., name=None, look=1, body=None, was=1.):
    y = swell(x, t) * .8
    with p.at(x, y, 2.4 * math.sin(t * 1.5 + x) + tilt, s):
        if sail:
            p.line([(-2, 1), (-2, 32)], '#7a4a2a', 1.0)
            p.line([(-10, 30.4), (8, 30.4)], '#7a4a2a', .8)
            tag(p, -1.4, 17.4, 1.02, 1.2 * math.sin(t * 2.2), was)
        jump = abs(math.sin(t * 8)) * 1.5 * glad
        arms = ((mix(-60, 75, glad) + 10 * math.sin(t * 13) * glad, mix(-30, 85, glad)), (mix(-100, 110, glad) - 10 * math.sin(t * 13) * glad, mix(-80, 95, glad)))
        figure(p, 11.6, 1.6 + jump, 10.5, top=body or '#ffffff', legs='#2c4080', skin='#d9a985', hair='#5a2f1a', face=look, arms=arms)
        if glad > .5:
            for k in (-1, 1):
                p.box(11.6 + k * 4.2 - 1.3, 5.6 + jump, 11.6 + k * 4.2 + 1.3, 8.6 + jump, SUN if k > 0 else CORAL, edge='#ffffff', ew=.25)
        hull = curve([(-17, 4.6), (-13, -3.6), (0, -5), (13, -3.6), (18.6, 5.4), (9, 3.4), (-6, 3.2)], 8)
        p.poly(hull, p.shade(0, 5, 0, -5, [(0, '#ffffff'), (.45, '#ffffff'), (.5, '#ff7a63'), (1, '#c42f36')]), edge=NAVY, ew=.5)
        if name:
            word(p, name, 0, -.9, 3.6, NAVY)


def row(p, x, t, s, tone, turn=0., strain=0., face=1):
    """A little rowing boat with one plain person."""
    y = swell(x, t) * .8
    with p.at(x, y, turn + 2 * math.sin(t * 1.7 + x), s, sx=s * face):
        k = math.sin(t * (3 + 5 * strain))
        figure(p, -1, -.6, 11, top=tone, legs='#2c4080', skin='#b98560', hair='#2a1810', sit=True, lean=-6 + 14 * k * strain, arms=((-14 + 16 * k, -4), (-14 + 16 * k, -4)))
        p.line([(2.4, 4.4 + k), (11.5, -2.6 - 1.2 * k)], '#7a4a2a', .7)
        p.poly([(10.4, -2 - 1.2 * k), (12.0, -1.2 - 1.2 * k), (14.0, -4 - 1.2 * k), (12.2, -4.8 - 1.2 * k)], '#7a4a2a')
        p.poly(curve([(-10.4, 3.4), (-7.6, -2.8), (0, -3.6), (7.6, -2.8), (10.8, 3.8), (4, 2.6), (-4, 2.6)], 8), tone, edge=NAVY, ew=.45)
        p.line([(-9.4, 1.8), (9.6, 2.2)], '#ffffff', .7)


# --- the rigged wheel ----------------------------------------------------------------------
@functools.lru_cache(None)
def disc():
    def paint(p):
        p.disc(0, 0, 30, NAVY)
        for k in range(20):
            a, b = 2 * math.pi * k / 20, 2 * math.pi * (k + 1) / 20
            tone = (CORAL, '#ffffff', '#23b9c4', SUN)[k % 4]
            n = k * 5
            if n in (10, 65):
                tone = '#0d1a3a'
            p.poly([(0, 0)] + [(28.4 * math.sin(u), 28.4 * math.cos(u)) for u in np.linspace(a - math.pi / 20, b - math.pi / 20, 8)], tone)
        for k in range(20):
            u = 2 * math.pi * k / 20
            n = k * 5
            word(p, str(n), 23 * math.sin(u) - 1.6 * math.cos(u) * 0, 23 * math.cos(u) - 1.7, 5.4 if n in (10, 65) else 4.2, SUN if n in (10, 65) else (NAVY if k % 4 in (1, 3) else '#ffffff'))
            p.disc(29.2 * math.sin(u + math.pi / 20), 29.2 * math.cos(u + math.pi / 20), .7, '#ffffff')
        p.disc(0, 0, 12.5, '#ffffff', edge=NAVY, ew=1)
    return Art(-31, -31, 31, 31, 15, paint, grain=.015)


def wheel(f, x, y, angle, open_=1., s=1.):
    """angle: the number (0-100) under the pointer. The hub is cut open and shows the brake that rigs it."""
    turn = angle * 3.6
    with f.world() as p:
        p.poly([(x - 9, -6), (x + 9, -6), (x + 3, y), (x - 3, y)], '#7a4a2a', edge='#4a2816', ew=.6)
        p.box(x - 30, -7, x + 30, 2.4, p.shade(0, 2, 0, -7, [(0, '#c98a4f'), (1, '#7a4a2a')]), edge='#4a2816', ew=.6, r=1)
        for k in range(6):
            p.box(x - 29 + k * 10, -7, x - 28.6 + k * 10, 2.4, '#4a2816', .7)
    f.art(disc(), x, y, turn, s)
    with f.world() as p:
        with p.at(x, y, 0, s):
            if open_ > 0:
                p.disc(0, 0, 11.5, INK, open_)
                with p.at(0, 0, turn):                                          # the cam has just two notches
                    pts = []
                    for u in np.linspace(0, 100, 200, endpoint=False):
                        near = min(abs(u - 10), abs(u - 65))
                        r = 7.6 - 2.8 * (near < 3.0)
                        v = math.radians(90 - u * 3.6)
                        pts.append((r * math.cos(v), r * math.sin(v)))
                    p.poly(pts, SUN, open_, edge='#b9822a', ew=.4)
                    p.disc(0, 0, 2.0, INK, open_)
                near = min(abs(angle % 100 - 10), abs(angle % 100 - 65)) < 2.0
                d = 4.9 if near else 7.7
                p.poly([(-1.3, 14), (1.3, 14), (1.3, d + 1.2), (0, d), (-1.3, d + 1.2)], CORAL, open_, edge='#ffffff', ew=.3)      # the hidden pin
            p.poly([(-3.4, 35), (3.4, 35), (0, 27)], CORAL, edge='#ffffff', ew=.7)
            p.disc(0, 35, 3.4, CORAL, edge='#ffffff', ew=.7)


def spin(t, t0, t1, stop, laps=2.):
    """The number under the pointer while the wheel slows from t0 to t1."""
    u = cl((t - t0) / (t1 - t0))
    return stop - 100 * laps * (1 - u) ** 2.4


# --- the ruler of guesses ----------------------------------------------------------------------
X0, PER = 552., .96                                                          # the place of 0 percent and the feet per percent


def ruler(p, y=26.):
    p.box(X0 - 3, y - 1, X0 + 100 * PER + 3, y + 7, '#ffffff', edge=NAVY, ew=.6, r=1)
    for n in range(0, 101, 5):
        x = X0 + n * PER
        big = n % 25 == 0
        p.line([(x, y - .4), (x, y + (2.6 if big else 1.4))], NAVY, .5 if big else .3)
        if big:
            word(p, str(n), x, y + 3.2, 3.4, NAVY)


def guess(f, k10, k65, a10=1., a65=1.):
    """Two boats tied to two random numbers. k: 0 above their own anchor, 1 at the answer people gave."""
    t = f.t
    with f.world() as p:
        ruler(p)
        for n, (num, end, k, a, tone) in enumerate(((10, 25, k10, a10, SUN), (65, 45, k65, a65, '#ff9ac0'))):
            if a <= 0:
                continue
            ax, bx = X0 + num * PER, X0 + mix(50 if n else 42, end, k) * PER
            drop = -11.5 - 90 * (1 - eo(a))
            chain(p, (bx, -3), (ax, drop - .4), 2.5 * math.sin(t) + (3 if n else -3), .95)
            anchor(p, ax, drop, .78, str(num), 0, 5 * math.sin(t * 1.1 + n), size=11, plate=INK)
            row(p, bx, t, .88, tone, -5 * (1 - k) * (1 if n else -1), strain=1 - k, face=-1 if n else 1)
            if k > .85:
                p.poly([(bx - 1.3, 25), (bx + 1.3, 25), (bx, 21.8)], tone, edge=NAVY, ew=.4)
                with p.at(bx, 17.2, 0, eo((k - .85) / .15)):
                    p.box(-8.2, -4.6, 8.2, 4.6, tone, edge=NAVY, ew=.7, r=1.6)
                    word(p, f'{end}%', 0, -3.2, 8.2, NAVY)


# --- the outlet pier --------------------------------------------------------------------------------
def shirt(p, x, y, s, tone, text, k, t):
    """One thing on a line with a tag on which a number is being stamped."""
    with p.at(x, y, 2.2 * math.sin(t * 1.9 + x), s):
        p.line(curve([(-5, -1), (0, 1.6), (5, -1)], 6, False), NAVY, .5)
        p.poly(curve([(-5, 0), (-10, -3.4), (-8.2, -8), (-5.6, -6.8), (-5.8, -20), (5.8, -20), (5.6, -6.8), (8.2, -8), (10, -3.4), (5, 0), (0, -2.4)], 4), tone, edge=NAVY, ew=.5)
        p.line([(3, -8), (4.6, -12)], '#ffffff', .4)
        with p.at(3.6, -17.6, -5):
            p.poly([(-6.6, -5), (6.6, -5), (6.6, 3.6), (3, 6), (-3, 6), (-6.6, 3.6)], '#ffffff', edge=NAVY, ew=.45)
            if k > 0:
                word(p, 'WAS', 0, 1.0, 3.0, NAVY)
                word(p, text, 0, -4.0, 4.7, CORAL)


def stamp(p, x, y, down):
    """A big stamp that prints any price it likes."""
    with p.at(x, y + 16 * (1 - down), -5):
        p.box(-6.6, 0, 6.6, 4, INK, r=.8)
        p.poly([(-4.4, 4), (4.4, 4), (2.4, 10), (-2.4, 10)], '#7a4a2a')
        p.disc(0, 13, 4.2, '#a8693a', edge='#4a2816', ew=.5)


def pier(f, flip=0.):
    with f.world() as p:
        x = 900
        for k in range(-2, 3):
            p.box(x + k * 24 - 1.6, -64, x + k * 24 + 1.6, 3, '#6b4026')
        p.box(x - 70, 2, x + 70, 5.4, p.shade(0, 5, 0, 2, [(0, '#d99b5c'), (1, '#8d5730')]), edge='#4a2816', ew=.5)
        p.poly([(x - 60, 58), (x + 60, 58), (x + 54, 48), (x - 54, 48)], '#ffffff', edge=NAVY, ew=.6)
        for k in range(12):
            a, b = x - 60 + k * 10, x - 54 + k * 9
            if k % 2:
                p.poly([(a, 58), (a + 10, 58), (b + 9, 48), (b, 48)], CORAL)
            p.disc(b + 4.5, 48, 4.5, CORAL if k % 2 else '#ffffff')
        with p.at(x, 65.5, 0, 1, sx=1) as _:                                    # the sign turns over
            h = max(.04, abs(math.cos(math.pi * flip)))
            p.c.scale(1, h)
            p.box(-24, -6.5, 24, 6.5, NAVY if flip < .5 else CORAL, edge='#ffffff', ew=.7, r=1.4)
            word(p, 'OUTLET' if flip < .5 else 'MADE UP', 0, -4.3, 10.4, SUN if flip < .5 else '#ffffff')
        for k in (-1, 1):
            p.box(x + k * 52 - 1.4, 5, x + k * 52 + 1.4, 58, '#7a4a2a', edge='#4a2816', ew=.4)
        p.line(curve([(x - 52, 41), (x, 38.6), (x + 52, 41)], 10, False), INK, .5)


def coin(p, x, y, r, part=1., text='$1', tone=SUN, a=1.):
    p.disc(x + r * .06, y - r * .08, r, '#8a5a10', .6 * a)
    p.disc(x, y, r, '#ffffff', .30 * a, edge='#b9822a', ew=r * .05)
    pts = [(x, y)] + [(x + r * math.sin(u), y + r * math.cos(u)) for u in np.linspace(0, 2 * math.pi * part, 70)]
    p.poly(pts, p.shade(x - r, y + r, x + r, y - r, [(0, '#fff0a0'), (.5, tone), (1, '#e09a1c')]), a, edge='#b9822a', ew=r * .05)
    if part >= 1:
        p.disc(x, y, r * .82, None, a, edge='#b9822a', ew=r * .035)
    word(p, text, x, y - r * .31, r * .86, NAVY, a)


def thumb(p, x, y, s, turn=0.):
    """A plain cartoon thumb that comes from below on the right."""
    skin, dark = '#e8b088', '#b97a56'
    with p.at(x, y, turn, s):
        p.poly(curve([(-6.4, 2), (-5.4, 7.4), (0, 9.8), (5.4, 7.6), (6.6, 2), (7.8, -12), (14, -30), (22, -62), (-6, -62), (-8, -30)], 9), skin, edge=dark, ew=.7)
        p.poly(curve([(-3.9, 3.4), (-3.2, 7.2), (0, 8.4), (3.2, 7.2), (3.9, 3.4), (0, 1.6)], 8), '#ffe3d0', edge=dark, ew=.4)
        for k in range(2):
            p.line([(-5.2, -8 - k * 2.2), (4.8, -8.6 - k * 2.2)], dark, .4, .7)


# --- the film -----------------------------------------------------------------------------------------
def main_view(f, drop=0., glad=0., loose=0., tilt=0., strike=1.):
    """The tag boat and what hangs under it."""
    t = f.t
    ocean(f)
    with f.world() as p:
        sway = 3.2 * math.sin(t * .9)
        if loose <= 0:
            chain(p, (-2, -4), (-2 + sway * .3, -14.4), .6 * math.sin(t), 1.25)
            anchor(p, -2 + sway * .3, -13.4, 1.16, turn=sway, strike=strike)
        else:
            chain(p, (-2, -4), (-3 + 2 * math.sin(t * 3), -10), 1.0, 1.25)
            y = -13.4 - 9 * loose - 13 * loose * loose
            chain(p, (-2, y + 6), (-2, y), 2, 1.25)
            anchor(p, -2, y, 1.16, turn=26 * min(1, loose), strike=1)
        boat(p, 0, t, 1.0, tilt, glad=glad)
    surface(f)


def draw(f):
    i, t, q = f.i, f.t, f.q
    if i == 0:
        cx, cy, z = f.track([(0, (0, -8.4, 11.6)), ((0, .7), (0, -10.5, 12.6))], 2.2)
        f.view(cx, cy, z)
        main_view(f, glad=.0)
        f.bloom(.35, 222)
        f.big(0, "YOU'RE ANCHORED", 330, 180, WHITE, delay=-.3)
    elif i == 1:
        late = cue(q, 1)
        f.view(mix(0, 5, ss((t - late) / .5)), mix(17, 13.5, ss((t - late) / .5)), mix(20, 23, ss((t - late) / .5)) + .5 * f.since(1))
        joy = ss((t - late) / .25)
        main_view(f, glad=joy, tilt=0)
        for n in range(3):
            f.burst(8, 22, late + n * .18, 26, 34, (SUN, '#ffffff', '#ff9ac0')[n], .7, 1.3, seed=n + 2, gravity=40)
        f.bloom(.3, 225)
        f.big(1, 'WHAT A DEAL!', 300, 185, (1, .82, .25), delay=late - q[1][0])
    elif i == 2:
        k = ss((f.since(2) - .10) / 1.15)
        f.view(mix(3, -1, k), mix(12, -33, k), mix(20, 21.5, k))
        main_view(f)
        r = np.random.default_rng(5)
        s = f.s
        for a, b, c in r.random((46, 3)):                                      # bubbles rush past
            u = (a + t * (.7 + c)) % 1
            s.ring(1080 * b, 1920 * (1 - u), 6 + 22 * c, FOAM_, .8 * math.sin(math.pi * k), 4)
        f.bloom(.35, 222)
    elif i == 3:
        late = cue(q, 3)
        k = ss((t - late + .1) / .5)
        pull = math.sin(f.since(3) * 3.1)
        f.view(mix(1, -4, k), mix(-37, -9, k), mix(20, 11.4, k))
        ocean(f)
        with f.world() as p:
            bx = 1 + 5 * pull * k
            chain(p, (bx, -4), (3, -14.6), 0, 1.25)
            anchor(p, 3, -13.6, 1.2, turn=-2 * pull)
            for n, name in enumerate(('$20', '$40', '$60')):                       # cheaper guesses, out of reach
                x = -47 + n * 9.8
                y = swell(x, t)
                p.disc(x, y + 1.2, 3.8, '#ffffff', edge=NAVY, ew=.5)
                p.poly([(x - 3.8, y + 1.2), (x + 3.8, y + 1.2), (x + 2.6, y - 1.8), (x - 2.6, y - 1.8)], CORAL)
                word(p, name, x, y + 6.0, 4.4, NAVY)
            row(p, bx, t, 1.5, SUN, 8 * pull * k, strain=1, face=-1)
        surface(f)
        f.bloom(.35, 222)
        if t > late - .1:
            f.big(3, 'YOUR GUESS', 330, 200, (1, .82, .25), delay=late - q[3][0] - .05)
    elif i in (4, 5):
        a, b = q[4][0], q[5][0]
        ten, sixty = cue(q, 5) - .32, q[5][1] - .32
        if t < ten + .22:
            ang = spin(t, a - .6, ten, 10, 3)
        else:
            ang = spin(t, ten + .22, sixty, 65, 1)
        close = ss((t - b) / .5)
        f.view(300, mix(26, 41, close), mix(12.6, 17.5, close) + .5 * f.since(i))
        f.shake(8 * max(0, 1 - abs(t - ten - .03) / .1) + 8 * max(0, 1 - abs(t - sixty - .03) / .1))
        ocean(f, 300)
        wheel(f, 300, 38, ang, f.k(4, .55, .5) if i == 4 else 1.)
        with f.world() as p:
            for n, (x, face, tone) in enumerate(((265, 1, '#ffffff'), (334, -1, '#23b9c4'))):
                figure(p, x if n else 268, 2.2, 21, top=tone, legs=NAVY, hair='#4a2816' if n else '#17131f', face=face, coat=not n, skin='#e0b18d', arms=((28 + 8 * math.sin(t * 5 + n), 40), (-98, -92)))
        surface(f)
        f.bloom(.35, 225)
        if i == 4:
            f.big(4, 'RIGGED', 300, 230, (1, .42, .34), delay=cue(q, 4) - a)
        elif t < ten + .60:
            f.big(5, '10', 330, 290, (1, .82, .25), delay=max(.05, ten - b))
        elif t > sixty - .05:
            f.big(5, '65', 330, 290, (1, .82, .25), delay=sixty - b)
    elif i == 6:
        f.view(1500, 13, mix(11.4, 12.6, cl(f.since(6) / 3)))
        ocean(f, 1500)
        sx, sy = f.px(1500, 13 + 1.5 * math.sin(t * 1.4))
        with f.world() as p:
            p.lamp(1500, 14, 60, (1, 1, .9), .45)
        f.s.world('earth', sx, sy, 27 * f.z, t, lon=mix(-1.0, -.45, eo(f.since(6) / 1.2)), lat=.05, light=(-.35, .5, .8))
        surface(f, .75)
        with f.world() as p:
            p.poly([(1440, -.4), (1560, -.4), (1560, -19), (1440, -19)], '#1fb0c2', .45)
        f.bloom(.3, 228)
        f.big(6, '??  PERCENT', 300, 200, WHITE, delay=.4)
    elif i == 7:
        late = cue(q, 7)
        u = ss((t - late + .3) / .6)
        f.view(mix(597, 601, u), 4.5, mix(10.75, 10.95, u) + .12 * math.sin(t))
        ocean(f, 600)
        ten = q[7][0]
        guess(f, ss((t - late + .95) / .7), ss((t - q[7][1] + 1.05) / .55), 1., cl((t - late + .3) / .5))
        surface(f)
        f.bloom(.3, 228)
        f.big(7, 'SAW 10' if t < late - .1 else 'SAW 65', 300, 210, (1, .82, .25) if t < late - .1 else (1, .62, .76), delay=0 if t < late - .1 else late - .1 - ten)
    elif i == 8:
        late = cue(q, 8)
        k = ss((t - late + .1) / .4)
        f.view(mix(561.5, 575, k), mix(-34, -17, k), mix(25, 13.4, k))
        f.shake(3 * k * abs(math.sin(t * 6)))
        ocean(f, 600, .35)
        with f.world() as p:
            ax = X0 + 9.6
            pull = 8 * k * abs(math.sin(t * 3.4))
            bx = X0 + 40 - pull
            chain(p, (bx, -3), (ax, -24), 0, 1.0)
            with p.at(ax, -23.6, 3 * math.sin(t)):                              # an anchor that is only an outline: nothing inside
                p.lamp(0, -18, 22, (.6, .9, 1), .5)
                for w_, c_ in ((1.6, '#0a1430'), (.6, '#d8fff2')):
                    p.disc(0, -2.8, 3.1, None, edge=c_, ew=w_)
                    p.box(-1.9, -30.6, 1.9, -5.4, None, edge=c_, ew=w_)
                    p.box(-11, -10.4, 11, -7.4, None, edge=c_, ew=w_, r=1)
                    for s in (-1, 1):
                        p.line(curve([(s * 1.9, -31.6), (s * 6.2, -30.6), (s * 11.0, -27.4), (s * 13.6, -22.0), (s * 18.2, -14.6), (s * 20.6, -23.2), (s * 15.0, -28.0), (s * 8.4, -34.0), (0, -36.6)], 9, False), c_, w_)
                word(p, '10', 0, -23.6, 11.5, '#ffffff', .75 + .25 * math.sin(t * 9))
            row(p, bx, t, 1.4, SUN, -9 * k, strain=1)
        surface(f, .3)
        f.bloom(.5, 200)
        if t < late - .1:
            f.big(8, 'EMPTY', 300, 230, (.7, .95, 1), delay=.05)
        else:
            f.big(8, 'STILL PULLS', 300, 200, (1, .82, .25), delay=late - q[8][0] - .05)
    elif i == 9:
        f.view(605, mix(-9, -13, f.k(9, 0, 2)), mix(16.5, 19, f.k(9, 0, 2.4)))
        ocean(f, 600)
        cut = math.sin(t * 15)
        with f.world() as p:
            chain(p, (605, 14), (605, -64), .5 * math.sin(t * 15), 3.6, n=20)
            with p.at(605 + 3.0 * cut, -9.5, 3 * cut):                             # a saw made of gold
                p.poly([(-22, 0)] + [(-22 + k * 1.1, -1.6 * (k % 2)) for k in range(35)] + [(16, 5), (-22, 3.4)], p.shade(0, 5, 0, -2, [(0, '#fff3b0'), (1, '#e0a02a')]), edge='#8a5a10', ew=.4)
                p.box(15, -2, 25, 7.4, '#7a4a2a', edge='#4a2816', ew=.5, r=2)
                word(p, '$ $ $', -3, .6, 3.6, '#8a5a10')
            r = np.random.default_rng(8)
            for a, b, c in r.random((26, 3)):                                      # coins sink past
                u = (a + t * (.20 + .15 * c)) % 1
                x, y = 580 + 50 * b, 20 - 80 * u
                p.disc(x, y, 1.7, SUN, edge='#b9822a', ew=.35, squash=.25 + .75 * abs(math.sin(t * 4 + 9 * a)))
        s = f.s
        for a, b in np.random.default_rng(int(t * 30)).random((12, 2)):
            x0, y0 = f.px(605, -9.5)
            an = math.pi * (.1 + .8 * a)
            s.dashed(x0 + 30 * math.cos(an), y0 - 30 * math.sin(an), x0 + (60 + 110 * b) * math.cos(an), y0 - (60 + 110 * b) * math.sin(an), .9, 5, (30, 0.1), (1, .95, .6))
        f.bloom(.5, 215)
        f.big(9, 'STILL HOLDS', 320, 200, WHITE, delay=cue(q, 9) - q[9][0])
    elif i in (10, 11):
        if i == 10:
            late = cue(q, 10)
            k = ss((t - late + .25) / .45)
            f.view(mix(900, 899, k), mix(36, 39, k), mix(10.6, 17.6, k))
            ocean(f, 900)
            pier(f, ss((t - late + .1) / .35))
            hits = [late + .05 + .36 * n for n in range(3)]
            with f.world() as p:
                for n, (x, tone, text) in enumerate(((881, '#23b9c4', '$120'), (900, SUN, '$95'), (919, '#ff9ac0', '$160'))):
                    shirt(p, x, 39, 1.05, tone, text, 1 if t > hits[n] else 0, t)
                for n, h in enumerate(hits):
                    d = 1 - abs(t - h) / .17
                    if d > 0:
                        stamp(p, 881 + 19 * n + 3.6, 19.4, eo(d))
                for n, (x, face) in enumerate(((848, 1), (862, 1), (940, -1), (953, -1))):
                    figure(p, x, 5.2, 21, top=(CORAL, '#ffffff', '#2c4080', '#1f9e74')[n], legs=NAVY, skin=('#8d5a3c', '#e8c0a0', '#c48a62', '#f0cfb2')[n], hair='#2a1810', face=face, step=.5 * math.sin(t * 5 + n), dress=n % 2 == 1, long_hair=n % 2 == 1)
            for h in hits:
                f.shake(5 * max(0, 1 - abs(t - h) / .12))
            surface(f)
            f.bloom(.3, 228)
        else:
            late = cue(q, 11)
            u = ss((t - late + .15) / .5)
            f.view(1200, -26, mix(11.4, 11.9, f.k(11, 0, 3)))
            ocean(f, 1200)
            with f.world() as p:
                p.lamp(1200, -20, 60, (1, 1, .8), .35)
                p.box(1167, 8, 1233, 11, '#7a4a2a', edge='#4a2816', ew=.5)              # a beam over the water
                hang = 4 * (1 - u)
                for x, top in ((1177, -9.6 - 3 * u), (1223, -12 + hang)):
                    chain(p, (x, 8), (x, top), 0, 1.0)
                coin(p, 1177, -24 - 3 * u, 15.5 * max(.02, eo(f.since(11, .08) / .3) + .12 * math.sin(math.pi * cl(f.since(11, .08) / .4))), 1, '+$1')
                if u > 0:
                    coin(p, 1223, -26 + hang, 15.5, mix(0, .77, u), '+77¢')
                for x, s_ in ((1177, 'OLD PRICE'), (1223, 'YOU PAY')):
                    word(p, s_, x, 14, 6.4, NAVY)
            surface(f)
            if t < late:
                f.burst(1177, -24, q[11][0] + .15, 26, 40, FOAM, .8, .7, seed=2, gravity=10, up=False)
            f.bloom(.35, 225)
            f.big(11, 'IT WORKS', 300, 205, WHITE, delay=late - q[11][0] + .15)
    elif i in (12, 13):
        down = eo(cl(f.since(12, .22) / .32))
        k = f.k(13, 0, 2.6)
        f.view(0, mix(13.6, 13.0, k), mix(33.5, 30.5, f.k(13, 0, .7)))
        f.shake(7 * max(0, 1 - abs(f.since(12, .5)) / .12))
        ocean(f)
        with f.world() as p:
            free = f.k(13, .1, .5)
            tag(p, 0, 15.5, 1.12, 1.4 * math.sin(t * 1.6), 1.)
            x, y = mix(24, -3.0, down) + .25 * math.sin(t * 2.3), mix(17, 20.9, down)
            thumb(p, x, y, .74, mix(96, 85, down))
            if free > 0:
                p.lamp(0, 7.4, 15, (1, .85, .3), .45 * free * (.7 + .3 * math.sin(t * 6)))
        f.bloom(.3, 228)
        if i == 12:
            f.big(12, 'COVER IT', 260, 215, WHITE, delay=.35)
        else:
            f.big(13, 'JUST THIS ONE?', 260, 180, (1, .82, .25), delay=.1)
    else:
        late = cue(q, 14)
        snap = q[14][0] + .62 * (late - q[14][0])
        loose = max(0., t - snap)
        back = ss((t - late - .25) / .6)
        f.view(0, mix(mix(-6, -13, ss(loose / .8)), -8.4, back), mix(12.6, 11.6, back))
        f.shake(10 * max(0, 1 - loose / .3) if loose > 0 else 0)
        main_view(f, loose=loose, glad=ss(loose / .3) * (1 - back))
        with f.world() as p:
            if loose <= 0:
                u = cl((t - snap + .5) / .5)
                for s_ in (-1, 1):                                              # bolt cutter
                    with p.at(-2 + s_ * mix(26, .8, eo(u)), -9.6, s_ * mix(-24, 0, u)):
                        p.poly([(0, 1.2), (s_ * 8, 3), (s_ * 9, -1.6), (s_ * 1.5, -2.4)], '#c9d8f0', edge=NAVY, ew=.5)
                        p.line([(s_ * 8, .6), (s_ * 30, 4)], CORAL, 2.6)
        for n in range(2):
            f.burst(-2, -9.6, snap, 24, 38, ('#fff3b0', '#ffffff')[n], .7, .7, seed=n, gravity=20, up=False)
        f.bloom(.35, 222)
        if loose > 0:
            f.big(14, 'FREE', 310, 270, WHITE, delay=snap - q[14][0], until=14)


FOAM_ = (.93, 1., .98)


def cover(f):
    f.t = .6
    f.view(-1, -20, 15.6, 1225)
    ocean(f)
    with f.world() as p:
        p.lamp(-2, -26, 48, (1, 1, .85), .45)
        chain(p, (-1.4, -3), (-1.4, -8.4), .4, 1.6)
        anchor(p, -1.4, -7.4, 1.32)
        boat(p, 0, .6, .66)
    surface(f)
    f.bloom(.35, 222)
    f.s.text('LOOK UNDER', 540, 350, 205, WHITE, outline=.07, fit=960)
    f.s.text('THE PRICE', 540, 560, 225, (1, .82, .25), outline=.07, fit=960)


def sound(m):
    q, at = m.q, m.at
    m.score('tide', energy=1.)
    drip = lambda t, g=.4, k=0: m.fx(m.ping(88 + k, .35), t, g, (k % 3 - 1) * .4)
    splash = lambda t, g=.7: m.fx(m.rush(.55, 700, 6000), t, g)
    m.fx(m.rush(2.6, 250, 1400), 0, .55)
    m.fx(m.clank(170), .06, .8)
    m.fx(m.boom(2, 40), .05, .7)
    for k in range(4):
        m.fx(m.clank(300 - 30 * k), .5 + .38 * k, .25, .3)
    late = cue(q, 1)
    m.fx(m.whoosh(.4, 400, 5000), at(1) - .12, .4)
    for k in range(6):
        m.fx(m.bell(.9, (1046, 1318, 1568)[k % 3]), late + k * .07, .3, (-1) ** k * .4)
    splash(at(2) + .18, 1.)
    m.fx(m.whoosh(1.2, 180, 1600, False), at(2) + .1, .8)
    for k in range(9):
        drip(at(2) + .2 + k * .1, .35, k % 5)
    m.fx(m.boom(2.2, 34), at(2) + 1.15, .9)
    m.fx(m.groan(1.0, 90, 64), at(3) + .1, .6)
    m.fx(m.groan(.9, 150, 110), cue(q, 3) + .2, .6)
    splash(cue(q, 3), .5)
    ten, sixty = cue(q, 5) - .32, q[5][1] - .32
    u = 0.
    while at(4) + u < ten:                                                     # the wheel ticks slower and slower
        m.fx(m.tick(1500), at(4) + u, .5, .2)
        u += mix(.035, .16, (u / (ten - at(4))) ** 2)
    m.fx(m.knock(110), ten, 1.)
    m.fx(m.bell(1.2, 880), ten, .5)
    u = 0.
    while ten + .25 + u < sixty:
        m.fx(m.tick(1500), ten + .25 + u, .45, .2)
        u += mix(.04, .14, u / (sixty - ten))
    m.fx(m.knock(96), sixty, 1.)
    m.fx(m.bell(1.2, 988), sixty, .5)
    m.fx(m.clank(420), cue(q, 4) + .05, .7)
    m.fx(m.whoosh(1.0, 200, 2400), at(6) - .1, .6)
    splash(at(6) + .1, .6)
    for k in range(3):
        m.fx(m.ping((67, 70, 74)[k], .8), cue(q, 6) + k * .16, .4)
    late = cue(q, 7)
    for t0, n in ((late - .95, 0), (q[7][1] - 1.05, 1)):
        m.fx(m.groan(.6, 130 + 40 * n, 90 + 30 * n), t0, .6, .5 * (-1) ** (n + 1))
        m.fx(m.ping(79 + 5 * n, 1.2), t0 + .6, .6)
    splash(late - .3, .8)
    m.fx(m.boom(2.4, 32), at(8) + .02, .9)
    m.fx(m.groan(1.1, 120, 70), cue(q, 8), .7)
    for k in range(int((q[9][1] - at(9)) * 4.7)):
        m.fx(m.rush(.13, 2500, 9000), at(9) + .06 + k / 4.77, .5, (-1) ** k * .3)
    for k in range(8):
        m.fx(m.ping(90 + (k * 5) % 7, .4), at(9) + .1 + k * .3, .22, (k % 3 - 1) * .6)
    m.fx(m.clank(140), cue(q, 9) + .1, .9)
    m.fx(m.crowd(1.6), at(10), .5)
    late = cue(q, 10)
    for k in range(3):
        m.fx(m.knock(130), late + .05 + .36 * k, 1., k * .5 - .5)
        m.fx(m.boom(.7, 60), late + .05 + .36 * k, .5)
    m.fx(m.ping(83, 1.), at(11) + .5, .5, -.4)
    splash(at(11) + .28, .7)
    late = cue(q, 11)
    for k in range(7):
        m.fx(m.tick(1200 + 110 * k), late - .15 + .07 * k, .5, .4)
    m.fx(m.bell(1.6, 1318), late + .36, .5, .4)
    m.fx(m.whoosh(.3, 400, 3000, False), at(12) + .15, .6)
    m.fx(m.knock(85), at(12) + .5, 1.)
    m.fx(m.ping(76, 1.4), at(13) + .15, .5)
    m.fx(m.ping(81, 1.4), cue(q, 13), .5)
    late = cue(q, 14)
    snap = q[14][0] + .62 * (late - q[14][0])
    m.fx(m.whoosh(.4, 500, 4000), snap - .42, .6)
    m.fx(m.crack(), snap, .8)
    m.fx(m.clank(520), snap + .02, .9)
    m.fx(m.rush(1.3, 200, 1500), snap + .1, .6)
    m.fx(m.boom(1.8, 36), late + .3, .7)
