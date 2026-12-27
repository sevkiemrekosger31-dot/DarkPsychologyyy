"""A doctor's white coat opens like a cabinet: inside, a machine hands out a gift and then asks a question. A printed page of 1946 come alive.

Units: the coat is 86 high, its hem at y = 0. Everything is ink on cream paper: brick red, teal, black, and halftone dots that grow when the camera comes close.
"""
import functools
import math

import cv2
import numpy as np

from studio.cut import C, H, W, Art, Pen, cl, col, eo, mix, over, ss
from studio.mind import curve

ID = 'doctors-smoke-camels'
TOPIC = 'The More Doctors cigarette campaign of 1946'
KIND = 'case file'
OBJECT = 'a white coat opened like a cabinet'
TITLE = 'How 113,597 Doctors Ended Up in a Cigarette Ad'
ABOUT = ('In 1946 Camel built a campaign on a survey of 113,597 doctors. The survey was run by its own ad agency, and historians say most of the doctors '
         'appear to have been asked for their brand right after receiving free cartons. The method was never described in the ads, so nobody can be fully sure. '
         'The machine in the coat is a picture of that method. All packs and pages here are invented.')
TAGS = ['Dark Psychology', 'Advertising Psychology', 'Persuasion', 'Manipulation', 'History of Advertising']
SOURCES = [
    ('Campaign launched in January 1946 and used for about six years; 113,597 physicians named after the Federal Trade Commission challenged earlier claims', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC1470496/'),
    ('The survey was the work of the William Esty Company, the advertising agency of the brand; doctors were asked at conferences and in their offices', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC1470496/'),
    ('Most doctors appear to have been asked for their brand just after receiving free cartons', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC1470496/'),
    ('Doctors were given a free carton and then asked which brand they smoked', 'https://www.history.com/articles/cigarette-ads-doctors-smoking-endorsement'),
    ('The ads never described the method, so it is not known for certain when the samples were sent', 'https://csts.ua.edu/?p=18195'),
]
LINES = [
    ('You trust this *coat.*|It once sold *cigarettes.*', None, .22),
    ('*1946.* Camel hangs its ads|on *doctors.*', 'Nineteen forty-six. Camel hangs its ads on doctors.', .20),
    ('Not a *few.* It says it asked|*113,597.*', 'Not a few. It says it asked one hundred thirteen thousand, five hundred ninety-seven.', .22),
    ('A number that *exact*|feels like *proof.*', None, .20),
    ('Now *open* the coat.', None, .62),
    ("Who did the counting?|The brand's own *ad agency.*", None, .22),
    ('And most doctors|appear to have been handed|*free cartons* first.', None, .20),
    ('Right after that, the question:|which brand do you *smoke?*', None, .20),
    ('With the answer|right there in their *hands.*', None, .30),
    ('Nobody has to *lie*|if you choose the *moment.*', None, .24),
    ('The number looked like *science.*|The method: a *gift,* then a *question.*', None, .28),
    ('So when an ad says|*experts recommend* it...', 'So when an ad says experts recommend it,', .10),
    ('ask who *paid.*|Ask who *counted.*', None, .16),
    ('Ask what the experts|were *handed* first.', None, .24),
    ('And ask yourself|why it still *works.*', None, .10),
]

PAPER, SAND, BRICK, DEEP, TEAL, DARK, INK, COAT = '#f1e3c4', '#dfcaa0', '#bf3f29', '#7d2215', '#23807c', '#0f4547', '#17120f', '#fdf8ec'
SKINS = ('#ecb996', '#d79b74', '#9c6244', '#e6ae88')


# --- printing ---------------------------------------------------------------------
def tone(p, pts, step, k, colour, a=1., turn=.62):
    """Halftone: a turned grid of dots inside an outline, k(x, y) is the ink from 0 to 1."""
    xs, ys = [q[0] for q in pts], [q[1] for q in pts]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    mx, my, ca, sa = (x0 + x1) / 2, (y0 + y1) / 2, math.cos(turn), math.sin(turn)
    n = int(math.hypot(x1 - x0, y1 - y0) / 2 / step) + 1
    with p.clip(pts):
        c = p.c
        c.new_path()
        for i in range(-n, n + 1):
            for j in range(-n, n + 1):
                x, y = mx + step * (i * ca - j * sa), my + step * (i * sa + j * ca)
                if x0 - step < x < x1 + step and y0 - step < y < y1 + step:
                    r = step * .72 * math.sqrt(cl(k(x, y)))
                    if r > step * .08:
                        c.new_sub_path()
                        c.arc(x, y, r, 0, 6.2832)
        c.set_source_rgba(*col(colour, a))
        c.fill()


def ink(p, pts, fill, w=.5, off=.28, a=1.):
    """Colour printed a hair out of register, then the black line."""
    if fill:
        p.poly([(x + off, y - off * .8) for x, y in pts], fill, a)
    if w:
        p.poly(pts, None, a, edge=INK, ew=w)


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def words(p, text, x, y, size, colour=INK, align='c', a=1., family='Anton', turn=0.):
    """Type that belongs to the drawing. size is in world units."""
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


@functools.lru_cache(None)
def grain():
    r = np.random.default_rng(46)
    n = sum(cv2.resize(r.normal(size=(H // k, W // k)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC) * g for k, g in ((2, 3.2), (7, 2.6), (60, 3.4)))
    y, x = np.mgrid[-1:1:H * 1j, -1:1:W * 1j].astype(np.float32)
    v = 243 + n - 26 * np.clip(np.hypot(x * .8, y) - .62, 0, 1)
    return np.dstack([np.clip(v * k, 0, 255) for k in (.955, .985, 1.)]).astype(np.uint8)


def press(f):
    """The tooth of the paper over the whole picture."""
    f._bake()
    f.img = cv2.multiply(f.img, grain(), scale=1 / 255)


def quad(f, art, corners, a=1., light=1.):
    """Prepared art on four world corners (top left, top right, bottom right, bottom left): doors and pages in perspective."""
    q = np.float32([f.px(*c) for c in corners])
    if a <= 0 or abs(cv2.contourArea(q)) < 60:
        return
    size, level = max(abs(q[1] - q[0]).max(), abs(q[3] - q[0]).max()), 0
    while level < len(art.levels) - 1 and max(art.levels[level + 1].shape[:2]) >= size:
        level += 1
    src = art.levels[level]
    h, w = src.shape[:2]
    m = cv2.getPerspectiveTransform(np.float32([(0, 0), (w, 0), (w, h), (0, h)]), q)
    layer = cv2.warpPerspective(src, m, (W, H), flags=cv2.INTER_LINEAR)
    if light != 1:
        layer = cv2.multiply(layer, (light, light, light, 1.))
    f._bake()
    f.img = over(f.img, layer, a)


def snap(u):
    """A quick move that goes a little too far and settles: the camera of this Short."""
    u = cl(u)
    return 1 - (1 - u) ** 3 * math.cos(u * 4.6)


def ribbon(f, i, text, y, size=150, back=BRICK, front=PAPER, delay=.05, until=None, turn=-3., x=540, fit=940, side=-1):
    """A headline printed on a strip of colour."""
    if f.clean:
        return
    t0, j = f.q[i][0] + delay, i if until is None else until
    t1 = f.q[j + 1][0] - .06 if j + 1 < len(f.q) else f.total + 1
    if not t0 <= f.t < t1:
        return
    s = f.s
    size *= min(1, fit / s.width(text, size))
    w, k = s.width(text, size), snap((f.t - t0) / .30) if t0 > .05 else 1
    c = s.c
    c.save()
    c.translate(x + side * (1 - k) * 1100, y)
    c.rotate(math.radians(turn))
    for d, tone_ in ((12, INK), (0, back)):
        c.new_path()
        for q in ((-w / 2 - 42 + d, -size * 1.02 + d), (w / 2 + 54 + d, -size * 1.02 + d), (w / 2 + 34 + d, size * .17 + d), (-w / 2 - 58 + d, size * .17 + d)):
            c.line_to(*q)
        c.close_path()
        c.set_source_rgba(*col(tone_))
        c.fill()
    s.font(size)
    c.move_to(-w / 2 + 4, 5)
    c.set_source_rgba(*col(INK, .55))
    c.show_text(text)
    c.move_to(-w / 2, 0)
    c.set_source_rgba(*col(front))
    c.show_text(text)
    c.restore()


# --- small things -----------------------------------------------------------------
def pack(p, x, y, h, turn=0., sticks=3, w=None):
    """An invented, plain pack: cream, one brick band, no name."""
    w = w or h * .66
    with p.at(x, y, turn):
        for k in range(sticks):
            q = -w * .26 + k * w * .26
            rise = h * (.24, .34, .20)[k % 3]
            ink(p, rect(q - w * .10, h * .40, q + w * .10, h * .5 + rise), COAT, h * .035, h * .012)
        ink(p, rect(-w / 2, -h / 2, w / 2, h / 2), PAPER, h * .04, h * .02)
        p.poly(rect(-w / 2, -h * .34, w / 2, -h * .02), BRICK)
        p.line([(-w / 2, h * .10), (w / 2, h * .10)], TEAL, h * .05, round_=False)
        p.poly(rect(w * .30, -h / 2, w / 2, h / 2), INK, .22)
        p.poly(rect(-w / 2, -h / 2, w / 2, h / 2), None, edge=INK, ew=h * .04)


def limb(p, pts, colour, w, edge=.018):
    p.line(pts, INK, w + edge * 2)
    p.line(pts, colour, w)


def doctor(p, x, y, h, carton=False, skin=0, lean=0., look=0., hair=INK):
    """A plain doctor from the front, no face: only glasses, a head mirror and a red stethoscope."""
    s = SKINS[skin % 4]
    with p.at(x, y, lean, h):
        for k in (-1, 1):
            limb(p, [(k * .045, .34), (k * .05, .05)], DARK, .062)
            p.disc(k * .062, .022, .046, INK, squash=.55)
        if not carton:
            for k in (-1, 1):
                limb(p, [(k * .12, .755), (k * .17, .60), (k * .165, .47)], COAT, .062)
                p.disc(k * .165, .435, .03, s, edge=INK, ew=.012)
        body = curve([(-.105, .805), (0, .825), (.105, .805), (.15, .75), (.135, .55), (.17, .24), (0, .225), (-.17, .24), (-.135, .55), (-.15, .75)], 6)
        ink(p, body, COAT, .018, .008)
        p.poly([(-.045, .82), (.045, .82), (0, .60)], SAND, edge=INK, ew=.01)
        p.poly([(-.014, .80), (.014, .80), (.02, .66), (0, .625), (-.02, .66)], BRICK)
        for k in (-1, 1):
            p.poly([(k * .045, .825), (k * .085, .75), (k * .055, .735), (k * .062, .715), (0, .59)], COAT, edge=INK, ew=.011)
        p.line([(0, .59), (0, .235)], INK, .011)
        for q in (.52, .43, .34):
            p.disc(.02, q, .009, INK)
        p.box(.05, .62, .105, .685, None, edge=INK, ew=.01)
        p.line([(.075, .665), (.075, .715)], TEAL, .012)
        for k in (-1, 1):
            p.box(k * .085 - .035, .30, k * .085 + .035, .38, None, edge=INK, ew=.009)
        p.poly([(-.15, .75), (-.17, .24), (-.12, .235), (-.105, .74)], TEAL, .22)
        p.line(curve([(-.05, .81), (-.075, .70), (-.05, .60), (-.02, .56)], 6, False), BRICK, .014)
        p.line(curve([(.05, .81), (.07, .72), (.05, .62)], 6, False), BRICK, .014)
        p.disc(-.02, .55, .018, SAND, edge=INK, ew=.009)
        if carton:
            pack(p, 0, .53, .19, 0, 3, .14)
            for k in (-1, 1):
                limb(p, [(k * .125, .755), (k * .185, .60), (k * .095, .50)], COAT, .062)
                p.disc(k * .078, .50, .03, s, edge=INK, ew=.012)
        limb(p, [(0, .80), (0, .85)], s, .05, .012)
        with p.at(look * .012, 0):
            p.disc(0, .915, .072, s, edge=INK, ew=.016, squash=1.2)
            p.poly(curve([(-.078, .91), (-.075, .985), (0, 1.012), (.075, .985), (.078, .91), (.06, .955), (0, .965), (-.06, .955)], 6), hair)
            p.line([(-.07, .955), (.07, .955)], INK, .012)
            p.disc(.0, .962, .027, PAPER, edge=INK, ew=.011)
            p.disc(.0, .962, .008, INK)
            for k in (-1, 1):
                p.disc(k * .028 + look * .014, .912, .02, COAT, .75, edge=INK, ew=.009)
            p.line([(-.008 + look * .014, .912), (.008 + look * .014, .912)], INK, .009)


def adman(p, x, y, h, hand):
    """The man from the agency, seen from the side, facing left, both hands at the crank."""
    with p.at(x, y, 0, h):
        hx, hy = (hand[0] - x) / h, (hand[1] - y) / h
        bow = .03 + .05 * (.5 - hy)
        sx, sy = -.02 - bow, .765

        def arm(d, w, tone_):
            reach = math.hypot(hx - sx, hy - sy + d)
            l1 = max(.20, reach / 2 + .004)
            u, v = (hx - sx) / 2, (hy - sy + d) / 2
            n = math.sqrt(max(0, l1 * l1 - reach * reach / 4)) / max(.01, reach)
            limb(p, [(sx, sy + d), (sx + u + (hy - sy) * n, sy + d + v - abs(hx - sx) * n), (hx, hy)], tone_, w)
            ex, ey = sx + u + (hy - sy) * n, sy + d + v - abs(hx - sx) * n
            limb(p, [(mix(ex, hx, .74), mix(ey, hy, .74)), (hx, hy)], PAPER, w * .78, .012)
        arm(-.01, .062, DEEP)
        for k, tone_ in ((-1, INK), (1, '#2b211c')):
            limb(p, [(.02 * k, .46), (.06 * k + .02, .25), (.11 * k + .02, .04)], tone_, .075, .008)
            p.poly([(.11 * k - .07, .0), (.11 * k + .06, .0), (.11 * k + .055, .05), (.11 * k - .02, .055)], INK)
        ink(p, curve([(-.09 - bow, .80), (.05 - bow, .82), (.10 - bow * .5, .72), (.10, .42), (-.075, .42), (-.09 - bow * .6, .62)], 6), BRICK, .018, .008)
        p.line([(-.075 - bow, .79), (-.085 - bow * .6, .62), (-.07, .44)], DEEP, .02)
        p.poly([(-.075 - bow, .82), (-.03 - bow, .82), (-.078 - bow, .70)], PAPER, edge=INK, ew=.008)
        for q in (.7, .6, .5):
            p.line([(-.04 - bow * q, q), (.08 - bow * q, q)], DEEP, .008, .8)
        limb(p, [(-.015 - bow, .80), (-.02 - bow, .85)], SKINS[0], .05, .01)
        p.disc(-.025 - bow, .905, .07, SKINS[0], edge=INK, ew=.015, squash=1.15)
        p.poly([(-.09 - bow, .905), (-.125 - bow, .885), (-.088 - bow, .872)], SKINS[0], edge=INK, ew=.01)
        p.poly([(.05 - bow, .95), (.052 - bow, .86), (.018 - bow, .85), (.005 - bow, .92)], INK)
        p.poly(curve([(-.095 - bow, .955), (-.08 - bow, 1.05), (-.03 - bow, 1.035), (.035 - bow, 1.055), (.055 - bow, .955)], 6), INK)
        p.line([(-.09 - bow, .972), (.05 - bow, .972)], BRICK, .022, round_=False)
        p.line([(-.155 - bow, .945), (.105 - bow, .955)], INK, .026)
        arm(0, .068, BRICK)
        p.disc(hx, hy, .036, SKINS[0], edge=INK, ew=.013)


def cog(p, x, y, r, turn, fill, n=12):
    pts = []
    for k in range(n * 4):
        a = turn + 2 * math.pi * (k + .5) / (n * 4)
        pts.append((x + (r if k % 4 < 2 else r * .84) * math.cos(a), y + (r if k % 4 < 2 else r * .84) * math.sin(a)))
    ink(p, pts, fill, r * .07, r * .03)
    p.disc(x, y, r * .62, None, edge=INK, ew=r * .05)
    for k in range(4):
        a = turn + k * math.pi / 2
        p.line([(x + r * .2 * math.cos(a), y + r * .2 * math.sin(a)), (x + r * .6 * math.cos(a), y + r * .6 * math.sin(a))], INK, r * .10)
    p.disc(x, y, r * .2, PAPER, edge=INK, ew=r * .07)


def clipboard(p, x, y, h, done=0., turn=0., mark=True):
    w = h * .74
    with p.at(x, y, turn):
        ink(p, rect(-w / 2, -h, w / 2, 0), DEEP, h * .03, h * .015)
        ink(p, rect(-w * .42, -h * .95, w * .42, -h * .08), PAPER, h * .018, 0)
        ink(p, rect(-w * .20, -h * .10, w * .20, h * .035), SAND, h * .025, 0)
        if mark:
            words(p, '?', 0, -h * .52, h * .42, BRICK)
        for k in range(3):
            yy = -h * (.62 + .11 * k)
            p.box(-w * .33, yy - h * .03, -w * .23, yy + h * .03, None, edge=INK, ew=h * .012)
            p.line([(-w * .14, yy), (w * .33, yy)], INK, h * .016, .7)
            if done * 3 > k:
                p.line([(-w * .34, yy), (-w * .28, yy - h * .03), (-w * .17, yy + h * .06)], BRICK, h * .03)


# --- the coat ---------------------------------------------------------------------
HALF = curve([(-33, 0), (-32.2, 20), (-30.4, 50), (-28.8, 72), (-26.6, 78), (-17, 82.4), (-7, 86.2)], 6, False) + curve([(-7, 86.2), (-5.6, 78), (-3.4, 64), (0, 50)], 6, False)[1:] + [(0, 0)]
FLIP = lambda pts: [(-x, y) for x, y in pts]


@functools.lru_cache(None)
def front(side):
    """One front of the coat, outside. side -1 is the viewer's left."""
    def paint(p):
        with p.at(0, 0, 0, 1, sx=-side):
            ink(p, HALF, COAT, .7, .25)
            tone(p, HALF, .95, lambda x, y: .42 * cl(1 - (x + 33) / 9) + .30 * cl(1 - abs(x + 20 + y * .05) / 2.4) * cl((40 - y) / 30) + .25 * cl(1 - abs(x + 9 - y * .04) / 1.8) * cl((34 - y) / 30) + .24 * cl(1 - y / 6), TEAL, .75)
            with p.clip(HALF):
                p.line([(-34, 2.6), (0, 2.6)], INK, .2, .6, dash=[1, .8])
                p.line([(-1.6, 0), (-1.6, 48)], INK, .2, .6, dash=[1, .8])
            lapel = [(-7, 86.2), (-12.8, 80), (-17, 67.4), (-10.4, 68.4), (-13, 62.4), (0, 45), (0, 50), (-3.4, 64), (-5.6, 78)]
            ink(p, lapel, COAT, .6, 0)
            tone(p, lapel, .95, lambda x, y: .34 * cl(1 - (x + 13) / 6), TEAL, .7)
            p.poly(rect(-26.5, 9, -7.5, 27), COAT, edge=INK, ew=.5)                # patch pocket
            tone(p, rect(-26.5, 9, -7.5, 27), .95, lambda x, y: .30 * cl((14 - y) / 6), TEAL, .7)
            p.line([(-26.5, 24.6), (-7.5, 24.6)], INK, .22, .7, dash=[1, .8])
            for y in ((40, 28, 16) if side < 0 else ()):
                p.disc(-3.8, y, 1.25, PAPER, edge=INK, ew=.35)
                for k in (-.35, .35):
                    p.disc(-3.8 + k, y, .18, INK)
        if side > 0:                                                               # breast pocket: a pack where the pens should be
            pack(p, 18.6, 58.4, 13, -5, 3, 9)
            p.poly(rect(12, 44, 25.4, 57), COAT, edge=INK, ew=.5)
            tone(p, rect(12, 44, 25.4, 57), .95, lambda x, y: .30 * cl((50 - y) / 8), TEAL, .7)
            p.line([(12, 54.8), (25.4, 54.8)], INK, .22, .7, dash=[1, .8])
        else:
            p.line([(-22.5, 50), (-22.5, 56)], INK, .9)
            p.box(-25.5, 41.5, -18.5, 50.5, PAPER, edge=INK, ew=.4)                # name tag, left blank
            p.box(-25.5, 47.8, -18.5, 50.5, BRICK)
            for y in (45.6, 43.6):
                p.line([(-24.3, y), (-19.8, y)], INK, .35, .8)
    x = sorted((side * 34, -side * 1))
    return Art(x[0], -1, x[1], 88, 20, paint)


@functools.lru_cache(None)
def lining(side):
    """The same front seen from inside once the door is open: a rack. Drawn as it is seen, hinge towards the coat."""
    def flip(u):                                                                   # distance from the hinge to picture x; an open left door has its free edge on the left
        return 33 - u if side < 0 else u
    pts = [(flip(x + 33), y) for x, y in HALF]

    def paint(p):
        ink(p, pts, COAT, .7, 0)
        inner = [(flip(min(31.4, max(1.6, x + 33))), min(84, max(1.8, y - (1.6 if y > 50 else 0)))) for x, y in HALF]
        p.poly(inner, TEAL, edge=INK, ew=.4)
        tone(p, inner, 1.1, lambda x, y: .20 + .35 * cl(1 - y / 60), DARK)
        r = np.random.default_rng(5 + side)
        edge = [q for q in HALF if q[0] > -7.1 and q[1] < 86.3]                    # the free edge: a broad white facing with the lapel
        facing = [(flip(x + 33), y) for x, y in [(-9, 0), (-9, 38), (-12, 52), (-18.4, 64.5), (-12.4, 66.4), (-16.4, 74), (-9.4, 85.2)] + [q for q in edge if q[1] > 0] + [(0, 0)]]
        for y in (6, 24, 42) if side < 0 else (45,):
            if side < 0:                                                           # shelves of packs
                p.box(9.6, y - 1.4, 31, y, PAPER, edge=INK, ew=.4)
                for k in range(4):
                    pack(p, 12.8 + k * 5.3, y + 5.4, 10.4, r.normal() * 2.2, 3, 4.8)
                p.line([(9.6, y + 5), (31, y + 5)], SAND, .9)
                p.line([(9.6, y + 5), (31, y + 5)], INK, .25)
            else:                                                                  # hooks with clipboards
                for k in (6.8, 16.8):
                    p.disc(k, y + 19, .8, SAND, edge=INK, ew=.3)
                    clipboard(p, k, y + 17.6, 14.4, 1, r.normal() * 3)
        if side > 0:
            ink(p, rect(1.6, 33, 23.4, 41.6), BRICK, .6, .3)
            p.box(2.6, 34.1, 22.4, 40.5, None, edge=PAPER, ew=.3)
            words(p, 'AD AGENCY', 12.5, 35.4, 4.3, PAPER)
        ink(p, facing, COAT, .7, 0)
        tone(p, facing, .95, lambda x, y: .34 * cl(1 - (abs(flip(x) - 24 if side < 0 else x - 24)) / 4) + .3 * cl(1 - y / 8), TEAL, .75)
        for y in (16, 28, 40):                                                     # buttonholes
            p.line([(flip(29.6), y), (flip(27.2), y)], INK, .7)
    return Art(-.6, -1, 33.6, 88, 20, paint)


@functools.lru_cache(None)
def sleeve(side):
    def paint(p):
        with p.at(0, 0, 0, 1, sx=-side):
            q = curve([(-26, 79), (-33, 74), (-38, 60), (-41.5, 42), (-44, 23), (-33.5, 20.5), (-31, 40), (-28.5, 58)], 8)
            ink(p, q, COAT, .7, .25)
            tone(p, q, .95, lambda x, y: .48 * cl(1 - (x + 44 - (y - 23) * .16) / 5) + .3 * cl(1 - abs(y - 46 + x * .3) / 1.6), TEAL, .75)
            p.line([(-43.4, 28), (-32.8, 25.6)], INK, .3, .8)
            p.disc(-41.4, 25.4, .9, PAPER, edge=INK, ew=.3)
            p.poly(curve([(-44, 23), (-33.5, 20.5), (-36, 19.4), (-42, 21)], 6), DARK, edge=INK, ew=.4)
    x = sorted((side * 46, side * 24))
    return Art(x[0], 17, x[1], 81, 20, paint)


@functools.lru_cache(None)
def cabinet():
    """The inside of the coat, cut open: wooden case, hopper, chute, belt, drawers. Moving parts are drawn live."""
    def paint(p):
        side_ = HALF[:37]                                                        # hem to neck
        back = side_ + [(-3, 84.6), (3, 84.6)] + FLIP(side_)[::-1]
        ink(p, back, COAT, .7, .25)
        with p.clip(back):
            p.poly(rect(-34, 72, 34, 90), DARK)
            for x in np.arange(-34, 34, 2.6):
                p.line([(x, 72), (x, 90)], TEAL, .8)
        p.poly(back, None, edge=INK, ew=.7)
        ink(p, curve([(-9.4, 84), (-8, 88.4), (0, 90.2), (8, 88.4), (9.4, 84), (6, 83), (0, 85), (-6, 83)], 6), COAT, .6, .2)
        p.poly(curve([(-24.5, 76.4), (-14, 81.4), (0, 86), (14, 81.4), (24.5, 76.4), (23.6, 73.8), (12, 77.6), (0, 80.4), (-12, 77.6), (-23.6, 73.8)], 6), '#a8643c', edge=INK, ew=.5)   # hanger
        tone(p, rect(-25, 73, 25, 80), .9, lambda x, y: .4, DEEP, .8)
        case = rect(-30, 1.4, 30, 73.6)
        ink(p, case, BRICK, .7, .2)
        tone(p, case, .9, lambda x, y: .22 + .3 * cl(1 - y / 30), DEEP)
        for x in (-29, 29):
            for y in np.arange(5, 72, 9.4):
                p.disc(x, y, .5, SAND, edge=INK, ew=.2)
        hole = rect(-27.4, 3.8, 27.4, 71)
        p.poly(hole, DARK, edge=INK, ew=.6)
        tone(p, hole, 1.05, lambda x, y: .10 + .42 * cl(1 - math.hypot(x * .9, (y - 34) * .8) / 30), TEAL, .85)
        # hopper with packs behind glass
        hop = [(-25.6, 70), (1.6, 70), (1.6, 60), (-10.6, 50.4), (-21.4, 50.4), (-25.6, 55)]
        ink(p, hop, SAND, .6, .2)
        with p.clip(hop):
            r = np.random.default_rng(3)
            for k in range(5):
                for j in range(3):
                    pack(p, -23 + k * 5.7 + (j % 2) * 2.2, 54 + j * 7.4, 8.4, r.normal() * 9, 3)
            p.poly([(-24, 70), (-19, 70), (-24.8, 57), (-26, 59)], COAT, .34)
        p.poly(hop, None, edge=INK, ew=.9)
        for x, y in ((-24.6, 69), (.5, 69), (.5, 61.4), (-24.6, 55.6)):
            p.disc(x, y, .5, BRICK, edge=INK, ew=.2)
        ink(p, rect(-20.6, 43.2, -11.4, 50.4), SAND, .55, .15)                    # chute
        p.poly(rect(-19.2, 43.2, -12.8, 49.6), INK)
        tone(p, rect(-20.6, 43.2, -19.2, 50.4), .6, lambda x, y: .5, DEEP)
        p.poly([(-20.6, 43.2), (-22.4, 41.4), (-9.6, 41.4), (-11.4, 43.2)], BRICK, edge=INK, ew=.45)
        # counter housing and printer
        ink(p, rect(4.4, 57.4, 26.4, 70), PAPER, .7, .2)
        tone(p, rect(4.4, 57.4, 26.4, 70), .8, lambda x, y: .35 * cl((61 - y) / 4), BRICK)
        words(p, 'DOCTORS ASKED', 15.4, 67.2, 2.0, INK)
        p.poly(rect(5.6, 59, 25.2, 66.2), INK)
        ink(p, rect(11.6, 47.4, 24.4, 54.2), SAND, .6, .2)
        p.poly(rect(13.4, 51.8, 22.6, 53), INK)
        tone(p, rect(11.6, 47.4, 24.4, 54.2), .7, lambda x, y: .4 * cl((50 - y) / 3), DEEP)
        for k in range(3):
            p.disc(14 + k * 2, 49.4, .55, (BRICK, TEAL, PAPER)[k], edge=INK, ew=.2)
        p.line([(18, 57.4), (18, 54.2)], INK, 1.5)
        p.line([(-1.4, 71), (-1.4, 57)], INK, 1.1)                                # post of the clipboard arm
        # belt frame
        p.poly(rect(-27.4, 19.6, 27.4, 22.0), SAND, edge=INK, ew=.5)
        for x in np.arange(-25, 27, 6.25):
            p.disc(x, 20.8, .45, INK)
        # drawers
        for a in range(2):
            for b in range(3):
                x, y = -26.2 + a * 9.2, 5 + b * 4.7
                ink(p, rect(x, y, x + 8.6, y + 4.1), SAND if (a + b) % 2 else PAPER, .4, .12)
                p.box(x + 1.4, y + 1.7, x + 5, y + 3.4, COAT, edge=INK, ew=.2)
                p.line([(x + 1.9, y + 2.55), (x + 4.4, y + 2.55)], INK, .25)
                p.disc(x + 6.7, y + 2.1, .6, BRICK, edge=INK, ew=.25)
    return Art(-35, -1, 35, 91.5, 26, paint)


STEP = 16.                                                                       # way between two stations on the belt


def machine(f, c, count=113597):
    """Live parts. c counts the cycles: in each one every doctor moves one station on and the station does its work."""
    n, u = math.floor(c), c - math.floor(c)
    move, act = ss(u / .38), cl((u - .38) / .62)
    with f.world() as p:
        # gears under the belt, driven from the crank on the right
        spin = c * 1.9
        cog(p, 22.4, 12, 6.2, spin, BRICK)
        cog(p, 11.0, 12.6, 5.6, -spin * 1.1 + .2, SAND, 11)
        cog(p, 1.0, 11.0, 4.8, spin * 1.28, TEAL, 10)
        cog(p, -5.2, 17.2, 2.7, -spin * 2.2, PAPER, 8)
        p.line([(26, 12), (40, 12)], INK, 2.2, round_=False)
        p.line([(26, 12), (40, 12)], SAND, 1.2, round_=False)
        # counter
        text = f'{int(count):06d}'
        for k, d in enumerate(text):
            x = 7.4 + k * 3.18
            p.poly(rect(x - 1.4, 59.6, x + 1.4, 65.6), p.shade(0, 65.6, 0, 59.6, [(0, SAND), (.5, COAT), (1, SAND)]))
            words(p, d, x, 60.7, 4.4, BRICK if k > 2 else INK)
            p.line([(x - 1.4, 62.6), (x + 1.4, 62.6)], INK, .1, .5)
        p.disc(16.0, 60.0, .32, COAT)
        # strip of results
        long_ = 3 + 5.2 * (u if u < .9 else .9)
        strip = [(14, 52.4), (22, 52.4), (22 + .2 * long_, 52.4 - long_), (14 + .5, 52.4 - long_ - .5)]
        p.poly(strip, COAT, edge=INK, ew=.3)
        with p.clip(strip):
            for k in range(5):
                y = 52.4 - long_ + 1.2 + k * 1.7
                p.line([(15.4, y), (16, y - .5), (17, y + .7)], BRICK, .4)
                p.line([(18, y), (20.6, y)], INK, .28)
    room = rect(-27.2, 4, 27.2, 71)
    with f.world() as p:
        with p.clip(room):
            p.poly(rect(-28, 22, 28, 24.4), INK)                                 # the belt itself
            for k in range(16):
                x = -34 + ((k + move + n) % 16) * 4
                p.poly([(x, 24.4), (x + 1.4, 24.4), (x + .9, 22), (x - .5, 22)], '#4a3f37')
            for k in range(5):
                x = -48 + STEP * k + STEP * move
                has = k >= 2 or k == 1 and act > .42
                doctor(p, x, 24.4 + .25 * math.sin(math.pi * cl(u / .38)) * (1 + k % 2), 15.6, has, (k - n) % 4, look=(1 if k == 1 else 0) if act > 0 else 1, hair=(INK, '#6a4630', SAND)[(k - n) % 3])
            if 0 < act < .42:                                                    # the gift falls
                v = act / .42
                pack(p, -16, mix(44, 32.8, v * v), 3.2, 40 * (1 - v), 3)
        # the arm with the question
        k = ss(act / .35) if act < .8 else 1 - ss((act - .8) / .2)
        a = math.radians(mix(2, -52, k))
        px, py = -1.4 + 12.6 * math.cos(a), 55.4 + 12.6 * math.sin(a)
        p.line([(-1.4, 55.4), (px, py)], INK, 1.7)
        p.line([(-1.4, 55.4), (px, py)], SAND, .9)
        p.disc(-1.4, 55.4, 1.4, BRICK, edge=INK, ew=.4)
        clipboard(p, px, py, 7.0, cl((act - .4) / .3), mix(12, -4, k))
        # the finger of the counter
        k = ss(act / .25) if act < .6 else 1 - ss((act - .6) / .3)
        p.line([(16, 47.4), (16, 45.4 - 3.0 * k)], INK, 1.5)
        p.poly(rect(13.6, 44.2 - 3.0 * k, 18.4, 45.8 - 3.0 * k), BRICK, edge=INK, ew=.4)
        if act > .25:
            v = cl((act - .25) / .3)
            p.line([(19.4, 38 + 3 * v), (20.6, 36.6 + 3 * v), (23.4, 40.6 + 3 * v)], PAPER, 1.1, 1 - .7 * cl((act - .7) / .3))


CRANK = (40, 12)


def crank(f, c, man=True):
    a = -c * 1.9
    hx, hy = CRANK[0] + 4.4 * math.cos(a), CRANK[1] + 4.4 * math.sin(a)
    with f.world() as p:
        p.disc(*CRANK, 2.2, BRICK, edge=INK, ew=.5)
        limb(p, [CRANK, (hx, hy)], SAND, 1.4, .35)
        p.disc(*CRANK, .8, INK)
        if man:
            p.disc(47.8, -2.6, 9, INK, .35, squash=.12)
            adman(p, 47.6, -2.6, 28, (hx, hy))
        p.disc(hx, hy, 1.1, INK)


def leaf(f, side, k):
    """One front swinging on its side seam. k: 0 shut, 1 wide open."""
    a, far, x0 = math.radians(124 * k), 170., side * 33.
    s = far / (far - 33 * math.sin(a))
    x1 = side * 33 * (1 - math.cos(a))
    top, low, mid = 88, -1, 42
    y1, y0 = mid + (top - mid) * s, mid + (low - mid) * s
    near = (x1 * (1 + (s - 1) * .4))
    if math.cos(a) > 0:                                                            # still seen from outside
        art = front(side)
        corners = [(x0, top), (near, y1), (near, y0), (x0, low)]
        quad(f, art, corners if side < 0 else [corners[1], corners[0], corners[3], corners[2]], light=1 - .25 * math.sin(a))
    else:
        corners = [(near, y1), (x0, top), (x0, low), (near, y0)]
        quad(f, lining(side), corners if side < 0 else [corners[1], corners[0], corners[3], corners[2]], light=1 - .08 * math.sin(a))


@functools.lru_cache(None)
def page(top=200):
    """The printed page on which the coat hangs."""
    def paint(p):
        p.poly(rect(-66, -110, 66, top), SAND)
        for k in range(7):                                                       # edges of the pages below
            p.line([(-57 - k * .8, -110), (-57 - k * .8, top)], '#a98f62', .16)
            p.line([(57 + k * .8, -110), (57 + k * .8, top)], '#a98f62', .16)
        sheet = rect(-56.4, -110, 56.4, top)
        p.poly(sheet, PAPER)
        with p.clip(rect(-56.4, -1.2, 56.4, top)):                               # rays
            for k in range(24):
                a, b = math.pi * 2 * k / 24, math.pi * 2 * (k + .5) / 24
                p.poly([(0, 44), (260 * math.cos(a), 44 + 260 * math.sin(a)), (260 * math.cos(b), 44 + 260 * math.sin(b))], '#e6b492')
            tone(p, rect(-60, -1.2, 60, top), 1.5, lambda x, y: (.10 + .40 * cl((math.hypot(x, y - 44) - 34) / 60)) * (int((math.atan2(y - 44, x) % (2 * math.pi)) / (2 * math.pi) * 48) % 2 == 0), BRICK, .85)
            p.disc(0, 44, 50, PAPER, .55)
        floor = rect(-56.4, -110, 56.4, -1.2)
        p.poly(floor, TEAL)
        tone(p, floor, 1.5, lambda x, y: .16 + .75 * cl(-y / 34), DARK)
        p.line([(-56.4, -1.2), (56.4, -1.2)], INK, .8)
        p.disc(0, -2.4, 47, INK, .42, squash=.09)
        for x0 in (-50, 3):                                                      # small print nobody can read
            r = np.random.default_rng(int(x0 + 90))
            for k in range(9):
                y, x = -33 - k * 3.4, x0
                while x < x0 + 44:
                    w = 2 + 5 * r.random()
                    if x + w < x0 + 47:
                        p.line([(x, y), (x + w, y)], PAPER, 1.0, .42, round_=False)
                    x += w + 1.2
        p.poly(rect(-53.6, -74, 53.6, top - 4), None, edge=INK, ew=.5)
        words(p, '46', 0, -71.6, 5, PAPER)
    return Art(-66, -110, 66, top, 15, paint)


def coat(f, opened, c, man=False, count=113597, shake=0., top=200):
    """The whole object. opened 0..1."""
    f.art(page(top))
    sway = .8 * math.sin(f.t * 2.1) + shake
    for side in (-1, 1):
        f.art(sleeve(side), side * 27, 77, sway * (1 if side < 0 else .7), pivot=(side * 27, 77))
    with f.world() as p:                                                         # hook
        q = [(0, 84), (0, 91)] + [(3.4 * math.sin(a), 94.4 - 3.4 * math.cos(a)) for a in np.linspace(0, 4.2, 14)]
        p.line(q, INK, 1.7)
        p.line(q, SAND, .8)
    f.art(cabinet())
    if opened > .01:
        machine(f, c, count)
    for side in (-1, 1):
        leaf(f, side, opened)
    if man:
        crank(f, c)


# --- the open magazine on a table -----------------------------------------------------
@functools.lru_cache(None)
def story_page():
    """A page of plain article: grey lines and two empty picture boxes."""
    def paint(p):
        p.poly(rect(0, 0, 124, 236), PAPER, edge='#a98f62', ew=1)
        tone(p, rect(0, 0, 124, 236), 2.2, lambda x, y: .16 * cl((x - 84) / 40), INK, .5)
        p.box(10, 204, 96, 216, INK)
        p.box(10, 194, 70, 200, BRICK)
        r = np.random.default_rng(8)
        ink(p, rect(10, 118, 114, 184), TEAL, .8, .4)
        tone(p, rect(10, 118, 114, 184), 2.0, lambda x, y: .7 * cl((150 - y) / 40), DARK)
        for x, h_ in ((30, 40), (52, 48), (74, 38), (94, 45)):
            p.disc(x, 118 + h_, 8, SAND, edge=INK, ew=.8)
            with p.clip(rect(10, 118, 114, 184)):
                p.poly(curve([(x - 14, 110), (x - 12, 118 + h_ - 14), (x, 118 + h_ - 7), (x + 12, 118 + h_ - 14), (x + 14, 110)], 6), INK)
        for x0 in (10, 64):
            for k in range(20):
                y, x = 108 - k * 4.6, x0
                while x < x0 + 44:
                    w = 3 + 7 * r.random()
                    p.line([(x, y), (min(x + w, x0 + 50), y)], INK, 1.3, .6, round_=False)
                    x += w + 1.8
        words(p, '45', 60, 5, 7, INK)
    return Art(-1, -1, 125, 237, 7, paint)


@functools.lru_cache(None)
def cloth():
    """The table: a printed check in brick red."""
    def paint(p):
        p.poly(rect(-170, -240, 170, 260), DEEP)
        for k in range(-9, 10):
            p.poly(rect(k * 19 - 5, -240, k * 19 + 5, 260), BRICK, .55)
        for k in range(-13, 15):
            p.poly(rect(-170, k * 19 - 5, 170, k * 19 + 5), BRICK, .55)
        tone(p, rect(-170, -240, 170, 260), 3.0, lambda x, y: .12 + .35 * cl((abs(x) - 60) / 90), INK, .55)
        # a cup and a pair of glasses, seen from above
        p.disc(42, -139, 26, INK, .4)
        p.disc(38, -135, 25, PAPER, edge=INK, ew=1.2)
        p.disc(38, -135, 17, COAT, edge=INK, ew=1)
        p.disc(38, -135, 14, '#4a2415', edge=INK, ew=.8)
        p.line([(55, -135), (66, -128)], INK, 7)
        p.line([(55, -135), (66, -128)], PAPER, 4.6)
        for k in (-1, 1):
            p.disc(-46 + k * 15, -128, 12, SAND, .35, edge=INK, ew=2.4)
        p.line([(-49, -128), (-43, -128)], INK, 2.4)
        p.line([(-73, -128), (-80, -156), (-72, -162)], INK, 2.4)
        p.line([(-19, -128), (-12, -156), (-20, -162)], INK, 2.4)
    return Art(-170, -240, 170, 260, 6, paint)


def flap(f, u, x0=-58., w=120., y0=-110., y1=158.):
    """A page turning over from right to left around the fold at x0. u: 0 lies right, 1 lies left."""
    if not 0 < u < 1:
        return
    a = math.pi * u
    s = 520 / (520 - w * math.sin(a))
    x1, mid = x0 + w * math.cos(a) * s, 40
    t, b = mid + (y1 - mid) * s, mid + (y0 - mid) * s
    corners = [(x0, y1), (x1, t), (x1, b), (x0, y0)]
    quad(f, story_page(), corners if u < .5 else [corners[1], corners[0], corners[3], corners[2]], light=1 - .35 * math.sin(a))


def turn_page(f, i, span=.42):
    """The cut between two scenes: a page flies past the lens."""
    u = (f.t - f.q[i][0] + .16) / span
    if 0 < u < 1:
        z, cx, cy = f.z, f.cx, f.cy
        w = W / z * 1.02
        h = H / z * 1.1
        flap(f, .18 + .82 * ss(u), cx - w / 2 - .04 * w, w, cy - h * .52, cy + h * .52)


# --- the crowd --------------------------------------------------------------------------
@functools.lru_cache(None)
def row(seed):
    def paint(p):
        r = np.random.default_rng(seed)
        for k in range(26):
            doctor(p, -123 + k * 9.84 + r.normal() * .5, .4, 21 + r.normal() * .7, False, int(r.integers(4)), hair=(INK, '#6a4630', SAND, INK)[int(r.integers(4))])
    return Art(-128, -.4, 128, 24, 20, paint)


@functools.lru_cache(None)
def horizon():
    def paint(p):
        p.poly(rect(-60, -110, 60, 110), PAPER)
        with p.clip(rect(-60, 0, 60, 110)):
            for k in range(28):
                a, b = math.pi * 2 * k / 28, math.pi * 2 * (k + .5) / 28
                p.poly([(0, 6), (220 * math.cos(a), 6 + 220 * math.sin(a)), (220 * math.cos(b), 6 + 220 * math.sin(b))], BRICK)
            tone(p, rect(-60, 0, 60, 110), 1.6, lambda x, y: .55 * cl(y / 90), DEEP)
        p.poly(rect(-60, -110, 60, 5), TEAL)
        tone(p, rect(-60, -110, 60, 5), 1.6, lambda x, y: .10 + .85 * cl(-y / 70), DARK)
        r = np.random.default_rng(9)
        for k in range(7):                                                       # the crowd goes on to the horizon
            s = .10 + .025 * k
            y = 5.6 - 24.2 * (s - .10) * .9
            p.poly(rect(-60, y, 60, y + 1.2 * s), INK, .3)
            for x in np.arange(-60 + (k % 2) * 4.9 * s, 60, 9.84 * s):
                h = 21 * s
                p.poly([(x - h * .15, y), (x + h * .15, y), (x + h * .12, y + h * .78), (x - h * .12, y + h * .78)], COAT, edge=INK, ew=h * .03)
                p.line([(x, y + h * .5), (x, y + h * .78)], BRICK, h * .05)
                p.disc(x, y + h * .9, h * .085, SKINS[int(r.integers(4))], edge=INK, ew=h * .02)
                p.poly(rect(x - h * .085, y + h * .92, x + h * .085, y + h * .99), INK)
        for k in range(16):                                                      # long shadows towards the reader
            x = -56 + k * 7.6
            p.poly([(x - 2.4, -39), (x + 2.4, -39), (x * 1.5 + 4.6, -110), (x * 1.5 - 4.6, -110)], INK, .30)
    return Art(-60, -110, 60, 110, 18, paint)


def crowd(f):
    u = f.since(2)
    f.view(0, mix(3, -2, ss(u / 4.5)), mix(9.2, 9.9, ss(u / 4.5)), 930)
    f.art(horizon(), 0, 0)
    rows = 11
    for k in range(rows):                                                        # far rows first
        d = k / (rows - 1)
        s = .26 * (7.6 ** d)
        y = 2.2 - 24.2 * (s - .26)
        on = cl((u + .42) * 7 - (rows - 1 - k) * .45)
        if on <= 0:
            continue
        shift = (4.9 if k % 2 else 0) + 1.1 * math.sin(f.t * 1.3 + k)
        with f.world() as p:
            p.poly(rect(-64, y - .8 * s, 64, y + 1.6 * s), INK, .34)
        n = math.ceil(130 / (240 * s)) if s < .5 else 1
        for j in range(n):
            f.art(row(k % 3), (shift + (j - (n - 1) / 2) * 246) * s, y - (1 - eo(on)) * 14 * s + abs(math.sin(f.t * 5 + k * 1.3)) * .35 * s, scale=s, tone=(mix(.72, 1, d),) * 3)


def counter(f, n, y=330, k=1.):
    """A printed counter with turning wheels, over the picture."""
    if f.clean or k <= 0:
        return
    c, text = f.s.c, f'{int(n):06d}'
    c.save()
    c.translate(540, y + (1 - k) * -500)
    c.scale(1, -1)
    p = Pen(c)
    ink(p, rect(-470, -112, 470, 128), BRICK, 9, 6)
    ink(p, rect(-440, -86, 440, 72), INK, 0, 0)
    words(p, 'DOCTORS ASKED, SAID THE ADS', 0, 86, 32, PAPER)
    for j, d in enumerate(text):
        x = -358 + j * 143 + (0 if j < 3 else 2)
        q = rect(x - 64, -76, x + 64, 62)
        p.poly(q, p.shade(0, 62, 0, -76, [(0, SAND), (.5, COAT), (1, SAND)]))
        roll = (n - int(n)) if j == 5 else 0
        with p.clip(q):
            words(p, d, x, -56 + roll * 130, 128, INK if j < 3 else BRICK)
            if roll:
                words(p, str((int(d) + 1) % 10), x, -56 + roll * 130 - 130, 128, BRICK)
        p.line([(x - 64, -7), (x + 64, -7)], INK, 2, .4)
    p.disc(71, -70, 9, BRICK)
    c.restore()


# --- the number under the glass -----------------------------------------------------------
@functools.lru_cache(None)
def figures():
    """113,597 printed large. Its dots are packs, which only the glass shows."""
    def paint(p):
        c = p.c
        p.poly(rect(-70, -116, 70, 120), PAPER)
        tone(p, rect(-70, -116, 70, 120), 1.7, lambda x, y: .05 + .20 * cl((abs(y - 14) - 30) / 60), BRICK, .8)
        for y in (43, -15):
            p.line([(-52, y), (52, y)], INK, 1.2, round_=False)
            p.line([(-52, y + (2.4 if y > 0 else -2.4)), (52, y + (2.4 if y > 0 else -2.4))], INK, .4, round_=False)
        c.save()
        c.translate(0, -8)
        c.scale(.47, -.47)
        c.select_font_face('Anton', C.FONT_SLANT_NORMAL, C.FONT_WEIGHT_NORMAL)
        c.set_font_size(82)
        w = c.text_extents('113,597')[4]
        c.restore()
        size = 44 * 104 / (w * .47) * .82
        c.save()
        c.translate(0, -8)
        c.scale(1, -1)
        c.set_font_size(size)
        c.select_font_face('Anton', C.FONT_SLANT_NORMAL, C.FONT_WEIGHT_NORMAL)
        w = c.text_extents('113,597')[4]
        c.move_to(-w / 2 + 1.1, 1.1)
        c.text_path('113,597')
        c.set_source_rgba(*col(INK))
        c.fill()
        c.move_to(-w / 2, 0)
        c.text_path('113,597')
        c.set_source_rgba(*col(TEAL))
        c.fill_preserve()
        c.clip()
        c.scale(1, -1)
        for a in range(-23, 24):
            for b in range(0, 26):
                pack(p, a * 2.5 + (b % 2) * 1.25, b * 2.3 + .6, 1.7, 0, 2)
        c.restore()
        r = np.random.default_rng(4)
        for x0 in (-52, 3):
            for k in range(20):
                y, x = -26 - k * 4, x0
                if -63 < y < -41:                                                # quiet strip for the caption
                    continue
                while x < x0 + 44:
                    q = 2 + 5 * r.random()
                    p.line([(x, y), (min(x + q, x0 + 49), y)], INK, 1.1, .5, round_=False)
                    x += q + 1.4
    return Art(-70, -116, 70, 120, 24, paint)


def magnifier(f, x, y, r, zoom, draw_):
    """A real lens: the scene is drawn again, larger, inside the ring."""
    f._bake()
    base, cx, cy, z = f.img, f.cx, f.cy, f.z
    sx, sy = f.px(x, y)
    f.view(x - (sx - W / 2) / (z * zoom), y + (sy - f.mid) / (z * zoom), z * zoom, f.mid)
    f.img = np.zeros_like(base)
    draw_()
    f._bake()
    mask = np.zeros((H, W), np.uint8)
    q = r * z
    cv2.circle(mask, (int(sx), int(sy)), int(q), 255, -1, cv2.LINE_AA)
    m = cv2.merge([mask] * 3)
    f.img = cv2.add(cv2.multiply(base, 255 - m, scale=1 / 255), cv2.multiply(f.img, m, scale=1 / 255))
    f.view(cx, cy, z, f.mid)
    with f.world() as p:
        a = -.95
        g = [(x + r * 1.02 * math.cos(a), y + r * 1.02 * math.sin(a)), (x + r * 2.6 * math.cos(a), y + r * 2.6 * math.sin(a))]
        p.line(g, INK, r * .36)
        p.line(g, DEEP, r * .25)
        p.line([(x + r * 1.0 * math.cos(a), y + r * 1.0 * math.sin(a)), (x + r * 1.25 * math.cos(a), y + r * 1.25 * math.sin(a))], SAND, r * .22)
        p.disc(x, y, r * 1.03, None, edge=INK, ew=r * .17)
        p.disc(x, y, r * 1.03, None, edge=SAND, ew=r * .09)
        p.line([(x + r * .82 * math.cos(b), y + r * .82 * math.sin(b)) for b in np.linspace(1.9, 2.8, 14)], COAT, r * .07, .8)


# --- the clock -------------------------------------------------------------------------------
def giftbox(p, x, y, w, lid=0., turn=0.):
    """A present. lid 0 shut, 1 lifted."""
    h = w * .62
    with p.at(x, y, turn):
        if lid > 0:
            p.poly(rect(-w * .46, h * .8, w * .46, h * 1.0), INK)
        ink(p, rect(-w / 2, 0, w / 2, h), TEAL, w * .022, w * .012)
        tone(p, rect(-w / 2, 0, w / 2, h), w * .045, lambda a, b: .15 + .5 * cl((a + w * .1) / w), DARK)
        p.poly(rect(-w * .09, 0, w * .09, h), BRICK, edge=INK, ew=w * .014)
        with p.at(-w * .1 * lid, h + w * .62 * lid, 14 * lid):
            ink(p, rect(-w * .55, 0, w * .55, w * .17), TEAL, w * .022, w * .012)
            p.poly(rect(-w * .09, 0, w * .09, w * .17), BRICK, edge=INK, ew=w * .014)
            for k in (-1, 1):
                p.poly(curve([(0, w * .17), (k * w * .16, w * .36), (k * w * .30, w * .30), (k * w * .24, w * .18)], 8), BRICK, edge=INK, ew=w * .018)
            p.disc(0, w * .20, w * .05, DEEP, edge=INK, ew=w * .014)


@functools.lru_cache(None)
def dial():
    def paint(p):
        p.poly(rect(-64, -120, 64, 110), DARK)
        tone(p, rect(-64, -120, 64, 110), 1.8, lambda x, y: .10 + .55 * cl(1 - math.hypot(x, y) / 90), TEAL)
        p.disc(1.6, -2, 45, INK, .6)
        p.disc(0, 0, 45, BRICK, edge=INK, ew=1.2)
        p.disc(0, 0, 39.5, PAPER, edge=INK, ew=.8)
        for k in range(60):
            a = math.pi * k / 30
            r0 = 34 if k % 5 == 0 else 36.4
            p.line([(r0 * math.cos(a), r0 * math.sin(a)), (38.6 * math.cos(a), 38.6 * math.sin(a))], INK, .9 if k % 5 == 0 else .35, round_=False)
        p.disc(0, 0, 21, DARK, edge=INK, ew=.8)                                  # cut open in the middle
        tone(p, [(21 * math.cos(a), 21 * math.sin(a)) for a in np.linspace(0, 6.28, 50)], 1.3, lambda x, y: .4 * cl(1 - math.hypot(x, y) / 20), TEAL)
        for a in np.linspace(0, 2 * math.pi, 12, endpoint=False):
            p.disc(42.3 * math.cos(a), 42.3 * math.sin(a), .8, SAND, edge=INK, ew=.25)
    return Art(-64, -120, 64, 110, 14, paint)


def moment(f):
    u = f.since(9)
    half = f.since(9, (f.q[9][1] - f.q[9][0]) * .45)
    k = snap(half / .55)
    f.view(0, mix(-2, 1, ss(u / 2.4)), mix(10.6, 11.6, ss(u / 2.4)), 860)
    f.art(dial())
    with f.world() as p:
        cog(p, -6, -3, 11, f.t * .9, BRICK, 14)
        cog(p, 10.2, 7.4, 8.2, -f.t * 1.2, SAND, 11)
        cog(p, 8, -11.4, 5.4, -f.t * 1.75, TEAL, 9)
        g = math.radians(118)                                                    # the gift stands still
        q = math.radians(mix(-62, 62, k))                                        # the question slides up behind it
        ring_ = [(38 * math.cos(a), 38 * math.sin(a)) for a in np.linspace(q, g, 30)]
        p.line(ring_, BRICK, 2.2)
        for a in (g, q):
            p.disc(29 * math.cos(a) + .6, 29 * math.sin(a) - .7, 10.4, INK, .5)
            p.disc(29 * math.cos(a), 29 * math.sin(a), 10.4, COAT, edge=INK, ew=.9)
        giftbox(p, 29 * math.cos(g), 29 * math.sin(g) - 6, 12)
        words(p, '?', 29 * math.cos(q), 29 * math.sin(q) - 6.6, 18, BRICK)
        a = math.radians(mix(118, 62, cl((u * 1.5) % 1.0) ** 2))
        p.line([(-6 * math.cos(a), -6 * math.sin(a)), (24 * math.cos(a), 24 * math.sin(a))], INK, 1.5)
        p.disc(0, 0, 2.1, BRICK, edge=INK, ew=.6)
        p.poly(rect(-64, -78, 64, -75), INK)                                     # gift, question, gift, question
        p.poly(rect(-64, -83, 64, -78), SAND, edge=INK, ew=.7)
        for k in range(9):
            x = -72 + ((k * 18 + f.t * 16) % 162)
            if k % 2:
                clipboard(p, x, -58, 16, 1, 0)
            else:
                giftbox(p, x, -75, 13)
        for x in np.arange(-60, 64, 10):
            p.disc(x, -80.5, .8, INK)


# --- today ---------------------------------------------------------------------------------------
def star(p, x, y, r, fill, w=.4):
    ink(p, [((r if k % 2 == 0 else r * .42) * math.cos(math.pi * (.5 + k / 5)) + x, (r if k % 2 == 0 else r * .42) * math.sin(math.pi * (.5 + k / 5)) + y) for k in range(10)], fill, w, 0)


@functools.lru_cache(None)
def shelf():
    """Four things of today, still without a coat."""
    def paint(p):
        p.poly(rect(-128, -110, 128, 120), PAPER)
        tone(p, rect(-128, -36, 128, 120), 1.9, lambda x, y: .10 + .42 * cl((y + 10) / 90), TEAL, .9)
        for k in range(16):                                                      # more boxes far behind
            x = -122 + k * 16.4
            h = 34 + 14 * ((k * 7) % 5) / 4
            p.poly(rect(x, -36, x + 13, -36 + h), TEAL, .30)
            p.poly(rect(x + 2, -36 + h * .55, x + 11, -36 + h * .8), PAPER, .5)
        for x in (-66, -22, 22, 66):
            p.disc(x + 4, -36, 20, INK, .28, squash=.12)
        # a pump bottle
        ink(p, curve([(-81, -35), (-81, 4), (-77, 11), (-66, 13), (-55, 11), (-51, 4), (-51, -35), (-66, -36)], 6), TEAL, .9, .4)
        ink(p, rect(-71, 12.6, -61, 18), COAT, .8, .3)
        ink(p, rect(-67.6, 18, -64.4, 25), COAT, .7, .3)
        ink(p, [(-84, 28), (-84, 25), (-72, 24.6), (-59, 24.6), (-59, 32), (-73, 32), (-80, 31)], COAT, .9, .3)
        ink(p, rect(-77, -2, -55, 7), PAPER, .6, .2)
        for k in range(3):
            p.disc(-71 + k * 5, 2.6, 1.7, BRICK, edge=INK, ew=.4)
        # a phone with five stars
        p.box(-38, -36, -6, 33, INK, r=4)
        p.box(-36, -33, -8, 30.4, '#cfe5d8', edge=INK, ew=.4, r=2.4)
        for k in range(5):
            star(p, -32.4 + k * 5.2, 17, 2.7, BRICK, .35)
        p.poly(rect(-32, 22, -12, 25.4), DARK)
        for k in range(2):
            p.line([(-32, 10.6 - k * 3.4), (-13 - k * 5, 10.6 - k * 3.4)], INK, .8, .6)
        # a jar of capsules
        ink(p, rect(6, -36, 38, 18), '#e0a052', .9, .4)
        with p.clip(rect(6, -36, 38, 18)):
            r = np.random.default_rng(6)
            for a in range(8):
                for b in range(10):
                    x, y, t = 8 + a * 4.2, -10 + b * 2.4, r.random() * 3
                    if b < 8:
                        p.line([(x - 1.4 * math.cos(t), y - 1.4 * math.sin(t)), (x, y)], COAT, 2.4)
                        p.line([(x, y), (x + 1.4 * math.cos(t), y + 1.4 * math.sin(t))], BRICK, 2.4)
            p.poly(rect(8, -36, 11, 18), COAT, .5)
        p.poly(rect(6, -36, 38, 18), None, edge=INK, ew=.9)
        ink(p, rect(3.6, 18, 40.4, 31), COAT, .9, .4)
        for x in np.arange(6, 40, 2.7):
            p.line([(x, 19.6), (x, 29.4)], INK, .45)
        # a carton
        ink(p, rect(50, -36, 82, 10), COAT, .9, .4)
        ink(p, [(50, 10), (56, 26), (76, 26), (82, 10)], BRICK, .9, .4)
        ink(p, rect(56, 26, 76, 32), BRICK, .9, .3)
        p.line([(56, 26), (66, 10), (76, 26)], INK, .6)
        p.poly(curve([(50, -4), (58, 2), (66, -3), (74, 3), (82, -2), (82, -20), (50, -20)], 6), TEAL)
        # the board
        ink(p, rect(-128, -42, 128, -36), BRICK, .9, .3)
        tone(p, rect(-128, -42, 128, -36), 1.1, lambda x, y: .5 * cl((-38 - y) / 3), DEEP)
        p.poly(rect(-128, -110, 128, -42), DARK)
        tone(p, rect(-128, -110, 128, -42), 1.7, lambda x, y: .55 * cl((y + 96) / 50), TEAL)
        for k in range(9):                                                       # price tags hang from it
            x = -112 + k * 28
            p.line([(x, -42), (x, -57)], INK, .4)
            ink(p, [(x - 7, -60), (x, -56), (x + 7, -60), (x + 7, -70), (x - 7, -70)], SAND, .6, .3)
            p.disc(x, -59, .8, INK)
            words(p, '$', x, -68.6, 8, BRICK)
    return Art(-128, -110, 128, 120, 13, paint)


@functools.lru_cache(None)
def jacket():
    """A small white coat for things."""
    w, h = 36., 38.

    def paint(p):
        for k in (-1, 1):
            with p.at(0, 0, 0, 1, sx=-k):
                limb(p, [(-w * .47, h * .86), (-w * .60, h * .50), (-w * .55, h * .16)], COAT, w * .15, .5)
                half = [(-w * .53, 0), (-w * .51, h * .8), (-w * .34, h), (-w * .20, h * 1.02), (0, h * .52), (0, 0)]
                ink(p, half, COAT, .8, .3)
                tone(p, half, 1.1, lambda a, b: .5 * cl(1 - (a + w * .53) / (w * .2)), TEAL, .75)
                p.poly([(-w * .20, h * 1.02), (-w * .36, h * .74), (-w * .22, h * .74), (-w * .26, h * .66), (0, h * .44), (0, h * .52)], COAT, edge=INK, ew=.6)
                p.box(-w * .44, h * .10, -w * .14, h * .32, None, edge=INK, ew=.5)
        for y in (.34, .20, .07):
            p.disc(1.6, h * y, .9, PAPER, edge=INK, ew=.4)
        for k in (-1, 1):
            p.line(curve([(k * w * .17, h * 1.0), (k * w * .23, h * .70), (k * w * .08, h * .46)], 8, False), INK, 1.9)
            p.line(curve([(k * w * .17, h * 1.0), (k * w * .23, h * .70), (k * w * .08, h * .46)], 8, False), BRICK, 1.1)
        p.disc(-w * .07, h * .42, 2.0, SAND, edge=INK, ew=.6)
    return Art(-27, -1, 27, 40, 16, paint)


# --- who paid, who counted, what was handed over -------------------------------------------------------
def coin(p, x, y, r, turn=0.):
    p.disc(x + r * .1, y - r * .1, r, INK)
    p.disc(x, y, r, '#e3b06a', edge=INK, ew=r * .12, squash=max(.18, abs(math.cos(turn))))
    if abs(math.cos(turn)) > .5:
        words(p, '$', x, y - r * .52, r * 1.4, INK)


def paid(f):
    u, half = f.since(12), (f.q[12][1] - f.q[12][0]) * .5
    k = snap((u - half + .1) / .34)
    f.view(0, 0, 10, 860)
    with f.world() as p:
        p.poly(rect(-60, -110, 60, 90), COAT)
        tone(p, rect(-60, -110, 60, 90), 2.4, lambda x, y: .42 * cl(1 - abs(x + 47 + y * .05) / 6) + .30 * cl(1 - abs(x - 38 + y * .04) / 4) + .55 * cl((-46 - y) / 40), TEAL, .8)
        p.poly([(45, 90), (45, -110), (60, -110), (60, 90)], BRICK, edge=INK, ew=1.1)          # the other front, lined in red
        tone(p, rect(45, -110, 60, 90), 1.8, lambda x, y: .6 * cl((52 - x) / 7), DEEP)
        p.line([(42, 90), (42, -110)], INK, .4, .7, dash=[1.8, 1.3])
        for y in (62, 26, -10, -46, -82):
            p.disc(36.4, y, 3.4, PAPER, edge=INK, ew=.9)
            for a, b in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
                p.disc(36.4 + a, y + b, .5, INK)
        # till, cut open: coins drop through the slot into a white pocket
        with p.at(mix(-8, -8, k), mix(-6, 22, k), 0, mix(1.0, .62, k)):
            for j in range(6):
                v = (f.t * 1.1 + j / 6) % 1
                coin(p, -3 + 5 * math.sin(j * 2.4), mix(58, 2, v * v), 5.2, f.t * 7 + j)
            pocket = [(-31, 12), (-30, -30), (-24, -36), (24, -36), (30, -30), (31, 12)]
            ink(p, pocket, COAT, 1.1, .5)
            tone(p, pocket, 1.7, lambda x, y: .45 * cl((-14 - y) / 22) + .4 * cl((abs(x) - 22) / 9), TEAL, .8)
            p.poly(rect(-27, -33, 27, 6), None, edge=INK, ew=.35)
            cut = curve([(-21, -28), (-20, 0), (-6, 3), (8, 0), (21, 2), (20, -27), (4, -30)], 10)
            p.poly(cut, DARK, edge=INK, ew=.9)
            with p.clip(cut):
                r = np.random.default_rng(2)
                fill = 4 + 6 * cl(u / 1.4)
                for j in range(46):
                    coin(p, -20 + 40 * r.random(), -30 + fill * 1.5 * (j / 46) + 2 * r.random() + 3, 4.6, 0 if j % 3 else 1.1)
            p.poly([(-32.5, 7), (32.5, 7), (32, 14), (-32, 14)], COAT, edge=INK, ew=1.0)
            p.line([(-31, 8.6), (31, 8.6)], INK, .35, .8, dash=[1.6, 1.2])
        if k > 0:
            y = mix(-150, -42, k)
            p.poly([(-60, y - 90), (60, y - 90), (60, y + 44), (-60, y + 32)], TEAL, edge=INK, ew=1.4)
            tone(p, [(-60, y - 80), (60, y - 80), (60, y + 44), (-60, y + 32)], 3.0, lambda a, b: .12 + .7 * cl((y + 16 - b) / 70), DARK)
            press_ = max(0, math.sin(f.t * 16)) ** 2
            with p.at(3, y + 7, -7, 1.06):                                       # a hand counter, one click per head
                limb(p, [(-66, -34), (-30, -15)], BRICK, 17, .9)
                limb(p, [(-34, -17.2), (-27.4, -13.8)], COAT, 18.4, .8)
                ink(p, curve([(-31, -5), (-24, -24), (-8, -25), (10, -22), (14, 0), (4, 16), (-14, 18), (-24, 8)], 8), SKINS[0], .9, .3)
                p.disc(1, -1, 19.4, INK)
                p.disc(0, 0, 18.4, SAND, edge=INK, ew=1)
                tone(p, [(18 * math.cos(a), 18 * math.sin(a)) for a in np.linspace(0, 6.28, 40)], 1.5, lambda a, b: .55 * cl((a - b) / 30), DEEP, .8)
                p.disc(0, 0, 15.8, None, edge=INK, ew=.4)
                p.box(-2.6, 17.2 - 2.2 * press_, 6.6, 23.4 - 2.2 * press_, BRICK, edge=INK, ew=.9, r=1)
                p.poly(rect(-15.4, -4.8, 15.4, 5.4), INK)
                last = 90 + (f.t * 5) % 7.99
                for j, d in enumerate(f'{int(113500 + last):06d}'):
                    p.poly(rect(-14.6 + j * 4.9, -3.9, -10.2 + j * 4.9, 4.5), COAT)
                    words(p, d, -12.4 + j * 4.9, -3.1, 7.0, BRICK if j > 2 else INK)
                words(p, 'YES', 0, 8.6, 4.4, INK)
                limb(p, [(-25, 2), (-17, 17), (-3, 27.4 - 2.2 * press_), (3.4, 26.8 - 2.2 * press_)], SKINS[0], 7.2, .9)
                p.disc(4.4, 28.2 - 2.2 * press_, 1.9, COAT, .8, edge=INK, ew=.4)
                for j in range(4):                                               # finger tips come round from behind
                    a = math.radians(-27 - j * 20)
                    limb(p, [(20.6 * math.cos(a), 20.6 * math.sin(a)), (14.2 * math.cos(a), 14.2 * math.sin(a) - .6)], SKINS[0], 5.0, .8)


def handed(f):
    u = f.since(13)
    lift = eo((u - (f.q[13][1] - f.q[13][0]) * .42) / .5)
    f.view(0, mix(3, 6, ss(u / 1.6)), mix(10.4, 11.6, ss(u / 1.8)), 900)
    with f.world() as p:
        p.poly(rect(-64, -100, 64, 100), PAPER)
        for k in range(26):
            a = 2 * math.pi * k / 26 + f.t * .16
            b = a + math.pi / 26
            p.poly([(0, 4), (150 * math.cos(a), 4 + 150 * math.sin(a)), (150 * math.cos(b), 4 + 150 * math.sin(b))], '#e39a78' if k % 2 else '#d98563', .9)
        p.disc(0, 6, 34 + 3 * math.sin(f.t * 5), PAPER, .8 * lift)
        if lift > 0:
            for k in range(5):
                w = eo(cl(lift * 1.6 - k * .12))
                pack(p, (-18 + k * 9) * w, 4 + 26 * w - abs(k - 2) * 3.4 * w + .6 * math.sin(f.t * 5 + k), 15, (-24 + 12 * k) * -w, 3)
        giftbox(p, 0, -20, 44, lift)
        for k in (-1, 1):                                                        # two white sleeves receive it
            with p.at(0, 0, 0, 1, sx=k):
                limb(p, [(66, -62), (37, -26)], COAT, 21, 1.0)
                p.line([(58, -60), (33, -29)], TEAL, 2.4, .4)
                p.line([(39.5, -15.8), (28.6, -32.4)], INK, .9)
                p.line([(43.2, -20.8), (33.4, -36.4)], INK, .5, .8)
                ink(p, curve([(35, -17), (28, -11), (20, -10), (13, -14), (12, -20), (17, -26), (25, -31.6), (30, -31)], 8), SKINS[1], 1.0, .3)
                for j in range(3):
                    p.line([(13.6 + j * .8, -17.6 - j * 3), (21 + j * .8, -16.6 - j * 3.2)], INK, .5)
        p.poly(rect(-64, -110, 64, -58), DARK)
        tone(p, rect(-64, -76, 64, -42), 2.6, lambda x, y: 1.0 * cl((-42 - y) / 18), DARK)


# --- the film -----------------------------------------------------------------------------------------
CYCLE = .78


def draw(f):
    i, t = f.i, f.t
    if i == 0:
        f.view(*f.track([(0, (0, 40.6, 9.0)), ((0, .9), (0, 40.2, 9.35))], 1.6))
        coat(f, mix(.93, 1, snap(t / .5)), t * CYCLE * 1.25 + .3, man=True, shake=2.5 * math.exp(-t * 3) * math.sin(t * 14))
        half = (f.q[0][1] - f.q[0][0]) * .5
        for k in range(9):                                                       # packs drop out of the machine
            u = f.since(0, half - .1 + k * .07)
            if 0 < u < 1.3:
                with f.world() as p:
                    pack(p, -16 + k * 4.2 + (k % 3 - 1) * 13 * u, 24 + 26 * u - 70 * u * u + 6 * (k % 2), 8.5, (k % 5 - 2) * 170 * u, 3)
        ribbon(f, 0, 'THIS COAT', 268, 140, INK, PAPER, delay=-1)
        ribbon(f, 0, 'SOLD CIGARETTES', 432, 146, BRICK, PAPER, delay=-1, side=1)
    elif i == 1:
        f.view(*f.track([(1, (-22, 22, 4.3)), ((1, .2), (-6, 20, 5.0))], 1.7), 860)
        f.art(cloth(), -4, 6)
        with f.world() as p:
            p.poly(rect(-190, -117, 72, 152), INK, .45)
        quad(f, story_page(), [(-178, 158), (-58, 158), (-58, -110), (-178, -110)])
        coat(f, 0, t, top=158)
        with f.world() as p:
            p.poly(rect(-66, -110, -56, 158), p.shade(-66, 0, -56, 0, [(0, INK, 0), (.45, INK, .5), (1, INK, 0)]))
            for k in range(5):                                                   # paper doctors stand up on the word
                a = f.since(1, (f.q[1][1] - f.q[1][0]) * .62 + (2 - abs(k - 2)) * -.07 + .1)
                if a > 0:
                    with p.at((k - 2) * 21, -20 - abs(k - 2) * -4, 0, 1, sx=1):
                        doctor(p, 0, 0, 44 * snap(a / .34), False, k, hair=(INK, '#6a4630', INK, SAND, INK)[k])
        flap(f, .12 + .88 * ss(f.since(1, -.12) / .62))
        press(f)
        ribbon(f, 1, '1946', 330, 215, TEAL, PAPER, delay=.0, turn=-4)
        return
    elif i == 2:
        crowd(f)
        press(f)
        go = f.q[2][0] + .30 * (f.q[2][1] - f.q[2][0])
        n = 113597 * eo((t - go + .5) / (f.q[2][1] - go - .2))
        counter(f, n if n < 113590 else 113597, 350, snap(f.since(2, .05) / .3))
        turn_page(f, 2)
        return
    elif i == 3:
        f.view(*f.track([(3, (0, 14, 9.4)), ((3, .2), (0, 12, 10.3))], 2.2), 760)
        f.art(figures())
        u = ss(f.since(3, .1) / 2.0)
        magnifier(f, mix(-36, 33, u), mix(9, 17, u) + 2 * math.sin(t * 2), 15.5, 2.7, lambda: f.art(figures()))
        press(f)
        ribbon(f, 3, 'SO EXACT', 372, 170, INK, PAPER, delay=.05, turn=-3)
        turn_page(f, 3, .36)
        return
    elif i == 4:
        k = snap(f.since(4, .22) / .75)
        f.view(*f.track([(4, (0, 42, 9.6)), ((4, .30), (0, 40, 12.2))], .9))
        coat(f, cl(k, 0, 1.03), t * CYCLE, shake=3 * math.exp(-max(0, f.since(4, .3)) * 3) * math.sin(t * 16) * (f.since(4) > .25))
        turn_page(f, 4, .34)
    elif i == 5:
        f.view(*f.track([(5, (24, 28, 12.5)), ((5, .05), (34, 18.5, 18.5)), ((5, 1.35), (35, 18.5, 20.5))], .55), 880)
        coat(f, 1, t * CYCLE * 1.4, man=True)
        ribbon(f, 5, 'NOT A LAB', 360, 190, INK, PAPER, delay=(f.q[5][1] - f.q[5][0]) * .48, turn=-3)
    elif i in (6, 7, 8):
        slow = f.q[6][0]
        c = (t - slow) * CYCLE + .30                                              # the belt keeps its rhythm through three lines
        keys = [(6, (-9, 41, 16.5)), ((6, .25), (-13.5, 38, 25)), (7, (1.5, 38.6, 26)), ((7, 1.2), (2.4, 38.4, 29)), (8, (1, 35, 40)), ((8, .5), (.8, 33.6, 48))]
        if i == 8:
            c = (f.q[8][0] - slow) * CYCLE + .30
            c = math.floor(c) + .70 + .02 * math.sin(t * 6)
        f.view(*f.track(keys, .45), 900)
        coat(f, 1, c)
        if i == 6:
            ribbon(f, 6, '1. A GIFT', 350, 185, BRICK, PAPER, delay=(f.q[6][1] - f.q[6][0]) * .52)
        elif i == 7:
            ribbon(f, 7, '2. A QUESTION', 350, 165, TEAL, PAPER, delay=.12, side=1, turn=3)
        else:
            with f.world() as p:
                k = snap(f.since(8, .28) / .3)
                if k > 0:
                    pts = [(0 + (10.6 if j % 2 else 7.6) * k * math.cos(j * math.pi / 14 + t * .5), 33.4 + (10.6 if j % 2 else 7.6) * k * math.sin(j * math.pi / 14 + t * .5)) for j in range(28)]
                    ink(p, pts, PAPER, .4, .12)
                    doctor(p, 0, 24.4, 15.6, True, 1, hair=INK, look=1)
                    pack(p, 0, 32.7 + .15 * math.sin(t * 9), 4.6 * (.7 + .3 * k), 0, 3, 3.3)
                    for q in (-1, 1):
                        p.disc(q * 1.7, 32.1, .62, SKINS[1], edge=INK, ew=.2)
    elif i == 9:
        moment(f)
        press(f)
        ribbon(f, 9, 'GIFT FIRST', 300, 165, BRICK, PAPER, delay=(f.q[9][1] - f.q[9][0]) * .5)
        turn_page(f, 9, .36)
        return
    elif i == 10:
        d = f.q[10][1] - f.q[10][0]
        f.view(*f.track([(10, (15, 62, 21)), ((10, .42 * d), (0, 40.2, 9.35))], .55), 930)
        coat(f, 1, t * CYCLE * 1.3, man=True)
        press(f)
        if f.since(10) < .42 * d:
            ribbon(f, 10, 'LOOKS LIKE SCIENCE', 390, 130, INK, PAPER, delay=.05, turn=-3)
        else:
            ribbon(f, 10, 'A GIFT', 268, 140, BRICK, PAPER, delay=.56 * d)
            ribbon(f, 10, 'THEN A QUESTION', 432, 146, TEAL, PAPER, delay=.78 * d, side=1)
        return
    elif i == 11:
        d = f.q[11][1] - f.q[11][0]
        f.view(*f.track([(11, (-46, 0, 10.4)), ((11, .30 * d), (-16, 0, 10.7)), ((11, .66 * d), (40, 0, 11.0))], .5), 900)
        f.art(shelf())
        for k, x in enumerate((-66, -22, 22, 66)):                               # and each one gets its coat
            u = f.since(11, d * (.05, .24, .56, .74)[k])
            if u > 0:
                v = snap(u / .32)
                f.art(jacket(), x, -36 + 70 * (1 - v), 9 * math.sin(u * 22) * math.exp(-u * 7), pivot=(0, 0))
        press(f)
        ribbon(f, 11, 'EXPERTS RECOMMEND', 350, 140, INK, PAPER, delay=.42 * d)
        turn_page(f, 11, .40)
        return
    elif i == 12:
        paid(f)
        press(f)
        half = (f.q[12][1] - f.q[12][0]) * .5
        if f.since(12) < half - .06:
            ribbon(f, 12, 'WHO PAID?', 330, 190, INK, PAPER, delay=0)
        else:
            ribbon(f, 12, 'WHO COUNTED?', 330, 165, INK, PAPER, delay=half - .06, side=1, turn=3)
        return
    elif i == 13:
        handed(f)
        press(f)
        ribbon(f, 13, 'WHAT CAME FIRST?', 320, 150, INK, PAPER, delay=.10)
        return
    else:
        u = f.since(14)
        k = snap((u - .35) / .8)
        f.view(*f.track([(14, (0, 43, 10.8)), ((14, .2), (0, 40.6, 9.0))], 1.3))
        coat(f, mix(0, .93, cl(k, 0, 1.05)), (t - f.total) * CYCLE * 1.25 + .3 + 8, man=k > .2)
        turn_page(f, 14, .36)
    press(f)


def cover(f):
    f.view(0, 48.5, 9.3, 1180)
    coat(f, 1, 5.80, man=True)
    with f.world() as p:                                                         # what falls out of the trusted coat
        pts = [((25 if j % 2 else 17.5) * math.cos(j * math.pi / 13 + .12), 37 + (25 if j % 2 else 17.5) * math.sin(j * math.pi / 13 + .12)) for j in range(26)]
        ink(p, [(x + 1.2, y - 1.4) for x, y in pts], INK, 0, 0)
        ink(p, pts, PAPER, .9, .2)
        tone(p, pts, 1.2, lambda x, y: .5 * cl((math.hypot(x, y - 37) - 13) / 10), BRICK, .9)
        pack(p, 0, 35.5, 26, -8, 3, 18)
    press(f)
    saved, f.t = f.t, 1.
    ribbon(f, 0, 'GIFT FIRST.', 300, 225, BRICK, PAPER, delay=-3, until=13)
    ribbon(f, 0, 'THEN ASK.', 520, 205, INK, PAPER, delay=-3, until=13)
    f.t = saved


def sound(m):
    m.score('lounge')
    m.fx(m.boom(1.6), 0, .6)
    m.fx(m.whoosh(.35, 500, 5000), 0, .4)
    half = (m.q[0][1] - m.q[0][0]) * .5
    for k in range(9):
        m.fx(m.knock(260 + 30 * (k % 4)), m.at(0) + half + .45 + k * .07, .34, (k % 3 - 1) * .5)
    for k in range(int(m.q[1][0] * 3)):                                          # the machine runs
        m.fx(m.clank(300 + 60 * (k % 2)), .1 + k / 3, .16, .4)
    for i in (1, 2, 3, 4, 9, 11, 14):                                            # paper
        m.fx(m.whoosh(.42, 900, 7000), m.at(i) - .2, .6)
        m.fx(m.crack()[:int(.12 * 48000)], m.at(i) + .16, .10)
    m.fx(m.boom(1.6, 50), m.at(1) + .05, .6)
    d = m.q[1][1] - m.q[1][0]
    for k in range(5):
        m.fx(m.knock(320), m.at(1) + d * .62 + abs(k - 2) * .07, .4, (k - 2) * .35)
    go, d = m.at(2) + .1, m.q[2][1] - m.q[2][0]
    for k in range(int(d * 16)):
        m.fx(m.tick(1100 + 25 * (k % 9)), go + k / 16, .22, (k % 5 - 2) * .2)
    m.fx(m.bell(1.6, 880), m.q[2][1] - .15, .5)
    m.fx(m.ping(81, 1.4), m.at(3) + .8, .3)
    m.fx(m.ping(76, 1.4), m.at(3) + 1.5, .25)
    m.fx(m.groan(1.0, 120, 90), m.at(4) + .15, .7)
    m.fx(m.boom(2, 42), m.at(4) + .55, .9)
    m.fx(m.clank(190), m.at(4) + .62, .6)
    for i, j in ((5, 9), (10, 11)):                                              # gears
        for k in range(int((m.at(j) - m.at(i)) * 4)):
            m.fx(m.clank(240 + 90 * (k % 2)), m.at(i) + k / 4, .15, .35)
    m.fx(m.boom(1.6, 46), m.at(5) + (m.q[5][1] - m.q[5][0]) * .48, .8)
    d = m.q[6][1] - m.q[6][0]
    m.fx(m.whoosh(.35, 400, 2500, False), m.at(6) + d * .42, .4, -.3)
    m.fx(m.knock(150), m.at(6) + d * .56, .9, -.3)
    m.fx(m.bell(1.2, 1046), m.at(6) + d * .56, .35, -.3)
    m.fx(m.knock(220), m.at(7) + .15, .8)
    for k in range(3):
        m.fx(m.tick(2100), m.at(7) + .6 + k * .16, .4, .2)
    m.fx(m.heart(), m.at(8) + .1, .8)
    d = m.q[9][1] - m.q[9][0]
    for k in range(int(d * 4)):
        m.fx(m.tick(1500 if k % 2 else 1900), m.at(9) + k / 4, .4)
    m.fx(m.whoosh(.5, 300, 3000), m.at(9) + d * .42, .5)
    m.fx(m.clank(150), m.at(9) + d * .62, .8)
    d = m.q[10][1] - m.q[10][0]
    m.fx(m.boom(1.6), m.at(10), .5)
    m.fx(m.whoosh(.5, 300, 3500, False), m.at(10) + d * .40, .5)
    m.fx(m.knock(160), m.at(10) + d * .58, .9, -.4)
    m.fx(m.knock(130), m.at(10) + d * .80, .9, .4)
    for k in range(3):
        m.fx(m.ping(79 + 4 * k, 1.2), m.at(11) + .25 + k * .16, .28, (k - 1) * .5)
    d = m.q[12][1] - m.q[12][0]
    for k in range(6):
        m.fx(m.ping(93 - k % 3, .5), m.at(12) + .05 + k * .13, .22, (k % 3 - 1) * .3)
    for k in range(6):
        m.fx(m.tick(1300), m.at(12) + d * .52 + k * .13, .45, .3)
    m.fx(m.clank(210), m.at(12) + d * .46, .5)
    d = m.q[13][1] - m.q[13][0]
    m.fx(m.whoosh(.6, 300, 5000), m.at(13) + d * .36, .5)
    for k in range(5):
        m.fx(m.bell(1.2, (784, 988, 1175, 1318, 1568)[k]), m.at(13) + d * .44 + k * .06, .25, (k - 2) * .3)
    m.fx(m.groan(.9, 120, 90), m.at(14) + .3, .6)
    m.fx(m.boom(1.8, 42), m.at(14) + .7, .6)
