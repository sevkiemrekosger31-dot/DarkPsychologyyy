"""Two dummy mothers cut in half in a laboratory at night: one holds a milk tank, the other a small furnace. One long gliding shot, no cuts.

Units: a mother is 107 high and stands on y = 0. The laboratory runs from x = -120 to 82, then comes a wall, and behind the wall a home from x = 92 to 250.
"""
import functools
import math

import cv2
import numpy as np

from studio.cut import H, W, WHITE, Art, cl, col, eo, mix, ss
from studio.mind import curve, figure, mix_hex

ID = 'cloth-mother'
TOPIC = 'Contact comfort'
KIND = 'why you do this'
OBJECT = 'two mothers cut in half'
TITLE = 'Why Baby Monkeys Chose the Mother With No Milk'
ABOUT = ('In 1958 Harry Harlow described eight newborn monkeys with two dummy mothers each, one of wire, one of cloth. For four of them only the wire one gave milk. '
         'When a moving toy scared them, they went to the cloth one, whichever had fed them. Both dummies were kept warm: the furnace is a picture of comfort, '
         'not of heat. By the standards of today the work was cruel. The step from monkeys to human relationships is ours, not a finding of the study.')
TAGS = ['Dark Psychology', 'Attachment', 'Relationship Psychology', 'Harlow Experiment', 'Psychology Facts']
SOURCES = [
    ('Eight newborn monkeys, each with a wire and a cloth mother; for four of them only the wire mother gave milk', 'https://psychclassics.yorku.ca/Harlow/love.htm'),
    ('The cloth mother was covered with sponge rubber and terry cloth; both mothers were warmed', 'https://psychclassics.yorku.ca/Harlow/love.htm'),
    ('Frightened by a moving toy, the infants went to the cloth mother, whichever mother had fed them', 'https://psychclassics.yorku.ca/Harlow/love.htm'),
    ('When only the wire mother had food, the infants fed there and returned to the cloth mother', 'https://www.psychologicalscience.org/publications/observer/obsonline/harlows-classic-studies-revealed-the-importance-of-maternal-contact.html'),
    ('The result spoke against the idea that infants bond with whoever feeds them', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9305880'),
]
LINES = [
    ('Only one of these mothers has *milk.*|The babies want the *other.*', None, .42),
    ('The first is bare *wire.*|Inside her, a full *tank.*', None, .36),
    ('The second is *cloth*|over sponge rubber.|Not a *drop* of milk.', None, .46),
    ('Psychologist *Harry Harlow*|built them for|eight newborn *monkeys.*', None, .40),
    ("By today's standards,|it was *cruel.*", None, .46),
    ('Then something strange|*rolled* toward them.', None, .30),
    ('Frightened, they did not run|to the *milk.*', None, .34),
    ('They ran to the *cloth.*|Even the ones the *wire* had fed.', None, .48),
    ('Food kept them *alive.*|*Comfort* is what they held on to.', None, .46),
    ('Monkeys are not people.|The next step is *ours,* not his.', None, .36),
    ("'But he pays for *everything.*'|That only describes the *tank.*", 'But he pays for everything. That only describes the tank.', .46),
    ('So ask one question.|When you are *scared,*', None, .14),
    ('does this person make you *calmer?*|Or more *afraid?*', None, .46),
    ('And which of the two|do you come *home* to?', None, .40),
]

NIGHT, DUSK, STEEL, MOON, EMBER, MILK = '#0a111d', '#1b2a40', '#8da5bd', '#c3daf0', '#ff9438', '#eef5fb'
WIRE_X, CLOTH_X = -27., 27.
SLIDE = .20                                                                      # how much slower the back walls move


# --- shapes -------------------------------------------------------------------------
def shifted(pts, d, close=True):
    """The same line moved d to its left side (inwards for a counter-clockwise outline)."""
    a = np.array(pts, float)
    b, c = (np.roll(a, 1, 0), np.roll(a, -1, 0)) if close else (np.vstack([a[:1], a[:-1]]), np.vstack([a[1:], a[-1:]]))
    t = c - b
    t /= np.maximum(1e-6, np.hypot(t[:, 0], t[:, 1]))[:, None]
    return [tuple(q) for q in a + np.stack([-t[:, 1], t[:, 0]], 1) * d]


def inset(pts, d, n=170, k=16):
    """An outline d further in, without the knots that simple shifting makes in tight corners."""
    a = np.array(pts, float)
    x0, y0 = a.min(0) - 2
    w, h = ((a.max(0) - a.min(0) + 4) * k).astype(int)
    m = np.zeros((h, w), np.uint8)
    cv2.fillPoly(m, [((a - (x0, y0)) * k).astype(np.int32)], 255)
    m = (cv2.distanceTransform(m, cv2.DIST_L2, 5) > d * k).astype(np.uint8)
    c = max(cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=len)[:, 0].astype(float)
    if cv2.contourArea(c.astype(np.float32), True) < 0:
        c = c[::-1]
    c = np.stack([np.convolve(np.r_[v[-9:], v, v[:9]], np.ones(19) / 19, 'valid') for v in c.T], 1)
    return [(x / k + x0, y / k + y0) for x, y in c[np.linspace(0, len(c) - 1, n, endpoint=False).astype(int)]]


BODY = curve([(-5, 81), (-14, 77.6), (-19.6, 69), (-17.4, 57), (-15.4, 48), (-18.4, 33), (-22.6, 16), (-24.4, 4), (-20, 2.4), (0, 2), (20, 2.4), (24.4, 4), (22.6, 16), (18.4, 33), (15.4, 48), (17.4, 57), (19.6, 69), (14, 77.6), (5, 81)], 8)
ARM = curve([(-15.6, 73), (-22.4, 64), (-25, 53), (-20.6, 43.6), (-12.4, 39.6), (-4.6, 40.4)], 10, False)
TORSO = curve([(-3.4, 58.6), (-9, 57), (-11.4, 52), (-9.4, 43), (-8.6, 34), (-8.8, 28), (0, 27), (8.8, 28), (8.6, 34), (9.4, 43), (11.4, 52), (9, 57), (3.4, 58.6)], 8)
turned = lambda pts: [(-x, y) for x, y in pts]


def mesh(p, pts, step, colour, w, a, lean=1.15):
    """Diamond wire inside an outline."""
    xs, ys = [q[0] for q in pts], [q[1] for q in pts]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    r = (y1 - y0) / lean
    with p.clip(pts):
        for s in (-1, 1):
            for x in np.arange(x0 - r, x1 + r, step):
                p.line([(x, y0), (x + s * r, y1)], colour, w, a)


def cable(p, pts, w, colour=STEEL, shine=MOON):
    p.line(pts, '#1a2636', w * 1.5)
    p.line(pts, colour, w)
    p.line([(x - w * .18, y + w * .2) for x, y in pts], shine, w * .34, .85)


def wire_tube(p, pts, w):
    """An arm or a leg made of wire."""
    a, b = shifted(pts, w / 2, False), shifted(pts, -w / 2, False)
    p.poly(a + b[::-1], '#13202f', .55)
    for k in range(0, len(pts) - 3, 3):
        p.line([a[k], b[k + 3]], STEEL, .34, .8)
        p.line([b[k], a[k + 3]], STEEL, .34, .8)
    for q in (a, b):
        cable(p, q, .62)
    for k in range(0, len(pts), 7):
        cable(p, [a[k], b[k]], .5)


def plush(p, pts, n, light, seed=1, fringe=True, size=.72):
    """Terry cloth: thousands of small loops, light(x, y) from 0 to 1."""
    r, n = np.random.default_rng(seed), int(n * 2.6)
    xs, ys = [q[0] for q in pts], [q[1] for q in pts]
    tone = lambda k: mix_hex('#3c2b34', '#b98a60', cl(k * 2)) if k < .5 else mix_hex('#b98a60', '#ffdca6', cl(k * 2 - 1))
    if fringe:
        for k in range(0, len(pts), 1):
            x, y = pts[k]
            p.disc(x + r.normal() * .2, y + r.normal() * .2, (1.0 + .4 * r.random()) * size, tone(light(x, y) * .8))
    p.poly(pts, tone(.42))
    with p.clip(pts):
        for _ in range(n):
            x, y = min(xs) + (max(xs) - min(xs)) * r.random(), min(ys) + (max(ys) - min(ys)) * r.random()
            k, a, d = light(x, y), r.random() * 6.28, (.5 + .5 * r.random()) * size
            p.line([(x, y), (x + d * math.cos(a), y + d * math.sin(a) * .7), (x + d * 1.3 * math.cos(a + .9), y + d * 1.3 * math.sin(a + .9) * .7)], tone(cl(k + .075 * r.normal())), .46 * size, .8)


# --- the wire mother ------------------------------------------------------------------
@functools.lru_cache(None)
def wire_mother():
    def paint(p):
        p.disc(0, 2, 25, '#0b131f', squash=.16)
        p.disc(0, 2.6, 24, '#33475c', edge='#7d96ad', ew=.5, squash=.13)
        p.poly(BODY, '#0f1a29', .62)
        mesh(p, BODY, 3.1, STEEL, .28, .34)
        side = [q for q in BODY if q[0] < 0]
        wide = lambda y: abs(np.interp(y, [q[1] for q in side[::-1]], [q[0] for q in side[::-1]]))
        for y in (6, 14.5, 23, 31.5, 40, 48.5, 57, 65.5, 74):                    # back halves of the hoops
            w = wide(y)
            cable(p, [(w * math.cos(a), y + 2.0 * math.sin(a)) for a in np.linspace(0, math.pi, 24)], .5, '#5d748b', '#8da5bd')
        p.lamp(0, 34, 26, '#4a86c0', .34)
        # the milk plant: pipes behind, tank in front
        for q in ([(-5, 12), (-12.6, 12), (-12.6, 56), (-6, 56)], [(6, 50), (12.4, 50), (12.4, 20), (8, 20)], [(0, 52), (0, 66), (9, 66)]):
            q = curve(q, 10, False) if False else q
            p.line(q, '#0c1522', 3.4)
            p.line(q, '#7690a8', 2.4)
            p.line([(x - .5, y + .5) for x, y in q], MOON, .5, .7)
        for x, y in ((-12.6, 30), (12.4, 36), (0, 58)):                          # flanges
            p.box(x - 2.2, y - .9, x + 2.2, y + .9, '#a9bfd3', edge='#1a2636', ew=.3)
        tank = [(-8.6, 13), (8.6, 13), (8.6, 48), (-8.6, 48)]
        p.box(-8.6, 13, 8.6, 48, '#17293c', edge='#a9bfd3', ew=.6, r=1.5)
        for y0, y1 in ((9.6, 14.6), (46.4, 51.4)):                                # steel caps
            p.box(-10, y0, 10, y1, p.shade(-10, 0, 10, 0, [(0, '#5a7087'), (.3, '#dbe8f4'), (.55, '#8da5bd'), (1, '#3a4e63')]), edge='#141f2e', ew=.45, r=1)
            for k in range(6):
                p.disc(-8 + k * 3.2, (y0 + y1) / 2, .6, '#2c3d50', edge='#dbe8f4', ew=.15)
        for x in (-6, 6):
            p.line([(x, 9.6), (x * 1.3, 4)], '#3a4e63', 1.6)
        p.disc(-12.6, 41, 3.5, '#dbe8f4', edge='#2c3d50', ew=.7)                  # gauge
        for a in np.linspace(-.6, 3.7, 9):
            p.line([(-12.6 + 2.5 * math.cos(a), 41 + 2.5 * math.sin(a)), (-12.6 + 3 * math.cos(a), 41 + 3 * math.sin(a))], '#2c3d50', .25)
        # front hoops, cut open in the middle: the bent ends of the wire
        for y in (6, 14.5, 23, 31.5, 40, 48.5, 57, 65.5, 74):
            w = wide(y)
            gap = 13.8 if 8 < y < 70 else 0
            for s in (-1, 1):
                a0 = math.acos(cl(gap / w)) if gap else math.pi / 2
                pts = [(s * w * math.cos(a), y - 2.4 * math.sin(a)) for a in np.linspace(0, a0, 14)]
                cable(p, pts, .72)
                if gap:
                    x, yy = pts[-1]
                    cable(p, curve([(x, yy), (x - s * 1.4, yy + .3), (x - s * 1.9, yy + 1.8), (x - s * .9, yy + 2.4)], 5, False), .62)
        for s in (-1, 1):                                                        # ribs
            for k in (.62, .84):
                cable(p, [(s * k * wide(y), y - 1.2) for y in np.linspace(4, 78, 26) if k * wide(y) > 13.4 or y > 70 or y < 8], .5)
        p.line(BODY + BODY[:1], '#121d2b', 2.0)
        cable(p, BODY + BODY[:1], 1.15)
        # head: a wire ball with a blank plate, and a bun of coiled wire
        for k in range(26):
            a = k * .62
            r = 5.4 - k * .19
            p.line([(r * math.cos(a), 101.4 + r * .8 * math.sin(a)), (r * math.cos(a + .62), 101.4 + r * .8 * math.sin(a + .62))], MOON if k % 3 == 0 else STEEL, .7)
        cable(p, [(-4, 79.4), (-3.4, 83)], 1.2)
        cable(p, [(4, 79.4), (3.4, 83)], 1.2)
        ball = [(9.6 * math.cos(a), 90 + 9.9 * math.sin(a)) for a in np.linspace(0, 6.2832, 60)]
        p.poly(ball, '#0f1a29', .9)
        for k in (-.75, -.4, 0, .4, .75):
            p.line([(9.6 * k * math.cos(a), 90 + 9.9 * math.sin(a)) for a in np.linspace(-1.57, 1.57, 20)], STEEL, .4, .8)
            w = math.sqrt(1 - k * k)
            p.line([(9.6 * w * math.cos(a), 90 + 9.9 * k - 1.6 * math.sin(a)) for a in np.linspace(0, math.pi, 20)], STEEL, .4, .8)
        p.disc(0, 89, 6.6, p.shade(-6, 96, 6, 82, [(0, '#dbe8f4'), (1, '#6d859d')]), edge='#2c3d50', ew=.5, squash=1.18)
        for x, y in ((0, 95.4), (0, 82.6), (-5.2, 89), (5.2, 89)):
            p.disc(x, y, .5, '#2c3d50')
        cable(p, ball, 1.0)
        for s in (ARM, turned(ARM)):
            wire_tube(p, s, 5.2)
        # the nozzle at the chest
        p.line([(9, 66), (12.4, 66)], '#0c1522', 5)
        p.box(8.4, 63.6, 12, 68.4, '#a9bfd3', edge='#1a2636', ew=.4, r=.6)
        p.poly([(12, 64.2), (15.4, 65), (16.6, 66), (15.4, 67), (12, 67.8)], '#e0b39a', edge='#1a2636', ew=.35)
    return Art(-29, -3, 29, 109, 24, paint, grain=.03)


def milk(f, x=WIRE_X, y=0., level=.86, k=1., half=8.0, low=14.6, high=46.4, drip=True):
    """Live: the surface moves, bubbles rise, a valve turns, a drop falls."""
    t = f.t
    with f.world() as p:
        top = low + (high - low) * level
        surface = [(x + u * half, y + top + .55 * math.sin(t * 2.1 + u * 2.6) + .3 * math.sin(t * 3.7 - u * 4)) for u in np.linspace(-1, 1, 20)]
        p.poly([(x - half, y + low)] + surface + [(x + half, y + low)], p.shade(x - half, 0, x + half, 0, [(0, '#9db8d2', k), (.28, MILK, k), (.6, '#d3e3f1', k), (1, '#7f9cb8', k)]))
        p.line(surface, WHITE, .5, .9 * k)
        r = np.random.default_rng(4)
        for a, b, c in r.random((9, 3)):
            u = (b + t * (.10 + .10 * c)) % 1
            p.disc(x + (a - .5) * 1.7 * half + .5 * math.sin(t * 2 + a * 9), y + mix(low + 1, top - 1, u), .28 + .45 * c, '#ffffff', .75 * k, edge='#a8c4de', ew=.12)
        p.poly([(x - half * .86, y + low), (x - half * .62, y + low), (x - half * .62, y + high), (x - half * .86, y + high)], WHITE, .30 * k)
        if drip:
            a = math.radians(210 - 200 * level + 5 * math.sin(t * 5))
            p.line([(x - 12.6, y + 41), (x - 12.6 + 2.4 * math.cos(a), y + 41 + 2.4 * math.sin(a))], '#b8402c', .5)
            with p.at(x, y + 58, t * 40):                                        # hand wheel of the valve
                p.disc(0, 0, 3.4, None, edge='#0c1522', ew=1.5)
                p.disc(0, 0, 3.4, None, edge='#d8654a', ew=.9)
                for q in range(3):
                    p.line([(-3.3 * math.cos(q * 1.047), -3.3 * math.sin(q * 1.047)), (3.3 * math.cos(q * 1.047), 3.3 * math.sin(q * 1.047))], '#d8654a', .7)
            u = (t * .62) % 1
            grow = cl(u / .45)
            fall = cl((u - .45) / .55)
            p.disc(x + 16.6, y + 65.2 - 62 * fall * fall, .5 + .7 * grow, MILK, 1 if fall < .98 else 0, squash=1.25)


# --- the cloth mother -------------------------------------------------------------------
def warm_side(x, y):
    """Moonlight from the left edge, the glow of the furnace from the middle."""
    return .30 + .30 * cl((-x - 4) / 20) + .22 * cl((y - 60) / 40) + .10 * cl(1 - abs(x) / 24)


STOVE = curve([(-6.4, 11), (-8.6, 16), (-9.6, 25), (-8.4, 34), (-5, 40), (0, 41), (5, 40), (8.4, 34), (9.6, 25), (8.6, 16), (6.4, 11), (0, 10.4)], 8)


def layers(p, outline, widths, seed=3):
    """Cloth, wool, foam and wood around the hollow, as a saw would show them."""
    r, d, rings = np.random.default_rng(seed), 0., [outline]
    for w in widths:
        d += w
        rings.append(inset(outline, d))
    for (a, b), name in zip(zip(rings, rings[1:]), ('cloth', 'wool', 'foam', 'wood')):
        base = {'cloth': '#d9ad7c', 'wool': '#9c4f3c', 'foam': '#e0ae52', 'wood': '#5d3826'}[name]
        p.poly(a, base)
        band = a + a[:1] + b[:1] + b[::-1]
        w = widths[('cloth', 'wool', 'foam', 'wood').index(name)]
        far = np.array(b)
        with p.clip(band):
            for x0, y0 in a:
                x1, y1 = b[int(np.hypot(*(far - (x0, y0)).T).argmin())]
                if name == 'cloth':                                               # loops on edge
                    for q in (.2, .55, .85):
                        p.disc(mix(x0, x1, q) + r.normal() * .1, mix(y0, y1, q) + r.normal() * .1, w * .20, None, edge='#8d6442' if q > .3 else '#ffe0b0', ew=.18)
                elif name == 'wool':
                    for q in range(3):
                        u = r.random()
                        p.line(curve([(mix(x0, x1, u) + r.normal() * .5, mix(y0, y1, u) + r.normal() * .5) for u in (.05, .4, .7, .95)], 4, False), ('#c8765a', '#6d2f28', '#e09a78')[q], .22, .9)
                elif name == 'foam':
                    for q in range(4):
                        u = r.random()
                        p.disc(mix(x0, x1, u) + r.normal() * .5, mix(y0, y1, u) + r.normal() * .5, .18 + .42 * r.random() ** 2, '#a06e26', .9, edge='#f6d58c', ew=.10)
                else:
                    p.line([(mix(x0, x1, .3), mix(y0, y1, .3)), (mix(x0, x1, .8) + .3, mix(y0, y1, .8) + .6)], '#8a5a3c', .25, .8)
        p.line(b + b[:1], '#2a1512', .35, .9)
    return rings[-1]


@functools.lru_cache(None)
def cloth_mother():
    def paint(p):
        p.disc(0, 2, 26, '#0b0c14', squash=.16)
        bun = [(5.8 * math.cos(a), 101.4 + 5.0 * math.sin(a)) for a in np.linspace(0, 6.2832, 40)]
        plush(p, bun, 420, warm_side, 5)
        fat = shifted(BODY, -1.0)
        for k, (x, y) in enumerate(fat):                                          # fluffy silhouette
            p.disc(x + .25 * math.sin(k * 2.3), y, 1.05 + .3 * math.sin(k * 1.7), mix_hex('#5a3e3a', '#d9ab78', warm_side(x, y) * .9))
        hollow = layers(p, fat, (2.5, 2.2, 4.0, 1.3))
        p.poly(hollow, p.shade(0, 6, 0, 76, [(0, '#5a2210'), (.45, '#3a150e'), (1, '#1a0b0d')]))
        with p.clip(hollow):
            p.lamp(0, 26, 34, '#ff7a22', .75)
            for y in np.arange(12, 80, 3.4):                                      # brick lining, lit from below
                for x in np.arange(-24 + (int(y / 3.4) % 2) * 2.6, 24, 5.2):
                    p.box(x, y, x + 4.7, y + 2.9, '#c8552a', .10 + .16 * cl(1 - (y - 14) / 50), r=.3)
        # the furnace
        p.box(-1.9, 38, 1.9, 74, p.shade(-2, 0, 2, 0, [(0, '#1c1a22'), (.35, '#6b6470'), (1, '#1c1a22')]), edge='#120c10', ew=.35)      # flue
        for y in (47, 58, 69):
            p.box(-2.7, y, 2.7, y + 1.7, '#57515c', edge='#120c10', ew=.3)
        for s in (-1, 1):                                                         # warm pipes into the arms
            q = curve([(s * 1.5, 63.4), (s * 6, 63), (s * 9, 61), (s * 9.8, 56)], 8, False)
            p.line(q, '#120c10', 2.4)
            p.line(q, '#a8583a', 1.6)
            p.line([(x, y + .35) for x, y in q], '#ffb06a', .4)
        for x in (-5.4, 5.4):
            p.line([(x, 12), (x * 1.35, 6.8)], '#1c1a22', 1.7)
        p.poly(STOVE, p.shade(-9, 0, 9, 0, [(0, '#24212b'), (.3, '#6e6773'), (.55, '#3c3742'), (1, '#17141c')]), edge='#0f0a0e', ew=.6)
        for y in (14.4, 35.6):
            w = 7.9
            p.line([(-w, y), (w, y)], '#120c10', .9)
            p.line([(-w, y + .3), (w, y + .3)], '#8a828e', .25)
        p.disc(0, 25, 7.0, '#0f0a0e')
        p.disc(0, 25, 6.2, '#3a1206')
        p.lamp(0, 23, 7, '#ff8a2a', .9)
        # head and arms, whole
        head_ = [(10.4 * math.cos(a), 90 + 10.4 * math.sin(a)) for a in np.linspace(0, 6.2832, 70)]
        neck = [(-5, 78), (5, 78), (4.4, 84), (-4.4, 84)]
        plush(p, neck, 200, lambda x, y: .22, 6, False)
        plush(p, head_, 2300, lambda x, y: warm_side(x, y) + .12 * cl((-x + y - 92) / 12) - .16 * cl((x - y + 88) / 16), 7)
        p.disc(0, 88.8, 6.6, p.shade(-6, 96, 6, 82, [(0, '#f3d7ae'), (1, '#b98d63')]), edge='#7a5438', ew=.4, squash=1.16)
        for k in range(22):                                                       # stitches round the blank face
            a = k / 22 * 6.2832
            p.line([(6.2 * math.cos(a), 88.8 + 7.2 * math.sin(a)), (7.4 * math.cos(a), 88.8 + 8.6 * math.sin(a))], '#6b4630', .3)
        for s in (ARM, turned(ARM)):
            q = shifted(s, 4.6, False) + shifted(s, -4.6, False)[::-1]
            p.poly(shifted(s, 5.0, False) + [(x, y - 1.6) for x, y in shifted(s, -5.4, False)[::-1]], '#1a0c10', .5)
            end = s[-1]
            plush(p, q, 1500, lambda x, y: warm_side(x, y) + .12, 8, True)
            ball = [(end[0] + 4.7 * math.cos(a), end[1] + 4.7 * math.sin(a)) for a in np.linspace(0, 6.2832, 30)]
            plush(p, ball, 260, lambda x, y: warm_side(x, y) + .16, 9, False)
    return Art(-31, -3, 31, 109, 24, paint, grain=.03)


@functools.lru_cache(None)
def grate():
    """Front of the furnace door, over the flames."""
    def paint(p):
        p.disc(0, 25, 6.6, None, edge='#120c10', ew=1.7)
        p.disc(0, 25, 6.8, None, edge='#7d7480', ew=.5)
        for x in (-3.4, 0, 3.4):
            p.line([(x, 25 - math.sqrt(6.4 ** 2 - x * x)), (x, 25 + math.sqrt(6.4 ** 2 - x * x))], '#120c10', .9)
        p.line([(-6.4, 25), (6.4, 25)], '#120c10', .8)
        p.box(6.4, 23.4, 9.2, 26.6, '#57515c', edge='#120c10', ew=.35)
        p.box(-4.6, 12, 4.6, 13.8, '#2a2630', edge='#8a828e', ew=.2)
    return Art(-11, 9, 11, 34, 26, paint)


def flicker(t):
    return 1 + .07 * math.sin(t * 11) + .05 * math.sin(t * 17.3 + 1) + .04 * math.sin(t * 5.1)


def glow(f, x, y, r, k):
    """The one warm light of the picture."""
    with f.world() as p:
        p.lamp(x, y, r, EMBER, .42 * k * flicker(f.t))
        p.lamp(x, y, r * .45, '#ffc27a', .30 * k * flicker(f.t))


def furnace(f, x=CLOTH_X, y=0., k=1., s=1.):
    """Fire, embers in the flue, light that breathes through the wool."""
    f.fire(x, y + 20.4 * s, 20, 9.5 * s, 9.0 * s, 3.4 * s, a=.95 * k, seed=3)
    f.art(grate(), x, y, scale=s)
    with f.world() as p:
        r = np.random.default_rng(6)
        for a, b in r.random((7, 2)):
            u = (a + f.t * (.16 + .1 * b)) % 1
            p.disc(x + s * 1.1 * math.sin(f.t * 2 + a * 20), y + s * mix(38, 73, u), .42 * s, '#ffc27a', (1 - u) * k)
        p.lamp(x, y + 30 * s, 22 * s, EMBER, .20 * k * flicker(f.t))


# --- the monkey ----------------------------------------------------------------------------
def monkey(p, x, y, h, face=1, pose='sit', phase=0., warm=.3, look=0.):
    """A small plain monkey. pose: sit, run or hold; phase moves legs, tail and head a little."""
    fur, dark, rim = mix_hex('#4b4653', '#7b5640', warm), mix_hex('#2b2a37', '#4a3028', warm), mix_hex('#9fc0de', '#ffb877', warm)
    skin = mix_hex('#b9a9ab', '#f0c39a', warm)

    def part(pts, tone, k=1.):
        p.poly(pts, tone)
        with p.clip(pts):
            for w in (.11, .075, .045):
                p.line(pts + pts[:1], rim, w, .13 * k)

    with p.at(x, y, 0, h, sx=h * face):
        s = math.sin(phase)
        if pose == 'run':
            tail = curve([(-.36, .42), (-.58, .52 + .04 * s), (-.70, .74), (-.58, .90 + .05 * s)], 8, False)
            p.line(tail, dark, .055)
            for k, (a, b) in enumerate(((-.24, .9), (-.18, -.9))):               # hind legs
                u = math.sin(phase + (0 if k else .7)) * .22
                p.line([(a, .34), (a - .06 + u * .6, .18), (a + u, .03)], dark if k == 0 else fur, .10)
            for k in range(2):
                u = math.sin(phase + 2.6 + k * .7) * .24
                p.line([(.22, .38), (.24 + u * .5, .20), (.28 + u, .03)], dark if k == 0 else fur, .08)
            part(curve([(-.38, .36), (-.26, .54), (.02, .56), (.28, .56), (.34, .40), (.20, .28), (-.08, .28), (-.30, .24)], 6), fur)
            hx, hy = .42, .64 + .02 * s
        else:
            lean = .02 * s
            tail = curve([(-.16, .08), (-.36, .03), (-.52, .12 + .03 * s), (-.50, .30), (-.38, .33 + .03 * s)], 8, False)
            p.line(tail, dark, .055)
            up = pose == 'hold'
            p.line([(.06, .50), (.24, .52 if up else .34), (.33, .66 if up else .12)], dark, .075)
            part(curve([(-.20, .06), (-.23, .24), (-.15, .48), (.0, .62), (.14, .54), (.18, .32), (.16, .06), (0, .0)], 6), fur)
            p.disc(.05, .15, .15, fur)
            p.line([(.06, .05), (.24, .035)], dark, .07)
            p.disc(.27, .04, .035, skin)
            p.line([(.02, .52), (.20, .56 if up else .36), (.31, .60 if up else .16)], fur, .085)
            p.disc(.325 if up else .315, .61 if up else .135, .036, skin)
            hx, hy = (.12 if up else .05) + lean, (.76 if up else .77)
        with p.at(hx, hy, 10 * look):
            p.disc(-.15, .03, .072, dark)
            p.disc(-.15, .03, .045, skin, .8)
            part([(.185 * math.cos(a), .18 * math.sin(a)) for a in np.linspace(0, 6.2832, 32)], fur, .8)
            p.disc(.07, .005, .118, skin, squash=1.05)
            p.disc(.115, -.055, .078, tuple(cl(v * 1.06) for v in skin), squash=.86)
            p.disc(.06, .035, .017, '#1b1420')
            p.disc(.135, .035, .017, '#1b1420')
            p.line([(-.10, .15), (0, .185), (.09, .165)], rim, .022, .5)


# --- the toy ---------------------------------------------------------------------------------
def toy(p, x, y, h, t, tone=None):
    """A tin bear on wheels with a drum. With a tone it is only a shadow."""
    c = (lambda q: tone) if tone else (lambda q: q)
    beat = math.sin(t * 13)
    with p.at(x, y, 1.6 * math.sin(t * 13), h):
        with p.at(-.34, .46, t * 210):                                            # winding key
            p.disc(-.05, 0, .055, c('#c9a24a'), edge=c('#3a2d12'), ew=.014)
            p.disc(.05, 0, .055, c('#c9a24a'), edge=c('#3a2d12'), ew=.014)
        p.line([(-.34, .46), (-.2, .46)], c('#8da5bd'), .03)
        p.box(-.34, .10, .36, .20, c('#5b7793'), edge=c('#142030'), ew=.014, r=.03)
        for k in (-.2, .22):
            p.disc(k, .085, .085, c('#33475c'), edge=c('#a9bfd3'), ew=.016)
            for q in range(3):
                a = -t * 7 + q * 2.09
                p.line([(k, .085), (k + .07 * math.cos(a), .085 + .07 * math.sin(a))], c('#a9bfd3'), .014)
        p.poly(curve([(-.20, .20), (-.24, .42), (-.14, .60), (.05, .62), (.15, .46), (.14, .20)], 6), c('#7f95a8'), edge=c('#142030'), ew=.016)
        p.line([(-.05, .60), (-.05, .20)], c('#4e6478'), .012)
        for q in (.27, .40, .53):
            p.disc(-.05, q, .012, c('#dbe8f4'))
        p.disc(-.16, .90, .065, c('#6d8396'), edge=c('#142030'), ew=.014)
        p.disc(.12, .90, .065, c('#6d8396'), edge=c('#142030'), ew=.014)
        p.disc(-.02, .76, .165, c('#8fa6b9'), edge=c('#142030'), ew=.016)
        p.disc(.09, .71, .075, c('#b9cbd9'), edge=c('#142030'), ew=.012, squash=.8)
        for k in (-.02, .10):
            p.disc(k, .80, .026, c('#ffd98a'), edge=c('#142030'), ew=.012)
        p.disc(.30, .36, .13, c('#d9c9a0'), edge=c('#8c4632'), ew=.045, squash=1.05)
        for k in (0, 1):
            u = beat if k else -beat
            p.line([(.05, .54), (.20, .58 + .06 * u), (.30, .47 + .07 * u)], c('#6d8396'), .05)
            p.disc(.31, .46 + .07 * u, .035, c('#c9553c'))


# --- the rooms ----------------------------------------------------------------------------------
def cell_xy(k):
    return -54 + (k % 4) * 36, 124 + (1 - k // 4) * 33


@functools.lru_cache(None)
def lab():
    def paint(p):
        p.box(-150, 0, 104, 262, p.shade(0, 0, 0, 200, [(0, '#16233a'), (.35, '#22344e'), (1, '#0d1626')]))
        r = np.random.default_rng(2)
        for x in np.arange(-150, 104, 7.4):                                       # tiles half way up
            for y in np.arange(0, 48, 7.4):
                k = r.random()
                p.box(x, y, x + 6.9, y + 6.9, mix_hex('#22344c', '#31486a', k), .8, r=.4)
        p.box(-150, 48, 104, 50.4, '#3b5474')
        # tall window with the moon
        for x0 in (-84, -47):
            p.box(x0 - 2.4, 55, x0 + 33.4, 113, '#0f1928')
            p.box(x0, 57.4, x0 + 31, 110.6, p.shade(0, 57, 0, 111, [(0, '#5f86b0'), (.6, '#33557f'), (1, '#1a3154')]))
            for k in range(3):
                p.box(x0 + 9.6 + k * 10.3 - .5, 57.4, x0 + 9.6 + k * 10.3 + .5, 110.6, '#0f1928') if k < 2 else None
            for y in (75, 93):
                p.box(x0, y - .5, x0 + 31, y + .5, '#0f1928')
            p.box(x0 - 4, 52.8, x0 + 35, 55.4, '#3b5474')
        p.lamp(-26, 99, 40, '#bcd8f5', .5)
        p.disc(-26, 99, 5.0, '#f2f8ff')
        # shelves with glass
        for y in (62, 84, 106):
            p.box(3, y - 1.6, 80, y, '#30455f', edge='#0f1928', ew=.3)
            x = 6.
            while x < 76:
                w, h, kind = 3 + 4.6 * r.random(), 7 + 9 * r.random(), int(r.integers(4))
                tint_ = ('#6f9cc4', '#86a9c0', '#5b7fa8', '#9db6cc')[int(r.integers(4))]
                if kind == 0:                                                     # flask
                    p.poly([(x, y), (x + w * 1.3, y), (x + w * .85, y + h * .55), (x + w * .85, y + h), (x + w * .45, y + h), (x + w * .45, y + h * .55)], tint_, .42, edge='#c3daf0', ew=.25)
                    p.poly([(x + .2, y + .2), (x + w * 1.28, y + .2), (x + w * 1.05, y + h * .3), (x + w * .24, y + h * .3)], tint_, .7)
                elif kind == 1:
                    p.box(x, y, x + w, y + h * .8, tint_, .42, edge='#c3daf0', ew=.25, r=.8)
                    p.box(x + w * .1, y + h * .8, x + w * .9, y + h * .95, '#22344c')
                    p.box(x + w * .1, y + h * .2, x + w * .9, y + h * .5, '#d5e2ee', .55)
                elif kind == 2:                                                   # books and folders
                    for q in range(3):
                        p.box(x + q * w * .36, y, x + q * w * .36 + w * .32, y + h * (.8 + .1 * q), ('#40597a', '#4f6f93', '#2d4460')[q], edge='#0f1928', ew=.15)
                else:
                    p.disc(x + w * .6, y + w * .6, w * .6, tint_, .42, edge='#c3daf0', ew=.25)
                    p.box(x + w * .42, y + w * 1.1, x + w * .78, y + w * 1.7, tint_, .42, edge='#c3daf0', ew=.2)
                x += w * 1.5 + 1.2 + 2 * r.random()
        # eight cells under the ceiling, each with its own pair
        p.box(-78, 118, 80, 190, '#101b2b', edge='#3b5474', ew=1)
        for k in range(8):
            x, y = cell_xy(k)
            p.box(x - 16, y, x + 16, y + 29, '#1b2c44', edge='#48648a', ew=.7)
            p.box(x - 16, y, x + 16, y + 2, '#48648a')
            for s, tone in ((-1, '#8da5bd'), (1, '#c79a6c')):
                p.poly(curve([(x + s * 8 - 4.6, y + 2), (x + s * 8 - 3.2, y + 12), (x + s * 8, y + 17), (x + s * 8 + 3.2, y + 12), (x + s * 8 + 4.6, y + 2)], 6), tone, .34 if s > 0 else .14, edge=mix_hex(tone, '#1b2c44', .45), ew=.45)
                p.disc(x + s * 8, y + 19.4, 2.4, tone, .36 if s > 0 else .2, edge=mix_hex(tone, '#1b2c44', .45), ew=.4)
                p.disc(x + s * 8, y + 22.4, 1.2, tone, .36 if s > 0 else .2, edge=mix_hex(tone, '#1b2c44', .45), ew=.3)
        for y, w in ((196, 3.4), (203, 2.2)):                                     # pipes under the ceiling
            p.line([(-150, y), (104, y)], '#0f1928', w + 1)
            p.line([(-150, y), (104, y)], '#48648a', w)
            p.line([(-150, y + w * .25), (104, y + w * .25)], '#8da5bd', w * .2, .7)
        for x in np.arange(-140, 100, 30):
            p.box(x, 192, x + 2, 207, '#2d4460')
        for x in np.arange(-150, 104, 42):                                        # beams
            p.box(x, 210, x + 7, 262, '#1d2d45', edge='#0f1928', ew=.5)
            p.line([(x + .6, 210), (x + .6, 262)], '#48648a', .5, .7)
        p.box(-150, 214, 104, 220, '#1d2d45', edge='#0f1928', ew=.5)
    return Art(-150, 0, 104, 262, 10, paint, grain=.05)


@functools.lru_cache(None)
def floor():
    def paint(p):
        p.box(-170, -90, 290, 0, p.shade(0, 0, 0, -90, [(0, '#1c2a3e'), (.3, '#121c2b'), (1, '#070b13')]))
        for k in range(-60, 100):                                                  # tiles in perspective
            x = -40 + k * 14
            p.line([(x, 0), ((x + 0) * 1.9 - 36, -90)], '#0c1420', .5, .7)
        y, d = 0., 3.0
        while y > -90:
            p.line([(-170, y), (290, y)], '#0c1420', .4 + d * .03, .7)
            y -= d
            d *= 1.32
        p.line([(-170, 0), (290, 0)], '#3b5474', .6, .8)
    return Art(-170, -90, 290, 0, 7, paint, grain=.06)


@functools.lru_cache(None)
def near():
    """Glass on the table right in front of the lens, out of focus."""
    def paint(p):
        p.box(-300, -30, 420, 6, p.shade(0, 6, 0, -4, [(0, '#1a2b42'), (1, '#070c15')]))
        p.line([(-300, 6), (420, 6)], '#7fa6cd', .8, .8)
        r = np.random.default_rng(12)
        x = -290.
        while x < 410:
            w, h, k = 10 + 9 * r.random(), 14 + 10 * r.random(), int(r.integers(3))
            if x > 88:                                                             # at home: cups, a bowl, a vase
                w, h = (11, 11) if k == 0 else (18, 7) if k == 1 else (9, 19)
                if k == 0:
                    p.disc(x + w + 1.6, 6 + h * .5, 3.4, None, edge='#1b2c44', ew=1.6)
                q = [(x + w * .2, 6), (x + w * .8, 6), (x + w, 6 + h), (x, 6 + h)] if k < 2 else [(x + 1, 6), (x + w - 1, 6), (x + w * .72, 6 + h), (x + w * .28, 6 + h)]
                if k == 2:
                    for a in (-.5, -.1, .35):
                        p.line([(x + w * .5, 6 + h), (x + w * .5 + 16 * math.sin(a), 6 + h + 9 * math.cos(a))], '#1b2c44', 1.1)
                        p.disc(x + w * .5 + 16 * math.sin(a), 6 + h + 9 * math.cos(a), 2.4, '#2f4a6e')
            elif k == 0:
                q = [(x, 6), (x + w * 1.4, 6), (x + w * .92, 6 + h * .6), (x + w * .92, 6 + h), (x + w * .48, 6 + h), (x + w * .48, 6 + h * .6)]
            elif k == 1:
                q = [(x, 6), (x + w, 6), (x + w, 6 + h * .8), (x, 6 + h * .8)]
            else:
                q = [(x, 6), (x + w * .5, 6), (x + w * .5, 6 + h * 1.1), (x, 6 + h * 1.1)]
            p.poly(q, '#101d2f', .90)
            p.poly([q[0], q[1], (mix(q[1][0], q[2][0], .3), mix(q[1][1], q[2][1], .3)), (mix(q[0][0], q[-1][0], .3), mix(q[0][1], q[-1][1], .3))], ('#35628f', '#2b4a6b', '#7a4a2a')[int(x) % 3], .55)
            p.line([q[0], q[-1], q[-2]], '#8fb6dc', .7, .6)
            p.line([(q[1][0] - 1, q[1][1] + 1), (q[2][0] - 1, q[2][1] - 1)], '#5d83ac', .5, .5)
            x += w * 1.6 + 22 * r.random()
    a = Art(-300, -30, 420, 34, 5, paint)
    a.levels = Art._pyramid(cv2.GaussianBlur(a.levels[0], (0, 0), 3.2))
    return a


# home: x from 92
DOOR = (151., 2., 193., 2. + 42 * H / W)


@functools.lru_cache(None)
def home():
    def paint(p):
        p.box(76, 0, 290, 150, p.shade(0, 0, 0, 150, [(0, '#1b2438'), (.5, '#253350'), (1, '#0e1524')]))
        for x in np.arange(76, 290, 6):                                            # quiet stripes on the wall
            p.box(x, 24, x + 2.6, 150, '#2d3d5e', .45)
        p.box(76, 0, 290, 22, '#1d2942')
        for x in np.arange(76, 290, 17):
            p.box(x + 1.6, 3.4, x + 15.4, 19, None, edge='#33476b', ew=.6)
        p.box(76, 22, 290, 24.4, '#3b5074')
        p.box(76, 0, 290, 2.4, '#33476b')
        # a window with the same moon
        p.box(225, 48, 262, 100, '#0f1928')
        p.box(227.4, 50.4, 259.6, 97.6, p.shade(0, 50, 0, 98, [(0, '#5f86b0'), (1, '#1a3154')]))
        p.disc(249, 86, 4, '#f2f8ff')
        p.lamp(249, 86, 26, '#bcd8f5', .4)
        p.box(242.8, 50.4, 244.2, 97.6, '#0f1928')
        p.box(227.4, 73, 259.6, 74.2, '#0f1928')
        # frames without pictures of anybody
        for x, y, w, h in ((127, 84, 13, 16), (203, 82, 17, 13), (103, 92, 15, 12)):
            p.box(x, y, x + w, y + h, '#0f1928', edge='#5b7793', ew=1.2)
            p.poly([(x + 1.4, y + 1.4), (x + w * .4, y + h * .6), (x + w * .6, y + h * .4), (x + w - 1.4, y + h * .7), (x + w - 1.4, y + 1.4)], '#33476b')
        x0, y0, x1, y1 = DOOR                                                      # frame of the door
        p.box(x0 - 5, 0, x1 + 5, y1 + 5, '#3a4d70', edge='#0f1928', ew=.6)
        p.box(x0 - 3.6, 0, x1 + 3.6, y1 + 3.6, '#4a6088', edge='#0f1928', ew=.4)
        p.box(x0, y0, x1, y1, '#05080e')
    return Art(76, 0, 290, 150, 10, paint, grain=.05)


@functools.lru_cache(None)
def partition():
    """The wall between laboratory and home, sawn through."""
    def paint(p):
        p.box(80, -2, 92, 214, '#3a2a30', edge='#0a0f18', ew=.6)
        r = np.random.default_rng(3)
        for k, y in enumerate(np.arange(-2, 214, 4.2)):
            for x in ((80.8, 86.4) if k % 2 else (80.8, 83.4, 89)):
                w = 5 if k % 2 else (2.2 if x < 82 else 5.2 if x < 88 else 2.2)
                p.box(x, y + .4, x + w, y + 3.8, mix_hex('#5b4650', '#7c5a58', r.random()), r=.3)
        p.box(78.6, -2, 80.8, 214, '#8da5bd')
        p.box(91.2, -2, 93.4, 214, '#6b82ab')
        p.line([(78.6, -2), (78.6, 214)], '#dbe8f4', .3)
    return Art(77, -2, 95, 214, 14, paint, grain=.05)


@functools.lru_cache(None)
def fridge():
    """The full refrigerator, cut open: somebody pays for all this."""
    def paint(p):
        p.box(96, 0, 121, 66, '#7f97b0', edge='#0f1928', ew=.7, r=2)
        p.box(97.4, 2, 119.6, 64.6, '#dbe8f4', r=1.4)
        p.box(98.6, 3.4, 118.4, 63.2, p.shade(0, 64, 0, 3, [(0, '#e9f3fb'), (1, '#7fa0c0')]), edge='#5b7793', ew=.4)
        for y in (17, 30, 43):
            p.box(98.6, y - .8, 118.4, y, '#a9c3da', edge='#5b7793', ew=.2)
        p.lamp(108, 61, 18, '#ffffff', .6)
        for x, h, c in ((100, 9, '#5f86b0'), (104, 11, '#eef5fb'), (108.4, 8, '#46658c'), (112.6, 10, '#9db6cc')):          # bottles
            p.box(x, 43, x + 3.2, 43 + h * .7, c, edge='#2c3d50', ew=.25, r=.5)
            p.box(x + 1, 43 + h * .7, x + 2.2, 43 + h, c, edge='#2c3d50', ew=.25)
        for k in range(4):
            p.disc(101.4 + k * 3.8, 32, 1.9, ('#8a9fb8', '#b8564a')[k % 2], edge='#2c3d50', ew=.25)
        p.poly([(112, 17), (118, 17), (118, 21.4)], '#e0c27a', edge='#2c3d50', ew=.25)
        p.box(99.6, 17, 110, 23, '#46658c', edge='#2c3d50', ew=.25, r=.6)
        p.box(100, 3.6, 117, 12, '#9dbad4', edge='#5b7793', ew=.4, r=.8)
        for k in range(4):
            p.disc(103 + k * 3.8, 13, 2.0, ('#6f9a78', '#b8564a', '#6f9a78', '#e0c27a')[k], edge='#2c3d50', ew=.25)
        p.box(100, 3.6, 117, 10.6, '#bcd3e6', .8, edge='#5b7793', ew=.4, r=.8)
    return Art(95, -1, 123, 68, 18, paint, grain=.02)


LEG = [(-4.6, 30), (-5.4, 15), (-5.6, 1.4)]


@functools.lru_cache(None)
def wire_man():
    """The provider: the same wire, the same tank, in the shape of a man."""
    def paint(p):
        for s in (LEG, turned(LEG)):
            q = curve(s, 12, False)
            wire_tube(p, q, 5.4)
            p.line([(s[-1][0] - 1.6, 1.2), (s[-1][0] + 4, 1.2)], STEEL, 1.8)
        p.poly(TORSO, '#0f1a29', .75)
        mesh(p, TORSO, 2.4, STEEL, .24, .45)
        p.box(-5.6, 31, 5.6, 52, '#17293c', edge='#a9bfd3', ew=.5, r=1)
        for y0 in (29, 50.4):
            p.box(-6.4, y0, 6.4, y0 + 3.2, p.shade(-6, 0, 6, 0, [(0, '#5a7087'), (.3, '#dbe8f4'), (.6, '#8da5bd'), (1, '#3a4e63')]), edge='#141f2e', ew=.35, r=.6)
            for k in range(4):
                p.disc(-4.5 + k * 3, y0 + 1.6, .42, '#2c3d50')
        cable(p, TORSO + TORSO[:1], .9)
        for y in (33, 40, 47):
            for s in (-1, 1):
                cable(p, [(s * 9.0, y), (s * 6.8, y - .8)], .5)
        a = curve([(-9.8, 55), (-13.4, 46), (-13.6, 37), (-11.4, 29)], 9, False)
        wire_tube(p, a, 3.8)
        b = curve([(9.8, 55), (14.4, 47), (19, 42.6), (24, 44)], 9, False)
        wire_tube(p, b, 3.8)
        cable(p, [(0, 58), (0, 61)], 2.0)
        ball = [(5.0 * math.cos(u), 65.6 + 5.6 * math.sin(u)) for u in np.linspace(0, 6.2832, 40)]
        p.poly(ball, '#0f1a29', .9)
        for k in (-.6, 0, .6):
            p.line([(5.0 * k * math.cos(u), 65.6 + 5.6 * math.sin(u)) for u in np.linspace(-1.57, 1.57, 16)], STEEL, .3, .8)
        p.disc(.4, 65.2, 3.6, p.shade(-4, 69, 4, 61, [(0, '#dbe8f4'), (1, '#6d859d')]), edge='#2c3d50', ew=.35, squash=1.2)
        cable(p, ball, .7)
        p.poly([(-5.3, 67), (-4.6, 71.6), (0, 73), (4.8, 71.4), (5.3, 67.4), (2, 69.4), (-3, 69.6)], '#2c3d50', edge='#8da5bd', ew=.3)
        p.poly([(-1.2, 57.6), (1.2, 57.6), (1.0, 55.4), (2.0, 53.8), (-2.0, 53.8), (-1.0, 55.4)], '#c3daf0', edge='#2c3d50', ew=.25)
    return Art(-17, -1, 28, 75, 26, paint, grain=.02)


@functools.lru_cache(None)
def cloth_man():
    """Somebody who calms: cloth, foam and a small fire."""
    lit = lambda x, y: .40 + .25 * cl(1 - abs(x) / 12) + .15 * cl((y - 40) / 30)

    def paint(p):
        for s in (LEG, turned(LEG)):
            q = curve(s, 12, False)
            plush(p, shifted(q, 3.2, False) + shifted(q, -3.2, False)[::-1], 520, lambda x, y: .30, 11, True, .6)
            p.disc(s[-1][0] + 1, 1.6, 3.6, '#5a3e3a', squash=.5)
        fat = shifted(TORSO, -1.4)
        plush(p, fat, 200, lit, 12, True, .6)
        hollow = layers(p, fat, (1.5, 1.4, 2.2, .8), 8)
        p.poly(hollow, p.shade(0, 28, 0, 58, [(0, '#5a2210'), (1, '#1a0b0d')]))
        with p.clip(hollow):
            p.lamp(0, 41, 13, '#ff7a22', .8)
        with p.at(0, 29.4, 0, .46):
            p.box(-1.9, 38, 1.9, 56, '#57515c', edge='#120c10', ew=.35)
            p.poly(STOVE, p.shade(-9, 0, 9, 0, [(0, '#24212b'), (.3, '#6e6773'), (.55, '#3c3742'), (1, '#17141c')]), edge='#0f0a0e', ew=.6)
            p.disc(0, 25, 7.0, '#0f0a0e')
            p.disc(0, 25, 6.2, '#3a1206')
            p.lamp(0, 23, 7, '#ff8a2a', .9)
        for a in (curve([(10.6, 55), (14.4, 46), (14.6, 37), (12.4, 29)], 9, False), curve([(-10.6, 55), (-15.6, 48), (-20.6, 44), (-25.4, 45)], 9, False)):
            plush(p, shifted(a, 2.7, False) + shifted(a, -2.7, False)[::-1], 420, lambda x, y: .52, 13, True, .6)
            plush(p, [(a[-1][0] + 2.9 * math.cos(u), a[-1][1] + 2.9 * math.sin(u)) for u in np.linspace(0, 6.2832, 20)], 90, lambda x, y: .6, 14, False, .6)
        ball = [(5.6 * math.cos(u), 65.6 + 6.2 * math.sin(u)) for u in np.linspace(0, 6.2832, 44)]
        plush(p, ball, 700, lit, 15, True, .6)
        p.disc(-.4, 65, 3.9, p.shade(-4, 69, 4, 61, [(0, '#f3d7ae'), (1, '#b98d63')]), edge='#7a5438', ew=.3, squash=1.18)
    return Art(-30, -1, 18, 75, 26, paint, grain=.02)


def receipt(f):
    """A bill that does not end, out of the fridge and over the floor."""
    with f.world() as p:
        w = 3.4
        pts = [(123 + 1.2 * math.sin(v * 2.2 + f.t * 1.4), 62 - v * 9) for v in np.linspace(0, 6.6, 30)] + [(124 + u * 9, 1.4 + 1.6 * abs(math.sin(u * 2.4 + f.t * .8)) - u * 2.2) for u in np.linspace(.1, 2.4, 14)]
        p.poly([(x - w / 2, y) for x, y in pts[:30]] + [(x + w / 2, y) for x, y in pts[:30]][::-1], '#e6eef6', edge='#48648a', ew=.25)
        p.line(pts[29:], '#aebfd2', 2.0)
        roll = (f.t * 3) % 2.2
        for v in np.arange(0, 57, 2.2):
            y = 61 - v - roll
            if y > 3:
                k = min(range(30), key=lambda j: abs(pts[j][1] - y))
                p.line([(pts[k][0] - 1.1, y), (pts[k][0] + (.2 if int(v) % 3 else .7), y)], '#5b7793', .35, .8)


def woman(f, x, y, h, light, tremble=0., a=1., face=1, arms=((-78, -40), (-98, -100))):
    """You: a plain figure with a small light in the chest."""
    t = f.t
    dx = tremble * .35 * math.sin(t * 38)
    with f.world() as p:
        p.disc(x, y - .4, 9, '#04070d', .55 * a, squash=.16)
        figure(p, x + dx, y, h, top=mix_hex('#4c6184', '#a06a4c', max(0., light)), legs='#1c2740', skin=mix_hex('#a9b3c6', '#eebd94', max(0., light)), hair='#141a2a', face=face, arms=arms, long_hair=True, a=a)
        k = (.55 + .45 * max(0., light)) * (1 - tremble * .5 * (math.sin(t * 23) > .2))
        tone = mix_hex('#86b7ea', EMBER, cl(light))
        p.lamp(x + dx + 1.2 * face, y + h * .69, 13 * k, tone, .75 * k * a)
        p.disc(x + dx + 1.2 * face, y + h * .69, 1.5, mix_hex('#dff0ff', '#ffe2b0', cl(light)), k * a)


# --- staging --------------------------------------------------------------------------------------
def motes(f, warm=0.):
    """Dust in the moonlight."""
    x_, r = f.s, np.random.default_rng(21)
    for a, b, c in r.random((46, 3)):
        sx = (a * 1.2 * W + 26 * math.sin(f.t * .5 + b * 20) - f.cx * f.z * (.5 + c) * .5) % (W + 40) - 20
        sy = (b * 1500 - f.t * (9 + 16 * c)) % 1500
        x_.dot(sx, sy, 1.2 + 2.0 * c, col(mix_hex('#a9c8e8', '#ffc890', warm))[:3], .12 + .30 * c * (.6 + .4 * math.sin(f.t * 2 + a * 30)))


def foreground(f, a=1., cx=None):
    save = f.cx, f.cy, f.z, f.mid
    f.view((f.cx if cx is None else cx) * 1.25, 0, 11, 1905)
    f.art(near(), a=a)
    f.view(*save)


def stage(f, warm=1., cold=1., pet=None, bear=None, cells=0., level=.86):
    """The laboratory. warm and cold are the strength of the two lights."""
    slide = cl(f.cx, -90, 60) * SLIDE
    f.sky([(-90, '#070b13'), (0, '#121c2b'), (262, '#0a111d')])
    f.art(lab(), slide, 0, tone=(mix(.55, 1, cold),) * 3)
    with f.world() as p:
        if cells > 0:
            for k in range(8):
                x, y = cell_xy(k)
                a = cl(cells * 9 - k)
                if a > 0:
                    x += slide
                    p.box(x - 15.6, y + 2, x + 15.6, y + 28.6, '#8fc0f0', .13 * a)
                    p.poly(curve([(x + 3.4, y + 2), (x + 4.8, y + 12), (x + 8, y + 17), (x + 11.2, y + 12), (x + 12.6, y + 2)], 6), '#d9a874', .9 * a)
                    p.disc(x + 8, y + 19.4, 2.5, '#e6b988', .95 * a)
                    p.disc(x + 8, y + 22.4, 1.3, '#d9a874', .95 * a)
                    p.lamp(x + 8, y + 9, 13, EMBER, .75 * a * flicker(f.t + k))
                    monkey(p, x - 1.4 + .3 * math.sin(f.t * 2 + k), y + 2, 11.5 * (.6 + .4 * eo(a)), 1 if k % 3 else -1, 'sit', f.t * 3 + k, .35)
        # moonlight falls through the window
        for x0 in (-84, -47):
            q = [(x0 + slide, 57), (x0 + 31 + slide, 57), (x0 + 74 + slide, -26), (x0 + 30 + slide, -26)]
            p.poly(q, p.shade(0, 57, 0, -26, [(0, '#9cc4ee', .16 * cold), (1, '#9cc4ee', 0)]))
    f.art(floor(), 0, 0)
    with f.world() as p:
        for x0 in (-84, -47):                                                      # its pattern on the floor
            for k in range(3):
                a, b = x0 + 42 + k * 14, x0 + 53 + k * 14
                p.poly([(a, -3), (b, -3), (b + 14, -15), (a + 12, -15)], '#9cc4ee', .13 * cold)
        p.disc(CLOTH_X, -3, 46, EMBER, 0)
        with p.at(CLOTH_X, -6, 0, 1):
            p.c.scale(1, .20)
            p.lamp(0, 0, 62, EMBER, .62 * warm * flicker(f.t))
        for x in (WIRE_X, CLOTH_X):
            p.disc(x, -.4, 27, '#04070d', .6, squash=.13)
    if bear is not None:                                                           # its shadow grows on the wall
        with f.world() as p:
            toy(p, bear + 34, -2, 84, f.t, (.05, .08, .145))
    glow(f, CLOTH_X, 44, 78, .9 * warm)
    f.art(wire_mother(), WIRE_X, 0, tone=(mix(.45, 1, cold),) * 3)
    milk(f, k=mix(.55, 1, cold), level=level)
    f.art(cloth_mother(), CLOTH_X, 0, tone=(mix(.55, 1.0, warm), mix(.55, 1.0, warm), mix(.66, 1.0, warm)))
    furnace(f, k=mix(.35, 1, warm))
    if pet:
        with f.world() as p:
            p.disc(pet['x'], pet['y'] - .3, 8.5, '#04070d', .5 if pet['y'] < 6 else 0, squash=.16)
            monkey(p, pet['x'], pet['y'], pet.get('h', 23), pet.get('face', 1), pet.get('pose', 'sit'), pet.get('phase', f.t * 2.4), pet.get('warm', .3), pet.get('look', 0))
    if bear is not None:
        with f.world() as p:
            p.disc(bear, -7.6, 13, '#04070d', .55, squash=.14)
            toy(p, bear, -8, 26, f.t)


START = (0., 45.5, 8.35)


def rest(f, **more):
    """The picture that opens and closes the film."""
    stage(f, warm=1.0, pet=dict(x=0, y=-5, h=25, warm=.42, look=math.sin(f.t * 1.4) * .5), **more)


def flat(f, hers, steady, afraid, door=0., gone=0., aside=0.):
    """The home behind the wall. steady lights the cloth man, afraid cools everything."""
    slide = (f.cx - 172) * SLIDE * cl(1 - door)
    f.sky([(-90, '#070b13'), (0, '#121c2b'), (150, '#0e1524'), (260, '#0a111d')])
    f.art(home(), 0, 0)
    x0, y0, x1, y1 = DOOR
    if door > 0:
        doorway(f, door)
    with f.world() as p:                                                           # the leaf: shut, or swung to the inside
        k = eo(door / .6) if door else 0
        w = (x1 - x0) * math.cos(1.5708 * k)
        if w > 1:
            d = 7 * math.sin(1.5708 * k)
            leaf = [(x0, y0), (x0 + w, y0 + d), (x0 + w, y1 - d * 1.3), (x0, y1)]
            p.poly(leaf, p.shade(x0, 0, x0 + w, 0, [(0, '#5b7199'), (1, '#3a4d70')]), edge='#0f1928', ew=.6)
            for a, b in ((.08, .44), (.52, .93)):
                for u0, u1 in ((.12, .46), (.54, .88)):
                    q = [(x0 + w * u, mix(y0 + d * u, y1 - d * 1.3 * u, v)) for u, v in ((u0, a), (u1, a), (u1, b), (u0, b))]
                    p.poly(q, '#33476b', .8, edge='#7d94bd', ew=.4)
            p.disc(x0 + w * .92, mix(y0, y1, .47), 1.5, '#c9a24a', edge='#0f1928', ew=.4)
            if door == 0:
                p.box(x0, y0 - .4, x1, y0 + .5, EMBER, .85)                         # light under the door
    f.art(floor(), 0, 0)
    with f.world() as p:
        with p.at((x0 + x1) / 2, -2, 0, 1):
            p.c.scale(1, .22)
            p.lamp(0, 0, 40, EMBER, .5)
        for x in (136, 209):
            p.disc(x, -.4, 15, '#04070d', .6, squash=.14)
        p.disc(109, -.4, 17, '#04070d', .6, squash=.12)
        p.lamp(112, 34, 34, '#bfe0ff', .16)
    he, she = 135 - 34 * aside, 209 + 34 * aside                                   # near things leave the picture as the lens moves in
    f.art(fridge(), -30 * aside)
    if aside < .1:
        receipt(f)
    f.art(wire_man(), he, 0)
    milk(f, he, 0, .92, 1, 5.2, 32.6, 50.2, False)
    with f.world() as p:                                                           # he holds out a card
        with p.at(he + 26, 45 + .5 * math.sin(f.t * 1.7), 8):
            p.box(-3.4, -2, 3.4, 2.2, '#dbe8f4', edge='#141f2e', ew=.3, r=.5)
            p.box(-3.4, .6, 3.4, 1.4, '#33476b')
    if steady > 0:
        glow(f, she, 42, 46, .9 * steady)
    f.art(cloth_man(), she, 0, tone=(mix(.42, 1, steady),) * 3)
    furnace(f, she, 29.4, mix(.25, 1, steady), .46)
    if hers:
        woman(f, a=1 - gone, **hers)


def doorway(f, k):
    """Behind the door stand the two mothers. At the end this picture fills the whole frame and is the first one again."""
    (x0, y1), (x1, y0) = f.px(DOOR[0], DOOR[1]), f.px(DOOR[2], DOOR[3])
    if x1 - x0 < 8:
        return
    f._bake()
    base, save, s = f.img, (f.cx, f.cy, f.z, f.mid), (x1 - x0) / W
    cx, cy, z = START
    f.view(cx - (x0 + s * W / 2 - W / 2) / (z * s), cy, z * s, y0 + s * 930)
    f.img = np.zeros_like(base)
    rest(f)
    f._bake()
    a, b, c, d = (int(round(v)) for v in (max(0, x0), max(0, y0), min(W, x1), min(H, y1)))
    if c > a and d > b:
        base = base.copy()
        base[b:d, a:c] = f.img[b:d, a:c]
    f.img = base
    f.view(*save)


def whisper(f, i, text, y, size=130, colour=WHITE, delay=.1, x=540, until=None, fit=960):
    """Words that appear like breath on glass, without a frame."""
    if f.clean:
        return
    t0, j = f.q[i][0] + delay, i if until is None else until
    t1 = f.q[j + 1][0] - .05 if j + 1 < len(f.q) else f.total + 1
    a = ss((f.t - t0) / .45) * (1 - ss((f.t - t1 + .3) / .3))
    if t0 < .1:
        a = 1 - ss((f.t - t1 + .3) / .3)
    if a <= 0:
        return
    s, c = f.s, col(colour)[:3]
    size *= min(1, fit / s.width(text, size, 'Fira Sans SemiBold'))
    s.glow(x, y - size * .35, size * 2.6, c, .10 * a)
    s.text(text, x, y + 14 * (1 - a), size, c, a, family='Fira Sans SemiBold', outline=.10)


PATH = [(0, START), ((0, .05), (1.5, 45.5, 8.8)), ((1, -.1), (-26, 40, 15.6)), ((1, 1.3), (-26.5, 37, 17.6)), ((2, -.1), (25.5, 38, 14.6)), ((2, 1.6), (26, 30, 17.2)),
        ((3, -.1), (0, 141, 9.0)), ((3, 1.7), (3, 143, 9.7)), ((4, -.35), (-70, 27, 12.4)), ((4, .9), (-71, 22, 14.6)), ((5, -.1), (-86, 27, 11.2)), ((5, 1.0), (-88, 27, 11.8)),
        ((6, -.05), (-52, 31, 11.0)), ((6, .85), (-12, 34, 11.0)), ((7, -.05), (18, 42, 12.0)), ((7, 1.4), (25, 48, 16.0)), ((8, -.1), (0, 46, 8.6)), ((8, 1.4), (2, 46, 8.9)),
        ((9, .0), (86, 46, 10.6)), ((9, 1.3), (113, 40, 11.4)), ((10, -.1), (128, 38, 12.0)), ((10, 1.5), (134, 41, 18.5)), ((11, -.1), (172, 37, 13.2)), ((11, .9), (173, 38, 15.0))]


def camera(f):
    """One gliding shot: long, slow moves that overlap."""
    v = f.track(PATH, 1.5)
    return v


def draw(f):
    i, t = f.i, f.t
    q = f.q
    half = lambda n, k=.5: q[n][0] + (q[n][1] - q[n][0]) * k
    warm = 0.
    if i <= 11:
        f.view(*camera(f))
    if i >= 12:                                                                    # calmer: to the right; afraid: to the left; then the door
        a, b, c = ss((t - q[12][0] + .1) / 1.2), ss((t - half(12, .58)) / 1.1), ss((t - q[13][0] + .15) / 1.0)
        cx = mix(mix(mix(173, 195, a), 152, b), 172, c)
        cy, z = mix(mix(38, 37, a), 34.67 + 4.67, c), mix(mix(mix(15.0, 13.4, a), 14.6, b), 13.6, c)
        end = f.total - .24
        go = ss((t - half(13, .30)) / (end - half(13, .30)))
        z = math.exp(mix(math.log(z), math.log(W / (DOOR[2] - DOOR[0])), go))
        cy = mix(cy, (DOOR[1] + DOOR[3]) / 2, go)
        f.view(cx, cy, z, mix(930, H / 2, go))
        near_ = a * (1 - b)
        hers = dict(x=mix(mix(mix(172, 183, a), 171, b), 180, c), y=-6, h=mix(56, 52, c), light=mix(mix(.35, 1, a), 0, b) if c == 0 else mix(0, .4, c),
                    tremble=b * (1 - c), face=1 if a > .1 and b < .4 else -1)
        flat(f, hers, max(.25, near_), b, door=cl((t - q[13][0] + .1) / (end - q[13][0])), gone=ss((go - .15) / .35), aside=go)
        warm = near_
    elif f.cx > 72 + .5 * W / f.z or i >= 10:
        k = f.k(11, .2, .8)
        flat(f, dict(x=172, y=-6, h=56, light=.35, face=-1, tremble=.35 * f.k(11, (q[11][1] - q[11][0]) * .55, .4)) if i >= 9 else None, .25 + .1 * k, 0)
        if f.cx - .5 * W / f.z < 95:
            f.art(partition())
    else:
        pet, bear, cells, w, c = dict(x=0, y=-5, h=25, warm=.42, look=math.sin(t * 1.4) * .5), None, 0., 1., 1.
        if i == 0:
            u = ss((t - half(0, .55)) / 1.4)
            pet.update(x=9 * u, pose='run' if 0 < u < 1 else 'sit', phase=t * 15 if 0 < u < 1 else t * 2.4, warm=.42 + .2 * u)
        elif i in (1, 2):
            pet = dict(x=10.5, y=-5, h=25, warm=.75, look=.6)
        elif i == 3:
            cells = cl((t - q[3][0] - .2) / (q[3][1] - q[3][0] - .5))
            pet = None if f.cy > 110 else dict(x=10.5, y=-5, h=25, warm=.75) if f.since(3) < 1 else None
        elif i == 4:
            pet = dict(x=-72, y=-6, h=23, face=1, warm=.08, look=.22 * math.sin(t * 1.1))
            w = .6
        elif i == 5:
            pet = dict(x=-72, y=-6, h=23, face=-1, warm=.08, look=.3)
            bear, w = mix(-146, -112, eo((t - q[5][0]) / (q[5][1] - q[5][0] + .3))), .6
        elif i == 6:                                                                # past the milk, without a look
            u = ss((t - q[6][0] - .25) / (q[7][0] - q[6][0] - .05))
            pet = dict(x=mix(-72, -2, u), y=-6 + 1.4 * abs(math.sin(t * 9)) * (u > .02), h=23, face=1 if u > .01 else -1, pose='run' if u > .01 else 'sit', phase=t * 19 if u > .01 else t, warm=mix(.08, .5, u))
            bear, w = -112 + 5 * f.k(6, 0, 1.5), .8
        elif i == 7:
            u = cl((t - q[7][0] + .1) / 1.05)
            hop = math.sin(math.pi * cl((u - .25) / .75))
            pet = dict(x=mix(-2, 19.5, ss(u)), y=mix(-6, 42.5, ss((u - .25) / .75)) + 7 * hop, h=24, pose='run' if u < 1 else 'hold', phase=t * 14 if u < 1 else t * 1.8, warm=mix(.5, .95, u))
            w = mix(.8, 1.1, ss((t - q[7][0] - .7) / 1.2))
        elif i == 8:
            pet = dict(x=19.5, y=42.5, h=24, pose='hold', phase=t * 1.8, warm=.95)
            k = f.k(8, .3, 1.2)
            w, c = mix(1.1, 1.18, k), mix(1, .45, ss((t - half(8, .42)) / .8))
        elif i == 9:
            pet = dict(x=19.5, y=42.5, h=24, pose='hold', phase=t * 1.8, warm=.95)
            w, c = 1.12, .5
        stage(f, w, c, pet, bear, cells)
        if f.cx + .5 * W / f.z > 76:                                                # the wall comes into the picture, and the home behind it
            if f.cx + .5 * W / f.z > 93:
                f._bake()
                left = int(cl(f.px(90, 0)[0], 0, W))
                keep = f.img[:, :left].copy()
                flat(f, None, .25, 0)
                f._bake()
                f.img = f.img.copy()
                f.img[:, :left] = keep
            f.art(partition())
        warm = cl(w - .7)
    if i == 4:
        f.veil('#050912', .28 * f.k(4, 0, .8))
    motes(f, .5 * warm)
    if i < 13:
        foreground(f)
    else:                                                                          # it leaves with the home and returns with the laboratory
        foreground(f, 1 - ss((go - .05) / .2)) if go < .3 else foreground(f, ss((go - .75) / .25), START[0])
    f.bloom(.62, 176)
    if i == 0:
        whisper(f, 0, 'milk', 322, 146, '#cfe6fb', delay=-1, x=315)
        whisper(f, 0, 'no milk', 322, 146, '#ffb066', delay=-1, x=772, fit=500)
    elif i == 4:
        whisper(f, 4, 'eight animals', 330, 145, '#e6f1fb', delay=.15)
    elif i == 8:
        whisper(f, 8, 'fed', 330, 170, '#a9cbeb', delay=.1, x=300)
        whisper(f, 8, 'safe', 330, 170, '#ffb066', delay=half(8, .42) - q[8][0], x=780)
    elif i == 10:
        whisper(f, 10, 'a full tank', 350, 170, '#cfe6fb', delay=half(10, .55) - q[10][0])
    elif i == 12:
        if t < half(12, .56):
            whisper(f, 12, 'calmer?', 350, 180, '#ffb066', delay=.45)
        else:
            whisper(f, 12, 'more afraid?', 350, 165, '#a9cbeb', delay=half(12, .60) - q[12][0])


def cover(f):
    f.view(0, 47, 9.0, 1262)
    stage(f, 1.25, .8, dict(x=19.5, y=42.5, h=25, pose='hold', phase=0, warm=.95))
    motes(f, .4)
    f.bloom(.7, 170)
    with f.world() as p:                                                         # quiet sky behind the words
        p.poly([(-70, 260), (70, 260), (70, 104), (-70, 104)], p.shade(0, 150, 0, 106, [(0, '#0a111d', .88), (.6, '#0a111d', .7), (1, '#0a111d', 0)]))
    s = f.s
    s.text('THEY CHOSE', 540, 380, 225, WHITE, outline=.07, fit=1000)
    s.text('HER', 775, 640, 290, col('#ff9d45')[:3], outline=.07)


def sound(m):
    m.score('dream')
    for k in range(int(m.seconds / 1.62)):                                        # the slow drip of the milk
        m.fx(m.ping(93, .35), .7 + k * 1.62, .10, -.5)
    m.fx(m.flames(min(m.seconds, m.at(3))), 0, .22, .5)
    m.fx(m.bell(2.4, 392), 0, .4)
    for k in range(5):
        m.fx(m.knock(130), m.at(0) + (m.q[0][1] - m.q[0][0]) * .56 + k * .2, .16, .1 + k * .08)
    m.fx(m.rush(2.4, 200, 800), m.at(1) - .2, .16, -.3)
    m.fx(m.clank(620), m.at(1) + .5, .22, -.4)
    for k in range(6):
        m.fx(m.ping(60 + (k * 5) % 9, .5), m.at(1) + 1.2 + k * .17, .16, -.3)
    m.fx(m.rush(2.0, 120, 600), m.at(2) - .2, .18, .3)
    m.fx(m.flames(m.q[2][1] - m.q[2][0]), m.at(2), .4, .3)
    d = m.q[3][1] - m.q[3][0] - .5
    for k in range(8):
        m.fx(m.ping((67, 71, 74, 78, 79, 83, 86, 90)[k], 1.2), m.at(3) + .2 + d * k / 9, .20, (k % 4 - 1.5) * .4)
    m.fx(m.boom(2.6, 36), m.at(4) + .1, .6)
    d = m.q[5][1] - m.q[5][0]
    for k in range(int((m.at(7) - m.at(5)) * 4.1)):                                # the toy and its drum
        m.fx(m.knock(240 if k % 2 else 200), m.at(5) + .1 + k / 4.1, .38 if k < d * 4.1 else .22, -.6 + .02 * k)
    for k in range(int((m.at(7) - m.at(5)) * 11)):
        m.fx(m.tick(2300), m.at(5) + k / 11, .12, -.6)
    go = m.at(6) + (m.q[6][1] - m.q[6][0]) * .35
    for k in range(int((m.at(7) + .4 - go) * 7)):
        m.fx(m.knock(120), go + k / 7, .24, -.2 + k * .04)
    m.fx(m.whoosh(.7, 200, 1500), m.at(7) + .2, .3, .3)
    m.fx(m.heart(), m.at(7) + 1.1, .7, .2)
    m.fx(m.bell(2.4, 523), m.at(7) + 1.1, .32, .3)
    m.fx(m.heart(), m.at(8) + (m.q[8][1] - m.q[8][0]) * .45, .7, .3)
    m.fx(m.rumble(2.6, 80), m.at(9), .35)
    m.fx(m.whoosh(1.4, 150, 1400), m.at(9) + .3, .25)
    for k in range(9):                                                             # the bill keeps printing
        m.fx(m.tick(900 + 60 * (k % 3)), m.at(10) + .1 + k * .11, .24, -.3)
    m.fx(m.clank(330), m.at(10) + (m.q[10][1] - m.q[10][0]) * .56, .35)
    m.fx(m.heart(), m.at(11) + .6, .5)
    d = m.q[12][1] - m.q[12][0]
    m.fx(m.bell(2.2, 587), m.at(12) + d * .30, .35, .4)
    m.fx(m.boom(2.2, 38), m.at(12) + d * .62, .6, -.3)
    for k in range(4):
        m.fx(m.knock(90), m.at(12) + d * .66 + k * .16, .3, -.3)
    m.fx(m.groan(1.1, 150, 120), m.at(13) - .05, .35)
    m.fx(m.whoosh(1.5, 150, 2500), m.at(13) + .5, .3)
