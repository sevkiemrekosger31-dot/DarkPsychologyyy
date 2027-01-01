"""A hallway sewn from felt. Everybody your mom calls family hangs on one rail, and in a hurry her hand lands one hook off.

Units: ten pixels at the usual distance. The floor is y = -42, the rail hangs at y = 41. Wool, dashed stitches, soft shadows, no outline.
The wall is cut away above the rail: behind the coats runs one chain, like in a dry cleaner's shop.
"""
import functools
import math

import cv2
import numpy as np

from studio.cut import C, H, W, Art, cl, col, eo, mix, ss
from studio.mind import curve, mix_hex

ID = 'family-coat-rack'
TOPIC = 'Misnaming: why your mother calls you by the wrong name'
KIND = 'is it you'
OBJECT = 'a hallway coat rack that runs on a chain'
TITLE = "Your Mom Calls You by the Dog's Name for a Reason"
ABOUT = ('Calling somebody close by the wrong name is an ordinary slip, and it is not random. In 2016 Samantha Deffler, David Rubin and colleagues at Duke University reported five surveys with '
         "more than 1,700 people: family members got the names of other family members, friends the names of friends, and the family dog counted too. Cats did not turn up. "
         'College students did it about as much as older people. The coat rack is a picture of a group of names in memory.')
TAGS = ['Psychology Facts', 'Family', 'Moms', 'Memory', 'Dark Psychology']
SOURCES = [
    ('Five surveys with more than 1,700 people; wrong names come from the same relationship category; dogs yes, cats no', 'https://today.duke.edu/2016/04/misnaming-study'),
    ('Physical resemblance and gender played little role; children got the names of siblings of another gender', 'https://www.scientificamerican.com/article/mom-i-m-joey-not-jennie/'),
    ('Overwhelmingly the wrong name was in the same category; a normal slip that has nothing to do with a bad memory', 'https://www.npr.org/transcripts/509353565'),
]
LINES = [
    ('Your mom called you *Buddy.*|Buddy is the *dog.*', None, .30),
    ('First she tried your *sister.*|Then your *brother.*', None, .28),
    ("She didn't forget your name.|She grabbed the wrong *coat.*", None, .30),
    ('Everybody she calls *family*|hangs on the same *rail.*', None, .28),
    ('And in a hurry,|her hand lands one *hook* off.', None, .32),
    ('Researchers surveyed more than|*seventeen hundred* people.', None, .26),
    ('The wrong name usually came|from the *same group.*', None, .28),
    ("Looks hardly mattered.|Sons got their *sister's* name.", None, .32),
    ('And the dog?|He has his *own* hook.', None, .28),
    ('Nobody got called the *cat.*', None, .36),
    ("So when she yells for the dog,|*come.* You're on the *rail.*", None, .14),
]

WALL, WALL2, CREAM, OAK, OAKD, FLOOR_, RUG = '#b8a5cd', '#ac97c3', '#f4e8d6', '#c08148', '#8a5330', '#74483c', '#c9503f'
RASP, NAVY, MUST, TEAL, MOSS, INK = '#cf3a62', '#2c4a80', '#f0ad2c', '#2a9d93', '#6c8f4e', '#35203f'
SKIN, SKIND, HAIR, DOG, DOGD, BONE = '#f0bd94', '#d59a70', '#6b3a22', '#c98a4b', '#8d5527', '#fdf6e7'
RAIL = 41.
GROUND = -42.


# --- wool -----------------------------------------------------------------------------------
@functools.lru_cache(None)
def wool():
    """Short loose fibres, lighter and darker, wider than the picture so that it can travel with the camera."""
    r = np.random.default_rng(5)
    a = np.zeros((H, W), np.float32)
    for x, y, d, n, v in zip(r.uniform(0, W, 52000), r.uniform(0, H, 52000), r.uniform(0, 2 * math.pi, 52000), r.uniform(6, 20, 52000), r.normal(0, 1, 52000)):
        mx, my = x + n * .5 * math.cos(d), y + n * .5 * math.sin(d)
        q = np.array([(x, y), (mx, my), (mx + n * .5 * math.cos(d + .7), my + n * .5 * math.sin(d + .7))], np.int32)
        cv2.polylines(a, [q], False, float(v), 1, cv2.LINE_AA)
    a = cv2.GaussianBlur(a, (0, 0), .7)
    big = cv2.resize(r.normal(size=(40, 24)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC)
    return np.clip(1 + .085 * a + .035 * big, .72, 1.22).astype(np.float32)


def felt(f):
    """Lay the wool over the picture."""
    f._bake()
    dx, dy = int(f.cx * f.z) % W, int(-f.cy * f.z) % H
    w = np.roll(wool(), (-dy, -dx), (0, 1))
    f.img = np.clip(f.img.astype(np.float32) * w[..., None], 0, 255).astype(np.uint8)


def inset(pts, d):
    """The same outline, d further in."""
    q = np.array(pts, float)
    a, b = np.roll(q, 1, 0), np.roll(q, -1, 0)
    t = b - a
    t /= np.maximum(np.hypot(t[:, 0], t[:, 1]), 1e-6)[:, None]
    area = (q[:, 0] * np.roll(q[:, 1], -1) - np.roll(q[:, 0], -1) * q[:, 1]).sum()
    n = np.stack([-t[:, 1], t[:, 0]], 1) * (1 if area > 0 else -1)
    return [tuple(v) for v in q + n * d]


def patch(p, pts, c, stitch=None, sh=1., a=1., d=1.15, w=.34):
    """One piece of felt: shadow, cloth, a light edge, a dashed seam."""
    if sh:
        for k, v in ((1.5, .10), (1., .13), (.5, .13)):
            p.poly([(x + sh * .7 * k, y - sh * 1.1 * k) for x, y in pts], '#241230', v * a)
    p.poly(pts, c, a)
    p.poly(pts, None, a * .55, edge=mix_hex(c, '#ffffff', .35), ew=.32)
    if stitch:
        q = inset(pts, d)
        p.line(q + [q[0]], stitch, w, .9 * a, dash=[1.5, 1.15])


def rect(x0, y0, x1, y1, r=1.5, n=5):
    out = []
    for x, y, q in ((x1 - r, y0 + r, -.5), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, .5), (x0 + r, y0 + r, 1)):
        out += [(x + r * math.cos((q + k / n / 2) * math.pi), y + r * math.sin((q + k / n / 2) * math.pi)) for k in range(n + 1)]
    return out


def word(p, text, x, y, size, colour, a=1., turn=0.):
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
    c.set_source_rgba(*col(colour, a))
    c.fill()
    c.restore()


def button(p, x, y, r, c=CREAM):
    p.disc(x + .2, y - .35, r, '#241230', .3)
    p.disc(x, y, r, c)
    p.disc(x, y, r * .72, None, edge=mix_hex(c, INK, .28), ew=r * .14)
    for dx, dy in ((-.25, -.25), (.25, -.25), (-.25, .25), (.25, .25)):
        p.disc(x + dx * r, y + dy * r, r * .13, INK)


def tag(p, text, x, y, size=5., tone=BONE, ink=INK, turn=0., bone=False, a=1.):
    """A name sewn on cloth; the dog has a bone."""
    w = len(text) * size * .40 + size * .9
    with p.at(x, y, turn):
        if bone:
            for s in (-1, 1):
                for d in (-1, 1):
                    p.disc(s * (w / 2 + .1 * size), d * size * .36, size * .46, tone, a)
        patch(p, rect(-w / 2, -size * .62, w / 2, size * .62, size * .3), tone, None if bone else mix_hex(tone, ink, .5), .5, a, .6, .22)
        word(p, text, 0, 0, size, ink, a)


# --- the hallway ------------------------------------------------------------------------------
@functools.lru_cache(None)
def hall():
    def paint(p):
        p.box(-190, -120, 190, 120, WALL)
        for k in range(-16, 17):
            p.box(k * 11.5, -120, k * 11.5 + 5.6, 120, WALL2)
            for j in range(-4, 9):                                                   # small sewn flowers
                x, y = k * 11.5 + 8.6, j * 15 + (7.5 if k % 2 else 0)
                for a in range(5):
                    p.disc(x + .95 * math.cos(a * 1.257 + .3), y + .95 * math.sin(a * 1.257 + .3), .62, '#e9dcf0')
                p.disc(x, y, .5, MUST)
        patch(p, rect(-190, GROUND - 2, 190, -12, .5), CREAM, '#cdb8a0', .8)            # panelling
        for k in range(-16, 17):
            patch(p, rect(k * 11.5 + 1.2, GROUND + 4, k * 11.5 + 10.3, -17, 1.2), '#ecdcc4', '#c7b095', .35, d=.9, w=.26)
        patch(p, rect(-190, -14.5, 190, -10.5, .6), OAK, OAKD, .8, d=.8, w=.26)
        p.box(-190, -120, 190, GROUND, FLOOR_)
        for k in range(9):
            p.line([(-190, GROUND - 4 - k * 7), (190, GROUND - 4 - k * 7)], '#5f382f', .5)
            for j in range(-12, 13):
                x = j * 30 + (k % 3) * 9
                p.line([(x, GROUND - 4 - k * 7), (x, GROUND - 11 - k * 7)], '#5f382f', .5)
        patch(p, rect(-190, GROUND - 1.2, 190, GROUND + 2.2, .5), OAK, OAKD, .7, d=.8, w=.26)
    return Art(-188, -118, 188, 118, 10, paint)


@functools.lru_cache(None)
def rug():
    def paint(p):
        q = [(66 * math.cos(a), 11 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 90, endpoint=False)]
        patch(p, q, RUG, CREAM, 1., d=2.)
        patch(p, [(.74 * x, .70 * y) for x, y in q], MUST, RUG, 0, d=1.3)
        patch(p, [(.48 * x, .42 * y) for x, y in q], RUG, CREAM, 0, d=1.)
    return Art(-70, -15, 70, 14, 12, paint)


def chain(p, y, x0, x1, t, speed=0., gears=()):
    """The rail with the wall cut away above it: links, two sprockets, all hooks on one loop."""
    hole = rect(x0, y - 2.2, x1, y + 17, 3)
    p.poly(hole, '#3b2447')
    p.poly(hole, None, edge='#8f78a8', ew=1.3)
    q = inset(hole, -1.6)
    p.line(q + [q[0]], CREAM, .34, .9, dash=[1.5, 1.15])
    with p.clip(hole):
        for gx, r in gears:
            a0 = t * speed / max(r, 1)
            g = []
            for k in range(14):
                a = a0 + k * 2 * math.pi / 14
                for d, v in ((-.15, .86), (-.09, 1.1), (.09, 1.1), (.15, .86)):
                    g.append((gx + r * v * math.cos(a + d), y + 8.2 + r * v * math.sin(a + d)))
            patch(p, g, MUST, OAKD, .7, d=.9, w=.28)
            p.disc(gx, y + 8.2, r * .5, '#c97f1c')
            button(p, gx, y + 8.2, r * .28)
        for yy, d in ((y + 1.6, 1), (y + 14.8, -1)):                                  # the two runs of the chain
            off = (d * t * speed) % 3.
            for k in range(int((x1 - x0) / 3) + 3):
                x = x0 - 3 + k * 3. + off
                p.disc(x, yy, 1.05, None, edge='#d8d2e4' if k % 2 else '#a79fbb', ew=.62, squash=.8)
    patch(p, rect(x0 - 3, y - 2.2, x1 + 3, y + .9, 1.2), OAK, OAKD, 1., d=.8, w=.28)


def hook(p, x, y, hot=False):
    p.line(curve([(x, y + 1), (x, y - 2.4), (x + 1.2, y - 4.0), (x + 2.6, y - 3.0), (x + 2.6, y - 1.8)], 5, False), '#241230', 1.1, .3)
    p.line(curve([(x, y + 1.3), (x, y - 2.1), (x + 1.2, y - 3.7), (x + 2.6, y - 2.7), (x + 2.6, y - 1.5)], 5, False), MUST if hot else '#e6e0ef', 1.0)


# --- what hangs there -----------------------------------------------------------------------------
def coat(p, x, y, who, s=1., sway=0., a=1., name=True):
    """A coat on its hook. (x, y) is the loop at the collar."""
    tone, trim, text = {'EMMA': (RASP, '#ffd1da', 'EMMA'), 'JAKE': (NAVY, CREAM, 'JAKE'), 'YOU': (MUST, '#fff3cf', 'YOU'), 'DAD': (MOSS, '#dfe8c8', 'DAD'), 'GRAN': ('#8d6bb0', '#eadcf5', 'GRAN'),
                        'BUDDY': (TEAL, '#d5f3ee', 'BUDDY'), 'LIZ': ('#e07a3f', '#ffe3cf', 'LIZ'), 'MARK': ('#4d8fc0', '#dcecf7', 'MARK'), 'SUE': ('#d9688f', '#ffe0ea', 'SUE')}[who]
    with p.at(x, y, sway, s):
        if who == 'BUDDY':                                                           # a dog's jumper with a collar
            body = curve([(-5.5, -3), (5.5, -3), (9.5, -9), (11, -22), (7, -27), (-7, -27), (-11, -22), (-9.5, -9)], 6)
            p.line([(0, 0), (-3.5, -4)], tone, 1.1, a)
            p.line([(0, 0), (3.5, -4)], tone, 1.1, a)
            for d in (-1, 1):
                patch(p, curve([(d * 7, -8), (d * 12.5, -9), (d * 14, -15), (d * 9, -16.5)], 5), mix_hex(tone, INK, .2), trim, .6, a, .8)
            patch(p, body, tone, trim, 1., a)
            for k in range(3):
                p.line([(-9.4 + .2 * k, -13.6 - 4 * k), (9.4 - .2 * k, -13.6 - 4 * k)], trim, 1.3, .9 * a)
            patch(p, rect(-6.2, -5.4, 6.2, -2.2, 1.2), RASP, '#ffd1da', .5, a, .7, .24)
            if name:
                tag(p, text, 0, -9.6, 4.6, bone=True, a=a)
            return
        p.line([(0, 0), (-4, -4)], tone, 1.2, a)
        p.line([(0, 0), (4, -4)], tone, 1.2, a)
        for d in (-1, 1):
            sl = curve([(d * 7.5, -4.5), (d * 12.5, -9), (d * 17, -30), (d * 11.5, -32), (d * 8, -15)], 6)
            patch(p, sl, mix_hex(tone, INK, .16) if who != 'JAKE' else CREAM, trim if who != 'JAKE' else NAVY, .8, a)
        patch(p, curve([(-6.5, -3.4), (6.5, -3.4), (10.5, -8), (11.8, -26), (14, -45), (0, -47), (-14, -45), (-11.8, -26), (-10.5, -8)], 7), tone, trim, 1.1, a)
        p.line([(0, -7), (0, -46)], mix_hex(tone, INK, .35), .5, a)
        if who == 'JAKE':
            patch(p, rect(-13.6, -46.6, 13.6, -42.6, 1), CREAM, NAVY, .3, a, .8, .26)
        if who in ('EMMA', 'GRAN', 'SUE'):
            for d in (-1, 1):
                patch(p, curve([(d * 1, -3), (d * 7, -4), (d * 8.5, -10), (d * 3, -11.5)], 6), trim, tone, .5, a, .8, .26)
        if who in ('YOU', 'LIZ', 'MARK'):
            patch(p, curve([(-6.6, -2.4), (0, 1.2), (6.6, -2.4), (5, -9.6), (0, -11.6), (-5, -9.6)], 6), mix_hex(tone, '#ffffff', .18), trim, .6, a, .9, .28)
        for k in range(3):
            button(p, 2.6 if who != 'JAKE' else 0, -24 - 6.6 * k, 1.25, trim)
        if name:
            tag(p, text, 0, -16.4, 6.2, a=a)


def mitt(p, x, y, turn=0., s=1., grip=1., sleeve=TEAL, arm=90.):
    """Mom's hand coming from the right: grip closes the fingers."""
    with p.at(x, y, turn, s):
        patch(p, [(9, -5.5), (arm, -11), (arm, 11), (9, 5.5)], sleeve, '#d5f3ee', 1.2)
        patch(p, rect(7, -6.8, 12.5, 6.8, 1.6), CREAM, TEAL, .7, d=1., w=.3)
        patch(p, curve([(8.5, -4.8), (1, -6), (-4.5, -3.4), (-5, 3), (0, 6), (8.5, 4.8)], 6), SKIN, None, .8)
        for k in range(4):
            yy = 4.2 - k * 2.9
            x1 = mix(-12.5 - (1.4 if k in (1, 2) else 0), -6.5, grip)
            y1 = yy - mix(0, 1.6, grip)
            p.line([(-2, yy), (mix(-7, -8.4, grip), yy), (x1, y1)], SKIND, 3.0)
            p.line([(-2, yy + .15), (mix(-7, -8.4, grip), yy + .15), (x1, y1 + .15)], SKIN, 2.5)
        p.line([(3, 5), (-2, mix(9.5, 7.4, grip)), (-5.5, mix(10.5, 6.2, grip))], SKIND, 3.4)
        p.line([(3, 5.1), (-2, mix(9.6, 7.5, grip)), (-5.5, mix(10.6, 6.3, grip))], SKIN, 2.9)


# --- who lives there ---------------------------------------------------------------------------------
def kid(p, x, y, s=1., wear='dog', arms=(0., 0.), lean=0., hair=HAIR, long=False, t=0., skin=SKIN):
    """A child without a face. wear: dog, EMMA, YOU, JAKE. arms: 0 down, 1 straight out, in degrees of lift."""
    tone, trim = {'dog': (TEAL, '#d5f3ee'), 'EMMA': (RASP, '#ffd1da'), 'YOU': (MUST, '#fff3cf'), 'JAKE': (NAVY, CREAM)}[wear]
    with p.at(x, y, lean, s):
        for d in (-1, 1):                                                              # legs and boots
            patch(p, rect(d * 5 - 2.9, 1, d * 5 + 2.9, 20, 2), '#4d5f8f', '#a9b6d8', .6, d=.9, w=.26)
            patch(p, curve([(d * 5 - 3.6, 0), (d * 5 + 5.2, 0), (d * 5 + 5, 3.6), (d * 5 + 2.6, 5.6), (d * 5 - 3.6, 5.6)], 5), RASP if wear != 'EMMA' else NAVY, CREAM, .6, d=.8, w=.24)
        for d, k in zip((-1, 1), arms):                                                # sleeves, hands
            a = math.radians(mix(-76, 34, k))
            sx, sy = d * 8.5, 40.
            ex, ey = sx + d * 15 * math.cos(a), sy + 15 * math.sin(a)
            nx, ny = -math.sin(a), math.cos(a)
            p.disc(ex + d * 2.4 * math.cos(a), ey + 2.4 * math.sin(a), 3.4, skin)
            q = [(sx + d * nx * 4.4, sy + ny * 4.4), (ex + d * nx * 3.6, ey + ny * 3.6), (ex - d * nx * 3.6, ey - ny * 3.6), (sx - d * nx * 4.4, sy - ny * 4.4)]
            patch(p, q, mix_hex(tone, INK, .14) if wear != 'JAKE' else CREAM, trim if wear != 'JAKE' else NAVY, .7)
        short = 21 if wear == 'dog' else 12
        body = curve([(-9, 45.5), (9, 45.5), (12, 40), (13, 27), (14.5, short), (0, short - 1.6), (-14.5, short), (-13, 27), (-12, 40)], 7)
        if wear == 'dog':
            patch(p, rect(-10.5, 13, 10.5, 24, 2), CREAM, '#cdb8a0', .5)                  # the shirt under a jumper that is too small
        patch(p, body, tone, trim, 1.)
        if wear == 'dog':
            for k in range(2):
                p.line([(-12.3 - .3 * k, 31.5 - 4.4 * k), (12.3 + .3 * k, 31.5 - 4.4 * k)], trim, 1.5, .9)
        else:
            for k in range(3):
                button(p, 2.4, 33 - 6 * k, 1.2, trim)
        # the face is plain cloth
        p.disc(0, 47, 4.2, SKIND)
        patch(p, [(12.2 * math.cos(a), 58.5 + 12.6 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 46, endpoint=False)], skin, None, .8)
        if long:
            for d in (-1, 1):
                patch(p, curve([(d * 8, 66), (d * 14.5, 60), (d * 14.5, 46), (d * 9.5, 43), (d * 9.6, 56)], 6), hair, None, .5)
        patch(p, curve([(-12.8, 58), (-12.6, 67), (-5, 73.5), (6, 73), (12.8, 66.5), (12.8, 58.5), (8.6, 64.4), (1, 66.5), (-7, 64.5)], 7), hair, mix_hex(hair, '#ffffff', .3), .5, d=1., w=.28)
        if wear == 'dog':                                                               # a hood with floppy ears
            hood = curve([(-14.2, 55), (-14, 68), (-6, 75.6), (6, 75.6), (14, 68), (14.2, 55), (10.6, 59), (9, 66), (0, 68.6), (-9, 66), (-10.6, 59)], 7)
            patch(p, hood, TEAL, trim, .8)
            for d in (-1, 1):
                w = 2.5 * math.sin(t * 7 + d)
                patch(p, curve([(d * 10.5, 73), (d * 17, 72), (d * (21 + w * .4), 62 + w), (d * 18.5, 54 + w), (d * 14.4, 60)], 7), DOGD, '#e0b27e', .8)


def dog(p, x, y, s=1., face=1, t=0., tilt=0., wag=1., sit=True, collar=True, bark=0.):
    """A sitting felt dog, seen from the side, its face towards `face`."""
    with p.at(x, y, 0, s, sx=s * face):
        w = math.sin(t * 17) * 15 * wag
        with p.at(-12, 6, w):
            patch(p, curve([(0, -2), (-9, 2), (-14, 9), (-11.5, 10.5), (-6, 5.5), (1, 3)], 6), DOG, None, .6)
        patch(p, curve([(-13, 0), (-14, 9), (-8, 19), (2, 27), (9, 26), (10.5, 12), (9, 0)], 7), DOG, '#f2cf9f', 1.)
        patch(p, curve([(-13.5, 0), (-14, 8), (-7, 12), (0, 7), (1.5, 0)], 7), mix_hex(DOG, DOGD, .35), '#f2cf9f', .4)
        patch(p, curve([(-6, 0), (4.6, 0), (4.6, 3), (-5, 3.6)], 5), BONE, None, .4)
        patch(p, curve([(3.6, 0), (12.5, 0), (12, 3), (8.8, 4), (9.4, 15), (4.6, 15)], 5), DOG, None, .4)
        patch(p, curve([(4, 24), (10.5, 23), (10.6, 10), (6.5, 7.5), (4, 14)], 6), BONE, None, .3)
        with p.at(5, 27, tilt):
            if collar:
                patch(p, rect(-6.5, -3.4, 7, 1, 1.6), RASP, '#ffd1da', .5, d=.8, w=.26)
            patch(p, curve([(-9, 2), (-9.5, 12), (-3, 19), (6, 18), (10.5, 11), (18, 9 + bark * 2), (19, 5 + bark), (15, 1.8), (6, 0), (-3, -1)], 7), DOG, '#f2cf9f', .9)
            if bark > 0:
                patch(p, curve([(8, .8), (17, 1.0 - 2 * bark), (16, -2.6 * bark), (8, -2 * bark)], 6), DOG, None, .3)
            patch(p, curve([(8.5, 9), (18, 9 + bark * 2), (19, 5.4 + bark), (14, 2.2), (7, 1.5)], 6), BONE, None, 0)
            p.disc(18.4, 8.6 + bark * 1.6, 1.9, INK)
            p.disc(7.2, 11.4, 1.35, INK)
            p.disc(7.6, 11.9, .42, '#ffffff')
            patch(p, curve([(-4, 16.5), (-11, 14), (-13.5, 3 - 3 * bark), (-9.5, -2 - 3 * bark), (-5, 4), (-1.5, 13)], 7), DOGD, '#e0b27e', .9)
            if collar:
                with p.at(2.0, -6.8, 0, 1, sx=face):                              # never mirror the name
                    tag(p, 'BUDDY', 0, 0, 4.3, bone=True)


def cat(p, x, y, s=1., t=0.):
    """A cat who was not asked."""
    fur, dark = '#6e6a85', '#4a4661'
    with p.at(x, y, 0, s):
        sweep = 8 * math.sin(t * 2.6)
        patch(p, curve([(9, 2), (19, 3), (25, 10 + sweep * .5), (22 + sweep * .3, 20 + sweep), (19 + sweep * .3, 19 + sweep), (20, 11 + sweep * .4), (14, 7), (8, 7)], 7), dark, None, .6)
        patch(p, curve([(-10, 0), (-11, 9), (-7, 22), (0, 27), (7, 22), (11, 9), (10, 0)], 7), fur, '#b5b1cc', 1.)
        patch(p, curve([(-4.5, 1), (-5, 14), (0, 20), (5, 14), (4.5, 1)], 7), CREAM, None, 0)
        for d in (-1, 1):
            patch(p, curve([(d * 2, 0), (d * 7.6, 0), (d * 7.2, 3.4), (d * 2.2, 3.4)], 5), CREAM, None, .3)
            patch(p, [(d * 3.5, 41), (d * 11, 50.5), (d * 11.5, 37)], fur, '#b5b1cc', .6, d=.9, w=.26)
            p.poly([(d * 6, 41.6), (d * 9.7, 46.4), (d * 10, 39.4)], '#e7a3b5')
        patch(p, [(12 * math.cos(a), 33.5 + 10.4 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 40, endpoint=False)], fur, '#b5b1cc', .9)
        for d in (-1, 1):                                                              # half-closed eyes
            p.disc(d * 4.8, 34.4, 2.3, '#e9e26a')
            p.box(d * 4.8 - .45, 32.4, d * 4.8 + .45, 35, INK)
            p.poly([(d * 1.8, 35.0), (d * 7.8, 36.0), (d * 7.8, 38), (d * 1.8, 38)], fur)
            p.line([(d * 2.0, 35.0), (d * 7.6, 36.0)], INK, .55)
            for k in (-1, 0, 1):
                p.line([(d * 5, 29.6 + k * .7), (d * 14.5, 29.8 + k * 2.0)], CREAM, .25, .9)
        p.poly([(-1.3, 31.2), (1.3, 31.2), (0, 29.6)], '#e7a3b5')
        p.line(curve([(-2.6, 27.8), (0, 28.9), (2.6, 27.8)], 6, False), INK, .5)


def bubble(p, text, x, y, size, k=1., tail=(10, -8), tone=BONE, ink=RASP):
    """A shout cut from felt."""
    if k <= 0:
        return
    with p.at(x, y, 0, .6 + .4 * eo(k)):
        w = len(text) * size * .42 + size * 1.1
        a = math.atan2(tail[1], tail[0])
        bx, by = w * .36 * math.cos(a), size * .5 * math.sin(a)
        patch(p, [(bx - 2.4 * math.sin(a), by + 2.4 * math.cos(a)), tail, (bx + 2.4 * math.sin(a), by - 2.4 * math.cos(a))], tone, None, .8)
        patch(p, rect(-w / 2, -size * .78, w / 2, size * .78, size * .5), tone, '#d9a3b0', .9, d=1.1)
        word(p, text, 0, 0, size, ink)


# --- time --------------------------------------------------------------------------------------------
def cue(q, i, n=1):
    w = [len(x.replace('*', '')) + 3 for x in LINES[i][0].split('|')]
    return q[i][0] + (q[i][1] - q[i][0]) * sum(w[:n]) / sum(w)


HOME = (0, 0, 10.)
ORDER = ('EMMA', 'JAKE', 'YOU', 'BUDDY', 'DAD', 'GRAN')


def room(f, with_rug=True):
    f.sky([(-400, col(WALL)[:3]), (400, col(WALL)[:3])])
    f.art(hall())
    if with_rug:
        f.art(rug(), 0, GROUND - 9)


def title(f, i, text, y=300, size=205, tone='#fff6e6', delay=.05, until=None):
    f.big(i, text, y, size, tone, delay=delay, until=until)


def opening(f, t, k=1.):
    """You in the dog's jumper, the dog beside you, your own coat still on the rail."""
    room(f)
    with f.world() as p:
        chain(p, RAIL, -60, 60, t, 2., ((-34, 6.2), (36, 6.2)))
        for x, who in ((-41, 'EMMA'), (41, 'YOU')):
            hook(p, x, RAIL)
            coat(p, x + 1.2, RAIL - 3, who, 1., 2.4 * math.sin(t * 2.2 + x))
        hook(p, 14, RAIL, True)
        up = .55 + .18 * math.sin(t * 5)
        kid(p, -9, GROUND - 7, 1.16, 'dog', (up, up), 1.6 * math.sin(t * 4), t=t)
        dog(p, 31, GROUND - 9, 1.16, -1, t, tilt=10 * math.sin(t * 3.2), bark=0)


def draw(f):
    i, t, q = f.i, f.t, f.q
    if i == 0 or i == 10:
        late = cue(q, i)
        if i == 0:
            cx, cy, z = f.track([(0, HOME), ((0, late - q[0][0]), (3, 2, 10.5))], .9)
            f.view(cx, cy, z)
            f.shake(3 * max(0, 1 - t / .3))
            opening(f, t)
            with f.world() as p:
                bubble(p, 'BUDDY!', 28, 49.5 + .4 * math.sin(t * 6), 11.5, 1, (30, -6))
        else:
            k = ss((t - late + .1) / .5)
            cx, cy, z = mix(9, 0, k), mix(2, 0, k), mix(10.6, 10, k)
            f.view(cx, cy, z)
            room(f)
            run = ss((t - late + .15) / .55)
            with f.world() as p:
                chain(p, RAIL, -60, 60, t, 2., ((-34, 6.2), (36, 6.2)))
                for x, who in ((-41, 'EMMA'), (41, 'YOU')):
                    hook(p, x, RAIL)
                    coat(p, x + 1.2, RAIL - 3, who, 1., 2.4 * math.sin(t * 2.2 + x))
                hook(p, 14, RAIL, True)
                up = .55 + .18 * math.sin(t * 5)
                hop = 3.4 * abs(math.sin(t * 9)) * (run < 1)
                kid(p, mix(-66, -9, run), GROUND - 7 + hop, 1.16, 'dog', (up, up), mix(-9, 0, run) + 1.6 * math.sin(t * 4), t=t)
                dog(p, 31, GROUND - 9 + 2.4 * abs(math.sin(t * 8)) * (1 - k), 1.16, -1, t, tilt=10 * math.sin(t * 3.2), bark=max(0, math.sin(t * 8)) * (1 - k))
                bubble(p, 'BUDDY!', 28, 49.5 + .4 * math.sin(t * 6), 11.5, f.k(10, .1, .15), (30, -6))
        felt(f)
        title(f, 0, 'WRONG NAME', 285, 210, delay=-.5)
        if i == 10:
            title(f, 10, 'WRONG NAME', 285, 210, delay=late - q[10][0] + .45)
    elif i in (1, 2):
        late = cue(q, i)
        xs = {'EMMA': -40, 'JAKE': -4, 'YOU': 32, 'BUDDY': 66}
        if i == 1:
            cx, cy, z = f.track([(1, (-34, 14, 13.2)), ((1, late - q[1][0] - .2), (-2, 14, 13.2))], .5)
        else:
            cx, cy, z = f.track([(2, (52, 16, 12.2)), ((2, late - q[2][0] - .5), (47, 13, 11.6))], .8)
        f.view(cx, cy, z)
        room(f, False)
        with f.world() as p:
            chain(p, RAIL, -70, 100, t, 0., ((-22, 6.2), (48, 6.2)))
            grab = [(1, q[1][0] + .35, 'EMMA'), (1, late + .05, 'JAKE')] if i == 1 else []
            held = ss((t - late + .15) / .4) if i == 2 else 0
            for who, x in xs.items():
                hook(p, x, RAIL, who == 'YOU' and i == 2)
                sw = 1.5 * math.sin(t * 2 + x)
                for _, t0, w_ in grab:
                    if w_ == who and t > t0:
                        sw += 11 * math.exp(-(t - t0) * 2.4) * math.sin((t - t0) * 9)
                if who == 'BUDDY' and i == 2:
                    coat(p, mix(x + 1.2, x - 2, held), mix(RAIL - 3, RAIL - 17, held), who, 1.25, 7 * held + sw)
                else:
                    if who == 'YOU' and i == 2 and not f.clean:
                        p.lamp(x + 1, 14, 40, '#fff3b8', .55 * (1 - held * .4) * (.8 + .2 * math.sin(t * 6)))
                    coat(p, x + 1.2, RAIL - 3, who, 1.12, sw)
            if i == 1:
                jump = ss((t - late + .28) / .3)
                reach = ss((t - q[1][0] - .12) / .25) if jump < .05 else 1
                x = mix(-40, -4, jump)
                y = 22 + 9 * math.sin(math.pi * jump)
                mitt(p, mix(x + 42, x + 16, reach), y, 8, 1.35, ss((t - q[1][0] - .3) / .1) * (1 - math.sin(math.pi * jump)))
                bubble(p, 'EMMA...', -25, 50.5, 10.5, ss((t - q[1][0] - .30) / .15) * (jump < .5), (24, -8))
                bubble(p, 'JAKE...', 6, 50.5, 10.5, ss((t - late - .02) / .15) * (jump > .5), (24, -8))
            else:
                mitt(p, mix(104, 75, ss((t - late + .5) / .35)), mix(RAIL - 14, RAIL - 20, held), 10, 1.35, ss((t - late + .2) / .12))
        felt(f)
        if i == 2:
            title(f, 2, 'STILL THERE', 320, 200, '#ffd76a', delay=.25) if t < late - .1 else title(f, 2, 'OOPS', 320, 240, delay=late - q[2][0])
    elif i in (3, 4):
        late = cue(q, i)
        rate = 9. if i == 3 else mix(9, 44, ss((t - q[4][0]) / .5)) if t < late + .35 else 0
        go = (t - q[3][0]) * 9. if i == 3 else (q[4][0] - q[3][0]) * 9 + _ride(t, q[4][0], late + .35)
        step = 30.
        f.view(*f.track([(3, (0, 21, 12.6)), ((3, .4), (0, 21, 10.2)), (4, (0, 18, 11.0)), ((4, late - q[4][0]), (2, 16, 12.4))], 1.1))
        f.shake(7 * max(0, 1 - (t - late - .35) / .3) if i == 4 and t > late + .35 else 0)
        room(f, False)
        end = (q[4][0] - q[3][0]) * 9 + _ride(1e9, q[4][0], late + .35)
        # the chain stops with the dog's jumper in her hand and your coat one hook to the left
        base = 4 - end
        with f.world() as p:
            chain(p, RAIL, -80, 80, go / 9, 9., ((-30, 6.4), (30, 6.4)))
            for n in range(-4, 30):
                x = base + go - n * step
                if not -95 < x < 95:
                    continue
                who = ORDER[(3 - n) % 6]
                hook(p, x, RAIL, who == 'YOU')
                lag = -5 * min(1, rate / 44) + 1.5 * math.sin(t * 3 + n) + (7 * math.exp(-(t - late - .35) * 2.6) * math.sin((t - late - .35) * 10) if i == 4 and t > late + .35 else 0)
                coat(p, x + 1.2, RAIL - 3, who, 1.25 if who == 'BUDDY' else 1.0, lag)
            if i == 3:
                k = eo(cl((t - late + .1) / .3))
                if k > 0:
                    with p.at(0, 69.5, 0, .7 + .3 * k):
                        for s in (-1, 1):
                            p.line([(s * 17, -12), (s * 17, 5)], MUST, .8)
                        patch(p, rect(-31, -7.5, 31, 7.5, 3), RASP, '#ffd1da', 1.2)
                        word(p, 'FAMILY', 0, 0, 12, CREAM)
            else:
                near = ss((t - late - .05) / .3)
                mitt(p, mix(60, 19, near), mix(8, 21, near), 14, 1.5, ss((t - late - .3) / .1))
        felt(f)
        if i == 4:
            k = ss((t - late - .5) / .25)
            f.arrow((6, 55), (-22, 33), (1, .84, .4), 17, k)
            title(f, 4, 'ONE HOOK OFF', 300, 190, delay=late - q[4][0] + .42)
    elif i == 5:
        late = cue(q, 5)
        f.view(0, mix(4, -4, cl(f.since(5) / 2.4)), mix(10.6, 9.6, cl(f.since(5) / 2.4)))
        f.sky([(-400, col('#4b3560')[:3]), (400, col('#4b3560')[:3])])
        u = mix(.30, 1, cl((t - q[5][0] + .15) / (q[5][1] - q[5][0] - .25)))
        quilt(f, u)
        felt(f)
        n = 1700 if u >= 1 else min(1699, sum(1 for _, y, _ in buttons() if y > mix(112, -118, ss(u * .96))))
        f.s.pill(W / 2 - 290, 138, 580, 240, (.12, .06, .18), .78, 44)
        f.hud('PEOPLE ASKED', f'{n:,}' + ('+' if u >= 1 else ''), colour='#ffd76a')
    elif i == 6:
        late = cue(q, 6)
        f.view(0, mix(3, 0, f.k(6, 0, 1.5)), mix(9.7, 10.2, f.k(6, 0, 2.)))
        room(f, False)
        with f.world() as p:
            for (y, text, tone, names) in ((57, 'FAMILY', RASP, ('EMMA', 'YOU', 'JAKE')), (4, 'FRIENDS', TEAL, ('LIZ', 'MARK', 'SUE'))):
                patch(p, rect(-60, y - 46, 60, y + 1, 2), mix_hex(WALL, '#ffffff' if y > 0 else INK, .18), None, 0)
                patch(p, rect(-60, y - 1.6, 60, y + 1.6, 1.2), OAK, OAKD, 1., d=.8, w=.28)
                swap = ss((t - late - (.0 if y > 0 else .25)) / .55)
                xs = [-34., 0., 34.]
                a, b = xs[1], xs[2]
                for n, who in enumerate(names):
                    x = xs[n]
                    dy = 0
                    if n == 1:
                        x, dy = mix(a, b, swap), 7 * math.sin(math.pi * swap)
                    elif n == 2:
                        x, dy = mix(b, a, swap), -6 * math.sin(math.pi * swap)
                    hook(p, xs[n], y)
                    coat(p, x + 1.2, y - 3 + dy, who, .86, 1.6 * math.sin(t * 2.4 + n + y) + 9 * math.sin(math.pi * swap) * (n > 0))
                k = eo(cl((t - q[6][0] - (.1 if y > 0 else .3)) / .3))
                if k > 0:
                    tag(p, text, -35, y + 3.6, 7.6 * k, tone, CREAM)
        felt(f)
    elif i == 7:
        late = cue(q, 7)
        f.view(*f.track([(7, (0, -4, 10.2)), ((7, late - q[7][0]), (0, 2, 12.4))], .8))
        room(f)
        k = ss((t - late + .22) / .25)
        with f.world() as p:
            chain(p, RAIL, -60, 60, t, 2., ((-34, 6.2), (36, 6.2)))
            hook(p, -24, RAIL, True)
            hook(p, 26, RAIL)
            jig = 1.5 * math.sin(t * 5)
            kid(p, 24, GROUND - 6, 1.04, 'EMMA' if k < .5 else 'YOU', (.1, .15), jig * .5, '#a4512c', True, t)
            kid(p, -21, GROUND - 8, 1.14, 'JAKE' if k < .5 else 'EMMA', (mix(.1, .9, k), mix(.1, .9, k)), jig + 6 * math.sin(math.pi * k), '#3a2418', False, t, '#c98f63')
            if k >= .5:
                tag(p, 'EMMA', -21.6, GROUND + 37, 6.2)
            else:
                tag(p, 'JAKE', -21.6, GROUND + 37, 6.2)
                tag(p, 'EMMA', 23.4, GROUND + 37, 5.8)
            bubble(p, 'EMMA!', -12, 50.5, 11.5, ss((t - late) / .15), (34, 5))
        felt(f)
    elif i in (8, 9):
        if i == 8:
            late = cue(q, 8)
            f.view(*f.track([(8, (3, -5, 11.4)), ((8, late - q[8][0] - .1), (3, 9, 11.8))], .7))
            room(f)
            k = ss((t - late + .05) / .35)
            with f.world() as p:
                chain(p, RAIL, -60, 64, t, 3., ((-34, 6.2), (40, 6.2)))
                for x, who in ((-33, 'JAKE'), (37, 'YOU')):
                    hook(p, x, RAIL)
                    coat(p, x + 1.2, RAIL - 3, who, .98, 2 * math.sin(t * 2.4 + x))
                hook(p, 2, RAIL, True)
                p.lamp(3, 24, 34, '#fff3b8', .5 * k)
                coat(p, 3.2, RAIL - 3, 'BUDDY', mix(1.2, 1.32, k), 3 * math.sin(t * 4))
                dog(p, -1, GROUND - 8 + 2.6 * abs(math.sin(t * 7)) * k, 1.2, 1, t, tilt=mix(0, 16, k), bark=.3 * k)
            felt(f)
            title(f, 8, 'HIS OWN HOOK', 300, 185, '#ffd76a', delay=late - q[8][0] + .1)
        else:
            f.view(0, mix(-16, -9, f.k(9, 0, .6)), mix(12, 14.5, f.k(9, 0, 1.6)))
            room(f)
            with f.world() as p:
                for x in (-26, 26):
                    patch(p, rect(x - 3, GROUND - 8, x + 3, -24, 1), OAKD, None, .6)
                patch(p, rect(-36, -26, 36, -20.5, 1.6), OAK, OAKD, 1.2, d=.9)
                cat(p, 0, -20.5, 1.12, t)
            f.veil('#1d0f2a', .34 * f.k(9, 0, .5))
            with f.world() as p:
                p.lamp(0, 8, 46, '#fff1c4', .34 * f.k(9, 0, .5))
            felt(f)
            title(f, 9, 'NOT ONCE', 300, 220, delay=.3)


def _ride(t, a, b):
    """Distance the chain has run since a when it speeds up and stops dead at b."""
    d = b - a
    u = cl((t - a) / d)
    return 30. * 6 * .5 * (u * .6 + u * u * .4) * max(1., round(d * 1.1))


@functools.lru_cache(None)
def buttons():
    """1,700 sewing buttons, one for each person, in the order in which they light up."""
    r = np.random.default_rng(3)
    out = []
    for row in range(50):
        for c in range(34):
            out.append((-52.3 + c * 3.17, 95 - row * 3.9, r.random()))
    return out


@functools.lru_cache(None)
def quilt_art(lit):
    def paint(p):
        for k in range(8):
            for j in range(13):
                p.box(-66 + k * 17, -115 + j * 17, -49 + k * 17, -98 + j * 17, ('#57406f', '#4b3560')[(k + j) % 2])
        if lit:
            tones = (RASP, MUST, TEAL, CREAM, '#8fb8e0', MOSS, '#e07a3f')
            for n, (x, y, v) in enumerate(buttons()):
                button(p, x, y, 1.38, tones[int(v * 7)])
    return Art(-60, -112, 60, 106, 11, paint)


def quilt(f, u):
    f.art(quilt_art(False))
    top = mix(112, -118, ss(u * .96))
    f._bake()
    before = f.img.copy()
    f.art(quilt_art(True))
    y = int(cl(f.px(0, top)[1], 0, H))
    f.img[y:] = before[y:]
    with f.world() as p:                                                               # the needle that sews them on
        x = 46 * math.sin(f.t * 9)
        p.line(curve([(x + 2, top + 3), (x + 16, top + 14), (x + 8, top + 26), (x + 30, top + 40)], 8, False), CREAM, .5)
        with p.at(x, top, 58):
            p.line([(-9, 0), (5, 0)], '#241230', 1.5, .3)
            p.line([(-9, .5), (5, .5)], '#f1eef6', 1.0)


def cover(f):
    f.t = .35
    f.view(0, 1, 10.4, 1120)
    opening(f, .35)
    with f.world() as p:
        bubble(p, 'BUDDY!', 27.5, 31.5, 10.6, 1, (30, 5))
    felt(f)
    f.s.text("THAT'S", 540, 395, 220, col('#fff6e6')[:3], outline=.09, fit=980)
    f.s.text('THE DOG', 540, 620, 235, col('#ffd76a')[:3], outline=.09, fit=980)


def sound(m):
    m.score('earth', energy=.7)
    q, at = m.q, m.at
    bark = lambda t, g=.6, pan=.4: [m.fx(m.noise(.13) * 0 + np.tanh(3 * np.sin(2 * np.pi * np.cumsum(np.linspace(420, 210, int(.13 * 48000))) / 48000)) * np.exp(-np.arange(int(.13 * 48000)) / 48000 * 22) * .6, t + d, g, pan) for d in (0, .17)]
    cloth = lambda t, g=.5, pan=0.: m.fx(m.rush(.22, 700, 5200), t, g, pan)
    m.fx(m.whoosh(.35, 300, 3000), 0, .4)
    m.fx(m.ping(72, .8), .05, .4, .4)
    bark(cue(q, 0) + .25, .7)
    for t0, pan in ((at(1) + .3, -.3), (cue(q, 1) + .02, .2)):
        m.fx(m.whoosh(.25, 400, 3500), t0 - .22, .4, pan)
        cloth(t0, .7, pan)
        m.fx(m.clank(620), t0 + .05, .2, pan)
        m.fx(m.ping(67, .6), t0 + .05, .3, pan)
    m.fx(m.ping(79, 1.4), at(2) + .3, .4)
    late = cue(q, 2)
    cloth(late - .15, .8, .4)
    m.fx(m.ping(60, .8), late + .05, .45, .3)
    m.fx(m.whoosh(.6, 250, 2600), at(3) - .15, .5)
    for k in range(int((q[3][1] - at(3)) * 9)):
        m.fx(m.tick(900 if k % 2 else 1150), at(3) + k / 9, .18, (k % 5 - 2) * .2)
    m.fx(m.knock(150), cue(q, 3) + .1, .7)
    late = cue(q, 4)
    for k in range(26):
        u = k / 26
        m.fx(m.tick(1000 + 30 * k), at(4) + (late + .35 - at(4)) * (1 - (1 - u) ** 1.6), .24, (k % 5 - 2) * .2)
    m.fx(m.clank(210), late + .36, .8)
    m.fx(m.boom(1.2, 52), late + .36, .7)
    cloth(late + .33, .7)
    m.fx(m.ping(63, .9), late + .55, .4)
    for k in range(40):
        m.fx(m.tick(1400 + (k * 7) % 9 * 90), at(5) + .05 + k * (q[5][1] - at(5)) / 42, .17, math.sin(k * 1.9) * .6)
    m.fx(m.ping(84, 1.2), q[5][1] - .1, .35)
    late = cue(q, 6)
    for d in (0., .25):
        m.fx(m.whoosh(.5, 400, 3600), late + d, .5, d * 2 - .3)
        m.fx(m.clank(560), late + d + .5, .25, d * 2 - .3)
    late = cue(q, 7)
    cloth(late - .2, .9, -.3)
    m.fx(m.ping(65, .8), late, .45, -.3)
    bark(at(8) + .25, .6, 0)
    m.fx(m.bell(1.2, 1175), cue(q, 8) + .1, .3)
    m.fx(m.whoosh(.7, 2400, 260, False), at(9) - .1, .5)
    m.fx(m.groan(1., 190, 150), at(9) + .5, .3)
    bark(at(10) + .12, .8)
    for k in range(5):
        m.fx(m.knock(210 + 20 * (k % 2)), cue(q, 10) - .1 + k * .12, .35, -.6 + k * .12)
