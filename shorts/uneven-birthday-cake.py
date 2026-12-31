"""A garden birthday in gouache. The cake looks fair from outside; cut open, one side has all the strawberries.

Units: the cake is 70 wide and 40 high, its foot is y = 0 and x = 0 is its middle. Painted in short brush strokes without any outline,
under sunlight that falls through leaves. The lens drifts, looks into the layers, and once hangs straight above the table.
"""
import functools
import math

import cv2
import numpy as np

from studio.cut import C, H, W, Art, cl, col, eo, mix, ss
from studio.mind import curve, mix_hex

ID = 'uneven-birthday-cake'
TOPIC = 'Parental favoritism'
KIND = 'is it you'
OBJECT = 'a birthday cake with unequal layers'
TITLE = 'The Kid Your Parents Go Easier On'
ABOUT = ('A 2025 analysis of data on 19,469 people by Alexander Jensen and McKell Jorgensen-Wells looked for the children parents favor. On average, parents were slightly easier on '
         'daughters and on responsible, agreeable children, and gave older siblings more freedom. The differences were small, the data cannot say why, and your family may be different. '
         'The cake is a picture, not a measurement.')
TAGS = ['Dark Psychology', 'Family Psychology', 'Siblings', 'Favorite Child', 'Psychology Facts']
SOURCES = [
    ('Data on 19,469 people: parents were more likely to favor daughters and conscientious children, and gave older siblings more autonomy; the study is correlational', 'https://www.apa.org/news/press/releases/2025/01/parental-favoritism'),
    ('Agreeable and responsible children were favored, daughters slightly more than sons, older siblings got more autonomy and less control', 'https://news.byu.edu/intellect/do-parents-really-have-a-favorite-child-heres-what-new-research-from-byu-says'),
    ('The tilt toward daughters came from the reports of parents; children generally did not notice it', 'https://www.bps.org.uk/research-digest/what-makes-favourite-child'),
]
LINES = [
    ('Your mom says she has no *favorite.*|Look at the *cake.*', None, .32),
    ("Same frosting. Same candles.|The *layers* aren't even.", None, .32),
    ('Psychologists pooled data|on more than *nineteen thousand* people.', None, .28),
    ('On average, parents went|a *little* easier on daughters.', None, .28),
    ("The parents said so themselves.|The kids mostly hadn't *noticed.*", None, .32),
    ('Responsible, easygoing kids|got a bit *more,* too.', None, .28),
    ('And the oldest often got|something else: *freedom.*', None, .32),
    ("It's a pattern, not a rule.|And not a verdict on *you.*", None, .32),
    ('So skip the *ranking.*|Ask for the slice you need:', None, .22),
    ("*'Mom, can I have an hour,*|*just us?'*", 'Mom, can I have an hour, just us?', .20),
]

LEAF, LEAFD, LEAFL, SUN, CREAM, CREAMD, SPONGE, SPONGED, JAM, JAMD = '#2f6b4a', '#163d31', '#7fae57', '#ffe9a8', '#fff6e6', '#e6cfb4', '#f0c070', '#c98a3e', '#e2344a', '#a01732'
PINK, PINKD, CORAL, CORALD, BLUE, BLUED, OCHRE, OCHRED, MINT, WHITE_ = '#ff9fb0', '#dd6a86', '#ff7a59', '#cf4a33', '#4f8fd6', '#2c5fa0', '#f2b632', '#c4841c', '#bfe5d2', '#ffffff'
SK1, SK2, SK3, H1, H2, H3 = '#f1c29d', '#e8b28a', '#f3c9a8', '#5a3220', '#3a2218', '#7a4526'


# --- brush -------------------------------------------------------------------------
def dab(p, pts, base, tones, n, size=2., angle=.5, seed=1, a=.75, fill=True):
    """Fill a shape with short strokes of a flat brush. tones(x, y, r) gives the colour of one stroke."""
    r = np.random.default_rng(seed)
    xs, ys = [q[0] for q in pts], [q[1] for q in pts]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    if fill:
        p.poly(pts, base)
    with p.clip(pts):
        for _ in range(n):
            x, y, d = x0 + (x1 - x0) * r.random(), y0 + (y1 - y0) * r.random(), size * (.6 + .8 * r.random())
            t = angle + .35 * r.normal()
            p.line([(x - d * math.cos(t), y - d * math.sin(t)), (x + d * math.cos(t), y + d * math.sin(t))], tones(x, y, r.random()), size * .55, a, round_=False)


def two(a, b, f=None):
    """A scale between two colours, by chance or by place."""
    return lambda x, y, r: mix_hex(a, b, cl((f(x, y) if f else 0) + (r if not f else .35 * (r - .5))))


# --- the cake -----------------------------------------------------------------------
def heights(u, tilt=1.):
    """Upper edges of the layers from left (0) to right (1). tilt 0 is a fair cake."""
    v = .5 + (u - .5) * tilt
    return mix(3.6, 24.6, v), mix(27.4, 28.4, v), mix(30.6, 35.2, v), 37.4


def berry(p, x, y, r, turn=0., whole=False):
    """Half a strawberry, as the knife shows it, or a whole one."""
    with p.at(x, y, turn, r):
        q = curve([(0, -1.05), (.72, -.25), (.86, .42), (.40, .82), (0, .70), (-.40, .82), (-.86, .42), (-.72, -.25)], 6)
        p.poly(q, JAMD)
        p.poly([(a * .94 - .03, b * .94 + .04) for a, b in q], JAM)
        if whole:
            p.poly(curve([(-.5, .55), (-.62, .0), (-.2, .3), (-.1, .62)], 5), '#ff7f7f', .8)
            for a, b in ((-.3, .1), (.2, .3), (.38, -.12), (0, -.3), (-.1, -.65), (-.45, .4), (.05, .05)):
                p.line([(a, b), (a + .02, b - .09)], '#ffe08a', .07)
            for k in range(5):
                a = math.pi * (.12 + .19 * k)
                p.poly(curve([(0, .62), (.34 * math.cos(a) + .10, .78 + .22 * math.sin(a)), (.72 * math.cos(a), .72 + .36 * math.sin(a)), (.34 * math.cos(a) - .10, .72 + .18 * math.sin(a))], 4), '#5f9a3e')
        else:
            p.poly([(a * .66, b * .66 + .02) for a, b in q], '#ff8f8d')
            p.poly([(a * .36, b * .42 + .04) for a, b in q], '#ffe3dc')


def section(p, tilt=1., seed=3, rich=1.):
    """The cut face of the cake and what stands behind it."""
    r = np.random.default_rng(seed)
    top = [(34.8 * math.cos(a), 40 + 8.2 * math.sin(a)) for a in np.linspace(0, math.pi, 40)]
    dab(p, top + [(-35, 39), (35, 39)], '#ffe6ea', two('#ffd3db', WHITE_), int(420 * rich), 1.8, .1, 5)
    for k in range(17):                                                           # piped cream along the far edge
        a = math.pi * (k + .5) / 17
        x, y = 32.2 * math.cos(a), 40.6 + 7.4 * math.sin(a)
        for d, c in ((2.5, PINKD), (2.2, PINK), (1.4, '#ffd0d8')):
            p.disc(x - (2.5 - d) * .3, y + (2.5 - d) * .5 + .6, d, c, squash=.86)
    us = np.linspace(0, 1, 48)
    X = lambda u: -35 + 70 * u
    face = [(-35, 0), (35, 0), (35, 40), (-35, 40)]
    p.poly(face, CREAM)
    edges = [[0.] * len(us)] + [[heights(u, tilt)[k] for u in us] for k in range(4)]
    tone = [two(SPONGED, SPONGE), None, two('#d79a4a', '#f6cf86'), None]
    for k in range(4):
        q = [(X(u), y) for u, y in zip(us, edges[k])] + [(X(u), y) for u, y in zip(us[::-1], edges[k + 1][::-1])]
        if k in (0, 2):
            dab(p, q, SPONGE if k == 0 else '#efc27c', tone[k], int((900 if k == 0 else 420) * rich), 1.3, .15, 7 + k, .6)
            with p.clip(q):                                                       # holes of the crumb
                for _ in range(int(260 * rich)):
                    x, y = -35 + 70 * r.random(), 40 * r.random()
                    p.disc(x, y, .16 + .42 * r.random() ** 2, '#a86c28', .6, squash=.7)
        else:
            dab(p, q, CREAM, two('#f4dcc8', WHITE_), int(520 * rich), 1.6, .05, 11 + k, .7)
    for n in range(26):                                                           # strawberries where the cream is deep enough
        u = (n * .618) % 1
        lo, hi, _, _ = heights(u, tilt)
        deep = hi - lo
        row = n % 3
        if deep < 4.6 and n % 4:
            continue
        s = min(4.7, deep * .30 + .35)
        rows = max(1, int(deep // 8.2))
        y = lo + deep * ((row % rows) + .5) / rows
        berry(p, X(cl(u, .06, .95)), y, s, 40 * (r.random() - .5))
    for x0, x1 in ((-36.4, -33.8), (33.8, 36.4)):                                  # frosting left and right, and on top
        dab(p, [(x0, -.4), (x1, -.4), (x1, 40.4), (x0, 40.4)], '#ffdbe1', two(PINK, WHITE_), int(150 * rich), 1.4, 1.5, 21)
    dab(p, curve([(-36.4, 37.6), (-20, 37.2), (0, 37.7), (18, 37.2), (36.4, 37.6), (36.6, 40.8), (0, 40.6), (-36.6, 40.8)], 6), '#ffe0e5', two(PINK, WHITE_), int(260 * rich), 1.6, .05, 23)


@functools.lru_cache(None)
def cake(tilt=1., ppf=20):
    return Art(-38, -2, 38, 52, ppf, lambda p: section(p, tilt, 3, 1. if ppf > 12 else .5), grain=.05)


@functools.lru_cache(None)
def stand():
    def paint(p):
        for y, w, h, c, d in ((-2.4, 43, 3.2, MINT, '#7fbfa4'), (-13, 15, 2.4, MINT, '#7fbfa4')):
            p.disc(0, y - 1.2, w, d, squash=.10)
            p.disc(0, y, w, c, squash=.10)
            p.disc(0, y + .5, w - 2, '#e8f8ef', squash=.09)
        dab(p, curve([(-4, -3), (-3, -8), (-9, -13.4), (9, -13.4), (3, -8), (4, -3)], 8), MINT, two('#8accb0', '#e8f8ef', lambda x, y: .6 - x / 12), 160, 1.4, 1.3, 4)
        p.disc(0, -2.0, 43, MINT, squash=.10)
        p.disc(0, -1.3, 41, '#e2f5ec', squash=.09)
        p.disc(0, -1.0, 36, '#8ab8a6', .6, squash=.09)
        for k in range(40):                                                       # scalloped rim
            a = math.pi + math.pi * (k + .5) / 40
            p.disc(43 * math.cos(a), -2.6 + 4.3 * math.sin(a), 1.3, '#d4efe2')
    return Art(-46, -17, 46, 4, 18, paint, grain=.04)


def candles(p, t, x0=-22., x1=22., y=41., h=7.2, n=5, lit=1.):
    for k in range(n):
        x = mix(x0, x1, k / (n - 1))
        z = 3.4 * math.sin(math.pi * (k + .5) / n)
        c = (CORAL, BLUE, OCHRE, BLUE, CORAL)[k % 5]
        p.box(x - .95, y + z, x + .95, y + z + h, c)
        for j in range(4):
            v = y + z + 1.2 + j * 2.4
            p.poly([(x - .95, v), (x + .95, v + 1.1), (x + .95, v + 2.0), (x - .95, v + .9)], WHITE_, .85)
        p.box(x + .3, y + z, x + .95, y + z + h, '#5a2a3a', .18)
        if lit > 0:
            fx, fy, s = x + .25 * math.sin(t * 7 + k * 2), y + z + h + 2.1, 1 + .10 * math.sin(t * 13 + k)
            p.lamp(fx, fy, 7.5, '#ffd36a', .55 * lit)
            p.poly(curve([(fx, fy + 3.0 * s), (fx + 1.15, fy - .4), (fx, fy - 1.7), (fx - 1.15, fy - .4)], 6), '#ff9d2e', lit)
            p.poly(curve([(fx, fy + 1.7 * s), (fx + .62, fy - .5), (fx, fy - 1.4), (fx - .62, fy - .5)], 6), '#fff2b0', lit)


# --- the garden ----------------------------------------------------------------------
@functools.lru_cache(None)
def garden():
    """Leaves in the shade, painted wet, out of focus."""
    def paint(p):
        p.box(-80, -90, 80, 150, p.shade(0, 150, 0, -30, [(0, '#2a6a55'), (.5, '#1f5442'), (1, '#143a30')]))
        r = np.random.default_rng(8)
        for k in range(2600):
            x, y = -80 + 160 * r.random(), -30 + 180 * r.random()
            v = .5 + .5 * math.sin(x * .09 + 1.3) * math.cos(y * .07 + x * .03)
            c = mix_hex(mix_hex(LEAFD, LEAF, r.random()), LEAFL, cl(v * 1.3 - .55) * r.random())
            d, a = 2.2 + 3.6 * r.random(), r.random() * 6.28
            p.line([(x, y), (x + d * math.cos(a), y + d * math.sin(a))], c, 1.6 + 1.6 * r.random(), .8)
        for k in range(46):                                                       # sun between the leaves
            x, y, d = -70 + 140 * r.random(), 20 + 120 * r.random(), 1.2 + 3.4 * r.random()
            p.disc(x, y, d, '#e9f2a0', .16)
            p.disc(x, y, d * .7, '#fdf6c0', .20)
        for x in (-52, 58):                                                       # two trunks
            p.poly(curve([(x - 4, -30), (x - 3, 40), (x - 6, 150), (x + 5, 150), (x + 3, 40), (x + 5, -30)], 8), '#3a2f2a', .8)
    a = Art(-80, -30, 80, 150, 6, paint)
    a.levels = Art._pyramid(cv2.GaussianBlur(a.levels[0], (0, 0), 5))
    return a


@functools.lru_cache(None)
def cloth():
    """The table: a white cloth with coral checks, its edge, and the folds that hang down."""
    def paint(p):
        far, near, y0, y1 = 70., 100., -8., -34.
        q = [(-far, y0), (far, y0), (near, y1), (-near, y1)]
        p.poly(q, '#fff3e4')
        n = 26
        at = lambda u, v: (mix(-far, far, u) * (1 + (near / far - 1) * v), mix(y0, y1, v))
        rows = [0, .10, .22, .37, .55, .76, 1.]
        for k in range(n):
            if k % 2 == 0:
                p.poly([at(k / n, 0), at((k + 1) / n, 0), at((k + 1) / n, 1), at(k / n, 1)], '#ff8f73', .42)
        for j in range(6):
            if j % 2 == 0:
                p.poly([at(0, rows[j]), at(1, rows[j]), at(1, rows[j + 1]), at(0, rows[j + 1])], '#ff8f73', .42)
        for k in range(n):                                                        # the hanging part, darker
            x0, x1 = at(k / n, 1)[0], at((k + 1) / n, 1)[0]
            p.poly([(x0, y1), (x1, y1), (x1, -120), (x0, -120)], '#e9cdb6')
            if k % 2 == 0:
                p.poly([(x0, y1), (x1, y1), (x1, -120), (x0, -120)], '#d9674e', .42)
        for j in range(11):
            if j % 2 == 0:
                p.poly([(-near, y1 - j * 8), (near, y1 - j * 8), (near, y1 - j * 8 - 8), (-near, y1 - j * 8 - 8)], '#d9674e', .34)
        for k in range(18):                                                       # folds
            x = -96 + k * 11.4
            p.poly(curve([(x, y1 - 1), (x + 3.4, y1 - 30), (x + 2, -120), (x - 3.6, -120), (x - 1.6, y1 - 30)], 6), '#7a3a4a', .16)
        p.line([(-near, y1), (near, y1)], '#fffaf0', .9)
        r = np.random.default_rng(3)
        for _ in range(500):                                                      # the brush is still visible
            x, y = -70 + 140 * r.random(), -34 + 26 * r.random()
            p.line([(x, y), (x + 5, y + .3)], WHITE_ if r.random() < .6 else '#f0b9a0', .5, .22)
    return Art(-70, -110, 70, -7.9, 11, paint, grain=.05)


@functools.lru_cache(None)
def dapple():
    """Light that came through leaves: soft coins of sun, larger than the picture."""
    r = np.random.default_rng(14)
    a = np.zeros((640, 440), np.float32)
    for _ in range(120):
        x, y, d = r.random() * 440, r.random() * 640, 10 + 26 * r.random()
        cv2.ellipse(a, (int(x), int(y)), (int(d), int(d * .62)), 35, 0, 360, float(.4 + .6 * r.random()), -1, cv2.LINE_AA)
    return cv2.GaussianBlur(a, (0, 0), 6)


def sunlight(f, k=1., warm=0.):
    """Shade on everything, sun where the leaves let it through. It wanders with the wind."""
    f._bake()
    t = f.t
    m = np.float32([[1, .02 * math.sin(t * .7), -70 + 22 * math.sin(t * .55)], [.02 * math.sin(t * .9), 1, -60 + 16 * math.sin(t * .8 + 1)]])
    s = cv2.warpAffine(dapple(), m, (270, 480), borderMode=cv2.BORDER_REFLECT)
    s = cv2.resize(np.clip(s, 0, 1), (W, H), interpolation=cv2.INTER_LINEAR)
    tone = (mix(.80, .66, warm), mix(.87, .80, warm), mix(.93, .98, warm))
    lit = (mix(1.02, .84, warm), mix(1.10, 1.04, warm), mix(1.14, 1.20, warm))
    g = cv2.merge([a + (b - a) * s * k for a, b in zip(tone, lit)])
    f.img = np.clip(f.img * g, 0, 255).astype(np.uint8)


def bunting(p, t, y=111., n=9):
    q = lambda u: (-60 + 120 * u, y - 13 * math.sin(math.pi * u) + .8 * math.sin(t * 1.6 + u * 9))
    p.line([q(u) for u in np.linspace(0, 1, 40)], '#f4e4c8', .5)
    for k in range(n * 2):
        a, b = q((k + .12) / (n * 2)), q((k + .88) / (n * 2))
        s = 1.6 * math.sin(t * 2.2 + k * 1.3)
        c = (CORAL, CREAM, BLUE, OCHRE, PINK)[k % 5]
        tip = ((a[0] + b[0]) / 2 + s, (a[1] + b[1]) / 2 - 8.4)
        p.poly([a, b, tip], c)
        p.poly([b, tip, (mix(a[0], b[0], .55), mix(a[1], b[1], .55))], '#5a2a3a', .16)


def scene(f, warm=0.):
    f.sky([(-120, '#143a30'), (150, '#2a6a55')])
    f.art(garden(), f.cx * .35, 0)
    with f.world() as p:
        if warm:
            p.lamp(-30, 70, 90, '#ffb45a', .5 * warm)
        bunting(p, f.t)


# --- people ----------------------------------------------------------------------------
def limb(p, pts, w, tone, dark, skin, hand=True, sleeve=.62):
    """An arm: a sleeve and a bare part, then a hand."""
    q = curve(pts, 10, False)
    n = int(len(q) * sleeve)
    p.line(q[n - 2:], mix_hex(skin, '#8a4a3a', .25), w * .80)
    p.line([(x - .3, y + .3) for x, y in q[n - 2:]], skin, w * .66)
    p.line(q[:n], dark, w * 1.12)
    p.line([(x - .35, y + .4) for x, y in q[:n]], tone, w * .88)
    if hand:
        palm(p, *q[-1], w * .70, skin)


def palm(p, x, y, r, skin):
    p.disc(x, y, r, mix_hex(skin, '#8a4a3a', .25))
    p.disc(x - r * .1, y + r * .12, r * .88, skin)


def bust(p, x, y, s, top, dark, skin, hair, style='short', hat=None, tilt=0., nod=0., t=0., apron=False, seed=1):
    """Head and shoulders from the front, no face: x, y is the middle of the shoulders, the head is 17 high at s = 1."""
    with p.at(x, y, tilt * .4, s):
        body = curve([(-4, 2.4), (-11, .6), (-13.6, -6), (-13.4, -32), (13.4, -32), (13.6, -6), (11, .6), (4, 2.4)], 7)
        dab(p, body, top, lambda a, b, r: mix_hex(top, dark, cl(.45 + a / 22 + .3 * (r - .5))), 90, 2.4, 1.3, seed, .55)
        if apron:
            dab(p, curve([(-6, -1), (-7.4, -8), (-10, -32), (10, -32), (7.4, -8), (6, -1), (3, -5), (-3, -5)], 6), CREAM, two('#e9d2bd', WHITE_), 60, 2, 1.4, seed + 3, .5)
        p.line([(0, 0), (0, 5.4)], mix_hex(skin, '#8a4a3a', .30), 5.4)
        with p.at(0, 11.5 - nod * 3.2, tilt, 1):
            back = dict(long=[(-8.6, 4), (-10, -5), (-9.4, -13), (-3, -13.6), (3, -13.6), (9.4, -13), (10, -5), (8.6, 4), (0, 10)],
                        bun=[(-8.4, 3), (-8.4, -4), (-5, -7), (5, -7), (8.4, -4), (8.4, 3), (0, 10)], short=None, tails=[(-8.8, 3), (-8.6, -4), (-5, -7), (5, -7), (8.6, -4), (8.8, 3), (0, 10)])[style]
            if back:
                p.poly(curve(back, 7), mix_hex(hair, '#0c0a10', .25))
            if style == 'bun':
                p.disc(0, 11.0, 4.0, hair)
                p.disc(-1, 11.8, 2.4, mix_hex(hair, WHITE_, .16))
            if style == 'tails':
                for e in (-1, 1):
                    q = curve([(e * 7.6, 1.5), (e * 13, 2.8 + math.sin(t * 3) * .5), (e * 14.4, -5), (e * 11.4, -10.6), (e * 10.2, -4)], 6)
                    p.poly(q, hair)
                    p.disc(e * 8.6, 1.2, 1.6, CORAL)
            p.disc(0, 0, 7.9, mix_hex(skin, '#8a4a3a', .22), squash=1.10)
            p.disc(-.7, .4, 7.2, skin, squash=1.10)
            p.disc(-2.6, 2.2, 3.4, mix_hex(skin, WHITE_, .35), .55)
            if nod < .55:
                for e in (-1, 1):
                    p.disc(e * 4.4 - .5, -2.4, 1.7, '#f08a78', .35)
            front = dict(short=[(-8.3, .5), (-8.8, 5.4), (-4, 10.0), (3, 10.4), (8.6, 6.2), (8.3, .4), (6.8, 4.2), (2, 5.8), (-3, 4.8), (-6.8, 3.6)],
                         long=[(-8.6, -3), (-9, 5.4), (-4, 10.0), (3, 10.2), (8.9, 5.6), (8.6, -3), (6.8, 3.4), (1.6, 7.0), (-4.8, 4.4)],
                         bun=[(-8.2, 0), (-8.6, 5.4), (-4, 9.6), (3, 9.8), (8.6, 5.6), (8.2, 0), (6.6, 4.4), (0, 7.4), (-6.6, 4.4)],
                         tails=[(-8.2, 0), (-8.8, 5.4), (-4, 9.8), (3, 10), (8.8, 5.6), (8.2, 0), (6, 3.2), (1.8, 3.6), (0, 5.4), (-1.8, 3.6), (-6, 3.2)])[style]
            if nod > 0:
                front = [(a, b - 5.0 * nod if b < 7 else b) for a, b in front]
            p.poly(curve(front, 7), hair)
            p.line(curve([(-6.4, 6), (-3, 8.4), (1.5, 8.6)], 6, False), mix_hex(hair, WHITE_, .28), .9, .8)
            if hat:
                with p.at(1.2, 8.4, -7):
                    p.poly([(-5.6, 0), (5.6, 0), (.4, 14.5)], hat[0])
                    with p.clip([(-5.6, 0), (5.6, 0), (.4, 14.5)]):
                        for j in range(4):
                            p.poly([(-7, 1.2 + j * 4.2), (7, 3.2 + j * 4.2), (7, 5.0 + j * 4.2), (-7, 3.0 + j * 4.2)], hat[1])
                        p.poly([(1.6, -1), (7, -1), (7, 16), (.4, 16)], '#5a2a3a', .16)
                    p.disc(.4, 14.6, 1.9, WHITE_)
                    p.disc(0, 15, 1.2, OCHRE)


def word(p, text, x, y, size, colour, a=1., turn=0.):
    if a <= 0:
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
    c.set_source_rgba(*col(colour, a))
    c.fill()
    c.restore()


SIB = dict(top=CORAL, dark=CORALD, skin=SK3, hair=H3, style='tails', hat=(OCHRE, WHITE_), seed=2)
YOU = dict(top=BLUE, dark=BLUED, skin=SK2, hair=H2, style='short', hat=(BLUE, WHITE_), seed=5)
MOM = dict(top='#8a5fb0', dark='#5c3a80', skin=SK1, hair=H1, style='bun', apron=True, seed=9)


def family(f, hug=1., nod=0., flames=1., tilt=1., show=1., lean=0.):
    """The table with all three behind the cake. hug lays her arms round both children."""
    t = f.t
    sway = .7 * math.sin(t * 1.5)
    with f.world() as p:
        bust(p, 0, 53.5 + .25 * math.sin(t * 2), 1.02, tilt=sway + lean, t=t, **MOM)
        bust(p, -37, 42 + .3 * math.sin(t * 2.3), .92, tilt=3 + sway, nod=nod, t=t, **SIB)
        bust(p, 37, 42 + .3 * math.sin(t * 2.1 + 1), .92, tilt=-5 - sway, nod=nod, t=t, **YOU)
        for e in (-1, 1):
            u = hug
            limb(p, [(e * 11, 51.5), (e * mix(17, 24, u), mix(40, 50.5, u)), (e * mix(16, 38, u), mix(32, 46, u)), (e * mix(14, 45, u), mix(30, 35.5, u))], 6.6, MOM['top'], MOM['dark'], MOM['skin'])
    f.art(cloth())
    f.art(stand())
    f.art(cake(tilt), 0, 0, a=show)
    with f.world() as p:
        candles(p, t, lit=flames)


def smile(f, k, i, on):
    """The side with more, warmed from inside."""
    if k <= 0:
        return
    with f.world() as p:
        with p.clip([(-34, 0), (34, 0), (34, 38), (-34, 38)]):
            p.lamp(-24, 15, 26, '#ff5a6a', .34 * k * (.8 + .2 * math.sin(f.t * 6)))


# --- straight from above -----------------------------------------------------------------
SPR = np.random.default_rng(31).random((900, 5))


def sprinkle(p, n, clip=None, dx=0., dy=0., keep=None):
    for a, b, c, d, e in SPR[:n]:
        r, th = 30.5 * math.sqrt(a), b * 2 * math.pi
        x, y = r * math.cos(th), r * math.sin(th)
        if keep and not keep(math.degrees(th) % 360):
            continue
        u = d * math.pi
        k = 1.15
        p.line([(x + dx - k * math.cos(u), y + dy - k * math.sin(u)), (x + dx + k * math.cos(u), y + dy + k * math.sin(u))], (CORAL, BLUE, OCHRE, '#4fae7c', '#b06fd0', JAM)[int(c * 6)], .95)


def wedge(p, a0, a1, dx, dy, n):
    """A piece of the round cake seen from above, with its cut side showing."""
    ring = lambda r: [(dx, dy)] + [(dx + r * math.cos(math.radians(a)), dy + r * math.sin(math.radians(a))) for a in np.linspace(a0, a1, 60)]
    p.poly([(x + 1.6, y - 3.4) for x, y in ring(35.5)], '#5a2a3a', .30)
    p.poly([(x, y - 2.2) for x, y in ring(35)], SPONGED)
    p.poly([(x, y - 1.3) for x, y in ring(35)], JAM)
    p.poly([(x, y - .7) for x, y in ring(35)], SPONGE)
    p.poly(ring(35), PINK)
    p.poly(ring(31.6), '#ffe3e8')
    for a in np.arange(math.ceil(a0 / 9) * 9 + 4.5, a1 - 2, 9):
        x, y = dx + 32.4 * math.cos(math.radians(a)), dy + 32.4 * math.sin(math.radians(a))
        for r, c in ((2.5, PINKD), (2.1, PINK), (1.1, '#ffd9df')):
            p.disc(x - (2.5 - r) * .4, y + (2.5 - r) * .4, r, c)
    with p.clip(ring(31)):
        r = np.random.default_rng(4)
        for k in range(90):
            q, th = 30 * math.sqrt(r.random()), 6.283 * r.random()
            x, y = dx + q * math.cos(th), dy + q * math.sin(th)
            p.line([(x, y), (x + 4 * math.cos(th + 1.5), y + 4 * math.sin(th + 1.5))], WHITE_ if k % 2 else '#ffcfd8', 1.2, .5)
        sprinkle(p, n, dx=dx, dy=dy)


def crown(p, x, y, s, hair, hat, tails=False, turn=0., top=CORAL, dark=CORALD, skin=SK3, reach=None):
    """A child seen from above: shoulders, hair, the point of a paper hat."""
    if reach:
        for e in (-1, 1):
            limb(p, [(x + e * 11 * s, y - 2), (x + e * 13 * s, y - 13), (reach[0] + e * 5.5, reach[1])], 5.2, top, dark, skin, sleeve=.55)
    with p.at(x, y, turn, s):
        dab(p, [(15.5 * math.cos(a), 7.4 * math.sin(a) + 1) for a in np.linspace(0, 6.283, 36)], top, two(top, dark, lambda a, b: .5 + a / 30), 50, 2.4, .2, 3, .5)
        if tails:
            for e in (-1, 1):
                p.poly(curve([(e * 7, 2), (e * 13, 5), (e * 17, 1), (e * 13, -2)], 6), hair)
                p.disc(e * 8.4, 2.4, 1.5, CORAL)
        p.disc(0, 0, 9.2, hair, squash=1.06)
        for k in range(9):
            a = .4 + k * .7
            p.line([(2.4 * math.cos(a), 2.4 * math.sin(a)), (8 * math.cos(a + .25), 8 * math.sin(a + .25))], mix_hex(hair, WHITE_, .18), .7, .7)
        for k in range(12):
            a0, a1 = k * math.pi / 6, (k + 1) * math.pi / 6
            p.poly([(0, .8), (6 * math.cos(a0), 6 * math.sin(a0)), (6 * math.cos(a1), 6 * math.sin(a1))], hat if k % 2 else WHITE_)
        p.disc(0, .8, 2.0, WHITE_)
        p.disc(-.3, 1.2, 1.2, OCHRE)


def above(f, i, t):
    a, b = f.q[i]
    if i == 2:
        u = cl((t - a + .1) / (b - a))
        f.view(0, mix(0, 3, u), mix(12.4, 10.8, eo(u)))
    else:
        f.view(0, 3.5, 10.4 + .25 * ss((t - a) / 2.4))
    f.sky([(-120, '#ffeadb'), (120, '#ffeadb')])
    with f.world() as p:
        s = 9.6
        for k in range(-7, 8):
            if k % 2 == 0:
                p.box(k * s, -100, (k + 1) * s, 110, '#ff8f73', .42)
        for k in range(-10, 12):
            if k % 2 == 0:
                p.box(-70, k * s, 70, (k + 1) * s, '#ff8f73', .42)
        p.disc(2, -4, 44, '#5a2a3a', .22)
        p.disc(0, 0, 43, '#d4efe2')
        p.disc(0, 0, 40.5, '#f0fbf5')
        if i == 2:
            n = int(900 * eo(cl((t - a + .15) / (b - a) * 1.15)))
            wedge(p, 90, 450, 0, 0, n)
            r = np.random.default_rng(int(t * 60))
            for k in range(26):                                                   # still falling
                x, y, z = r.uniform(-34, 34), r.uniform(-34, 34), r.random()
                v = r.random() * 3.14
                p.line([(x - 2 * math.cos(v) * (1 + z), y - 2 * math.sin(v) * (1 + z)), (x + 2 * math.cos(v) * (1 + z), y + 2 * math.sin(v) * (1 + z))], (CORAL, BLUE, OCHRE, '#4fae7c', '#b06fd0', JAM)[k % 6], 1.4 + z, .8)
        else:
            go = eo((t - a - .35) / .55)
            cut_ = 13.                                                            # degrees past the middle: a little, not half a cake
            wedge(p, 90 - cut_ * .5, 270 + cut_ * .5, -7.0 * go, 0, 900)
            wedge(p, -90 + cut_ * .5, 90 - cut_ * .5, 7.0 * go, 0, 900)
            k = ss((t - cue(f.q, i, 1) + .05) / .3)
            if k > 0:                                                             # the small extra
                pulse = .75 + .25 * math.sin(t * 8)
                for a0, a1 in ((90 - cut_ * .5, 97), (263, 270 + cut_ * .5)):
                    q = [(-7.0, 0)] + [(-7.0 + 35 * math.cos(math.radians(v)), 35 * math.sin(math.radians(v))) for v in np.linspace(a0, a1, 12)]
                    p.poly(q, JAM, .85 * k * pulse)
            if go < 1:                                                            # the knife
                y = mix(60, -44, cl((t - a + .1) / .45))
                p.poly([(-1.2, y), (1.2, y), (1.6, y + 40), (-1.6, y + 40)], '#dfe7ee')
                p.box(-2.2, y + 40, 2.2, y + 62, '#7a4526', r=1.6)
            w = ss((t - a - .5) / .5)
            crown(p, -26, mix(75, 47, w), 1.02, H3, OCHRE, True, 6 * math.sin(t * 2), CORAL, CORALD, SK3, (-20, mix(60, 24, w)))
            crown(p, 27, mix(75, 47, w), 1.0, H2, BLUE, False, -5 * math.sin(t * 2.2), BLUE, BLUED, SK2, (21, mix(60, 24, w)))
    sunlight(f, 1.)


# --- closer things ------------------------------------------------------------------------
def plate(p, x, y, w):
    for d, c in ((-1.0, '#a9d5c1'), (0, '#eefaf4')):
        p.disc(x, y + d, w, c, squash=.13)
    p.disc(x, y + .5, w * .74, '#d3ece0', squash=.12)


def piece(p, x, y, w, h, tilt=0., key=0., t=0., top=None):
    """One slice from the side: its cut face, frosting at the back."""
    with p.at(x, y, tilt):
        X = lambda u: -w / 2 + w * u
        p.poly([(X(0) + 1, -.6), (X(1) + 2.4, -.6), (X(1) + 2.4, h - .6), (X(0) + 1, h - .6)], '#5a2a3a', .25)
        r = np.random.default_rng(6)
        for y0, y1, c, d in ((0, .30, SPONGED, SPONGE), (.30, .46, '#f4dcc8', WHITE_), (.46, .72, '#d79a4a', '#f6cf86'), (.72, .90, '#f4dcc8', WHITE_)):
            q = [(X(0), h * y0), (X(1), h * y0), (X(1), h * y1), (X(0), h * y1)]
            dab(p, q, d, two(c, d), int(w * (y1 - y0) * 20), 1.3, .1, 5, .5)
        for k in range(int(w / 6)):
            berry(p, X(.09 + .82 * k / max(1, int(w / 6) - 1)), h * (.38 if k % 2 else .81), h * .072, 30 * (r.random() - .5))
        dab(p, [(X(1) - 2.6, 0), (X(1) + .8, 0), (X(1) + .8, h), (X(1) - 2.6, h)], '#ffdbe1', two(PINK, WHITE_), 60, 1.4, 1.5, 8)
        dab(p, curve([(X(0) - .4, h * .90), (X(.5), h * .885), (X(1) + 1, h * .9), (X(1) + 1, h + 1), (X(.5), h + .6), (X(0) - .4, h + .9)], 6), '#ffe0e5', two(PINK, WHITE_), 80, 1.6, .05, 9)
        if key > 0:
            keyed(p, X(.42), h * .50, h * .23, key, t)
        if top is not None:
            for n in range(top):
                berry(p, X(.24 + n * .26), h + 3.8, 4.4, 10 * (n - 1), True)


def keyed(p, x, y, s, k, t):
    """A house key baked into the crumb."""
    p.lamp(x + s * .8, y, s * 4.2, '#ffd34a', .55 * k)
    for d, c in ((.10, '#8a5a10'), (0, '#ffc938')):
        with p.at(x + s * d, y - s * d * 1.4, 0, s):
            p.disc(-.55, 0, .98, None, edge=c, ew=.44)
            p.box(.35, -.20, 3.1, .20, c, r=.1)
            for a, h in ((2.1, .75), (2.55, .55), (2.95, .8)):
                p.box(a - .14, -h, a + .14, 0, c)
    with p.at(x, y, 0, s):
        p.line([(.5, .10), (2.9, .10)], '#fff3b8', .10)
        a = np.linspace(1.6, 3.4, 12)
        p.line([(-.55 + .98 * math.cos(v), .98 * math.sin(v)) for v in a], '#fff3b8', .13)
        q = 2.6 * ((t * .6) % 1) - .2
        if 0 < q < 2.6:
            for v in range(4):
                b = v * math.pi / 2
                p.line([(q, .1), (q + .5 * math.cos(b), .1 + .5 * math.sin(b))], WHITE_, .10)


def helper(f, i, t):
    """The kid who clears the table, and a hand that finds one more strawberry."""
    a, b = f.q[i]
    half = cue(f.q, i, 1)
    u = ss((t - a + .1) / 2.4)
    f.view(mix(-6, 4, u), mix(24, 21, u), mix(11.4, 12.4, u))
    scene(f)
    with f.world() as p:
        bust(p, -23, 35 + .4 * math.sin(t * 3), 1.32, tilt=4, t=t, **{**YOU, 'top': '#4fae7c', 'dark': '#2c7a55', 'hat': None, 'hair': H1, 'skin': SK1})
    f.art(cloth())
    with f.world() as p:
        for k in range(9):                                                        # the stack of plates he carries
            y = -3 + k * 2.1 + .3 * math.sin(t * 6 + k)
            p.disc(-26 + .4 * math.sin(k * 2 + t * 3), y - .7, 15, '#8fc4ae', squash=.10)
            p.disc(-26 + .4 * math.sin(k * 2 + t * 3), y, 15, '#eefaf4' if k % 2 else MINT, squash=.10)
        for e in (-1, 1):
            limb(p, [(-23 + e * 16, 30), (-23 + e * 21, 14), (-26 + e * 13, 2)], 7, '#4fae7c', '#2c7a55', SK1, sleeve=.5)
        plate(p, 22, -9, 26)
        piece(p, 22, -8, 32, 27, 0, 0, t, top=1)
        go = ss((t - half + .15) / .45)
        x, y = mix(44, 26, go), mix(62, 28.5, go)
        if t > half + .32:                                                        # it has landed, the hand goes away
            berry(p, 27.5, 22.6, 4.6, 8, True)
            back = ss((t - half - .42) / .5)
            x, y = mix(26, 42, back), mix(28.5, 62, back)
        else:
            berry(p, x + 1.5, y - 5.4, 4.6, 8, True)
        limb(p, [(74, y + 42), (54, y + 26), (x + 8, y + 8), (x + 3, y + .5)], 9, MOM['top'], MOM['dark'], MOM['skin'], sleeve=.66)
        for d in (-2.6, .4, 3.2):
            p.line([(x + 3 + d * .8, y + 1), (x + 1.4 + d, y - 4.4)], SK1, 2.5)
    sunlight(f)
    title(f, i, [('ONE MORE', '#fff6e6')], 330, 230, delay=half - a + .30)


def oldest(f, i, t):
    a, b = f.q[i]
    half = cue(f.q, i, 1)
    u, v = ss((t - a + .1) / 1.4), ss((t - half + .1) / .6)
    f.view(mix(4, -2, u), mix(24, 20, u), mix(10.6, 12.0, u) + .5 * v)
    scene(f, .25 * v)
    with f.world() as p:
        gate(p, -36, 6, ss((t - half) / .8), t)
        bust(p, 27, 41 + .3 * math.sin(t * 2), 1.36, tilt=-5, t=t, **{**SIB, 'top': OCHRE, 'dark': OCHRED, 'hair': H2, 'style': 'long', 'skin': SK2, 'hat': None})
    f.art(cloth())
    with f.world() as p:
        plate(p, -4, -9, 40)
        piece(p, -6, -8, 52, 33, 0, .35 + .65 * v, t)
        limb(p, [(43, 30), (47, 14), (mix(38, 28, v), mix(4, 9, v)), (mix(30, 16.5, v), mix(2, 9.5, v))], 8, OCHRE, OCHRED, SK2, sleeve=.52)
    sunlight(f, 1, .2 * v)
    title(f, i, [('FREEDOM', '#ffe07a')], 330, 250, delay=half - a + .15)


def gate(p, x, y, k, t):
    """A garden gate at the end of the path. It opens."""
    p.poly(curve([(x - 6, y), (x + 8, y), (x + 40, -20), (x - 40, -20)], 6), '#e8d6a4', .85)
    p.lamp(x + 1, y + 16, 30, '#fff0b0', .75 * k)
    for e in range(-4, 6):
        if e in (0, 1):
            continue
        q = x + e * 7.4 - 3
        p.poly([(q, y - 2), (q + 4.6, y - 2), (q + 4.6, y + 20), (q + 2.3, y + 23.6), (q, y + 20)], '#fff6e6')
        p.poly([(q + 3, y - 2), (q + 4.6, y - 2), (q + 4.6, y + 20), (q + 3, y + 22)], '#cfc0ae')
    for h in (4, 14):
        p.box(x - 40, y + h, x - 3.4, y + h + 2, '#f0e2cf')
        p.box(x + 11, y + h, x + 50, y + h + 2, '#f0e2cf')
    c = math.cos(math.radians(74 * k))
    for e in range(3):
        q0, q1 = x - 3 + 14 * c * e / 3, x - 3 + 14 * c * (e + .8) / 3
        p.poly([(q0, y - 1 - 2 * k * e / 3), (q1, y - 1 - 2 * k * e / 3), (q1, y + 22), (q0, y + 22)], '#ffffff' if e % 2 else '#f4e6d2')
    p.line([(x - 3, y + 5), (x - 3 + 14 * c, y + 17)], '#e0cdb4', 1.6)


def many(f, i, t):
    """Twelve families. Most lean one way, some do not lean, one leans the other way."""
    a, b = f.q[i]
    half = cue(f.q, i, 1)
    v = ss((t - half + .1) / .7)
    f.view(mix(0, 18.5, v), mix(16, 2.0, v), mix(9.6, 17.5, v))
    f.sky([(-120, '#ffeadb'), (120, '#ffe0cc')])
    with f.world() as p:
        for k in range(-6, 7):
            if k % 2 == 0:
                p.box(k * 9.6, -100, (k + 1) * 9.6, 110, '#ff8f73', .28)
    kinds = (1, 1, .55, 1, 0, 1, .55, 1, -1, 1, 0, 1)
    for n, k in enumerate(kinds):
        x, y = -34 + (n % 3) * 34, 49 - (n // 3) * 25
        on = eo((t - a + .12 - .045 * n) / .3)
        if on <= 0:
            continue
        s = .40 * (.5 + .5 * on)
        with f.world() as p:
            p.disc(x, y - 1.6, 16.5, '#5a2a3a', .18, squash=.13)
            p.disc(x, y - .6, 16.2, '#eefaf4', squash=.12)
        f.art(cake(float(k), 9), x, y, 1.2 * math.sin(t * 2 + n), s)
        with f.world() as p:
            for e in (-6, 0, 6):
                p.box(x + e - .45, y + 17, x + e + .45, y + 21, (CORAL, BLUE, OCHRE)[int(e / 6) + 1])
                p.disc(x + e, y + 22.3, .8, '#ffb52e', squash=1.5)
    if v < 1:
        title(f, i, [('A PATTERN', '#ffffff')], 300, 220, fade=1 - v)
    sunlight(f, .8)


def cue(q, i, n):
    w = [len(x.replace('*', '')) + 3 for x in LINES[i][0].split('|')]
    return q[i][0] + (q[i][1] - q[i][0]) * sum(w[:n]) / sum(w)


def title(f, i, rows, y, size, delay=.05, until=None, gap=1.06, fade=1.):
    """Letters like piped icing: a thick soft edge in dark green, a pink second coat."""
    if f.clean:
        return
    t0, j = f.q[i][0] + delay, i if until is None else until
    t1 = f.q[j + 1][0] - .06 if j + 1 < len(f.q) else f.total + 1
    a = (1 if t0 < .1 else ss((f.t - t0) / .16)) * (1 - ss((f.t - t1 + .12) / .12)) * fade
    if a <= 0:
        return
    s, c = f.s, f.s.c
    for k, (text, colour) in enumerate(rows):
        n = min(size, size * 950 / s.width(text, size)) * (.9 + .1 * a)
        yy = y + k * size * gap
        c.push_group()
        s.text(text, 540, yy + n * .055, n, col('#12382c')[:3], 1, outline=.17, shadow=False)
        s.text(text, 540, yy, n, col('#12382c')[:3], 1, outline=.13, shadow=False)
        s.text(text, 540, yy + n * .018, n, col(PINKD if colour != '#ffe07a' else OCHRED)[:3], 1, outline=0, shadow=False)
        s.text(text, 540, yy - n * .012, n, col(colour)[:3], 1, outline=0, shadow=False)
        c.pop_group_to_source()
        c.paint_with_alpha(a)


HOME = (0., 26.6, 10.9)


def draw(f):
    i, t, q = f.i, f.t, f.q
    if i in (2, 3):
        above(f, i, t)
        if i == 2:
            title(f, 2, [('19,469 PEOPLE', '#ffffff')], 330, 230, delay=.25)
        else:
            title(f, 3, [('A LITTLE MORE', '#fff6e6')], 265, 200, delay=cue(q, 3, 1) - q[3][0])
    elif i == 5:
        helper(f, i, t)
    elif i == 6:
        oldest(f, i, t)
    elif i == 7:
        many(f, i, t)
    elif i in (0, 1):
        mid = cue(q, 1, 1)
        a, b = q[1][0], q[1][1]
        cx, cy, z = f.track([(0, HOME), ((0, cue(q, 0, 1) - q[0][0] - .1), (0, 25.5, 11.6)), ((1, -.05), (-14, 47, 17)), ((1, .75), (14, 47, 17)), ((1, mid - a - .2), (-17, 20, 20.5)), ((1, mid - a + .75), (17, 20, 20.5))], .75)
        f.view(cx, cy, z)
        scene(f)
        family(f, 1, flames=1)
        smile(f, cl(t / .4 + .5) if i == 0 else ss((t - mid) / .4), i, 0)
        sunlight(f)
        if i == 0:
            title(f, 0, [('NO FAVORITES?', '#fff6e6')], 345, 260, delay=-9)
    elif i == 4:
        half = cue(q, 4, 1)
        k = ss((t - half + .1) / .6)
        cx, cy, z = f.track([(4, (0, 38, 15.0)), ((4, half - q[4][0] - .1), (0, 30, 11.4))], .9)
        f.view(cx, cy, z)
        scene(f)
        t_ = f.t
        with f.world() as p:
            u = ss((t - q[4][0] - .05) / .4)
            bust(p, 0, 53.5, 1.02, tilt=-4 * u, t=t_, **MOM)
            bust(p, -37, 40, .92, tilt=6, nod=.9 * k + .06 * math.sin(t * 9) * k, t=t_, **SIB)
            bust(p, 37, 40, .92, tilt=-6, nod=.9 * k + .06 * math.sin(t * 8 + 1) * k, t=t_, **YOU)
            limb(p, [(-11, 51), (-21, 40), (-15, 34), (-8, 38)], 6.6, MOM['top'], MOM['dark'], SK1)
            limb(p, [(11, 51), (23, 46), (24, 55), (mix(16, 20, u), mix(54, 69, u))], 6.6, MOM['top'], MOM['dark'], SK1, sleeve=.55)
            for d in (-2.4, -.8, .8, 2.4):                                        # an open hand: yes, me
                x, y = mix(16, 20, u), mix(54, 69, u)
                p.line([(x + d, y + 2), (x + d * 1.5, y + 7.4)], SK1, 1.7)
        f.art(cloth())
        f.art(stand())
        f.art(cake())
        with f.world() as p:
            candles(p, t, lit=1 - k)
            for e, c, d, s in ((-1, CORAL, CORALD, SK3), (1, BLUE, BLUED, SK2)):
                bob = 3.2 * abs(math.sin(t * 7 + e)) * k
                plate(p, e * 41, -6, 13)
                piece(p, e * 41, -5.4, 11, 8, 0)
                limb(p, [(e * 47, 26), (e * 50, 12), (e * 42, 6 + bob)], 5.6, c, d, s, sleeve=.5)
                p.line([(e * 42, 6 + bob), (e * 39, 14 + bob * 1.3)], '#dfe7ee', 1.3)
        sunlight(f)
        title(f, 4, [('SHE KNEW', '#fff6e6')], 330, 240, delay=.35, until=None, fade=1 - k)
        title(f, 4, [('THEY DIDN\'T', '#fff6e6')], 330, 240, delay=half - q[4][0] + .1)
    else:
        half = cue(q, 8, 1)
        fall = cl((t - q[8][0] - .45) / .7)
        k = ss((t - half + .1) / .7)
        end = ss((t - f.total + .75) / .55)
        warm = ss((t - q[9][0] + .3) / .9) * (1 - end)
        cx, cy, z = f.track([(8, (0, 28, 11.6)), ((8, half - q[8][0] - .1), (13, 31, 13.6)), ((9, .1), (15, 33, 14.4)), ((9, q[9][1] - q[9][0] - .35), HOME)], .85)
        f.view(cx, cy, z)
        scene(f, warm)
        sit = ss((t - q[9][0] + .25) / .7) * (1 - end)
        with f.world() as p:
            m = mix(0, 11, sit)
            bust(p, m, 53.5 - 4 * sit, 1.02, tilt=-7 * sit * 1. + .7 * math.sin(t * 1.5), t=t, **MOM)
            bust(p, -37, 42, .92, tilt=3, t=t, **SIB)
            bust(p, 37 - 2 * sit, 42, .92, tilt=-5 + 14 * sit, t=t, **YOU)
            for e in (-1, 1):
                u = max(1 - k, end)
                if e > 0:
                    u = max(u, sit)
                limb(p, [(m + e * 11, 51.5 - 4 * sit), (m * .4 + e * mix(17, 24, u), mix(40, 50.5, u)), (e * mix(16, 38, u), mix(32, 46, u)), (e * mix(14, 45, u), mix(30, 35.5, u))], 6.6, MOM['top'], MOM['dark'], SK1)
        f.art(cloth())
        f.art(stand())
        f.art(cake())
        with f.world() as p:
            candles(p, t)
            if i == 8 and fall < 1:                                               # first and second prize, until the pins let go
                for e, n in ((-1, '1'), (1, '2')):
                    tone = OCHRE if n == '1' else '#a9b7c9'
                    with p.at(e * 40.6, 28 - 75 * fall * fall, 220 * fall * e, 1.3):
                        for d in (-1.2, 1.2):
                            p.line([(d, -2), (d * 2, -8)], mix_hex(tone, '#5a2a3a', .25), 2.0, round_=False)
                        for j in range(12):
                            p.disc(3.1 * math.cos(j * .5236), 3.1 * math.sin(j * .5236), 1.2, tone)
                        p.disc(0, 0, 3.0, WHITE_)
                        word(p, n, 0, 0, 4.8, '#5a2a3a')
            u = k * (1 - end)
            if u > 0:                                                             # you hold out your plate
                x, y = mix(50, 27, u), mix(6, 33, u)
                limb(p, [(47, 27), (52, 15), (x + 14, y - 3)], 5.8, BLUE, BLUED, SK2, sleeve=.5)
                plate(p, x, y, 13)
                piece(p, x, y + .6, 14, 10)
        smile(f, max(end, 1 - k), i, 0)
        sunlight(f, 1, .8 * warm)
        if i == 8:
            title(f, 8, [('NO RANKING', '#fff6e6')], 335, 230, delay=.35, fade=1 - k)
        else:
            title(f, 9, [('JUST US', '#ffe07a')], 262, 200, delay=.12, fade=1 - cl(end * 3))
            title(f, 9, [('NO FAVORITES?', '#fff6e6')], 345, 260, delay=-9, fade=cl(end * 3 - 2))


def cover(f):
    f.view(0, 28.0, 11.6, 1180)
    scene(f)
    family(f, 1, flames=1)
    smile(f, 1.3, 0, 0)
    sunlight(f)
    title(f, 0, [('THEY GOT', '#fff6e6'), ('MORE', '#ffe07a')], 372, 212, delay=-9, gap=1.0)


# --- sound ------------------------------------------------------------------------------
def sound(m):
    m.score('lounge', energy=0.)
    b = m.seconds / round(m.seconds / 1.32)                                       # a small waltz for plucked strings and celesta, a little out of tune
    chords = ((53, 60, 65, 69), (48, 58, 64, 67), (50, 57, 62, 65), (46, 58, 62, 65), (53, 60, 65, 69), (55, 58, 62, 67), (48, 58, 64, 70), (53, 60, 65, 69))
    tune = ((81, 0, 77), (79, 0, 76), (77, 81, 0), (74, 0, 77), (84, 0, 81), (82, 79, 0), (76, 0, 79), (77, 0, 0))
    bars = round(m.seconds / b)
    for n in range(bars):
        ch, t0 = chords[n % 8], n * b
        m.put(m.music, m.note('harp', ch[0] - 0, 1.2), t0, .22, -.2)
        for j in (1, 2):
            for v in ch[1:]:
                m.put(m.music, m.note('marimba', v, .4), t0 + j * b / 3, .10, .2)
        for j, v in enumerate(tune[n % 8]):
            if v:
                m.put(m.music, m.note('box', v - 12, .9), t0 + j * b / 3, .11, .35)
                if n % 4 == 3:                                                    # the wrong neighbour note: something is not fair here
                    m.put(m.music, m.note('box', v - 11, .7), t0 + j * b / 3 + .02, .05, -.35)
    r = np.random.default_rng(2)
    for k in range(int(m.seconds / .9)):                                          # birds
        t0 = k * .9 + .5 * r.random()
        for j in range(2 + int(3 * r.random())):
            m.fx(m.ping(98 + int(5 * r.random()), .12), t0 + j * .09, .035, 1.6 * r.random() - .8)
    m.fx(m.crowd(2.4), 0, .16)
    m.fx(m.horn(.5, 392), .02, .30, .4)                                           # a party blower
    c = [cue(m.q, i, 1) for i in range(len(m.q))]
    m.fx(m.boom(1.2, 60), c[0] + .02, .55)
    m.fx(m.ping(67, 1.2), c[0] + .02, .35)
    m.fx(m.whoosh(.6, 300, 2600), m.at(1) - .1, .35, -.3)
    m.fx(m.whoosh(.7, 200, 1800, False), c[1] - .2, .35, .3)
    for k in range(4):
        m.fx(m.knock(140 - 18 * k), c[1] + .3 + k * .22, .35, k * .4 - .6)
    d = m.q[2][1] - m.q[2][0]
    for k in range(70):                                                           # sprinkles
        m.fx(m.tick(2600 + 900 * r.random()), m.at(2) + d * .85 * (k / 70) ** .8, .13, 1.6 * r.random() - .8)
    m.fx(m.whoosh(.4, 900, 6000), m.at(3) - .05, .35)
    m.fx(m.knock(110), m.at(3) + .36, .7)
    m.fx(m.ping(79, .9), c[3] + .05, .35, -.4)
    m.fx(m.ping(83, .9), c[3] + .17, .30, -.4)
    m.fx(m.ping(64, 1.2), m.at(4) + .3, .4)
    for k in range(6):                                                            # forks on plates
        m.fx(m.clank(1500 + 130 * (k % 3)), c[4] + .05 + k * .24, .10, (-1) ** k * .6)
    for k in range(7):
        m.fx(m.clank(1100 + 60 * k), m.at(5) + .1 + k * .13, .07, -.5)
    m.fx(m.knock(230), c[5] + .30, .5, .4)
    m.fx(m.ping(88, .8), c[5] + .33, .35, .4)
    m.fx(m.whoosh(.9, 200, 2400), c[6] - .1, .35, -.5)
    for k, v in enumerate((77, 81, 84, 89)):
        m.fx(m.bell(1.6, 440 * 2 ** ((v - 69) / 12)), c[6] + .1 + k * .09, .20, .3)
    for k in range(12):
        m.fx(m.knock(190 + 14 * k), m.at(7) - .05 + k * .05, .26, (k % 3 - 1) * .6)
    m.fx(m.rush(1.4, 200, 900), c[7] - .1, .18)
    for e in (-1, 1):
        m.fx(m.ping(76 if e < 0 else 72, .5), m.at(8) + .45, .35, e * .6)
        m.fx(m.knock(160), m.at(8) + 1.02 + .05 * e, .4, e * .6)
    m.fx(m.whoosh(.5, 300, 1800), c[8] - .1, .25, .5)
    for k, v in enumerate((72, 76, 79)):
        m.fx(m.bell(1.8, 440 * 2 ** ((v - 69) / 12)), m.at(9) + .1 + k * .12, .20, .2)
