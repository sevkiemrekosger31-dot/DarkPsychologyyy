"""A playground drawn with sidewalk chalk. You sit on one end of a seesaw, and a wall in the middle hides whether anybody sits on the other.

The pictures are drawn in light on black; chalk() rubs them onto asphalt: the darker a colour, the fewer grains stick.
Units: ten pixels at the usual distance. The painted ground is y = -32, the pivot of the seesaw is at (0, -10).
"""
import functools
import math

import cv2
import numpy as np

from studio.cut import C, H, W, cl, col, eo, mix, ss
from studio.mind import curve

ID = 'one-sided-seesaw'
TOPIC = 'Friendships that are not returned'
KIND = 'is it you'
OBJECT = 'a seesaw with a wall across its middle'
TITLE = 'Half Your Friends Might Not Call You a Friend'
ABOUT = ('In a 2016 study by Abdullah Almaatouq, Laura Radaelli, Alex Pentland and Erez Shmueli, 84 students in one class scored how close they were to each other. They expected 94 percent of '
         'their friendships to be mutual. 53 percent were. This is one class, and where a friendship begins on such a scale is a matter of choice, so it is no law for everybody. '
         'It also does not mean that the others disliked them. The seesaw is a picture.')
TAGS = ['Friendship', 'One Sided Friendship', 'Psychology Facts', 'Dark Psychology', 'Fake Friends']
SOURCES = [
    ('84 students; 94 percent of the friendships were expected to be mutual, 53 percent were (Almaatouq and others, PLOS ONE, 2016)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4803335'),
    ('We are bad at judging who our friends are, says Erez Shmueli', 'https://sciencedaily.com/releases/2016/05/160505140917.htm'),
    ('Criticism: one business class, a subjective cut-off, and a missing nomination is not dislike', 'https://theconversation.com/research-check-is-it-true-only-half-your-friends-actually-like-you-63763'),
]
ONE_LIGHT = dict(tint=(16, 18, 34))
LINES = [
    ("You'd call them a *friend.*|Would they say your *name?*", None, .30),
    ("You can't see the other end.|So you just *assume.*", None, .30),
    ('In one class, *eighty-four* students|rated how close they were.', None, .26),
    ('They expected nearly *every* friendship|to go both ways.', None, .30),
    ('About *half* did.', None, .55),
    ("One class isn't the *world.*|But now turn it *around.*", None, .32),
    ('Somebody may be sitting|across from *your* empty seat.', None, .30),
    ('They text first. They *remember.*|And you never noticed.', None, .32),
    ('So text that one *tonight.*|Not the one you chase.', None, .30),
    ('Then go down your list *again...*', None, .12),
]

CHALK, YELLOW, PINK, SKYC, GREEN, ORANGE, LILAC = '#ffffff', '#ffe14d', '#ff7db0', '#7cc8ff', '#8cf09a', '#ffa45c', '#c9a6ff'
SKIN, SKIN2, HAIR, HAIR2 = '#ffcfa3', '#d99a6c', '#a86a3c', '#6f5cff'
FLOOR = -32.
PIV = (0., -10.)
ARM = 39.                                                                          # from the pivot to a seat


# --- asphalt and chalk ---------------------------------------------------------------------------
@functools.lru_cache(None)
def ground_():
    """Asphalt with its little stones, and the grain that decides where chalk can stick."""
    r = np.random.default_rng(12)
    fine = r.normal(size=(H, W)).astype(np.float32)
    mid = cv2.resize(r.normal(size=(H // 3, W // 3)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC)
    big = cv2.resize(r.normal(size=(H // 160, W // 160)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC)
    relief = .55 * cv2.GaussianBlur(fine, (0, 0), 1.0) * 2.4 + .6 * mid
    rank = np.clip(.5 + .23 * relief, 0, 1)
    tone = .200 + .020 * mid + .028 * cv2.GaussianBlur(fine, (0, 0), .8) + .016 * big
    stones = (mid > 1.55).astype(np.float32) * .13
    stones = cv2.GaussianBlur(stones, (0, 0), .8)
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    light = 1.16 - .30 * np.hypot((x - 420) / 1100, (y - 820) / 1500) ** 1.6
    base = (tone + stones) * light
    for pts in (curve([(-20, 1560), (210, 1610), (430, 1570), (640, 1690), (900, 1660), (1100, 1760)], 10, False), curve([(640, 1690), (690, 1800), (650, 1940)], 10, False)):
        cv2.polylines(base, [np.int32(pts)], False, .09, 3, cv2.LINE_AA)
    return np.clip(np.dstack([base * 1.10, base * 1.02, base]), 0, 1), rank


def chalk(f, spin=0., dust=0.):
    """Rub the drawing onto the ground. spin turns the drawing, not the ground."""
    f._bake()
    a = f.img
    if spin:
        a = cv2.warpAffine(a, cv2.getRotationMatrix2D((W / 2, 900), spin, 1 - .10 * abs(math.sin(math.radians(spin)))), (W, H))
    a = a.astype(np.float32) / 255
    base, rank = ground_()
    m = a.max(2)
    hue = a / np.maximum(m, .02)[..., None]
    soft = cv2.GaussianBlur(m, (0, 0), 5)                                             # fine powder beside every stroke
    k = np.clip((m ** .85 * 1.22 - rank * .86) * 4.2, 0, 1) * (.80 + .20 * m)
    k = np.maximum(k, .10 * soft + dust)
    hue = np.where(m[..., None] > .06, hue, 1.)
    f.img = np.clip((base * (1 - k[..., None]) + hue * (.93 + .07 * rank[..., None]) * k[..., None]) * 255, 0, 255).astype(np.uint8)
    sticks(f)


def sticks(f):
    """Real chalks that somebody left on the ground."""
    x = f.s.c
    for px, py, deg, n, c in ((196, 1742, -24, 150, PINK), (330, 1800, 12, 120, YELLOW), (905, 1835, 38, 140, SKYC)):
        x.save()
        x.translate(px, py)
        x.rotate(math.radians(deg))
        x.set_source_rgba(0, 0, 0, .42)
        x.rectangle(-n / 2 + 8, 4, n, 34)
        x.fill()
        g = C.LinearGradient(0, -17, 0, 17)
        for at, k in ((0, .78), (.3, 1.08), (.62, .92), (1, .58)):
            g.add_color_stop_rgba(at, *[cl(v * k) for v in col(c)[:3]], 1)
        x.set_source(g)
        x.rectangle(-n / 2, -17, n, 34)
        x.fill()
        x.scale(.42, 1)
        x.arc((n / 2) / .42, 0, 17, 0, 7)
        x.set_source_rgba(*[cl(v * .96) for v in col(c)[:3]], 1)
        x.fill()
        x.restore()


# --- strokes ---------------------------------------------------------------------------------------------
_beat = [0]


def wob(pts, k=.16):
    """Hand-drawn lines never sit still: three slightly different versions take turns."""
    r = np.random.default_rng(_beat[0] * 97 + len(pts) * 13 + int(abs(pts[0][0] * 7 + pts[0][1] * 3)))
    n = max(2, len(pts) // 4 + 2)
    dx, dy = (np.interp(np.linspace(0, n - 1, len(pts)), np.arange(n), r.normal(size=n) * k) for _ in range(2))
    return [(x + u, y + v) for (x, y), u, v in zip(pts, dx, dy)]


def stroke(p, pts, c=CHALK, w=.8, a=1., close=False, dash=None, k=.16):
    q = list(pts) + ([pts[0]] if close else [])
    if len(q) < 6:                                                                     # more points, so that the hand can shake
        q = [(mix(u[0], v[0], s / 4), mix(u[1], v[1], s / 4)) for u, v in zip(q, q[1:]) for s in range(4)] + [q[-1]]
    q = wob(q, k)
    p.line(q, tuple(v * a for v in col(c)[:3]), w, 1., dash=dash)


def rub(p, pts, c, a=.5, gap=1.5, lean=.55, edge=True, w=.75, hatch=True, k=.16):
    """A filled shape: a soft rub, hatching on top, an outline."""
    tone = lambda k: tuple(v * k for v in col(c)[:3])
    p.poly(pts, (0, 0, 0))
    p.poly(pts, tone(a))
    if hatch:
        xs, ys = [q[0] for q in pts], [q[1] for q in pts]
        y0, y1 = min(ys), max(ys)
        d = (y1 - y0) * lean
        r = np.random.default_rng(_beat[0] + int(abs(y0 * 5)))
        with p.clip(pts):
            for x in np.arange(min(xs) - abs(d), max(xs) + abs(d), gap):
                e = r.normal() * .13 * gap
                p.line([(x + e, y0), (x + d - e, y1)], tone(min(1, a + .36)), gap * .42)
    if edge:
        stroke(p, pts, c, w, 1., True, k=k)


def word(p, text, x, y, size, c=CHALK, a=1., turn=0., hollow=False, family='Anton'):
    if a <= 0 or size <= 0:
        return
    g = p.c
    g.save()
    g.translate(x, y)
    g.rotate(math.radians(turn))
    g.scale(1, -1)
    g.select_font_face(family, C.FONT_SLANT_NORMAL, C.FONT_WEIGHT_NORMAL)
    g.set_font_size(size)
    w = g.text_extents(text)[4]
    g.move_to(-w / 2, size * .42)
    g.text_path(text)
    g.set_source_rgba(*[v * a for v in col(c)[:3]], 1)
    if hollow:
        g.set_line_width(size * .06)
        g.stroke()
    else:
        g.fill()
    g.restore()


def circle(x, y, r, n=26, sq=1.):
    return [(x + r * math.cos(a), y + r * sq * math.sin(a)) for a in np.linspace(0, 2 * math.pi, n, endpoint=False)]


# --- people --------------------------------------------------------------------------------------------------
def pal(p, x, y, h, c=YELLOW, skin=SKIN, hair=HAIR, face=1, arms=((-40, 10), (-60, -10)), sit=True, step=0., lean=0., long=False, ghost=False, a=1.):
    """A chalk person, no face. Sitting: (x, y) is the seat; standing: the ground. ghost: only a dashed outline of someone who isn't there."""
    with p.at(x, y, lean * face, h, sx=h * face):
        up = 0. if sit else .44
        dash = [.05, .04] if ghost else None
        dim = lambda q, k: tuple(v * k for v in col(q)[:3])
        pen = lambda pts, tone, w, close=False: stroke(p, pts, tone, w, a, close, dash, .003)
        ray = lambda q, deg, n: (q[0] + n * math.cos(math.radians(deg)), q[1] + n * math.sin(math.radians(deg)))
        def arm(pair):
            s = (.01, .33 + up)
            e = ray(s, pair[0], .17)
            w = ray(e, pair[1], .15)
            if ghost:
                pen([s, e, w], c, .016)
                return
            p.line([s, e, w], (0, 0, 0), .135)
            p.line([s, e, w], dim(c, .92), .105)
            p.disc(*ray(w, pair[1], .03), .052, dim(skin, .96))
        arm(arms[1])
        for s in (-1, 1):
            legs = [(.0, .035), (.21, .03 + .02 * s), (.24 + .03 * s, -.22)] if sit else [(s * .03, .46), (s * (.05 + .15 * step), .22), (s * (.06 + .17 * step), .02)]
            fx, fy = legs[-1]
            shoe = curve([(fx - .055, fy - .035), (fx + .10, fy - .035), (fx + .10, fy + .01), (fx + .03, fy + .045), (fx - .055, fy + .035)], 4)
            if ghost:
                pen(legs, c, .016)
                continue
            p.line(legs, (0, 0, 0), .140)
            p.line(legs, dim(SKYC if c != SKYC else LILAC, .80 if s > 0 else .62), .105)
            p.poly(shoe, dim(CHALK, .95))
        body = curve([(-.125, .0 + up), (.115, .0 + up), (.135, .20 + up), (.085, .41 + up), (-.085, .41 + up), (-.145, .20 + up)], 6)
        face_ = circle(.015, .545 + up, .150, 30)
        if ghost:
            p.poly(body, dim(c, .30))
            p.poly(face_, dim(c, .30))
            pen(body, c, .020, True)
            pen(face_, c, .020, True)
            return
        rub(p, body, c, .72 * a, .040, .4, True, .022, k=.003)
        if long:
            rub(p, curve([(-.12, .64 + up), (.0, .70 + up), (.02, .54 + up), (-.06, .28 + up), (-.20, .27 + up), (-.20, .48 + up)], 6), hair, .62 * a, .034, .4, True, .020, k=.003)
        rub(p, face_, skin, .92 * a, .05, .4, True, .016, hatch=False, k=.003)
        rub(p, curve([(-.150, .52 + up), (-.150, .66 + up), (.01, .735 + up), (.155, .665 + up), (.160, .595 + up), (.03, .635 + up), (-.07, .56 + up)], 6), hair, .66 * a, .034, .5, True, .020, k=.003)
        arm(arms[0])


# --- the playground ---------------------------------------------------------------------------------------------
def doodles(p, t, sun=True, hop=True):
    """What children left around it: a sun, clouds, grass, a hopscotch."""
    far = np.random.default_rng(4)
    edge = [(-60, -31)] + [(-58 + 4 * (k % 2) + 2 * far.random(), -24 + k * 6.5) for k in range(13)] + [(-50 + 10 * k, 58 + 5 * far.random()) for k in range(11)] + [(57 - 4 * (k % 2), 54 - k * 6.5) for k in range(13)] + [(60, -31)]
    rub(p, edge, '#4f8fe0', .20, 2.6, .35, False)
    for x0, y1, w in ((-34, -6, 46), (28, -12, 52), (2, -17, 40)):                         # hills
        rub(p, [(x0 + w * u, FLOOR + (y1 - FLOOR) * math.cos(u * math.pi / 2) ** .8) for u in np.linspace(-1, 1, 24)], '#4fae6a', .24, 1.9, -.4, True, .8)
    if sun:
        x, y = 15, 50
        rub(p, circle(x, y, 5.4), YELLOW, .75, 1.3)
        for k in range(11):
            a = k * 2 * math.pi / 11 + .15 * math.sin(t * 1.2)
            stroke(p, [(x + 7 * math.cos(a), y + 7 * math.sin(a)), (x + (9.4 + k % 2 * 1.6) * math.cos(a), y + (9.4 + k % 2 * 1.6) * math.sin(a))], YELLOW, .9)
    for x, y, s in ((-36 + 2 * math.sin(t * .4), 40, .9), (-10 - 2 * math.sin(t * .5), 50, .6)):
        q = curve([(x - 9 * s, y), (x - 8 * s, y + 5 * s), (x - 2 * s, y + 8 * s), (x + 4 * s, y + 6.5 * s), (x + 10 * s, y + 4 * s), (x + 9 * s, y - .5 * s)], 7)
        rub(p, q, CHALK, .55, 1.5)
    q = [(x, FLOOR + .8 * math.sin(x * .2)) for x in np.linspace(-58, 58, 50)]
    stroke(p, q, GREEN, 1.1)
    for k in range(34):
        x = -56 + k * 3.4
        for d in (-1, 0, 1):
            stroke(p, [(x + d * .6, FLOOR + .4), (x + d * 1.5 + .4 * math.sin(t * 2 + k), FLOOR + 3.4 - abs(d))], GREEN, .5, .8)
    if hop:
        for n, (x, y, s) in enumerate(((-9, -62, 1), (-9, -76, 1), (-16, -90, 1), (-2, -90, 1), (-9, -104, 1))):
            q = [(x - 6.6, y - 6.2), (x + 6.6, y - 6.2), (x + 6.6, y + 6.2), (x - 6.6, y + 6.2)]
            stroke(p, q, (PINK, SKYC, YELLOW, GREEN, ORANGE)[n], .8, .55, True)
            word(p, str(n + 1), x, y, 7.5, (PINK, SKYC, YELLOW, GREEN, ORANGE)[n], .5)


def wall(p, k=1., fall=0., t=0.):
    """Bricks across the middle. k: how far it is built, fall: how far it has come down."""
    r = np.random.default_rng(7)
    n = 0
    for row in range(15):
        y = FLOOR + row * 5.2
        for c in range(2 + row % 2):
            x0 = -7.6 + c * 7.6 - (3.8 if row % 2 else 0)
            x1 = min(7.6, x0 + 7.6)
            x0 = max(-7.6, x0)
            n += 1
            a, b, d = r.random(3)
            if n > k * 40:
                continue
            u = eo(cl(fall * 1.6 - b * .5))
            dx, dy, turn = (1 if a > .5 else -1) * u * (10 + 26 * d), -u * u * (y - FLOOR) + 9 * math.sin(math.pi * u), 200 * (a - .5) * u
            with p.at((x0 + x1) / 2 + dx, y + 2.6 + dy, turn):
                w = (x1 - x0) / 2 - .25
                rub(p, [(-w, -2.3), (w, -2.3), (w, 2.3), (-w, 2.3)], ORANGE if (row + c) % 3 else '#ff8a6a', .42 + .14 * a, 1.5, .5, True, .6)


def beam(p, tilt, c1=CHALK, seats=True):
    """The plank. tilt > 0: the left end is down."""
    L = ARM + 6
    with p.at(*PIV, tilt):
        rub(p, [(-L, -1.5), (L, -1.5), (L, 1.5), (-L, 1.5)], LILAC, .62, 1.8, .6, True, .8)
        for s in (-1, 1):
            stroke(p, [(s * (ARM - 10), 1.5), (s * (ARM - 10), 7.5), (s * (ARM - 13.5), 7.5)], CHALK, 1.1)
            rub(p, [(s * ARM - 6, 1.5), (s * ARM + 6, 1.5), (s * ARM + 6, 3.4), (s * ARM - 6, 3.4)], PINK if s > 0 else YELLOW, .7, 1.2, .5, True, .7)


def frame_(p):
    for s in (-1, 1):
        stroke(p, [(PIV[0], PIV[1]), (s * 9.5, FLOOR)], CHALK, 1.6)
    rub(p, circle(*PIV, 3.0), YELLOW, .7, 1.1)


def seat(side, tilt):
    """World position of a seat, side -1 left, 1 right."""
    a = math.radians(tilt)
    x, y = side * ARM, 3.4
    return PIV[0] + x * math.cos(a) - y * math.sin(a), PIV[1] + x * math.sin(a) + y * math.cos(a)


def seesaw(p, t, tilt, left=None, right=None, brick=1., fall=0., tags=()):
    """Everything on the playground. left and right are people, given as keyword arguments."""
    frame_(p)
    beam(p, tilt)
    for side, who in ((-1, left), (1, right)):
        if who:
            x, y = seat(side, tilt)
            who = dict(who)
            x, y = x + who.pop('dx', 0), y + who.pop('dy', 0)
            pal(p, x, y, **{**dict(h=47, face=-side, lean=-2), **who})
    if brick > 0:
        wall(p, brick, fall, t)
    for text, side, c in tags:
        x, y = seat(side, tilt)
        w = len(text) * 3.1 + 3
        with p.at(x, y - 14 if side * tilt < 0 else y - 12):
            rub(p, [(-w / 2, -4.6), (w / 2, -4.6), (w / 2, 4.6), (-w / 2, 4.6)], c, .96, 1.4, .4, True, .7, False)
            word(p, text, 0, 0, 7.4, (0, 0, 0))


ME = dict(c=YELLOW, skin=SKIN, hair=HAIR, long=True)
THEY = dict(c=PINK, skin=SKIN2, hair=HAIR2)
HOLD = ((-24, 20), (-44, 6))


# --- the class --------------------------------------------------------------------------------------------------------
@functools.lru_cache(None)
def people84():
    """Places for 84 students in three rings, and the ties between them."""
    out = []
    for n, r in ((40, 45.), (28, 32.5), (16, 20.)):
        for k in range(n):
            a = 2 * math.pi * (k + .5 * (n % 3)) / n
            out.append((r * math.cos(a), 6 + r * 1.06 * math.sin(a)))
    r = np.random.default_rng(21)
    ties = []
    while len(ties) < 62:
        a, b = r.integers(0, 84, 2)
        d = math.dist(out[a], out[b])
        if a != b and 11 < d < 46 and (a, b) not in ties and (b, a) not in ties:
            ties.append((int(a), int(b)))
    return out, ties


def tie(p, a, b, c, both, k=1., w=.7):
    """An arrow between two people, with a tip at one end or at both."""
    d = math.dist(a, b)
    ux, uy = (b[0] - a[0]) / d, (b[1] - a[1]) / d
    s, e = (a[0] + ux * 3.0, a[1] + uy * 3.0), (a[0] + ux * mix(3.1, d - 3.0, k), a[1] + uy * mix(3.1, d - 3.0, k))
    stroke(p, [s, e], c, w, 1, k=.1)
    for (x, y), g in ((e, 1),) + (((s, -1),) if both else ()):
        stroke(p, [(x - g * 2.4 * ux - 1.5 * uy, y - g * 2.4 * uy + 1.5 * ux), (x, y), (x - g * 2.4 * ux + 1.5 * uy, y - g * 2.4 * uy - 1.5 * ux)], c, w, 1, k=.05)


def classroom(p, t, shown, ties_, broken):
    """shown: how many of the 84 are drawn, ties_: how many lines, broken: how far half of the lines have lost one tip."""
    spots, ties = people84()
    for n, (a, b) in enumerate(ties):
        k = cl(ties_ * (len(ties) + 8) - n)
        if k <= 0:
            continue
        odd = n % 2 == 1
        u = cl(broken * 2.2 - (n % 17) / 17) if odd else 0
        tie(p, spots[a], spots[b], GREEN if u < .5 else PINK, u < .5, k, .62)
    for n, (x, y) in enumerate(spots):
        if n < shown:
            c = (YELLOW, SKYC, ORANGE, LILAC, CHALK)[n * 7 % 5]
            p.disc(x, y, 3.0, (0, 0, 0))
            p.disc(x, y + .7, 1.35, tuple(v * .92 for v in col((SKIN, SKIN2)[n % 2])[:3]))
            p.poly(curve([(x - 2.3, y - 2.4), (x + 2.3, y - 2.4), (x + 1.5, y - .6), (x - 1.5, y - .6)], 4), tuple(v * .85 for v in col(c)[:3]))


# --- time --------------------------------------------------------------------------------------------------------------
def cue(q, i, n=1):
    w = [len(x.replace('*', '')) + 3 for x in LINES[i][0].split('|')]
    return q[i][0] + (q[i][1] - q[i][0]) * sum(w[:n]) / sum(w)


def dark(f):
    f.sky([(-400, (0, 0, 0)), (400, (0, 0, 0))])


def bubble(p, x, y, w, text, c, k, turn=0., tail=1):
    if k <= 0:
        return
    with p.at(x, y, turn, .5 + .5 * eo(k)):
        q = curve([(-w / 2, -4.6), (w / 2, -4.6), (w / 2 + 1.6, 0), (w / 2, 4.6), (-w / 2, 4.6), (-w / 2 - 1.6, 0)], 5)
        p.poly([(tail * (w / 2 - 8), -4.2), (tail * (w / 2 + 1), -10.5), (tail * (w / 2 - 2), -4.2)], col(c)[:3])
        rub(p, q, c, .98, 1.5, .5, True, .8, False)
        word(p, text, 0, 0, 6.2, (0, 0, 0))


TILT = 14.


def draw(f):
    i, t, q = f.i, f.t, f.q
    _beat[0] = int(t * 7) % 3 + 1
    dark(f)
    spin = 0.
    if i in (0, 9):
        late = cue(q, i) if i == 0 else 0
        if i == 0:
            f.view(*f.track([(0, (0, 5, 10.3)), ((0, late - q[0][0]), (2, 6, 10.9))], 1.0))
            bounce = 3.0 * math.exp(-t * 2.2) * math.cos(t * 9) + .8 * math.sin(t * 2.2)
            with f.world() as p:
                doodles(p, t)
                seesaw(p, t, TILT + bounce, {**ME, 'arms': HOLD if t < late else ((46, 92), (-44, 6)), 'lean': -3}, dict(c=PINK, ghost=True, arms=HOLD), brick=0)
                for k in range(3):                                                          # where somebody should be
                    x, y = seat(1, TILT + bounce)
                    word(p, '?', x - 10 + 8 * k, y + 41 + 2.2 * math.sin(t * 4 + k), 8.5 if k == 1 else 6.5, PINK, ss((t - late - .1 * k) / .2))
        else:
            f.view(0, 4, 10.0)
            with f.world() as p:
                stroke(p, [(-38, 62), (38, 62), (38, -34), (-38, -34)], CHALK, 1., .9, True)
                word(p, 'MY FRIENDS', 0, 54, 9, CHALK)
                for n, (name, c) in enumerate((('SAM', YELLOW), ('ALEX', SKYC), ('KIM', GREEN), ('JO', ORANGE), ('CHRIS', LILAC))):
                    y = 40 - n * 16
                    k = ss((t - q[9][0] - .12 * n + .1) / .15)
                    if k > 0:
                        word(p, name, -19, y, 9.5, c, k)
                        tie(p, (-4, y), (18, y), c, n in (2, 4), k, 1.1)
                        rub(p, [(19.5, y - 5), (31.5, y - 5), (31.5, y + 5), (19.5, y + 5)], GREEN if n in (2, 4) else PINK, .96, 1.6, .5, True, .8, False) if k > .5 else None
                        word(p, 'ME' if n in (2, 4) else '?', 25.5, y, 7.6, (0, 0, 0))
        chalk(f)
        if i == 0:
            f.big(0, 'JUST YOU?', 285, 215, '#ffffff', delay=-.5)
        else:
            f.big(9, 'WHO SAYS YOU?', 262, 170, '#ffe14d', delay=.35)
    elif i == 1:
        late = cue(q, 1)
        f.view(*f.track([(1, (-3, 5, 10.6)), ((1, late - q[1][0] - .2), (-15, 7, 12.4))], .9))
        k = ss((t - q[1][0] + .1) / 1.0)
        with f.world() as p:
            doodles(p, t, sun=False)
            look = .5 + .5 * math.sin(t * 3)
            seesaw(p, t, TILT, {**ME, 'arms': ((mix(46, 58, look), mix(120, 132, look)), (-44, 6)), 'lean': -5}, dict(c=PINK, ghost=True, arms=HOLD), brick=k)
            u = ss((t - late) / .25)
            if u > 0:                                                                      # what you believe is behind it
                x, y = -27, 42
                rub(p, curve([(x - 15, y - 2), (x - 12, y + 9), (x, y + 13), (x + 12, y + 9), (x + 15, y - 2), (x + 8, y - 9), (x - 8, y - 9)], 7), SKYC, .16 * u, 1.9, .5, True, .9)
                for n in range(3):
                    stroke(p, circle(x - 8 - 2.6 * n, y - 12 - 3.4 * n, 1.8 - .45 * n, 12), SKYC, .7, u, True)
                with p.at(x, y + 1.5, 0, .36 * (.6 + .4 * u)):
                    rub(p, [(-24, -12), (24, -12), (24, -9.4), (-24, -9.4)], LILAC, .6, 2, .5, True, 1.4)
                    pal(p, -19, -9, 27, YELLOW, face=1, long=True)
                    pal(p, 19, -9, 27, PINK, SKIN2, HAIR2, face=-1)
        chalk(f)
        f.big(1, 'PROBABLY FINE', 290, 180, '#7cc8ff', delay=late - q[1][0])
    elif i in (2, 3, 4):
        if i == 2:
            shown = int(84 * cl((t - q[2][0] + .25) / (cue(q, 2) - q[2][0] + .2)))
            links, broken = 0., 0.
        else:
            shown, links = 84, cl((t - q[3][0] + .1) / 1.1)
            broken = cl((t - q[4][0] + .02) / .55) if i == 4 else 0.
        f.view(0, mix(3, 7, f.k(2, 0, 2.)), mix(10.0, 10.6, f.k(2, 0, 2.4)) + (1.2 * ss(f.since(4) / .9) if i == 4 else 0))
        f.shake(5 * max(0, 1 - f.since(4) / .4) if i == 4 else 0)
        with f.world() as p:
            classroom(p, t, shown, links, broken)
            if i == 2:
                word(p, str(max(1, shown)), 0, 6, 21, CHALK)
            elif i == 4:
                u = ss((t - q[4][0]) / .2)
                p.disc(0, 6, 15 * u, (0, 0, 0))
                word(p, 'HALF', 0, 6, 15 * u, PINK)
        chalk(f)
        if i == 2:
            f.big(2, '84 STUDENTS', 285, 195, '#ffffff', delay=.1)
        elif i == 3:
            f.big(3, 'ALL MUTUAL?', 285, 195, '#8cf09a', delay=.5)
        else:
            f.big(4, 'ONLY HALF', 285, 205, '#ff7db0', delay=.15)
    elif i in (5, 6, 7):
        late = cue(q, i)
        turn = ss((t - late - .05) / .85) if i == 5 else 1.
        if i == 5:
            f.view(0, mix(4, 3, turn), 10.2)
            spin = 180 * turn - (180 if turn > .5 else 0)
        elif i == 6:
            f.view(*f.track([(6, (3, 5, 10.3)), ((6, late - q[6][0]), (-3, 6, 10.9))], 1.0))
        else:
            f.view(*f.track([(7, (2, 8, 10.6)), ((7, late - q[7][0]), (0, 6, 10.2))], .9))
        with f.world() as p:
            doodles(p, t, sun=i != 7)
            if turn <= .5:
                seesaw(p, t, TILT + .8 * math.sin(t * 2.2), {**ME, 'arms': HOLD}, dict(c=PINK, ghost=True, arms=HOLD), brick=1)
            else:
                ping = abs(math.sin(t * 5))
                seesaw(p, t, -TILT + .8 * math.sin(t * 2.2), dict(c=YELLOW, ghost=True, arms=HOLD), {**THEY, 'arms': ((mix(20, 30, ping), 80), (-44, 6)) if i == 7 else HOLD}, brick=1,
                       tags=(('YOU', -1, YELLOW),) if i != 5 else ())
            if i == 7:
                for n, (x, y, w, text, c) in enumerate(((28, 31, 37, 'GOOD LUCK TODAY', SKYC), (24, 43.5, 33, 'HOW DID IT GO?', GREEN), (28, 56, 37, 'HAPPY BIRTHDAY!', ORANGE))):
                    bubble(p, x, y + .5 * math.sin(t * 3 + n), w, text, c, ss((t - q[7][0] - .05 - .42 * n) / .18), (-3, 2, -2)[n])
                u = ss((t - late) / .3)
                if u > 0:
                    x, y = seat(-1, -TILT)
                    word(p, '...', x, y + 42, 15, CHALK, u * (.7 + .3 * math.sin(t * 7)), 0)
        chalk(f, spin)
        if i == 5:
            f.big(5, 'ONE CLASS', 285, 205, '#ffffff', delay=.1) if t < late - .1 else f.big(5, 'TURN IT AROUND', 272, 165, '#ffe14d', delay=late - q[5][0])
        elif i == 6:
            f.big(6, 'YOUR SEAT', 285, 210, '#ffe14d', delay=late - q[6][0])
        else:
            f.big(7, 'NO REPLY', 262, 190, '#ff7db0', delay=late - q[7][0] + .1)
    else:
        late = cue(q, 8)
        k = ss((t - q[8][0] + .05) / .65)
        fall = cl((t - q[8][0] - .25) / 1.2)
        level = ss((t - q[8][0] - .45) / .6)
        f.view(0, mix(6, 3, k), mix(10.2, 10.8, ss(f.since(8) / 2)))
        f.shake(4 * max(0, 1 - abs(t - q[8][0] - .5) / .3))
        tilt = mix(-TILT, 0, level) + 5 * math.exp(-max(0, t - q[8][0] - 1.0) * 2.4) * math.sin(max(0, t - q[8][0] - 1.0) * 8)
        with f.world() as p:
            doodles(p, t)
            seesaw(p, t, tilt, {**ME, 'arms': ((mix(70, 46, level), 90), (-44, 6)), 'dy': 30 * (1 - eo(k)), 'dx': -8 * (1 - k)}, {**THEY, 'arms': ((46 + 10 * math.sin(t * 9), 90), (-44, 6))}, brick=1 if fall < 1 else 0, fall=fall)
            bubble(p, -22, 41, 37, 'THINKING OF YOU', YELLOW, ss((t - q[8][0] - .5) / .2), 3, -1)
            u = ss((t - q[8][0] - .9) / .25)
            bubble(p, 35, 50, 21, 'HEY YOU!', PINK, u, -4)
            for n in range(5):                                                                # hearts are easy with chalk
                v = (t * .5 + n * .2) % 1
                if level > .9:
                    x, y = -10 + 5 * n + 2 * math.sin(t * 3 + n), 2 + 26 * v
                    stroke(p, [(x, y - 2), (x - 2.2, y + .4), (x - 1.2, y + 1.9), (x, y + .8), (x + 1.2, y + 1.9), (x + 2.2, y + .4)], PINK, .8, 1 - v, True)
        chalk(f, dust=.10 * math.sin(math.pi * cl(fall * 1.1)))
        f.big(8, 'TEXT THEM', 272, 205, '#8cf09a', delay=.3)


def cover(f):
    f.t = .4
    _beat[0] = 1
    dark(f)
    f.view(0, 4.5, 10.4, 1160)
    with f.world() as p:
        doodles(p, .4, sun=False)
        seesaw(p, .4, TILT, {**ME, 'arms': ((46, 92), (-44, 6)), 'lean': -3}, dict(c=PINK, ghost=True, arms=HOLD), brick=0)
        x, y = seat(1, TILT)
        word(p, '?', x - 1, y + 44, 15, PINK)
    chalk(f)
    f.s.text('ARE THEY', 540, 400, 225, (1, 1, 1), outline=.09, fit=980)
    f.s.text('EVEN THERE?', 540, 618, 225, col('#ff7db0')[:3], outline=.09, fit=980)


def sound(m):
    m.score('tide', energy=.8)
    q, at = m.q, m.at
    scratch = lambda t, d=.16, g=.5, pan=0.: m.fx(m.rush(d, 2200, 7600), t, g, pan)
    creak = lambda t, d=.7, a=210, b=150, g=.4, pan=0.: m.fx(m.groan(d, a, b), t, g, pan)
    creak(0, .8, 240, 160, .5)
    m.fx(m.knock(110), .06, .7, -.5)
    late = cue(q, 0)
    for k in range(3):
        scratch(late + .1 * k, .12, .5, .5)
        m.fx(m.ping(70 + 3 * k, .6), late + .1 * k + .05, .25, .5)
    for k in range(13):
        m.fx(m.knock(160 + (k * 37) % 60), at(1) - .05 + k * .08, .34, 0)
    scratch(cue(q, 1), .4, .4, -.4)
    m.fx(m.ping(76, 1.2), cue(q, 1) + .1, .3, -.4)
    for k in range(28):
        scratch(at(2) - .1 + k * (cue(q, 2) - at(2) + .1) / 28, .05, .42, math.sin(k * 1.7) * .6)
    for k in range(20):
        scratch(at(3) + k * .052, .10, .40, math.sin(k * 2.3) * .6)
    for k in range(4):
        m.fx(m.ping((67, 71, 74, 79)[k], .8), at(3) + .3 + k * .14, .22, k * .3 - .4)
    m.fx(m.boom(1.9, 42), at(4) + .02, .9)
    for k in range(12):
        m.fx(m.tick(800 - 35 * k), at(4) + .03 + k * .045, .34, math.sin(k) * .6)
    late = cue(q, 5)
    m.fx(m.whoosh(.95, 220, 3200), late, .75)
    creak(late + .2, .8, 130, 200, .4)
    m.fx(m.knock(100), late + .92, .6, .4)
    m.fx(m.ping(64, 1.4), cue(q, 6) + .05, .4, -.5)
    creak(at(6) + .2, .9, 190, 150, .35)
    for k in range(3):
        m.fx(m.ping(83 + 2 * k, .5), at(7) + .08 + k * .42, .42, .4)
        m.fx(m.ping(88 + 2 * k, .5), at(7) + .16 + k * .42, .3, .4)
        scratch(at(7) + .05 + k * .42, .14, .4, .4)
    m.fx(m.boom(1.4, 50), cue(q, 7) + .1, .6, -.4)
    m.fx(m.whoosh(.4, 400, 3200, False), at(8) - .05, .5, -.5)
    for k in range(12):
        m.fx(m.knock(130 + (k * 53) % 90), at(8) + .32 + k * .07, .5, (-1) ** k * .5)
    m.fx(m.rumble(1.0, 120), at(8) + .3, .5)
    m.fx(m.ping(83, .6), at(8) + .55, .4, -.4)
    m.fx(m.ping(88, .8), at(8) + .95, .4, .4)
    for k in range(5):
        scratch(at(9) + .12 * k, .12, .45, -.2)
        m.fx(m.tick(1300), at(9) + .12 * k + .08, .25, .3)
