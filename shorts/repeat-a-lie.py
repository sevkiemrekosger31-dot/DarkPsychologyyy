"""A rotary press for beliefs, printed as a poster in black, off-white and one red. Units: the picture is 100 wide, its centre is (0, 0)."""
import functools
import math

import cv2
import numpy as np

from studio.cut import C, H, W, Art, cl, eo, mix, ss
from studio.mind import curve, figure, mix_hex

ID = 'repeat-a-lie'
TOPIC = 'Illusory truth effect'
KIND = 'why you do this'
OBJECT = 'a printing press for beliefs'
TITLE = 'Your Brain Goes Easy on a Lie It Has Heard Before'
ABOUT = ('The Pacific is the largest ocean, and you knew that. In a 2015 study, false statements that students demonstrably knew were false still scored a little higher when repeated: '
         '2.93 instead of 2.59 on a scale from 1 (definitely false) to 6 (definitely true). The shift is small, and so was the sample of 40. '
         'The authors call it knowledge neglect. The printing press is a picture, not anatomy.')
TAGS = ['Psychology', 'Illusory Truth Effect', 'Misinformation', 'Dark Psychology', 'Critical Thinking']
SOURCES = [
    ('Forty Duke students, a six-point scale, known falsehoods: 2.59 when new, 2.93 when repeated (Experiment 1)', 'https://www.apa.org/pubs/journals/features/xge-0000098.pdf'),
    ('The false sentence about the Atlantic is one of the statements used in the study', 'https://www.apa.org/pubs/journals/features/xge-0000098.pdf'),
    ('Repeated statements are easier to process and seem truer, even when people know better', 'https://pubmed.ncbi.nlm.nih.gov/26301795/'),
    ('The Pacific is the largest ocean basin, the Atlantic the second largest', 'https://oceanservice.noaa.gov/facts/biggestocean.html'),
]
LINES = [
    ("The Atlantic is the *biggest* ocean.|You know that's *wrong.*", None, .18),
    ('Good. Now hear it *again.*|The Atlantic is the biggest ocean.', None, .16),
    ('Feels like nothing?|*Look inside.*', None, .56),
    ('The first time, your brain does the *work.*|Word by word.', None, .16),
    ('The second time,|the type is *already set.*', None, .16),
    ('It just runs *smoother.*|And smooth feels a little like *true.*', None, .44),
    ('Forty Duke students graded statements|from one, false, to six, *true.*', None, .18),
    ('Falsehoods they knew were false|got a *2.59.*', None, .14),
    ('Seen *twice?*|*2.93.*', None, .24),
    ('A *small* nudge. Still on the false side.|But it *moved.*', None, .24),
    ('The ugly part? They *knew better.*|The press ran *anyway.*', None, .22),
    ('The fact checker was in the building.|Nobody *rang the bell.*', None, .28),
    ('Next time a claim feels familiar,|ask *where you heard it first.*', None, .16),
    ('*Familiar* is not a *source.*', None, .26),
    ('Now once more,|with the *lamp on:*', None, .06),
]
ENDING = .26

INK, PAP, RED = '#15110f', '#efe6d3', '#d9261c'
G1, G2, G3, G4 = '#cfc4af', '#a29784', '#6f665b', '#3b3531'
SENTENCE = ('THE ATLANTIC', 'IS THE BIGGEST', 'OCEAN')
BEAT = .5


def rgb(c):
    return tuple(int(c[k:k + 2], 16) / 255 for k in (1, 3, 5)) if isinstance(c, str) else c[:3]


def when(q, i, word_):
    """The second at which a word of line i is spoken, estimated from its place in the line."""
    said = lambda v: v.replace('2.59', 'two point five nine').replace('2.93', 'two point nine three').lower()
    text = said(LINES[i][0].replace('*', '').replace('|', ' '))
    a, b = q[i]
    return a + (b - a) * text.index(said(word_)) / len(text)


def word(p, text, x, y, size, colour, a=1., align='c', turn=0., fit=None, tall=1., mirror=False, squeeze=False):
    """Lettering inside the drawn world."""
    if a <= 0 or abs(tall) < .02:
        return
    c = p.c
    c.save()
    c.translate(x, y)
    c.rotate(math.radians(turn))
    c.scale(-1 if mirror else 1, -tall)
    c.select_font_face('Anton', C.FONT_SLANT_NORMAL, C.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)
    w = c.text_extents(text)[4]
    if fit and w > fit:
        if squeeze:                                          # narrower letters of the same height
            c.scale(fit / w, 1)
        else:
            c.set_font_size(size * fit / w)
            w = fit
    c.move_to(-w / 2 if align == 'c' else 0 if align == 'l' else -w, 0)
    c.text_path(text)
    c.set_source_rgba(*rgb(colour), a)
    c.fill()
    c.restore()


# --- paper, ink and dots --------------------------------------------------------------
def dots(k, step=13, angle=45):
    """Turn a grey picture (0..1, 1 = full ink) into printed dots."""
    y, x = np.mgrid[0:k.shape[0], 0:k.shape[1]].astype(np.float32)
    a = math.radians(angle)
    u, v = x * math.cos(a) + y * math.sin(a), -x * math.sin(a) + y * math.cos(a)
    screen = (np.cos(u * 2 * math.pi / step) + np.cos(v * 2 * math.pi / step)) / 4 + .5
    return np.clip((k - screen) * step * .55 + .5, 0, 1)


def _blend(a, b, k):
    a, b = (np.float32([c * 255 for c in rgb(v)[::-1]]) for v in (a, b))
    return (a + (b - a) * k[..., None]).clip(0, 255).astype(np.uint8)


@functools.lru_cache(None)
def plate(kind, cx=540, cy=700):
    """Full-screen poster grounds with rays and a printed shadow."""
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    far = np.hypot(x - cx, (y - cy) * .8)
    rays = (np.sin(np.arctan2(y - cy, x - cx) * 14) > 0).astype(np.float32)
    rays = cv2.GaussianBlur(rays, (0, 0), 1.)
    if kind == 'light':
        base = _blend(PAP, '#e0d4bd', rays)
        k = dots(np.clip((far - 520) / 1250, 0, .72))
        return _over(base, '#a29784', k * .75)
    if kind == 'red':
        base = _blend(RED, '#c21c14', rays)
        return _over(base, '#5a0c08', dots(np.clip((far - 420) / 1150, 0, .85)) * .85)
    if kind == 'dark':
        base = _blend('#1a1613', '#221d19', rays)
        return _over(base, '#6f665b', dots(np.clip(.42 - far / 1500, 0, .4)) * .55)
    if kind == 'black':
        return _over(np.full((H, W, 3), [int(c * 255) for c in rgb('#14100e')[::-1]], np.uint8), '#4a423b', dots(np.clip((y / H - .1) * .30, 0, .3), 11) * .45)


def _over(base, colour, k):
    c = np.float32([v * 255 for v in rgb(colour)[::-1]])
    return (base + (c - base) * k[..., None]).clip(0, 255).astype(np.uint8)


@functools.lru_cache(None)
def fibres():
    """Newsprint: grain and specks that darken the whole picture a little."""
    r = np.random.default_rng(7)
    a = 246 + cv2.GaussianBlur(r.normal(size=(H + 64, W + 64)).astype(np.float32), (0, 0), .8) * 13
    a += cv2.resize(r.normal(size=(60, 34)).astype(np.float32), (W + 64, H + 64), interpolation=cv2.INTER_CUBIC) * 3
    a = a.clip(200, 255).astype(np.uint8)
    for x, y, d, n in zip(r.integers(0, W, 260), r.integers(0, H, 260), r.random(260) * 6.3, r.integers(4, 20, 260)):
        cv2.line(a, (int(x), int(y)), (int(x + n * math.cos(d)), int(y + n * math.sin(d))), int(r.integers(205, 236)), 1, cv2.LINE_AA)
    return cv2.merge([a] * 3)


def ground(f, kind, cx=540, cy=700):
    f.img = plate(kind, cx, cy).copy()


def newsprint(f):
    """The last pass before the words: paper under everything, trembling like old film."""
    f._bake()
    n = int(f.t * 10)
    f.img = cv2.multiply(f.img, fibres()[n * 23 % 60:, n * 37 % 60:][:H, :W], scale=1 / 250)


def poster(f, text, x, y, size, colour, t0, t1, turn=0., align='c', band=None, fit=960):
    """Letters that hit the paper: hard in, hard out. band: a bar of colour behind them."""
    t = f.t
    if f.clean or not t0 <= t < t1:
        return
    s = 1 + 1.1 * (1 - cl((t - t0) / .09)) if t0 > 0 else 1.
    x_, c = f.s, f.s.c
    size = min(size, size * fit / max(1, x_.width(text, size)))
    c.save()
    c.translate(x, y)
    c.rotate(math.radians(-turn))
    c.scale(s, s)
    x_.font(size)
    w = c.text_extents(text)[4]
    left = -w / 2 if align == 'c' else 0 if align == 'l' else -w
    if band:
        c.set_source_rgba(*rgb(band), 1)
        for a, b in ((left - size * .20, -size * .98), (left + w + size * .26, -size * 1.04), (left + w + size * .18, size * .16), (left - size * .26, size * .13)):
            c.line_to(a, b)
        c.close_path()
        c.fill()
    c.move_to(left, 0)
    c.text_path(text)
    c.set_source_rgba(*rgb(colour), 1)
    c.fill()
    c.restore()


# --- machine parts ----------------------------------------------------------------------
STEEL = [(0, '#0b0908'), (.13, '#0b0908'), (.14, '#57504a'), (.24, '#57504a'), (.25, '#efe6d3'), (.31, '#efe6d3'), (.32, '#6f665b'), (.44, '#6f665b'), (.45, '#2a2522'), (.74, '#2a2522'), (.75, '#0f0c0b'), (1, '#0f0c0b')]


def roller(p, y, r, x0, x1, t, v, marks=9, wet=False, stops=STEEL):
    """A cylinder seen from the front, with hard poster bands of light and dashes that show how fast it turns."""
    p.box(x0, y - r, x1, y + r, p.shade(0, y + r, 0, y - r, stops))
    n = max(3, int(marks))
    for k in range(n):
        a = (v * t / r + 2 * math.pi * k / n) % (2 * math.pi)
        if math.cos(a) > .08:
            yy = y - r * math.sin(a)
            for j in range(9):
                x = mix(x0, x1, (j + .5 + .28 * (k % 3 - 1)) / 9)
                p.line([(x - 1.5, yy), (x + 1.5, yy)], '#efe6d3' if not wet else '#8f8576', .32 * math.cos(a) + .08, .55 * math.cos(a), round_=False)
    for x in (x0, x1):
        p.box(x - .7, y - r * 1.02, x + .7, y + r * 1.02, INK)


def gear(p, x, y, r, n, turn, fill=INK, edge=PAP, spokes=5, hole=True):
    pts = []
    for k in range(n):
        for d, q in ((-.27, .90), (-.17, 1.06), (.17, 1.06), (.27, .90)):
            u = 2 * math.pi * (k + d) / n + turn
            pts.append((x + r * q * math.cos(u), y + r * q * math.sin(u)))
    p.poly(pts, fill, edge=edge, ew=.28)
    if hole and spokes:
        for k in range(spokes):
            u, w = turn + 2 * math.pi * k / spokes, math.pi / spokes * .66
            q = [(x + r * .72 * math.cos(u + d), y + r * .72 * math.sin(u + d)) for d in np.linspace(-w, w, 9)]
            q += [(x + r * .32 * math.cos(u + d), y + r * .32 * math.sin(u + d)) for d in np.linspace(w * .7, -w * .7, 6)]
            p.poly(q, edge)
    p.disc(x, y, r * .20, edge)
    p.disc(x, y, r * .10, fill)


def drum(p, x, y, r, turn, spokes=6, face=INK, edge=PAP, rim_=.13, hub=RED):
    """A cylinder in section: a thick shell, spokes, a red hub."""
    p.disc(x, y, r, face)
    p.disc(x, y, r * (1 - rim_), edge)
    for k in range(spokes):
        u = turn + 2 * math.pi * k / spokes
        p.line([(x, y), (x + r * (1 - rim_) * math.cos(u), y + r * (1 - rim_) * math.sin(u))], face, r * .13, round_=False)
    p.disc(x, y, r * .28, face)
    p.disc(x, y, r * .15, hub)


def hatch(p, x0, y0, x1, y1, step=2.2):
    """A cut face: red with slanted lines, the draughtsman's sign for 'sliced here'."""
    p.box(x0, y0, x1, y1, RED)
    with p.clip([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]):
        for k in np.arange(x0 - (y1 - y0), x1, step):
            p.line([(k, y0), (k + (y1 - y0), y1)], '#7a120c', .42)
    p.box(x0, y0, x1, y1, None, edge=INK, ew=.4)


def printed(p, x, y, size, tone, a=1., fit=54, lead=1.12, tall=1., lines=SENTENCE, mirror=False):
    """The sentence, its first line at y."""
    for k, s in enumerate(lines):
        word(p, s, x, y - k * size * lead * tall, size, tone, a, fit=fit, tall=tall, mirror=mirror)


# --- the press from the front (lines 1, 2, 11, 15) -----------------------------------------
PY, PR, NIP = 7.0, 10.0, -3.0
LOOP = 33.0
INKERS = ((20.3, 3.2), (26.0, 2.6), (31.2, 2.8), (35.6, 1.9))


@functools.lru_cache(None)
def loft():
    """The hall behind the press: tall windows, a gallery with a desk nobody uses."""
    def paint(p):
        for x in (-52, -30, -8, 14, 36):
            p.box(x, 50, x + 17, 100, '#d9ccb5', edge=G2, ew=.8)
            for k in range(1, 3):
                p.line([(x + 17 * k / 3, 50), (x + 17 * k / 3, 100)], G2, .5)
            for y in np.arange(58, 100, 9):
                p.line([(x, y), (x + 17, y)], G2, .5)
        p.box(-60, 46.4, 60, 49.2, G3)
        for x in np.arange(-58, 60, 5):
            p.line([(x, 49.2), (x, 56)], G3, .5)
        p.line([(-60, 56), (60, 56)], G3, .9)
    return Art(-60, 44, 60, 101, 12, paint)


@functools.lru_cache(None)
def frame_():
    """The two side walls of the press, cut open in red, with the beam and the feet."""
    def paint(p):
        for s in (-1, 1):
            a, b = sorted((33 * s, 49 * s))
            wall_ = [(a, -98), (b, -98), (b, 38 if s > 0 else 40), (b - 2 * s if s > 0 else b, 45), (a, 45)] if s > 0 else [(a, -98), (b, -98), (b, 45), (a + 2, 45), (a, 38)]
            p.poly(wall_, INK)
            for y in np.arange(-88, 44, 6.6):                                                   # bolts
                p.disc(34.9 * s, y, .62, G2)
                p.disc(34.9 * s - .15, y + .15, .30, PAP)
            p.line([(33.4 * s, -98), (33.4 * s, 45)], G2, .35)
        p.box(37.4, -29, 48.4, 36, '#241f1b')                                                   # the window sawn into the right wall
        hatch(p, 36.2, -30.2, 38.0, 37.2, 1.7)
        hatch(p, 36.2, 35.6, 49, 37.4, 1.7)
        hatch(p, 36.2, -30.4, 49, -28.6, 1.7)
        p.box(-49, -29, -38, 36, '#241f1b')
        hatch(p, -38.4, -30.2, -36.6, 37.2, 1.7)
        hatch(p, -49, 35.6, -36.6, 37.4, 1.7)
        hatch(p, -49, -30.4, -36.6, -28.6, 1.7)
        p.box(-50, 40.5, 50, 47.4, INK)                                                         # the beam and its name
        p.line([(-50, 46.8), (50, 46.8)], G2, .4)
        p.box(-17, 41.0, 17, 46.9, RED, edge=PAP, ew=.5)
        word(p, 'THE DAILY ECHO', 0, 42.3, 4.4, PAP)
        for s in (-1, 1):
            for k in range(4):
                p.disc(s * (22 + 6.6 * k), 44, 1.2, G3)
                p.line([(s * (22 + 6.6 * k) - .8, 44.5), (s * (22 + 6.6 * k) + .8, 43.5)], INK, .3)
        p.box(-31, 36.8, 31, 40.5, G4)                                                          # the ink trough
        p.poly([(-30, 40.5), (30, 40.5), (27, 36.6), (-27, 36.6)], INK)
    return Art(-50, -98, 50, 48, 13, paint, grain=.02)


def feed(t):
    """The paper moves on by one whole sentence per second: a jerk, then a rest in which you can read it."""
    n = math.floor(t)
    return LOOP * (n + .965 * ss((t - n - .08) / .34) + .035 * (t - n)) + 26


def press(f, tones, go, turn=0., cross=0.):
    """go: length of paper that has run through; tones(n) is the ink of the n-th copy."""
    t = f.t
    f.art(frame_(), turn=turn)
    with f.world() as q, q.at(0, 0, turn) as p:
        for s in (-1, 1):                                                                       # gear train in the cut walls
            for y, r, n, v in ((7, 8.3, 22, 1), (20.6, 5.2, 14, -1.59), (29.6, 3.6, 10, 2.29), (-7.4, 5.9, 16, -1.40), (-20.4, 6.9, 18, 1.2)):
                with p.clip([(38.0 * s, -28.6), (49.9 * s, -28.6), (49.9 * s, 35.6), (38.0 * s, 35.6)]):
                    gear(p, 44.6 * s, y, r, n, s * v * go / 10, '#efe6d3', '#241f1b')
        for n, (y, r) in enumerate(INKERS):                                                       # the ink rollers slide sideways as they turn
            d = 1.3 * math.sin(t * 3.1 + n * 2) * (n % 2)
            roller(p, y, r, -31 + d, 31 + d, go, (-1) ** n, 7, wet=True)
        for k in range(5):                                                                        # ink runs out of the trough
            x = -24 + 12 * k + 2 * math.sin(k * 5)
            p.line([(x, 37.4), (x, 36.4 - .5 * math.sin(t * 4 + k))], '#0b0908', 1.5)
        roller(p, PY, PR, -31, 31, go, 1, 3, stops=[(0, '#0b0908'), (.10, '#0b0908'), (.11, G4), (.22, G4), (.23, G2), (.34, G2), (.35, '#8a8071'), (.52, '#8a8071'), (.53, '#57504a'), (.76, '#57504a'), (.77, '#1c1815'), (1, '#0f0c0b')])
        first = math.floor(go / LOOP)
        with p.clip([(-31, NIP), (31, NIP), (31, PY + PR), (-31, PY + PR)]):                       # raised type on the plate, in mirror writing
            for c in range(first - 1, first + 3):
                for k, s in enumerate(SENTENCE):
                    d = -(go - c * LOOP - (2 - k) * 9.6)                                                    # distance before the nip
                    a = d / PR
                    if .1 < a < math.pi - .1:
                        yy, tall = PY - PR * math.cos(a), math.sin(a)
                        word(p, s, .35, yy - 4.2 * tall - .35, 9.4, '#0b0908', 1, fit=55, tall=tall, mirror=True)
                        word(p, s, 0, yy - 4.2 * tall, 9.4, PAP, 1, fit=55, tall=tall, mirror=True)
        web = [(-30.5, NIP), (30.5, NIP), (30.5, -37), (-30.5, -37)]
        p.box(-31, NIP - .5, 32, -37, '#0b0908')
        p.poly(web, p.shade(0, NIP, 0, -37, [(0, '#8a7f6c'), (.05, '#d9ceb8'), (.14, '#f7f0df'), (.86, '#f7f0df'), (1, '#b3a892')]))
        with p.clip(web):
            for c in range(first - 2, first + 2):
                for k, s in enumerate(SENTENCE):
                    d = go - c * LOOP - (2 - k) * 9.6
                    word(p, s, 0, NIP - d - 4.2, 9.4, tones(c), fit=55)
                yy = NIP - (go - c * LOOP - 26.4)
                p.line([(-30, yy), (30, yy)], G2, .22, dash=[1, 1])
            for k in range(14):                                                                     # holes along both edges
                yy = NIP - ((go + k * 3) % 42)
                for s in (-1, 1):
                    p.disc(29.2 * s, yy, .42, '#57504a')
            if cross > 0:                                                                            # what you know: wrong
                for n, (a, b) in enumerate((((-27, -8), (27, -33)), ((26, -7), (-26, -34)))):
                    k = cl((cross - n * .5) * 2)
                    if k > 0:
                        e = (mix(a[0], b[0], k), mix(a[1], b[1], k))
                        for w, d, al in ((4.6, 0, .92), (1.0, 3.1, .8), (.7, -3.0, .8)):
                            p.line([(a[0], a[1] + d), (e[0], e[1] + d)], RED, w, al)
        p.box(-32, NIP - 1.0, 32, NIP + .4, '#0b0908')
        roller(p, -43, 8.2, -50, 50, go, 1, 3, stops=[(0, G4), (.08, G4), (.09, '#1c1815'), (1, '#0f0c0b')])          # the dark drum that the paper dives under
        big = [(-31, -51), (31, -51), (50.4, -98), (-50.4, -98)]                                         # and comes out towards you
        p.poly(big, p.shade(0, -51, 0, -92, [(0, '#8a7f6c'), (.12, '#d9ceb8'), (.4, '#f7f0df'), (1, '#f7f0df')]))
        with p.clip(big):
            for c in range(first - 4, first + 1):
                for k, s in enumerate(SENTENCE):
                    u = (go - c * LOOP - (2 - k) * 9.6 - 52) / 32
                    if -.2 < u < 1.5:
                        v = u * .62 + .38 * u * abs(u)
                        word(p, s, 0, -53 - 41 * v - 7 * (.8 + .4 * v), 9.4 * (1 + .52 * v), tones(c), fit=54 * (1 + .52 * v))
        p.line([(-31, -51), (-50.4, -98)], G2, .5)
        p.line([(31, -51), (50.4, -98)], G2, .5)
        p.box(-50, -51.6, 50, -50.6, '#0b0908')


def desk_above(f, on, turn=0., a=1.):
    """The checker's desk on the gallery, small: dark until somebody turns on its lamp."""
    with f.world() as q, q.at(0, 0, turn) as p:
        x, y, c = 27, 49.2, INK if on else G3
        if on:
            p.poly([(x - 9.8, y + 17.4), (x - 5.4, y + 15.4), (x - 1, y + 6.6), (x - 62, NIP - 2), (x - 78, 30)], p.shade(x - 7, y + 16, x - 60, 0, [(0, '#fff6d8', .95), (1, '#fff6d8', .10)]))
        p.box(x - 12, y + 5.6, x + 12, y + 6.9, c)
        for d in (-10.5, 9.5):
            p.box(x + d, y, x + d + 1.2, y + 5.6, c)
        p.line([(x + 6, y + 6.9), (x + 7.5, y + 13), (x - 2, y + 18), (x - 6, y + 17)], c, 1.0)
        p.poly([(x - 9.9, y + 17.6), (x - 5.4, y + 15.0), (x - 2.6, y + 18.4), (x - 5.8, y + 20.4)], RED if on else c)
        if on:
            p.disc(x - 7.4, y + 16.4, 1.5, '#fff6d8')
        for k in range(3):
            p.box(x - 1 + k * .5, y + 6.9 + k * 1.3, x + 4 + k * .3, y + 8.1 + k * 1.3, (c, G2, c)[k])


# --- the press from the side, sliced (lines 3 and 6) -------------------------------------------
TRAIN = (  # x, y, radius, direction
    (-6.2, 22.9, 4.0, -1), (6.2, 22.9, 4.0, -1), (0, 31.4, 6.5, 1), (-7.4, 38.9, 4.0, -1), (7.4, 38.9, 4.0, -1), (0, 46.3, 6.5, 1), (-8.2, 52.0, 3.5, -1), (-14.4, 56.2, 4.0, 1))


def section(f, speed=1., p=None):
    """Reel, ink train, plate and paper in section. The film of ink is drawn red so that you can follow it."""
    t, go = f.t, f.t * 20 * speed
    p.poly([(-30, -92), (-30, 30), (-24, 64), (28, 64), (34, 30), (34, -92)], INK)                       # body of the frame
    p.poly([(-26.6, -30), (-26.6, 29), (-21.2, 60.6), (25.2, 60.6), (30.6, 29), (30.6, -30)], '#e6dac3')
    for y in np.arange(-26, 60, 5.4):                                                                    # printed shade inside
        n = 13
        for k in range(n):
            x = -25 + k * 4.5 + (int(y * 10) % 2) * 2
            if -21.5 - (29 - y) * .17 < x < 26:
                p.disc(x, y, .45 + .010 * (60 - y), G1)
    hatch(p, -30, -32.5, 34, -29.4)
    hatch(p, -23.6, 60.6, 27.6, 63.6)
    for s, x in ((-1, -29.8), (1, 30.8)):
        hatch(p, x, -30, x + 3.0, 29)
    # paper: reel, guide, nip, out
    p.disc(-42, -14, 15.5, '#cfc4af', edge=INK, ew=.7)
    for k in range(1, 8):
        p.disc(-42, -14, 15.5 * (1 - k * .105), None, edge=G2, ew=.3)
    drum(p, -42, -14, 3.6, go / 15, 3)
    for k in range(3):
        u = -go / 15 + k * 2.1
        p.line([(-42 + 5 * math.cos(u), -14 + 5 * math.sin(u)), (-42 + 14 * math.cos(u), -14 + 14 * math.sin(u))], G2, .4)
    path = [(-42, 1.5), (-21, -3.4), (-18, -8), (0, -8.2), (19, -8), (23, -4.4), (60, 4)]
    p.line(path, INK, 1.9)
    p.line(path, '#fffaf0', 1.15)
    for k in range(9):                                                                                    # printed marks ride along after the nip
        d = (go + k * 7) % 63
        if d < 19:
            q = (d, -8.1)
        elif d < 24.3:
            u = (d - 19) / 5.3
            q = (mix(19, 23, u), mix(-8, -4.4, u))
        else:
            u = (d - 24.3) / 38.7
            q = (mix(23, 60, u), mix(-4.4, 4, u))
        p.line([(q[0] - 1.6, q[1] + .5), (q[0] + 1.6, q[1] + .6)], RED, .9, round_=False)
    for x, y in ((-19.6, -5.6), (20.8, -7.6)):
        drum(p, x, y, 2.7, go / 2.7, 3)
    # trough and train
    p.poly([(-29, 65), (-29, 54), (-19, 49.6), (-16.8, 51.8), (-17.4, 54.0), (-25.4, 57.4), (-25.4, 65)], INK)
    p.poly([(-26.2, 62.6 + .4 * math.sin(t * 5)), (-26.2, 57.0), (-18.6, 53.4), (-17.6, 57.4), (-18.4, 62.2 - .4 * math.sin(t * 5))], RED)
    for x, y, r, d in TRAIN[::-1]:
        p.disc(x, y, r + .62, RED)
        drum(p, x, y, r, d * go / r, 4 if r < 5 else 5)
    p.disc(0, 6, 14.9, RED)
    drum(p, 0, 6, 14, -go / 14, 6, rim_=.11)
    for k in range(38):                                                                                    # type stands out from the plate
        u = -go / 14 + 2 * math.pi * k / 38
        if k % 19 > 1:
            q = 14.0, 15.7
            p.line([(q[0] * math.cos(u), 6 + q[0] * math.sin(u)), (q[1] * math.cos(u), 6 + q[1] * math.sin(u))], INK, 1.25, round_=False)
    drum(p, 0, -21.6, 12.8, go / 12.8, 6, rim_=.11)


def operator(p, x, y, t, h=17, face=1, busy=1., top=INK, legs=G4, skin=PAP, hat=RED, arms=None, **kw):
    a = arms or ((12 + 22 * busy * math.sin(t * 6), 40 + 18 * busy * math.sin(t * 6 + 1)), (-60, -30))
    figure(p, x, y, h, top, legs, skin, INK, face, arms=a, hat=hat, **kw)


def inside(f):
    """The steel door splits, and there is the machine."""
    t = f.t
    k = eo((t - when(f.q, 2, 'look') + .34) / .44)
    f.view(mix(0, 1, k), mix(6, 2.5, k), mix(10.4, 12.2, ss(f.since(2) / 2.2)))
    ground(f, 'red', 540, 760)
    if k > 0:
        with f.world() as p:
            section(f, 1., p)
            p.box(36, 14.2, 60, 16, INK)                                                                     # a platform with the operator
            for x in np.arange(37, 60, 3):
                p.line([(x, 14.2), (x + 2, 11)], INK, .4)
            operator(p, 42.5, 16, t, 18, -1)
            p.box(-60, -34, 60, -92, INK)
            p.box(-60, -79.4, 60, -78, G3)
            for n, x in enumerate((-41, -20, 8, 30)):                                                          # bundles of the finished paper, ready to go out
                for j in range(6 + n % 2 * 2):
                    d = .7 * math.sin(j * 2.3 + n)
                    p.box(x + d, -78 + 2.5 * j, x + 17 + d, -75.9 + 2.5 * j, PAP if j % 2 else G1, edge=INK, ew=.3)
                p.box(x + 7.4, -78, x + 9.2, -62.9 + (n % 2) * 5, RED)
            for n in range(3):
                x = -58 + ((t * 13 + n * 45) % 130)
                operator(p, x, -78, t, 21, 1, step=.8 * math.sin(t * 8 + n), arms=((8, 6), (-6, -4)), top=G2, legs=G3, skin=PAP, hat=RED)
                p.box(x + 4.6, -70 + .3 * math.sin(t * 16), x + 14, -64.4 + .3 * math.sin(t * 16), PAP, edge=INK, ew=.4)
    if k < 1:
        with f.world() as p:
            for s in (-1, 1):
                d = s * 62 * k
                q = sorted((0, 60 * s))
                p.box(q[0] + d, -100, q[1] + d, 100, '#241f1b')
                p.box(q[0] + d + 1.4, -98, q[1] + d - 1.4, 98, None, edge=G4, ew=.8)
                with p.clip([(q[0] + d, -100), (q[1] + d, -100), (q[1] + d, 100), (q[0] + d, 100)]):
                    for y in np.arange(-96, 100, 7.2):
                        p.disc(d + s * 4, y, .9, G2)
                        p.disc(d + s * 47.5, y, .9, G2)
                    word(p, 'ECHO', d, 9, 47, PAP)
                    p.box(d - 60, 1, d + 60, 4, RED)
                    p.box(d - 60, 53, d + 60, 56, RED)
                    p.box(d + s * 7 - 1.4, -18, d + s * 7 + 1.4, -4, PAP, r=1.4)
                p.line([(d, -100), (d, 100)], '#0b0908', 1.2)


# --- setting the type by hand (line 4), and finding it set (line 5) -----------------------------
ROWS = (('THE ATLANTIC', 41), ('IS THE BIGGEST', 24.5), ('OCEAN', 8))


def block(p, ch, x, y, w, h, a=1., face=PAP, wet=0.):
    """One piece of type: a leaden block with its letter."""
    p.poly([(x + w, y), (x + w + 1.2, y + 1.0), (x + w + 1.2, y + h + 1.0), (x + 1.2, y + h + 1.0), (x, y + h), (x, y)], G4 if face == PAP else '#0b0908')
    p.box(x, y, x + w, y + h, p.shade(0, y + h, 0, y, [(0, face), (.5, face), (.501, mix_hex(face, G2, .35)), (1, mix_hex(face, G2, .35))]), edge=INK, ew=.35)
    word(p, ch, x + w / 2, y + h * .16, h * .86, INK if wet == 0 else RED, fit=w * .80, squeeze=True)


def slots(text):
    w, x, out = 6.3, 0, []
    for ch in text:
        out.append((ch, x))
        x += w if ch != ' ' else 3.0
    return [(ch, a - x / 2) for ch, a in out], w


def rack(p, dark=False):
    c, e = (INK, PAP) if not dark else ('#2a2522', G2)
    p.box(-49, 3, 49, 60, c)
    p.box(-46.4, 5.6, 46.4, 57.4, '#c2b69f' if not dark else '#3b3531', edge=e, ew=.4)
    for _, y in ROWS:
        p.box(-46.4, y - 2.0, 46.4, y, c)
        p.line([(-46.4, y - .2), (46.4, y - .2)], e, .3)
    for x in (-47.7, 47.7):
        for y in np.arange(7, 58, 6.2):
            p.disc(x, y, .55, G2)


def bench(p, dark=False):
    """The floor, and under it the cases with all the letters."""
    p.box(-60, -34, 60, -31.6, PAP if dark else INK)
    p.box(-60, -92, 60, -34, INK)
    p.box(-60, -52, 60, -51, G4)
    r = np.random.default_rng(3)
    for i in range(9):
        for j in range(4):
            x, y = -56 + i * 12.6, -91 + j * 9.6
            p.box(x, y, x + 11.6, y + 8.6, '#0b0908', edge=G4, ew=.4)
            for k in range(4):
                p.box(x + 1 + 2.5 * k, y + 1 + r.random(), x + 3.1 + 2.5 * k, y + 4 + 2 * r.random(), G3, edge='#0b0908', ew=.2)
            word(p, 'ETAOINSHRDLUATLANTICOCEANBIGGESTTHEIS'[(i * 4 + j) % 36], x + 9.6, y + 5.4, 2.6, G2)


def by_hand(f):
    t, (a, b) = f.t, f.q[3]
    f.view(mix(-6, 2, ss((t - a) / 3)), 2, mix(10.9, 11.5, ss((t - a) / 3)))
    ground(f, 'light', 540, 700)
    cells, w = slots(ROWS[0][0])
    step = (b - a + .1) / 9.0
    with f.world() as p:
        p.poly([(-60, 60), (60, 60), (60, 64), (-60, 64)], INK)                                          # the crane rail
        rack(p)
        n = -1
        for ch, x in cells:
            if ch == ' ':
                continue
            u = (t - a - .05 - n * step) / (step * .9)
            n += 1
            if u >= 1:
                block(p, ch, x, 41, w - .5, 14.4)
            elif u > 0:                                                                                      # the hook lowers it, crooked, slowly
                y = 41 + 16 * (1 - eo(u * 1.1)) + .5
                xx = x + 5 * (1 - eo(u))
                p.line([(xx + 2.9, 62), (xx + 2.9, y + 15)], INK, .5)
                p.box(xx + .4, 60.6, xx + 5.4, 63.4, RED)
                with p.at(xx + 2.9, y + 7, 9 * math.sin(u * 9) * (1 - u)):
                    block(p, ch, -2.9, -7, w - .5, 14.4, wet=1)
        for text, y in ROWS[1:]:                                                                            # the lines still to come, only outlines
            c2, _ = slots(text)
            for ch, x in c2:
                if ch != ' ':
                    p.box(x + .4, y + .4, x + w - 1, y + 12.6, None, edge=G2, ew=.3)
        p.box(-60, -18, 60, -16.4, INK)                                                                       # a plank with porters
        for x in np.arange(-44, 50, 22):
            p.line([(x, -18), (x, -34)], INK, .9)
            p.line([(x, -18), (x + 22, -34)], INK, .4)
            p.line([(x, 3), (x, -18)], INK, .7)
        letters = 'NTICISTHEBIGGEST'
        for k in range(5):                                                                                    # each letter is carried by somebody
            x = 58 - ((t * 11 + k * 25) % 125)
            s = math.sin(t * 9 + k * 2)
            operator(p, x, -16.4 + .3 * abs(s), t, 11.4, -1, step=s * .8, arms=((78, 88), (100, 92)), hat=None, top=(RED if k == 2 else G4), legs=INK, skin='#fff6e4')
            block(p, letters[k * 3 % 16], x - 2.6, -4.6 + .3 * abs(s), 4.6, 6.4)
        bench(p)
        for k in range(3):                                                                                    # and carts below
            x = -62 + ((t * 9 + k * 44) % 132)
            for d in (-4.6, 4.6):
                gear(p, x + d, -29.4, 2.2, 9, -t * 4, INK, PAP, 0, False)
            p.box(x - 7.6, -27.2, x + 7.6, -25.6, INK)
            for j in range(2):
                block(p, letters[(k * 5 + j * 2) % 16], x - 6.6 + j * 6.6, -25.6, 5.2, 6.4)
            operator(p, x - 12, -31.6, t, 13, 1, step=.8 * math.sin(t * 8 + k), arms=((8, 4), (-4, -2)), hat=INK, top=G4, legs=INK, skin='#fff6e4', lean=10)


def already_set(f):
    t, u = f.t, f.since(4)
    down = eo((t - when(f.q, 4, 'already') + .15) / .20)
    f.view(mix(3, 0, ss(u / 2)), 2, mix(12.4, 10.9, ss(u / .5)))
    if down > 0:
        f.shake(18 * max(0, 1 - (t - when(f.q, 4, 'already')) / .25))
    ground(f, 'dark', 540, 640)
    with f.world() as p:
        p.poly([(-60, 60), (60, 60), (60, 64), (-60, 64)], G4)
        rack(p, True)
        for text, y in ROWS:
            cells, w = slots(text)
            for ch, x in cells:
                if ch != ' ':
                    block(p, ch, x, y, w - .5, 13.4)
        for x in (-34, 0, 34):
            q = mix(66, 58.2, down)
            p.box(x - 7, q, x + 7, q + 3.4, RED, edge='#5a0c08', ew=.4)
            p.line([(x, q + 3.4), (x, 100)], G2, 2.2)
            p.line([(x - .5, q + 3.4), (x - .5, 100)], PAP, .5)
        p.box(-60, -18, 60, -16.4, G2)
        for x in np.arange(-44, 50, 22):
            p.line([(x, 3), (x, -18)], G4, .7)
            p.line([(x, -18), (x, -34)], G4, .9)
        nap = .5 * math.sin(t * 2)
        operator(p, -31, -15.2, t, 17, 1, sit=True, arms=((-50, -20), (-70, -40)), top=PAP, legs=G2, skin=G1, hat=RED, lean=-8 + nap)     # nobody carries anything now
        p.box(-37, -16.4, -26, -11.2, G3)
        operator(p, 1, -16.4, t, 17, -1, arms=((-125, -95), (-60, -80)), top=G1, legs=G3, skin=G1, hat=INK, lean=-12 + nap)
        operator(p, 30, -16.4, t, 17, 1, arms=((10 - 24 * down, 4 - 20 * down), (-80, -70)), top=PAP, legs=G2, skin=G1, hat=RED)
        p.box(37.2, -16.4, 41.4, -5.6, G3)
        p.disc(39.3, -4.8 - .7 * down, 1.9, RED)
        for k in range(3):                                                                                   # snoring
            v = (t * .5 + k / 3) % 1
            word(p, 'Z', -26 + 6 * v, -1 + 11 * v, 2.6 + 3.4 * v, PAP, 1 - v)
        for k, x in enumerate((-36, 6, 40)):                                                                    # the carts are parked, one porter snores against his
            for d in (-4.6, 4.6):
                gear(p, x + d, -29.4, 2.2, 9, .3 * k, G2, INK, 0, False)
            p.box(x - 7.6, -27.2, x + 7.6, -25.6, G2)
        operator(p, 17.4, -31.0, t, 14, 1, sit=True, arms=((-64, -30), (-80, -50)), top=G2, legs=G3, skin=G1, hat=RED, lean=-16 - nap)
        bench(p, True)


# --- the paper that gets darker (lines 6 and 13) -------------------------------------------------
PITCH = 62.0
TONES = ['#e2d7c2', '#c9bda7', '#a29784', '#6f665b', '#3b3531', '#15110f']


def heads(p, t, go, hot):
    """Six print heads over the running paper, each with its own ink train."""
    for k in range(6):
        x = k * PITCH
        p.line([(x, 17.8), (x, 80)], G4, 9, round_=False)
        p.line([(x - 3.5, 17.8), (x - 3.5, 80)], G2, .6, round_=False)
        p.disc(x, 30.4, 11.6, RED)
        drum(p, x, 30.4, 10.8, -go / 10.8, 6, rim_=.12, face='#0b0908')
        for j in range(24):
            u = -go / 10.8 + 2 * math.pi * j / 24
            p.line([(x + 10.8 * math.cos(u), 30.4 + 10.8 * math.sin(u)), (x + 12.4 * math.cos(u), 30.4 + 12.4 * math.sin(u))], PAP, 1.0, round_=False)
        for d, y, r in ((-8.6, 47.2, 5.2), (8.6, 47.2, 5.2), (0, 57.6, 6.4)):
            p.disc(x + d, y, r + .7, RED)
            drum(p, x + d, y, r, go / r * (1 if d else -1), 4, face='#0b0908')
        w = 4.6 + 3.0 * k                                                                                     # a dial: how easily it goes down
        p.poly([(x - 15, 70), (x + 15, 70), (x + 13, 78), (x - 13, 78)], '#0b0908', edge=G2, ew=.4)
        for j in range(6):
            p.box(x - 12 + 4.1 * j, 71.4, x - 8.8 + 4.1 * j, 76.4, RED if j <= k else G4)


def smoother(f):
    t, (a, b) = f.t, f.q[5]
    hit = when(f.q, 5, 'true') + .02
    u = cl((t - a) / (hit - a - .25))
    pan = PITCH * 5 * (.35 * u + .65 * u ** 1.8)                                                               # the camera gains speed: smoother and smoother
    tilt = 7
    close = eo((t - hit + .10) / .14)
    after = t - hit
    f.view(0, 0, mix(11.4, 12.6, close))
    if after > 0:
        f.shake(30 * max(0, 1 - after / .3))
    ground(f, 'black')
    go = t * 26
    with f.world() as q, q.at(0, 0, tilt) as p, p.at(-pan, 0) as p:
        heads(p, t, go, u)
        p.poly([(-80, -19.5), (PITCH * 6, -19.5), (PITCH * 6, 18.4), (-80, 18.4)], '#f7f0df')
        for k in range(-1, 6):
            x = (k + .0) * PITCH + 1
            tone = TONES[max(0, k)]
            for j, s in enumerate(('THE ATLANTIC IS', 'THE BIGGEST', 'OCEAN')):
                word(p, s, x, 6.6 - 11.2 * j, 10.6, tone, fit=52)
            p.line([(x + PITCH / 2, -19.5), (x + PITCH / 2, 18.4)], G2, .3, dash=[1.2, 1.2])
        for k in range(110):
            x = -80 + (k * 4.2 + (go % 4.2))
            for y in (-18.2, 17.2):
                p.disc(x, y, .5, INK)
        p.box(-80, -23, PITCH * 6, -19.5, G4)                                                                    # the table under it
        p.box(-80, -23.6, PITCH * 6, -22.8, G2)
        for k in range(26):
            x = -76 + k * 17
            drum(p, x, -27.6, 4.0, -go / 4, 3, face=G4, edge=G1, hub=INK)
        p.box(-80, -72, PITCH * 6, -31.6, '#0b0908')
        p.box(-80, -71.2, PITCH * 6, -70, G3)
        for k in range(14):                                                                                        # porters keep feeding ink underneath
            x = -70 + k * 31
            p.box(x + 9, -70, x + 18, -58, G4, edge=G2, ew=.4, r=1)
            p.box(x + 9, -65.4, x + 18, -64.4, G2)
            p.box(x + 9.6, -58.8, x + 17.4, -57.6, RED)
            operator(p, x, -70, t + k, 20, 1 if k % 2 else -1, .8, top=G3, legs=G4, skin=G2, hat=G3)
        if after > -.12:                                                                                            # and the stamp comes down
            x = PITCH * 5 + 1
            k = 1 if after > 0 else 1 - (-after / .12)
            if after > 0:
                with p.at(x + 4, -8.4, -13, .92):
                    p.box(-26, -9.6, 26, 9.6, '#f7f0df', .86, r=1.4)
                    for d, w in ((0, 1.8), (2.6, .6)):
                        p.box(-26 + d, -9.6 + d, 26 - d, 9.6 - d, None, edge=RED, ew=w, r=1.4)
                    word(p, 'TRUE', 0, -5.9, 15.6, RED)
            lift = cl((after - .05) / .16)
            if lift < 1:
                with p.at(x + 4 + 34 * lift, -8.4 + 50 * (1 - k) + 74 * lift, -13):
                    p.box(-27.4, -11, 27.4, 11, RED, edge='#5a0c08', ew=.8, r=1.6)
                    p.box(-24, -7.8, 24, 7.8, None, edge='#ff8a7a', ew=.6)
                    p.box(-5, 2, 5, 60, INK, edge=G2, ew=.4)


def backwards(f):
    """The same paper, run the other way, to the place where the sentence came from."""
    t, (a, b) = f.t, f.q[12]
    ask = when(f.q, 12, 'where')
    u = ss((t - a - .1) / (ask - a + .35))
    pan = mix(PITCH * 5, -92, u)
    end = ss((t - ask - .1) / .5)
    f.view(0, mix(0, 2, end), mix(11.2, 10.6, end))
    ground(f, 'light', 540, 760)
    go = -t * 40
    with f.world() as q, q.at(0, 0, -6) as p, p.at(-pan, 0) as p:
        for k in range(-1, 6):
            x = k * PITCH + 30
            p.box(x - 4, 18.4, x + 4, 90, INK)
            p.line([(x - 2.6, 18.4), (x - 2.6, 90)], G2, .5)
            drum(p, x, 27.2, 8.6, -go / 8.6, 5)
            drum(p, x, 42.6, 6.2, go / 6.2, 4)
        p.poly([(-92, -19.5), (PITCH * 7, -19.5), (PITCH * 7, 18.4), (-92, 18.4)], '#fffaf0', edge=INK, ew=.8)
        for k in range(-1, 7):
            for j, s in enumerate(('THE ATLANTIC IS', 'THE BIGGEST', 'OCEAN')):
                word(p, s, k * PITCH + 1, 6.6 - 11.2 * j, 10.6, TONES[int(cl(k, 0, 5))], 1 if k >= 0 else .6, fit=52)
        with p.at(PITCH * 5 + 4, -8.4, -13, .92):
            p.box(-26, -9.6, 26, 9.6, '#fffaf0', .86, r=1.4)
            p.box(-26, -9.6, 26, 9.6, None, edge=RED, ew=1.8, r=1.4)
            word(p, 'TRUE', 0, -5.9, 15.6, RED)
        for k in range(120):
            x = -90 + (k * 4.2 + (go % 4.2))
            for y in (-18.2, 17.2):
                p.disc(x, y, .5, INK)
        x, y, r = -92, -10, 28.6                                                                                     # the reel, with nothing in its core
        p.disc(x + 1.4, y - 1.4, r + 1, INK)
        p.disc(x, y, r, '#fffaf0', edge=INK, ew=1.0)
        for k in range(1, 9):
            p.disc(x, y, r * (1 - k * .062), None, edge=G2 if k % 2 else G3, ew=.45)
        for k in range(5):
            v = go / r + k * 1.26
            p.line([(x + r * .52 * math.cos(v), y + r * .52 * math.sin(v)), (x + r * .95 * math.cos(v), y + r * .95 * math.sin(v))], G3, .5)
        p.disc(x, y, r * .47, INK)
        beat = 1 + .06 * math.sin(t * 9)
        word(p, '?', x, y - 9.6 * beat, 26 * beat, RED, turn=6)
    with f.world() as p:
        p.box(-60, -34, 60, -92, INK)
        p.box(-60, -35.4, 60, -34, RED)
        for k in range(5):
            x = -66 + ((t * 26 + k * 28) % 140)
            p.line([(x - 5, -56 + math.sin(t * 11 + k)), (x + 22, -57 + math.sin(t * 11 + k + 1))], PAP, .7)
            operator(p, x, -72, t, 20, -1, step=.9 * math.sin(t * 11 + k), arms=((20, 60), (-140, -100)), top=G3, legs=G4, skin=G1, hat=RED if k == 2 else G3, lean=8)
        p.box(-60, -73, 60, -72, G3)


# --- forty students and a ruler (lines 7 to 10) ----------------------------------------------------
@functools.lru_cache(None)
def tribune():
    def paint(p):
        r = np.random.default_rng(4)
        for row in range(3, -1, -1):
            y = -2 + row * 12.7
            p.box(-60, y - 12.7, 60, y, ('#2a2522', '#332d29')[row % 2])
            p.box(-60, y - .8, 60, y, PAP if row % 2 == 0 else G2)
            for i in range(10):
                x = -45 + i * 10
                a, b, c = r.random(3)
                figure(p, x + a - .5, y, 15.6 + 1.6 * b, (PAP, G2, G1, G3)[int(c * 4)], G4 if c > .5 else G3, ('#fff6e4', '#a29784', '#cfc4af', '#6f665b')[int(b * 4)], '#0b0908', 1 if i % 2 else -1, arms=((-82, -76), (-70, 40)), long_hair=a > .55, dress=a > .8)
    return Art(-60, -17, 60, 60, 14, paint)


def ruler_tile(p, n, x, y, w, h, on, small=True):
    p.box(x + .8, y - .8, x + w, y + h - .8, '#0b0908')
    p.box(x, y, x + w - .8, y + h, RED if on else PAP, edge=INK, ew=.4)
    word(p, str(n), x + w / 2 - .4, y + h * .15, h * .90, PAP if on else INK)
    for k in range(5):
        p.line([(x + w * k / 5, y + h), (x + w * k / 5, y + h - (3.2 if k == 0 else 1.6))], INK if not on else PAP, .4)


def students(f):
    t, u = f.t, f.since(6)
    one, six = when(f.q, 6, 'one,'), when(f.q, 6, 'six')
    f.view(0, mix(6, 3, ss((t - one + .3) / .35)), mix(10.8, 11.0, ss(u / 3)))
    ground(f, 'black')
    f.art(tribune())
    with f.world() as p:
        r = np.random.default_rng(8)
        for row in range(4):                                                                                    # each holds up a grade
            for i in range(10):
                a, b, c = r.random(3)
                x, y = -45 + i * 10 + (1.2 if i % 2 else -.8), -2 + row * 12.7 + 6.6
                k = cl((u - .15 - .02 * i - .10 * row) / .12)
                if k > 0:
                    n = 1 + int(a * 6 + t * (1.4 + b)) % 6
                    with p.at(x, y + 1.6 * k + .5 * math.sin(t * 5 + 7 * c), 8 * math.sin(t * 3 + 9 * a), k):
                        p.box(-2.3, -2.6, 2.3, 2.6, PAP, edge=INK, ew=.4)
                        word(p, str(n), 0, -1.9, 4.6, RED if n == 6 else INK)
        at = 1 + 5 * ss((t - one) / max(.2, six - one)) if t > one else 0
        for n in range(1, 7):
            ruler_tile(p, n, -47.4 + (n - 1) * 15.9, -29.4, 15.9, 18.4, round(at) == n)
        if t > one:
            word(p, 'DEFINITELY FALSE', -47.2, -34.4, 4.8, RED if at < 2 else G2, align='l')
        if t > six - .1:
            word(p, 'DEFINITELY TRUE', 47.2, -34.4, 4.8, RED, align='r')
        p.box(-60, -92, 60, -50, '#0b0908')
        for k in range(12):                                                                                       # the front row, from behind
            x = -56 + k * 10.4
            d = .5 * math.sin(t * 2 + k * 1.7)
            p.poly(curve([(x - 6, -93), (x - 5, -72 + d), (x - 1.6, -68 + d), (x + 1.6, -68 + d), (x + 5, -72 + d), (x + 6, -93)], 6), (G4, '#2a2522', G3)[k % 3])
            p.disc(x, -62.6 + d, 4.0, (G3, G4, '#2a2522')[k % 3], squash=1.15)


def sheet_(p, x, y, w, turn=0., tone=INK, stamp=0.):
    with p.at(x, y, turn, w / 60):
        p.box(-29, -20, 32, 18, '#0b0908', .75)
        p.box(-30, -18.5, 30, 20, '#fffaf0', edge=INK, ew=.8)
        for j, s in enumerate(SENTENCE):
            word(p, s, 0, 7.2 - 11.6 * j, 10.8, tone, fit=54)


def gauge(f):
    """A tall ruler, a red pointer, and how often the sentence was seen."""
    i, t, q = f.i, f.t, f.q
    twice = i == 8
    hit = when(q, 8, '2.93')
    if not twice:
        go = when(q, 7, '2.59')
        u = eo((t - go + .30) / .36)
        v = mix(3.12 + .16 * math.sin(t * 9) + .07 * math.sin(t * 23), 2.59, u)
        f.view(-1.5, 14, mix(11.0, 11.6, ss(f.since(7) / 3)))
        ground(f, 'light', 640, 560)
    else:
        v = mix(2.59, 2.93, eo((t - hit + .02) / .12))
        f.view(-.5, 16, mix(13.4, 11.6, ss(f.since(8) / .25)))
        if t > hit:
            f.shake(22 * max(0, 1 - (t - hit) / .3))
        ground(f, 'red', 700, 640)
    Y = lambda n: 10 + (n - 2.59) * 44
    y = Y(v)
    with f.world() as p:
        p.box(-52, -100, -25, 110, INK, edge=PAP, ew=.5)                                                           # the ruler
        for k in range(18, 46):
            n = k / 10
            yy = Y(n)
            long_ = 12 if k % 10 == 0 else 8 if k % 5 == 0 else 5
            p.line([(-25, yy), (-25 - long_, yy)], PAP, .8 if k % 10 == 0 else .4, round_=False)
            if k % 10 == 0:
                word(p, str(k // 10), -41, yy - 4.6, 12, PAP)
        if not twice:
            k = eo((f.since(7) + .10) / .28)
            sheet_(p, 12, mix(110, 62, k), 66, -4 + 1.5 * math.sin(t * 2.4), INK)                                    # they know what it is
            w = when(q, 7, 'false')
            with p.at(12, 62, -4 + 1.5 * math.sin(t * 2.4)):
                g = cl((t - w + .06) / .16)
                if g > 0:
                    p.line([(-27, -15), (mix(-27, 29, g), mix(-15, 17, g))], RED, 4.2)
                if g >= 1:
                    g = cl((t - w - .10) / .14)
                    p.line([(-27, 17), (mix(-27, 29, g), mix(17, -15, g))], RED, 4.2)
        else:
            y0 = Y(2.59)
            sheet_(p, 9, 2.4, 40, 6 + math.sin(t * 2.4), G3)
            k = eo((f.since(8) + .02) / .22)
            sheet_(p, 25, mix(40, 1.6, k), 42, -5 + math.sin(t * 2.8), INK)
            p.box(-25, y0 - .45, -13, y0 + .45, INK)
            word(p, '2.59', -13.4, y0 - 6.6, 6.4, INK, align='r')
            if v > 2.6:
                hatch(p, -25, y0, -20.4, y - 4)
        p.poly([(-28, y), (-20, y + 5.2), (60, y + 5.2), (60, y - 5.2), (-20, y - 5.2)], RED if not twice else PAP)
        p.poly([(-28, y), (-20, y + 5.2), (-20, y - 5.2)], INK)
        word(p, 'SEEN TWICE' if twice else 'SEEN ONCE', 13, y - 3.4, 8.8, INK if twice else PAP)
        p.box(-60, -100, 60, -17.6, INK)
        p.box(-60, -17.6, 60, -16.6, RED if not twice else PAP)
        for row, (yy, h) in enumerate(((-57, 19), (-84, 22))):                                                          # graders at their desks below
            for k in range(8):
                x = -56 + 15 * k + 7 * row
                figure(p, x, yy, h, (G3, G2)[row], G4, G1, '#0b0908', 1, sit=True, arms=((-34 + 8 * math.sin(t * 7 + k), -6 + 12 * math.sin(t * 9 + 2 * k)), (-50, -20)))
                p.box(x + 3.4, yy + h * .44, x + 11.4, yy + h * .49, PAP)
                p.line([(x + 10.4, yy), (x + 10.4, yy + h * .44)], G2, .7)
            p.box(-60, yy - 1, 60, yy, G3)
    return f'{v:.2f}', y


def nudge(f):
    """The whole ruler: two marks close together, both under the middle."""
    t = f.t
    moved = when(f.q, 9, 'but it')
    k = ss((t - moved + .1) / .3)
    f.view(mix(0, 5, k), mix(18, 7, k), mix(10.6, 12.6, k))
    ground(f, 'light', 540, 900)
    Y = lambda n: -31 + (n - 1) * 17.2
    a, b = Y(2.59), Y(2.93)
    with f.world() as p:
        p.box(-60, Y(3.5), 60, 120, '#e6dac3')
        for x in np.arange(-130, 60, 4):                                                                                 # the true side, only hatched
            p.line([(x, Y(3.5)), (x + 80, Y(3.5) + 90)], G1, .4)
        word(p, 'TRUE', 9, Y(3.5) + 20, 41, '#d3c7b0', fit=76)
        p.box(-60, -100, 60, Y(3.5), INK)
        p.box(-60, Y(3.5) - .7, 60, Y(3.5) + .7, RED)
        word(p, 'TRUE SIDE', 46, Y(3.5) + 3.0, 8.4, INK, align='r')
        word(p, 'FALSE SIDE', 46, Y(3.5) - 9.6, 8.4, PAP, align='r')
        p.box(-47, Y(1) - 3, -33, Y(6) + 5, PAP, edge=INK, ew=.8)
        for n in range(1, 7):
            word(p, str(n), -42.6, Y(n) - 2.8, 7.6, INK)
            p.line([(-37, Y(n)), (-33, Y(n))], INK, .7, round_=False)
            for j in range(1, 5):
                if n < 6:
                    p.line([(-35, Y(n + j / 5)), (-33, Y(n + j / 5))], INK, .4, round_=False)
        p.box(-33, -34, -10, a, G4, edge=PAP, ew=.5)                                                                     # one low step
        p.box(-10, -34, 15, b, G3, edge=PAP, ew=.5)
        p.box(-33, a - .9, -10, a, PAP)
        p.box(-10, b - .9, 15, b, RED)
        word(p, '2.59', -21.5, a - 11, 8.4, PAP)
        word(p, '2.93', 2.5, b - 12.4, 8.4, PAP)
        g = ss((t - moved + .30) / .45)
        x = mix(-21, 2, g)
        y = mix(a, b, ss((g - .35) / .3)) + 1.4 * math.sin(math.pi * g)
        operator(p, x, y, t, 19, 1, 0, step=.9 * math.sin(g * math.pi * 3) if g < 1 else .06 * math.sin(t * 3), top=PAP if y + 12 < Y(3.5) else G3, legs=G1, skin='#fff6e4', hat=RED, arms=((-60 + 50 * math.sin(g * 9), -30), (-120, -90)))
        if t > moved:
            kk = eo((t - moved) / .18)
            p.box(-11.6, a, -8.4, mix(a, b, kk), RED)
            word(p, '+0.34', -21.8, a + 1.6 + 1.2 * kk, 8.6, RED, kk)
        p.box(-60, -100, 60, -34, '#0b0908')
        for k_ in range(9):
            for row, v in enumerate((-6, 4, -8, 5)):
                word(p, 'FALSE', -76 + 19 * k_ + (t * v) % 19, -56 - 11 * row, 6.4, '#2a2522' if row % 2 else G4)


# --- the switch that is wired to nothing (line 11) --------------------------------------------------------
def switch(f):
    t = f.t
    pull = when(f.q, 10, 'knew better')
    any_ = when(f.q, 10, 'the press')
    k = ss((t - pull + .12) / .26)
    late = t > any_ - .05
    f.view(8, 8.7, 9.0 + .3 * ss((t - any_) / .4))
    if late:
        f.shake(8 * (.4 + .6 * math.sin(t * 50) ** 2))
    ground(f, 'red', 340, 640)
    go = 22 * min(t, pull) + 5 * cl(t - pull, 0, any_ - pull) + 48 * max(0., t - any_)
    press(f, lambda n: INK, go)
    f.view(0, 0, 10.8)
    with f.world() as p:
        p.poly([(-4, -100), (100, -100), (100, 100), (14, 100)], '#0b0908', .93)                                          # a slanted black sheet for the switch
        p.line([(-4, -100), (14, 100)], PAP, 1.2)
        p.box(15, -30, 46, 50, G1, edge=PAP, ew=.8, r=1.5)                                                                # slate
        p.box(16.4, -28.6, 44.6, 48.6, G4, r=1.2)
        for x in (18.6, 42.4):
            for y in (-26, 46):
                p.disc(x, y, 1.1, G1)
        p.box(17.6, 34.6, 43.4, 45, RED, edge=PAP, ew=.5)
        word(p, 'KNOWING', 30.5, 40.4, 5.0, PAP, fit=23)
        word(p, 'BETTER', 30.5, 35.4, 5.0, PAP, fit=23)
        for x in (21.6, 39.4):                                                                                                 # jaws and hinges
            p.box(x - 2.4, 22, x + 2.4, 31, '#d9ccb5', edge='#0b0908', ew=.5)
            p.box(x - .9, 25, x + .9, 32, '#0b0908')
            p.box(x - 2.6, -7, x + 2.6, 1.6, '#d9ccb5', edge='#0b0908', ew=.5)
        a = mix(0, 1, k)                                                                                                   # 0 up and closed, 1 folded down
        tip = -2.6 + 30 * math.cos(math.pi * .86 * a)
        for x in (21.6, 39.4):
            p.line([(x, -2.6), (x, tip)], '#0b0908', 3.4, round_=False)
            p.line([(x, -2.6), (x, tip)], '#f7f0df', 2.2, round_=False)
            p.disc(x, -2.6, 1.7, RED)
        s = 1 + .35 * math.sin(math.pi * a)
        p.box(30.5 - 11.5 * s, tip - 2.1 * s, 30.5 + 11.5 * s, tip + 2.1 * s, '#0b0908', r=1)
        p.box(30.5 - 11 * s, tip - 1.6 * s, 30.5 + 11 * s, tip + 1.6 * s, RED, r=1)
        p.line([(30.5 - 6 * s, tip + .6 * s), (30.5 + 6 * s, tip + .6 * s)], '#ff8a7a', .5)
        if a >= 0:                                                                                                 # somebody hangs on the handle with all their weight
            y = tip - 22.6 - 1.6 * s
            sw = 5 * math.sin(t * 5) * (1 - a) + 1.5 * math.sin(t * 9) * a
            operator(p, 30.5, y, t, 20.5, -1, arms=((84, 90), (96, 90)), top=PAP, legs=G1, skin='#fff6e4', hat=RED, lean=sw, step=.3 * math.sin(t * 7))
        on = a < .5
        p.box(17.6, -26.8, 29.8, -20.6, PAP if on else '#1c1815', r=.6)
        word(p, 'ON', 23.7, -25.8, 5, INK if on else G3)
        p.box(31.2, -26.8, 43.4, -20.6, RED if not on else '#1c1815', r=.6)
        word(p, 'OFF', 37.3, -25.8, 5, PAP if not on else G3)
        for k_ in range(3):                                                                                                 # its cable ends in the air
            p.line(curve([(26 + 4 * k_, -30), (25 + 4 * k_, -52), (30 + 3 * k_, -66), (22 + 5 * k_, -80 + 2 * math.sin(t * 3 + k_))], 8, False), (PAP, RED, G2)[k_], .9)
            p.disc(22 + 5 * k_, -80 + 2 * math.sin(t * 3 + k_), .9, PAP)


# --- the checker nobody called (line 12) ---------------------------------------------------------------------
@functools.lru_cache(None)
def office():
    def paint(p):
        p.box(-60, -34, 60, 100, '#2a2522')
        p.box(-60, -34, 60, 14, '#221d19')
        for x in np.arange(-60, 60, 8):
            p.line([(x, -34), (x, 14)], '#3b3531', .6)
        p.box(-60, 14, 60, 15.4, '#57504a')
        p.box(-44, 26, 4, 78, '#0b0908')                                                                                     # window to the press hall
        p.box(-42, 28, 2, 76, '#cfc4af')
        p.box(26, 44, 47, 62, '#efe6d3', edge='#0b0908', ew=.8)                                                               # what the room is for
        word(p, 'FACT', 36.5, 53.8, 7.6, INK)
        word(p, 'CHECK', 36.5, 46.2, 7.0, INK)
        p.box(16, 30, 48, 31.4, '#6f665b')
        r = np.random.default_rng(6)
        x = 17
        while x < 46:
            w, h = 1.6 + 1.6 * r.random(), 7 + 4 * r.random()
            p.box(x, 31.4, x + w, 31.4 + h, ('#6f665b', '#a29784', '#3b3531', '#cfc4af')[r.integers(4)], edge='#0b0908', ew=.3)
            x += w + .15
        p.box(-60, -92, 60, -34, '#0b0908')
        for k in range(12):
            p.line([(-66 + 12 * k, -34), (-190 + 34.5 * k, -92)], '#2a2522', .7)
        p.box(-33, -10.4, 40, -7, '#6f665b')                                                                                     # the desk
        p.box(-33, -8.0, 40, -7, '#cfc4af')
        p.box(-30, -34, -8, -10.4, '#3b3531', edge='#0b0908', ew=.5)
        p.box(18, -34, 37, -10.4, '#3b3531', edge='#0b0908', ew=.5)
        for y in (-32, -25, -18):
            p.box(-28.4, y, -9.6, y + 6, '#2a2522', edge='#6f665b', ew=.35)
            p.box(-21, y + 2.4, -17, y + 3.4, '#a29784')
            p.box(19.6, y, 35.4, y + 6, '#2a2522', edge='#6f665b', ew=.35)
            p.box(25.6, y + 2.4, 29.4, y + 3.4, '#a29784')
        for k in range(4):
            p.box(22 + .6 * (k % 2), -7 + 2.2 * k, 37 - .8 * (k % 3), -5.0 + 2.2 * k, ('#cfc4af', '#a29784', '#6f665b', '#efe6d3')[k], edge='#0b0908', ew=.3)
        p.line([(-26, -7), (-28, 6), (-18, 13), (-14, 11)], '#6f665b', 1.2)                                                      # her lamp, off
        p.poly([(-17.8, 12.4), (-12.4, 14.4), (-7.6, 7.2), (-15.6, 4.6)], '#3b3531', edge='#a29784', ew=.5)
        p.box(-30, -7, -22, -5.8, '#6f665b')
    return Art(-60, -92, 60, 100, 12, paint, grain=.02)


def waiting(f):
    t, u = f.t, f.since(11)
    bell = when(f.q, 11, 'nobody')
    k = ss((t - bell + .1) / .30)
    cx, cy, z = mix(1.6, 27, k), mix(1, 27, k) - .8 * ss(u / 2), mix(11.6 + 1.1 * ss(u / 2.4), 21, k)
    f.view(cx, cy, z)
    f.img[:] = 0
    f.art(office())
    with f.world() as p:
        win_ = [(-42, 28), (2, 28), (2, 76), (-42, 76)]
        with p.clip(win_):                                                                                                         # the press goes on behind the glass
            gear(p, -34, 44, 17, 20, t * 1.6, G3, G1)
            gear(p, -6, 62, 13, 16, -t * 2.0, INK, G1)
            gear(p, -8, 32, 9, 12, t * 2.9, G2, G1)
            for j in range(4):
                y = 24 + ((t * 26 + j * 15) % 60)
                p.box(-24, y, -15, y + 9, '#fffaf0', edge=INK, ew=.4)
                for d in range(3):
                    p.line([(-22.4, y + 2.2 + 2.2 * d), (-16.6, y + 2.2 + 2.2 * d)], INK, .8, round_=False)
        for x in (-27.3, -12.6):
            p.line([(x, 28), (x, 76)], '#0b0908', 1.2)
        p.line([(-42, 52), (2, 52)], '#0b0908', 1.2)
        p.poly([(-42, 28), (2, 28), (44, -34), (-14, -34)], '#efe6d3', .10 + .02 * math.sin(t * 11))                               # its light falls into her dark room
        p.poly([(-14, -34), (44, -34), (78, -92), (6, -92)], '#efe6d3', .13 + .02 * math.sin(t * 11))
        for k in range(4):                                                                                                             # shadows of the running sheets cross the floor
            v = (t * .9 + k / 4) % 1
            x0, y0 = mix(8, 34, v), mix(-34, -96, v ** 1.3)
            p.poly([(x0, y0), (x0 + 12 + 5 * v, y0), (x0 + 16 + 8 * v, y0 - 5 - 4 * v), (x0 + 3 + 2 * v, y0 - 5 - 4 * v)], '#0b0908', .55)
        figure(p, 3, -34, 40, G2, G3, PAP, '#0b0908', -1, sit=True, long_hair=True, arms=((-52, 12 + 3 * math.sin(t * 7)), (-70, -10)), lean=2 + 1.2 * math.sin(t * 1.5))
        p.box(-3, -34, 11, -22, '#2a2522')
        p.disc(-12.5, -3.4, 3.4, None, edge=PAP, ew=.9)                                                                           # a magnifier, waiting
        p.line([(-10, -5.6), (-6.4, -6.6)], PAP, 1.3)
        bx, by = 24.5, 22.0
        p.disc(bx + .8, by - .8, 6.6, '#0b0908')
        p.disc(bx, by, 6.4, RED, edge='#5a0c08', ew=.6)
        p.disc(bx, by, 4.6, None, edge='#ff8a7a', ew=.4)
        p.disc(bx - 2, by + 2.2, 1.1, '#ffb0a4')
        p.disc(bx, by, 1.3, '#0b0908')
        p.line([(bx + 7.6, by - 5.8), (bx + 5.2, by - 1.6)], G1, .8)                                                                 # clapper, still
        p.disc(bx + 5.4, by - 1.8, .9, G1)
        for a in (100, 122, 146, 168):                                                                                                 # a spider has moved in
            v = math.radians(a)
            p.line([(bx, by), (bx + 11 * math.cos(v), by + 11 * math.sin(v))], PAP, .14, .8)
        for r_ in (5, 7, 9, 10.6):
            p.line([(bx + r_ * (1 - .05 * (j % 2)) * math.cos(math.radians(100 + 68 * j / 6)), by + r_ * (1 - .05 * (j % 2)) * math.sin(math.radians(100 + 68 * j / 6))) for j in range(7)], PAP, .13, .8)
        d = 3 + 1.2 * math.sin(t * 2.2)
        sx, sy = bx - 9.4, by + 5.2 - d
        p.line([(bx - 9.4, by + 5.2), (sx, sy)], PAP, .12)
        p.disc(sx, sy, .62, PAP)
        for s in (-1, 1):
            for j in range(3):
                p.line([(sx, sy), (sx + s * 1.0, sy + .5 - .4 * j), (sx + s * 1.4, sy - .3 - .4 * j)], PAP, .13)
        p.line([(bx, by - 6.4), (bx + .3 * math.sin(t * 2), by - 16)], G1, .35)
        p.poly([(bx - 1.0, by - 16), (bx + 1.4, by - 16), (bx + .2, by - 18.4)], RED)


# --- under the lamp (line 14) -----------------------------------------------------------------------------------
def pencil(p, x, y, turn, s=1.):
    """A pencil in a hand; its point is at (x, y)."""
    with p.at(x, y, turn, s):
        p.poly([(0, 0), (4.4, 1.5), (4.4, -1.5)], '#e6cfa8', edge=INK, ew=.3)
        p.poly([(0, 0), (1.5, .52), (1.5, -.52)], INK)
        p.box(4.4, -1.5, 44, 1.5, INK, edge=PAP, ew=.35)
        p.line([(4.6, .5), (44, .5)], G2, .4)
        p.box(34, -1.7, 39, 1.7, RED)
        p.poly(curve([(12, -9), (9, -2), (12, 4), (20, 7), (32, 5), (40, -4), (42, -16), (26, -18), (16, -14)], 8), PAP, edge=INK, ew=.8)
        p.poly([(36, 4), (48, -8), (80, -34), (62, -52), (30, -20)], INK)
        p.line([(33, 5.5), (45, -9)], PAP, 3.2)
        p.poly(curve([(9.6, -1.4), (9.4, 2.4), (13, 3.6), (22, 1.6), (22, -2.6), (13, -3.6)], 7), PAP, edge=INK, ew=.7)
        for k in range(2):
            p.line(curve([(14 + 4 * k, -6 - 3.4 * k), (19 + 4 * k, -4.4 - 3 * k), (27 + 3 * k, -6 - 3 * k)], 6, False), INK, .6)


def lamplight(f):
    t, (a, b) = f.t, f.q[13]
    no = when(f.q, 13, 'not')
    f.view(0, mix(2, 0, ss(f.since(13) / 1.6)), mix(10.6, 11.6, ss(f.since(13) / 1.7)))
    on = 1 if t - a > .07 and not .11 < t - a < .15 else .15
    ground(f, 'black')
    with f.world() as p:
        for x in np.arange(-60, 60, 20):
            p.box(x, -100, x + 19.4, 100, '#2a2522')
            p.line(curve([(x + 6, -100), (x + 8, -60), (x + 5, 0), (x + 7, 100)], 8, False), '#1c1815', .5)
        for k in range(26):                                                                                                        # the lamp's circle, in printed rings
            p.disc(0, 10, 66 - 1.6 * k, '#efe6d3', .045 * on)
        with p.at(0, 6, 5):
            p.box(-40, -36, 43, 38, '#0b0908', .8)
            p.box(-42, -33, 41, 41, '#fffaf0' if on == 1 else G2)
            p.line([(-37, 35.6), (36, 35.6)], INK, .5)
            word(p, 'THE DAILY ECHO', -.5, 36.4, 3.0, INK)
            for j, s in enumerate(SENTENCE):
                word(p, s, -.5, 21.5 - 12.6 * j, 13.0, INK if j < 3 else G3, fit=70)
            with p.at(2, -17.5, 6):
                p.box(-27, -9.6, 27, 9.6, '#fffaf0', .85, r=1.4)
                for d, w in ((0, 1.8), (2.6, .6)):
                    p.box(-27 + d, -9.6 + d, 27 - d, 9.6 - d, None, edge=RED, ew=w, r=1.4)
                word(p, 'TRUE', 0, -5.9, 15.6, RED)
            k = eo((t - no + .05) / .22)
            tip = (-24, -20)
            if t > no - .05:                                                                                                         # crossed out
                e = (mix(-30, 33, k), mix(-22, -11, k))
                p.line([(-30, -22), e], INK, 2.6)
                tip = e
            pencil(p, tip[0], tip[1], -24 + 3 * math.sin(t * 20) * (k < 1), 1.05)
        for k in range(3):                                                                                                         # her tools lie ready at the edge of the light
            with p.at(20 + 3 * k, -66 - 2.6 * k, -8 + 7 * k):
                p.box(-19, -15, 21, 13, '#0b0908', .6)
                p.box(-20, -13, 20, 15, (G3, G2, G1)[k], edge='#0b0908', ew=.4)
                for j in range(5):
                    p.line([(-16, 10 - 4.4 * j), (15 - 5 * (j % 3), 10 - 4.4 * j)], G4, .9)
        p.disc(-26.6, -64.8, 13.4, '#0b0908', .5)
        p.line([(-19, -73), (-6, -88)], '#0b0908', 5)
        p.line([(-18.4, -72.4), (-5.6, -87)], RED, 3)
        p.disc(-28, -63, 12.6, G4, edge=PAP, ew=2)
        p.disc(-28, -63, 11, '#efe6d3', .22 + .05 * math.sin(t * 6))
        p.line(curve([(-36, -60), (-33, -55), (-28, -53)], 6, False), PAP, 1.1, .8)
        p.box(-60, -100, 60, -34.4, '#0b0908', .50)
        p.box(-60, -48.6, 60, -34.4, '#0b0908', .45)


# --- all lines ----------------------------------------------------------------------------------------------------
def draw(f):
    i, t, q = f.i, f.t, f.q
    thump = 2.2 * math.exp(-((t % BEAT) / .07))
    if i == 0:
        wrong = when(q, 0, 'wrong') - .04
        f.view(0, 4.0, 10.2 + .25 * ss(t / 3))
        f.shake(thump)
        ground(f, 'light', 540, 420)
        f.art(loft())
        desk_above(f, False)
        press(f, lambda n: G4, feed(min(t, math.floor(wrong) + .5)), cross=cl((t - wrong) / .30))
        newsprint(f)
        poster(f, 'YOU KNOW', 60, 268, 172, INK, -1, q[1][0] - .1, align='l')
        poster(f, 'BETTER', 1010, 446, 184, PAP, -1, q[1][0] - .1, 0, 'r', band=RED)
    elif i == 1:
        snap = when(q, 1, 'the atlantic')
        k = eo((t - snap + .06) / .12)
        f.view(mix(0, -1, k), mix(-7.6, -11.6, k), mix(13.0, 15.0, k) + .3 * f.since(1))
        f.shake(thump * 1.6)
        ground(f, 'red', 540, 640)
        press(f, lambda n: INK, feed(t * 1.5), turn=mix(-9, 9, k))
        newsprint(f)
        poster(f, 'AGAIN', 540, 455, 260, PAP, when(q, 1, 'hear it') - .02, snap + .02, 9, band=INK)
    elif i == 2:
        inside(f)
        newsprint(f)
    elif i == 3:
        by_hand(f)
        newsprint(f)
        poster(f, '1ST TIME', 80, 232, 165, PAP, q[3][0] - .1, q[4][0] - .1, 3, 'l', band=RED)
    elif i == 4:
        already_set(f)
        newsprint(f)
        poster(f, '2ND TIME', 1000, 232, 165, INK, q[4][0] - .1, q[5][0] - .1, -3, 'r', band=PAP)
    elif i == 5:
        smoother(f)
        newsprint(f)
    elif i == 6:
        students(f)
        newsprint(f)
        poster(f, '40 STUDENTS', 540, 292, 190, PAP, q[6][0] - .02, q[7][0] - .1, 0, band=RED)
    elif i in (7, 8):
        shown, y = gauge(f)
        sy = f.px(0, y)[1]
        newsprint(f)
        if i == 7:
            poster(f, shown, 1030, sy - 92, 300, INK, when(q, 7, '2.59') - .10, q[8][0] - .1, 0, 'r', fit=640)
        else:
            poster(f, shown, 1030, sy - 96, 380, PAP, when(q, 8, '2.93') - .02, q[9][0] - .1, 0, 'r', fit=680)
    elif i == 9:
        nudge(f)
        newsprint(f)
        poster(f, 'SMALL', 1015, 300, 190, INK, when(q, 9, 'small') - .05, when(q, 9, 'still') - .02, 0, 'r')
        poster(f, 'STILL FALSE', 1015, 300, 170, RED, when(q, 9, 'still') - .02, when(q, 9, 'but it') - .1, 0, 'r')
    elif i == 10:
        switch(f)
        newsprint(f)
        poster(f, 'ANYWAY', 40, 1255, 200, PAP, when(q, 10, 'the press') + .10, q[11][0] - .1, 8, 'l', band=RED, fit=560)
    elif i == 11:
        waiting(f)
        newsprint(f)
    elif i == 12:
        backwards(f)
        newsprint(f)
        poster(f, 'HEARD IT WHERE?', 540, 300, 165, RED, when(q, 12, 'where') - .05, q[13][0] - .1, 6)
    elif i == 13:
        lamplight(f)
        newsprint(f)
        poster(f, 'SAYS WHO?', 540, 330, 200, RED, when(q, 13, 'source') - .22, q[14][0] - .1, -4, band=PAP)
    else:
        on = t > when(q, 14, 'with the') + .04
        k = ss((t - q[14][0]) / (f.scene.total - q[14][0] - .2))
        f.view(mix(5, 0, k), mix(12, 4.0, k), mix(8.8, 10.2, k))
        f.shake(thump)
        ground(f, 'light' if on else 'dark', 540, 420)
        f.art(loft(), tone=None if on else (.30, .30, .30))
        desk_above(f, False) if not on else None
        press(f, lambda n: G4, feed(t - f.scene.total))
        if on:
            desk_above(f, True)
        newsprint(f)
        if not on:
            f.veil('#0b0908', .45)
        elif t - when(q, 14, 'with the') - .04 < .07:
            f.veil('#fff6d8', .5)


def cover(f):
    f.view(0, -9, 11.6, 1010)
    ground(f, 'red', 540, 900)
    press(f, lambda n: INK, 26.4, turn=-5)
    with f.world() as p:
        with p.at(3, -26, 10, 1.22):
            p.box(-27, -9.6, 27, 9.6, '#fffaf0', .92, r=1.4)
            for d, w in ((0, 2.0), (2.8, .7)):
                p.box(-27 + d, -9.6 + d, 27 - d, 9.6 - d, None, edge=RED, ew=w, r=1.4)
            word(p, 'TRUE', 0, -5.9, 15.6, RED)
    newsprint(f)
    poster(f, 'SAY IT', 60, 372, 250, INK, -1, 9, 4, 'l', band=PAP)
    poster(f, 'AGAIN', 1020, 630, 280, PAP, -1, 9, 4, 'r', band=INK)


def sound(m):
    q, at = m.q, lambda i, w: when(m.q, i, w)
    m.score('machine', energy=1., quiet=((q[11][0] - .1, q[12][0] - .1),))
    # the press itself: two strokes per beat, silent where the checker waits
    for k in range(int(m.seconds / BEAT)):
        t0 = k * BEAT
        if q[11][0] - .15 < t0 < q[12][0] - .1 or q[13][0] - .1 < t0 < q[14][0]:
            continue
        soft = .5 if q[6][0] < t0 < q[10][0] else 1.
        m.fx(m.knock(88), t0, .55 * soft, -.3)
        m.fx(m.clank(610), t0 + BEAT / 2, .10 * soft, .4)
    m.fx(m.boom(1.8, 40), 0, .7)
    wrong = at(0, 'wrong') - .04
    for k in range(2):
        m.fx(m.rush(.16, 1400, 7000), wrong + k * .15, 1.0, k * .6 - .3)
    m.fx(m.boom(1.2, 50), wrong + .15, .5)
    m.fx(m.knock(70), at(1, 'hear it') - .02, 1.)
    m.fx(m.boom(1.6, 42), at(1, 'the atlantic') - .06, .7)
    m.fx(m.clank(150), at(2, 'look') - .34, .8)
    m.fx(m.groan(.8, 90, 60), at(2, 'look') - .32, .6)
    m.fx(m.whoosh(.5, 250, 2600), at(2, 'look') - .32, .5)
    a, b = q[3]
    for k in range(9):                                                              # every letter lands with a click
        m.fx(m.knock(260 + 25 * (k % 4)), a + .05 + (k + .85) * (b - a + .1) / 9, .55, k * .2 - .8)
        m.fx(m.tick(1300), a + .05 + (k + .85) * (b - a + .1) / 9, .3)
    m.fx(m.clank(120), at(4, 'already') - .02, 1.)
    m.fx(m.boom(1.6, 40), at(4, 'already') - .02, .9)
    hit = at(5, 'true') + .02
    m.fx(m.whoosh(max(.6, hit - q[5][0]), 180, 4200), q[5][0], .55)
    for k in range(6):
        m.fx(m.knock(200), q[5][0] + (hit - q[5][0]) * (k / 6) ** .62, .45, k * .3 - .8)
    m.fx(m.knock(60), hit, 1.)
    m.fx(m.boom(2.2, 38), hit, 1.)
    m.fx(m.clank(190), hit + .02, .6)
    m.fx(m.crowd(2.6), q[6][0], .3)
    one, six = at(6, 'one,'), at(6, 'six')
    for k in range(6):
        m.fx(m.ping(60 + 2 * k, .5), one + (six - one) * k / 5, .32, k * .3 - .75)
    go = at(7, '2.59')
    for k in range(6):
        m.fx(m.tick(1000 + 90 * k), go - .30 + k * .05, .35)
    m.fx(m.knock(130), go + .02, .9)
    m.fx(m.rush(.2, 900, 5000), m.at(8), .5)
    m.fx(m.boom(1.8, 46), at(8, '2.93'), .9)
    m.fx(m.ping(74, 1.), at(8, '2.93'), .35)
    moved = at(9, 'but it')
    m.fx(m.knock(170), moved - .22, .7)
    m.fx(m.knock(210), moved + .02, .8)
    m.fx(m.ping(66, .8), moved + .02, .35)
    pull = at(10, 'knew better')
    m.fx(m.clank(230), pull - .05, .8, .4)
    m.fx(m.knock(80), pull + .14, 1., .4)
    m.fx(m.rumble(1.4, 120), at(10, 'the press') - .1, .7)
    m.fx(m.boom(1.6, 40), at(10, 'the press') - .05, .8)
    m.fx(m.rumble(q[11][1] - m.at(11) + .3, 70), m.at(11) - .1, .35)
    for k in range(5):                                                              # a clock in an empty room, and a pen that waits
        m.fx(m.tick(850 if k % 2 else 760), m.at(11) + .15 + .52 * k, .4, .3)
    m.fx(m.bell(.5, 2093), at(11, 'nobody') + .05, .05)
    m.fx(m.whoosh(1.2, 3200, 300, True), m.at(12) - .05, .5)
    m.fx(m.boom(1.4, 44), at(12, 'where'), .6)
    m.fx(m.tick(500), m.at(13) + .05, 1.)
    m.fx(m.tick(620), m.at(13) + .10, .8)
    m.fx(m.rush(.24, 1600, 7000), at(13, 'not') - .05, .9)
    m.fx(m.knock(75), at(13, 'source') - .22, .9)
    m.fx(m.whoosh(.5, 250, 1800), m.at(14) - .1, .3)
    m.fx(m.tick(500), at(14, 'with the') + .04, 1.)
    m.fx(m.clank(880), at(14, 'with the') + .04, .35)
