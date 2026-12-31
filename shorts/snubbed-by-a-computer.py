"""Somebody goes quiet, and the tank in your chest runs dry. Then a cheerful 16-bit ball game, sawn open below the player's feet: four tanks drain under the lawn.

Everything is drawn in real pixels on a small canvas and enlarged without smoothing. Units are game pixels: you stand at x = 0, the lawn is y = 0, y grows downwards.
Other levels: kitchen x = 1000, bars x = 2000, alarm room x = 3000, the wall of studies x = 4000, the cliff x = 5000, the new friends x = 6000.
"""
import functools
import math

import cv2
import numpy as np

from studio.cut import H, W, cl, col, eo, mix, ss

ID = 'snubbed-by-a-computer'
TOPIC = 'Ostracism and the Cyberball game'
KIND = 'why you do this'
OBJECT = 'a lawn with four tanks underneath'
TITLE = 'Why the Silent Treatment Hurts So Much'
ABOUT = ('They did not yell, they just stopped answering. Psychologists study that feeling with a ball game: two other players stop throwing to you, and within minutes people '
         'report less belonging, control, self-esteem and meaning. In one experiment, being told that the other two were only a computer did not lower the distress. '
         'A ball game is not a relationship, and the tanks are a picture, not anatomy. If silence is part of a relationship that scares you, help exists: in the US, 1-800-799-7233.')
TAGS = ['Dark Psychology', 'Silent Treatment', 'Ostracism', 'Social Psychology', 'Being Ignored']
SOURCES = [
    ('Distress was no lower when participants were told they were merely playing with a computer; one or two tosses near the start, then none (Williams, 2007, on Zadro and others, 2004)', 'https://www.hendrix.edu/uploadedFiles/Academics/Faculty_Resources/2016_FFC/Williams%20(2007).pdf'),
    ('Belonging, self-esteem, control and meaningful existence; learning that it is a computer fails to relieve the pain', 'https://www.scientificamerican.com/article/the-pain-of-exclusion'),
    ('120 Cyberball studies: a large effect at the first measure, a smaller one at the last; most games have three players', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4449005'),
]
LINES = [
    ("They didn't yell.|They just *stopped* answering you.", None, .24),
    ('No insult. No slammed door.|Nothing to *point* at.', None, .28),
    ('Psychologists turned that silence|into a *ball game.*', None, .24),
    ('You get the ball *once.*|Maybe twice.', None, .26),
    ('Then the other two|only throw to each *other.*', None, .30),
    ('Now look *under* your feet.', None, .34),
    ('Belonging. Control. Self-esteem.|*Meaning.* All of it drains.', None, .30),
    ("Some players were told the *truth:*|it's only a *computer.*", None, .28),
    ('It hurt about as *much.*', None, .34),
    ('The alarm in you never asks *who.*|It only counts the *silence.*', None, .30),
    ('So say it *once:* I noticed.|Then stop *chasing.*', None, .28),
    ('Go where people *throw back.*', None, .34),
    ('You were never too *sensitive.*', None, .08),
]
NIGHT_, PAPER_, RED_, YEL, BLU, PUR = '#1c1a3a', '#fff7e0', '#ff4b4b', '#ffd23f', '#3a78ff', '#a457ff'
TANKS = (('BELONG', '#ff5c8a'), ('CONTROL', '#4fc3ff'), ('ESTEEM', '#ffc93c'), ('MEANING', '#7ce05a'))
ROWS = dict(A='0E11111F111111', B='1E11111E11111E', C='0E11101010110E', D='1E11111111111E', E='1F10101E10101F', F='1F10101E101010', G='0E11101711110F', H='1111111F111111',
            I='0E04040404040E', J='0702020202120C', K='11121418141211', L='1010101010101F', M='111B1515111111', N='11191915131311', O='0E11111111110E', P='1E11111E101010',
            Q='0E11111115120D', R='1E11111E141211', S='0F10100E01011E', T='1F040404040404', U='1111111111110E', V='11111111110A04', W='11111115151B11', X='11110A040A1111',
            Y='11110A04040404', Z='1F01020408101F')
ROWS.update({'0': '0E11131519110E', '1': '040C040404040E', '2': '0E11010204081F', '3': '1F02040201110E', '4': '02060A121F0202', '5': '1F101E0101110E', '6': '0608101E11110E',
             '7': '1F010204080808', '8': '0E11110E11110E', '9': '0E11110F01020C', '.': '00000000000C0C', ',': '000000000C0408', '!': '04040404040004', '?': '0E110102040004',
             "'": '04040800000000', '-': '0000001F000000', ':': '000C0C000C0C00', '>': '08040201020408', '_': '0000000000001F', '+': '0004041F040400', '=': '00001F001F0000'})


def cue(q, i, n=1):
    w = [len(p.replace('*', '')) + 3 for p in LINES[i][0].split('|')]
    return q[i][0] + (q[i][1] - q[i][0]) * sum(w[:n]) / sum(w)


@functools.lru_cache(None)
def bgr(c):
    r, g, b, _ = col(c)
    return int(b * 255), int(g * 255), int(r * 255)


@functools.lru_cache(4096)
def blend(a, b, k):
    u, v = col(a), col(b)
    return '#' + ''.join(f'{int(255 * mix(m, n, k)):02x}' for m, n in zip(u[:3], v[:3]))


@functools.lru_cache(None)
def glyphs(text, s):
    """A pixel word as a mask, s canvas pixels per dot."""
    m = np.zeros((7, max(1, 6 * len(text) - 1)), np.uint8)
    for n, ch in enumerate(text):
        code = ROWS.get(ch)
        if code:
            for y in range(7):
                v = int(code[2 * y:2 * y + 2], 16)
                for x in range(5):
                    if v >> (4 - x) & 1:
                        m[y, 6 * n + x] = 1
    m = np.kron(m, np.ones((s, s), np.uint8))
    if s > 1:                                                                      # bold strokes for the headlines
        m = np.maximum(m, np.pad(m, ((0, 0), (1, 0)))[:, :-1])
    return m


class Px:
    """A small canvas. All coordinates are game pixels; the camera is (cx, cy)."""

    def __init__(self, cx, cy, z):
        self.z, self.w, self.h = z, int(W / z) + 3, int(H / z) + 3
        self.fx, self.fy = cx - W / 2 / z, cy - H / 2 / z
        self.ox, self.oy = math.floor(self.fx), math.floor(self.fy)
        self.a = np.zeros((self.h, self.w, 3), np.uint8)

    def xy(self, x, y):
        return int(math.floor(x + .5)) - self.ox, int(math.floor(y + .5)) - self.oy

    def box(self, x, y, w, h, c):
        if w <= 0 or h <= 0:
            return
        u, v = self.xy(x, y)
        a, b = self.xy(x + w, y + h)
        self.a[max(0, v):max(0, b), max(0, u):max(0, a)] = bgr(c)

    def frame(self, x, y, w, h, c, t=1):
        self.box(x, y, w, t, c)
        self.box(x, y + h - t, w, t, c)
        self.box(x, y, t, h, c)
        self.box(x + w - t, y, t, h, c)

    def disc(self, x, y, r, c):
        cv2.circle(self.a, self.xy(x, y), int(round(r)), bgr(c), -1, cv2.LINE_8)

    def line(self, x0, y0, x1, y1, c, t=1):
        cv2.line(self.a, self.xy(x0, y0), self.xy(x1, y1), bgr(c), t, cv2.LINE_8)

    def poly(self, pts, c):
        cv2.fillPoly(self.a, [np.int32([self.xy(*p) for p in pts])], bgr(c), cv2.LINE_8)

    def text(self, text, x, y, s=1, c='#ffffff', edge=None, align='c', low=None):
        """low: the colour of the lower half of the letters."""
        m = glyphs(text, s)
        u, v = self.xy(x, y)
        u -= m.shape[1] // 2 if align == 'c' else m.shape[1] if align == 'r' else 0
        if edge:
            big = cv2.dilate(cv2.copyMakeBorder(m, 3, 3, 3, 3, cv2.BORDER_CONSTANT), np.ones((3, 3), np.uint8), iterations=1 if s < 3 else 2)
            self._paste(big, u - 3, v - 3 + (1 if s < 3 else 2), edge)
            self._paste(big, u - 3, v - 3, edge)
        self._paste(m, u, v, c)
        if low:
            k = m.copy()
            k[:m.shape[0] * 4 // 7] = 0
            self._paste(k, u, v, low)
        return m.shape[1]

    def _paste(self, m, u, v, c):
        x0, y0, x1, y1 = max(0, u), max(0, v), min(self.w, u + m.shape[1]), min(self.h, v + m.shape[0])
        if x1 > x0 and y1 > y0:
            self.a[y0:y1, x0:x1][m[y0 - v:y1 - v, x0 - u:x1 - u] > 0] = bgr(c)

    def dither(self, x, y, w, h, c, k):
        """A checker pattern: k 0..3 for how dense."""
        u, v = self.xy(x, y)
        a, b = self.xy(x + w, y + h)
        u, v, a, b = max(0, u), max(0, v), min(self.w, a), min(self.h, b)
        if a > u and b > v:
            yy, xx = np.mgrid[v + self.oy:b + self.oy, u + self.ox:a + self.ox]
            on = [(xx + yy) % 2 == 0, (xx % 2 == 0) & (yy % 2 == 0), (xx % 4 == 0) & (yy % 4 == 0), (xx + yy) % 2 >= 0][k]
            self.a[v:b, u:a][on] = bgr(c)

    def big(self):
        m = np.float32([[self.z, 0, (self.ox - self.fx) * self.z], [0, self.z, (self.oy - self.fy) * self.z]])
        return cv2.warpAffine(self.a, m, (W, H), flags=cv2.INTER_NEAREST, borderMode=cv2.BORDER_REPLICATE)


@functools.lru_cache(None)
def screen():
    """Faint lines of an old monitor and darker corners."""
    y, x = np.mgrid[-1:1:H * 1j, -1:1:W * 1j].astype(np.float32)
    m = 1 - .20 * np.clip(np.hypot(x * .8, y) - .72, 0, 1) * 2
    m[::6] *= .90
    m[1::6] *= .95
    return np.dstack([(255 * m).clip(0, 255).astype(np.uint8)] * 3)


# --- the players -----------------------------------------------------------------------------
def player(c, x, y, shirt, cap, step=0., left=(-5, 9), right=(5, 9), skin='#e8b088', cpu=0., head=0, face=1, hair=None, sit=False):
    """34 pixels tall, no face. left and right are the hands, measured from the shoulders. cpu above .5 shows a monitor instead of a head."""
    dark, out = blend(shirt, '#1c1a3a', .38), '#1c1a3a'
    lift = [int(round(2.4 * max(0, k * math.sin(step)))) for k in (-1, 1)]
    if sit:
        c.box(x - 6, y - 8, 12, 5, '#33406e')
        c.box(x + 5 * face - 2, y - 7, 5, 7, '#33406e')
        c.box(x + 5 * face - 2, y - 2, 7, 3, out)
        y += 3
    else:
        for k, up in zip((-1, 1), lift):
            c.box(x + (-6 if k < 0 else 1), y - 10 - up, 5, 9, '#33406e')
            c.box(x + (-6 if k < 0 else 1) - (face < 0), y - 3 - up, 6, 3, out)
    c.box(x - 8, y - 24, 16, 15, out)
    c.box(x - 7, y - 23, 14, 13, shirt)
    c.box(x - 7, y - 13, 14, 3, dark)
    c.box(x - 7, y - 23, 3, 13, blend(shirt, '#ffffff', .3))
    for s, hnd in ((-1, left), (1, right)):
        sx, sy = x + s * 7, y - 20
        c.line(sx, sy, sx + hnd[0], sy + hnd[1], out, 5)
        c.line(sx, sy, sx + hnd[0], sy + hnd[1], dark if s * face < 0 else shirt, 3)
        c.box(sx + hnd[0] - 1, sy + hnd[1] - 1, 3, 3, skin)
    hy = y - 24 + head
    if cpu > .5:
        c.box(x - 9, hy - 14, 18, 14, out)
        c.box(x - 8, hy - 13, 16, 12, '#c9cbe0')
        c.box(x - 6, hy - 11, 12, 8, '#12301f')
        c.text('>_', x - 5, hy - 10, 1, '#5cff9a', align='l')
        c.box(x - 1, hy - 18, 2, 4, out)
        c.box(x - 2, hy - 20, 4, 3, RED_)
        return
    c.box(x - 7, hy - 11, 14, 12, out)
    c.box(x - 8, hy - 9, 16, 8, out)
    c.box(x - 6, hy - 10, 12, 10, skin)
    c.box(x - 7, hy - 8, 14, 6, skin)
    c.box(x - 6 if face > 0 else x + 3, hy - 8, 3, 6, blend(skin, '#7a3a2a', .25))
    if hair:
        c.box(x - 8, hy - 14, 16, 6, hair)
        c.box(x - 8 if face > 0 else x + 3, hy - 10, 5, 9, hair)
    else:
        c.box(x - 8, hy - 15, 16, 7, out)
        c.box(x - 7, hy - 14, 14, 5, cap)
        c.box(x - 5, hy - 14, 5, 2, blend(cap, '#ffffff', .45))
        c.box(x + (3 if face > 0 else -12), hy - 10, 9, 3, out)
        c.box(x + (3 if face > 0 else -11), hy - 9, 8, 1, cap)


def ball(c, x, y, t, r=5):
    c.disc(x, y, r + 1, '#1c1a3a')
    c.disc(x, y, r, '#ffffff')
    k = int(t * 10) % 4
    dx, dy = ((1, 0), (.7, .7), (0, 1), (-.7, .7))[k]
    c.line(x - dx * r * .8, y - dy * r * .8, x + dx * r * .8, y + dy * r * .8, RED_, 3)
    c.box(x - 3, y - 4, 2, 2, '#ffffff')


def toss(u, a, b, high):
    return mix(a[0], b[0], u), mix(a[1], b[1], u) - 4 * high * u * (1 - u)


# --- the level -----------------------------------------------------------------------------------
def sky(c, t, gloom=0., x0=0.):
    """Bands of blue, a square sun, clouds and hills that lag behind the camera."""
    bands = ('#3f9df5', '#55b2fb', '#74c8ff', '#9adbff', '#c4edff')
    grey = ('#4a5480', '#5a6592', '#6b77a3', '#7d89b2', '#929dc0')
    for n in range(5):
        c.box(c.ox, -190 + n * 38 if n else -400, c.w, 400 if not n else 60, blend(bands[n], grey[n], gloom))
        if n:
            c.dither(c.ox, -190 + n * 38 - 4, c.w, 4, blend(bands[n], grey[n], gloom), 0)
    mid = c.ox + c.w / 2
    far = lambda x, k: mid + (x + x0 - mid) * k + mid * 0
    sx = mid + 48
    c.disc(sx + 10, -100, 15, blend('#fff0a0', '#aab0cc', gloom))
    c.disc(sx + 10, -100, 12, blend('#ffe04a', '#c5cae0', gloom))
    white, shade = blend('#ffffff', '#a9b2cf', gloom), blend('#d3ecff', '#8b95b8', gloom)
    for n, (x, y, s) in enumerate(((-70, -108, 1.), (10, -128, .8), (90, -92, 1.2), (150, -118, .9))):
        u = c.ox - 40 + ((x + t * (3 + n) - c.ox * .25) % (c.w + 90))
        for a, b, w, h in ((0, 4, 30, 8), (5, 0, 16, 7), (14, -4, 12, 10)):
            c.box(u + a * s, y + b * s + 3, w * s, h * s, shade)
            c.box(u + a * s, y + b * s, w * s, h * s, white)
    for k, step, high, tone, dull in ((.35, 74, 46, '#8fdc8a', '#6f86a0'), (.6, 58, 30, '#55bd62', '#53718a')):
        for n in range(-6, 8):
            x = mid + n * step - (mid * k) % step
            c.disc(x, -6 + high * .35, high, blend(tone, dull, gloom))


def lawn(c, t, gloom=0., x0=-400, x1=400, open_=0.):
    """Grass, soil and stones. open_ 1 shows the steel room under the player."""
    g = lambda a, b='#4b5a6a': blend(a, b, gloom)
    c.box(x0, 0, x1 - x0, 400, g('#b4703c'))
    r = np.random.default_rng(9)
    for a, b, d in r.random((90, 3)):
        x, y = x0 + (x1 - x0) * a, 10 + 190 * b
        c.box(x, y, 3 + 6 * d, 2 + 3 * d, g('#96572c') if d > .5 else g('#cc8a50'))
    for a, b, d in r.random((26, 3)):
        x, y = x0 + (x1 - x0) * a, 16 + 180 * b
        c.disc(x, y, 3 + 3 * d, g('#7c7590'))
        c.box(x - 2, y - 2, 2, 1, g('#b5aecb'))
    c.dither(x0, 5, x1 - x0, 5, g('#7a4420'), 0)
    c.box(x0, 0, x1 - x0, 6, g('#3fae3a'))
    c.box(x0, 0, x1 - x0, 3, g('#7fe04c'))
    for n in range(int((x1 - x0) / 5)):
        x = x0 + n * 5
        c.box(x + n * 7 % 3, 6, 2, 2 + n * 5 % 3, g('#3fae3a'))
        if n % 7 == 3:
            c.box(x, -4, 1, 4, g('#2f8f34'))
            c.box(x - 1, -6, 3, 3, g((RED_, '#ffffff', YEL)[n % 3]))


def plant(c, t, level, heat=0., drip=True, y=12, names=True, only=4):
    """The steel room with four tanks; level: how full each one is."""
    c.box(-88, y, 176, 66, '#1c1a3a')
    c.box(-86, y + 2, 172, 62, blend('#2e2c5c', '#5c1f3a', heat))
    c.dither(-86, y + 2, 172, 62, blend('#3a3870', '#7a2440', heat), 1)
    c.box(-3, 5, 6, y - 1, '#1c1a3a')                                             # the pipe that starts between your feet
    c.box(-1, 5, 2, y - 1, '#b9bde0')
    c.box(-70, y + 4, 140, 4, '#8d92bd')
    c.box(-70, y + 4, 140, 1, '#d5d8f2')
    for n, (name, tone) in enumerate(TANKS):
        x = -84 + n * 42.6
        c.box(x + 17, y + 6, 5, 6, '#8d92bd')
        c.box(x + 1, y + 11, 38, 39, '#12102a')
        c.box(x + 3, y + 13, 34, 35, '#24224a')
        v = cl(level[n])
        if v > .02:
            h = 35 * v
            wob = math.sin(t * 5 + n * 1.7)
            c.box(x + 3, y + 48 - h, 34, h, tone)
            c.box(x + 3, y + 48 - h, 34, 2, blend(tone, '#ffffff', .6))
            c.box(x + 3 + (17 if wob > 0 else 0), y + 47 - h, 17, 1, tone)
            for k in range(3):
                u = (t * .8 + k / 3 + n * .21) % 1
                if h > 8:
                    c.box(x + 8 + k * 10, y + 47 - (h - 4) * u, 2, 2, blend(tone, '#ffffff', .5))
        c.box(x + 5, y + 15, 2, 30, '#5a588c')
        c.frame(x + 1, y + 11, 38, 39, '#b9bde0', 1)
        if names:
            c.text(name, x + 20.5, y + 54, 1, '#ffffff' if v > .15 else '#ff8a8a')
        if drip and v > .02 and level[n] < .99:
            for k in range(3):
                u = (t * 2 + k / 3 + n * .4) % 1
                c.box(x + 19, y + 50 + 12 * u, 2, 3, tone)
    if heat > .3 and int(t * 5) % 2:
        for s in (-1, 1):
            c.disc(s * 80, y + 6, 3, RED_)


def rally(t, T=.86):
    """The two others play over your head: (ball position, whose hands are up, number of throws)."""
    k, u = divmod(t / T, 1)
    L, R = (-58, -34), (58, -34)
    a, b = (L, R) if int(k) % 2 == 0 else (R, L)
    v = cl((u - .12) / .76)
    return toss(v, a, b, 40), (u < .16 or u > .84, int(k) % 2 == 0, u), int(k)


def others(c, t, cpu=0., still=False, y=0, ghost=False):
    (bx, by), (near, right, u), n = rally(t)
    thrower_left = right
    up = lambda on: ((-1, -13), (1, -13)) if on else ((-5, 8), (5, 8))
    l_up = (thrower_left and u < .25) or (not thrower_left and u > .72)
    r_up = (not thrower_left and u < .25) or (thrower_left and u > .72)
    for x, tone, on, face in ((-58, BLU, l_up, 1), (58, PUR, r_up, -1)):
        a, b = up(on)
        player(c, x, y - (2 if on else 0), tone, tone, 0, a, b, cpu=cpu, face=face, skin='#c98a62' if x < 0 else '#f0cba8')
    ball(c, bx, by + y, t)
    return bx, by, n


# --- you, close up ---------------------------------------------------------------------------------
class Twice:
    """Draws on the same canvas, but s times as large around one point."""

    def __init__(self, c, x, y, s):
        self.c, self.x, self.y, self.s = c, x, y, s

    def box(self, x, y, w, h, tone):
        self.c.box(self.x + x * self.s, self.y + y * self.s, w * self.s, h * self.s, tone)

    def line(self, x0, y0, x1, y1, tone, t=1):
        self.c.line(self.x + x0 * self.s, self.y + y0 * self.s, self.x + x1 * self.s, self.y + y1 * self.s, tone, t * self.s)


def doorway(c, t, y, gone=0.):
    """Night at home. The other one has turned away and stands in the lit door."""
    c.box(c.ox, c.oy, c.w, c.h, '#232c5e')
    c.dither(c.ox, c.oy, c.w, c.h, '#2c3873', 1)
    for k in range(7):                                                             # light from the door on the wall
        c.dither(118 - k * 7, y - 96 - k * 4, 70 + k * 7, 160 + k * 8, '#3d4a8c', 2 if k > 2 else 1)
    c.box(126, y - 88, 60, 400, '#1c1a3a')
    c.box(130, y - 84, 60, 400, '#ffcf6b')
    c.dither(130, y - 84, 60, 60, '#ffe7a0', 0)
    c.box(130, y + 62, 60, 300, '#d8923f')
    z = Twice(c, 153 + 3 * gone, y + 62 - 3 * gone, 2)
    player(z, 0, 0, '#5b6f8f', '#5b6f8f', t * 9 * (gone > 0), (-3, 9), (3, 9), skin='#c98a62', hair='#2a2036', face=1)
    z.box(-8, -37, 16, 14, '#1c1a3a')                                              # from behind: only hair
    z.box(-7, -36, 14, 12, '#2f2440')
    z.box(-5, -34, 3, 5, '#4b3a63')


def close(c, x, y, t, level, deep=54, glow=1.):
    """You, from the chest up, looking after them. The chest is sawn open: the tank behind it runs dry. y: the shoulders."""
    out, skin, dark = '#1c1a3a', '#e8b088', '#c07f5e'
    shirt, shade, light = YEL, '#d99a1f', '#fff0a0'
    for r, tone in ((22, out), (19, shirt)):                                       # shoulders and arms
        for k in (-1, 1):
            c.disc(x + k * 38, y + 20, r, tone)
            c.box(x + k * 38 - r, y + 20, 2 * r + 1, 300, tone)
        c.box(x - 38, y + 20 - r, 77, 320, tone)
    c.box(x + 45, y + 24, 12, 300, shade)
    c.dither(x + 38, y + 8, 14, 300, shade, 0)
    c.box(x - 54, y + 18, 4, 60, light)
    for k in (-1, 1):
        c.box(x + k * 37 - 1, y + 42, 2, 300, out)
    c.box(x - 13, y - 12, 26, 18, out)                                             # neck
    c.box(x - 10, y - 12, 20, 15, dark)
    hy = y - 10
    c.box(x - 28, hy - 42, 56, 36, out)                                            # head
    c.box(x - 24, hy - 42, 48, 41, out)
    c.box(x - 25, hy - 42, 50, 33, skin)
    c.box(x - 21, hy - 42, 42, 38, skin)
    c.box(x - 21, hy - 8, 42, 4, dark)
    c.dither(x - 25, hy - 13, 50, 5, dark, 0)
    c.box(x - 25, hy - 36, 13, 24, '#7a3a2a')                                      # hair at the back, an ear
    c.box(x - 21, hy - 12, 7, 5, '#7a3a2a')
    c.box(x - 12, hy - 29, 9, 14, out)
    c.box(x - 11, hy - 28, 8, 12, dark)
    c.box(x - 9, hy - 26, 4, 7, '#a7664a')
    c.disc(x - 1, hy - 40, 28, out)                                                # cap, cut flat below
    c.disc(x - 1, hy - 40, 25, RED_)
    c.box(x - 25, hy - 34, 50, 22, skin)
    c.dither(x - 25, hy - 13, 50, 5, dark, 0)
    c.box(x - 28, hy - 34, 3, 26, out)
    c.box(x + 25, hy - 34, 3, 26, out)
    c.box(x - 25, hy - 36, 13, 24, '#7a3a2a')
    c.box(x - 12, hy - 29, 9, 14, out)
    c.box(x - 11, hy - 28, 8, 12, dark)
    c.box(x - 9, hy - 26, 4, 7, '#a7664a')
    c.box(x - 29, hy - 43, 78, 9, out)
    c.box(x - 26, hy - 41, 50, 5, '#c42a3a')
    c.box(x + 20, hy - 41, 26, 5, RED_)
    c.box(x - 17, hy - 59, 9, 5, '#ff9a8a')
    c.box(x - 34, y + 10, 68, deep + 6, out)                                       # the opening
    c.box(x - 31, y + 13, 62, deep, '#b9bde0')
    c.box(x - 28, y + 16, 56, deep - 6, '#1b1838')
    c.dither(x - 28, y + 16, 56, deep - 6, '#2b2552', 1)
    bottom, h = y + 10 + deep, (deep - 6) * cl(level)
    beat = .5 + .5 * math.sin(t * 9)
    if glow > 0:
        c.dither(x - 28, y + 16, 56, deep - 6, blend('#5c1f3a', '#c42a4a', beat * glow), 1)
    if h > 1:
        w = math.sin(t * 7)
        c.box(x - 28, bottom - h, 56, h, '#ff5c8a')
        c.box(x - 28 + (28 if w > 0 else 0), bottom - h - 2, 28, 2, '#ff5c8a')
        c.box(x - 28, bottom - h, 56, 2, '#ffc0d2')
        c.dither(x - 28, bottom - h * .5, 56, h * .5, '#d9376a', 0)
        for k in range(4):
            u = (t * .7 + k / 4) % 1
            if h > 9:
                c.box(x - 20 + k * 13, bottom - 3 - (h - 7) * u, 3, 3, '#ffc0d2')
    for k in range(5):                                                             # the scale of the gauge
        c.box(x - 28, y + 19 + k * (deep - 12) / 4, 8 if k % 2 == 0 else 5, 2, '#8d92bd')
    for a in (-1, 1):
        for b in (0, 1):
            c.box(x + a * 30 - 1, y + 13 + b * (deep - 2), 2, 2, '#5a588c')
    if glow > 0:                                                                   # the alarm lamp
        c.disc(x + 20, y + 24, 6, out)
        c.disc(x + 20, y + 24, 4, RED_ if beat > .4 else '#7a2436')


def leave(f, c, t, level, y=154, gone=0., deep=54, glow=1.):
    doorway(c, t, y, gone)
    close(c, 66, y, t, level, deep, glow)
    for k in range(3):                                                             # it runs out through the bottom of the frame
        u = (t * 1.6 + k / 3) % 1
        c.box(58 + 6 * k, y + deep + 14 + 60 * u * u, 3, 5, '#ff5c8a')


# --- other levels --------------------------------------------------------------------------------------
def kitchen(c, t, poke, say=None, out=0.):
    """Two at a table at night, one says nothing. say: your one sentence."""
    X = 1000
    c.box(X - 200, -300, 400, 320, '#2b3a6b')
    c.dither(X - 200, -300, 400, 320, '#32437a', 1)
    c.box(X - 200, 0, 400, 300, '#6b4a3a')
    for k in range(12):
        c.box(X - 200 + k * 36 + (0 if 1 else 0), 0, 1, 300, '#54382c')
    c.box(X - 200, 0, 400, 3, '#8d6650')
    c.box(X - 64, -104, 42, 46, '#ffffff')                                        # window with a moon
    c.box(X - 61, -101, 36, 40, '#141a3c')
    c.disc(X - 38, -86, 7, '#fff0b0')
    c.disc(X - 35, -88, 6, '#141a3c')
    c.box(X - 44, -101, 2, 40, '#ffffff')
    c.disc(X + 46, -88, 15, '#1c1a3a')                                            # the clock is the loudest thing here
    c.disc(X + 46, -88, 13, PAPER_)
    a = t * 4
    c.line(X + 46, -88, X + 46 + 9 * math.sin(a), -88 - 9 * math.cos(a), RED_, 1)
    c.line(X + 46, -88, X + 46 + 5, -91, NIGHT_, 2)
    c.box(X - 1, -140, 2, 46, '#1c1a3a')                                          # lamp
    c.poly([(X - 14, -84), (X + 14, -84), (X + 7, -95), (X - 7, -95)], YEL)
    for k in range(6):
        c.dither(X - 16 - k * 6, -84 + k * 9, 32 + k * 12, 9, '#5a6494', 1)
    player(c, X - 50, 0, YEL, RED_, 0, (-4, 7), (13, 1 - int(2 * math.sin(t * 6))) if poke else (6, 7), face=1, sit=True)
    player(c, X + 50, 0, '#5b6f8f', '#5b6f8f', 0, (-6, 7), (3, 8), skin='#c98a62', hair='#2a2036', face=1, sit=True)
    c.box(X - 34, -22, 68, 5, '#d08a54')
    c.box(X - 34, -18, 68, 2, '#8d5630')
    c.box(X - 28, -16, 5, 16, '#8d5630')
    c.box(X + 23, -16, 5, 16, '#8d5630')
    c.box(X - 14, -27, 9, 5, '#ffffff')
    c.box(X + 6, -27, 9, 5, '#ffffff')
    for k in range(2):
        c.box(X - 11 + k * 20, -32 - (t * 6 + k * 3) % 5, 1, 3, '#c5cde8')
    k = int(t * 2.4) % 4                                                           # an empty speech bubble
    if not say:
        c.box(X + 26, -66, 42, 20, '#1c1a3a')
        c.box(X + 28, -64, 38, 16, '#ffffff')
        c.poly([(X + 40, -48), (X + 48, -48), (X + 46, -42)], '#ffffff')
        for n in range(k):
            c.box(X + 36 + n * 9, -57, 4, 4, '#8d92bd')
    if poke:                                                                       # you point, and there is nothing there
        x, y = X + 3 + 2 * math.sin(t * 7), -54
        for j in range(16):
            if (j + int(t * 8)) % 2:
                an = 2 * math.pi * j / 16
                c.box(X + 3 + 15 * math.cos(an) - 1, -56 + 12 * math.sin(an), 3, 2, '#ffffff')
        c.text('?', X + 3, -61, 2, YEL, NIGHT_)
    if say and out > 0:
        c.box(X - 62, -72, 72 * out, 22, '#1c1a3a')
        c.box(X - 60, -70, 68 * out, 18, '#ffffff')
        if out > .9:
            c.poly([(X - 50, -53), (X - 40, -53), (X - 47, -44)], '#ffffff')
            c.text(say, X - 26, -65, 1, NIGHT_)


def bars(c, t, u):
    """Two columns of the same height: people, and a computer."""
    X = 2000
    c.box(X - 200, -300, 400, 330, '#ffb36b')
    for k in range(10):
        c.box(X - 200, -190 + k * 22, 400, 11, '#ffc382')
    c.box(X - 200, 30, 400, 300, '#a4502e')
    c.box(X - 200, 30, 400, 4, '#ffdca8')
    for n, (x, name, tone) in enumerate(((X - 42, 'PEOPLE', BLU), (X + 42, 'COMPUTER', '#c9cbe0'))):
        h = 84 * eo(cl(u * 1.25 - .1 * n)) + math.sin(t * 9 + n) * (u >= 1)
        c.box(x - 25, 30 - h, 50, h, '#1c1a3a')
        c.box(x - 23, 32 - h, 46, h - 2, RED_)
        c.box(x - 23, 32 - h, 8, h - 2, '#ff8a7a')
        c.dither(x + 8, 32 - h, 15, h - 2, '#c42a3a', 0)
        c.box(x - 29, 26 - h, 58, 8, '#1c1a3a')
        c.box(x - 27, 28 - h, 54, 4, '#ffd9c8')
        if h > 26:
            c.box(x - 25, 13, 50, 13, '#1c1a3a')
            c.text(name, x, 16, 1, '#ffffff')
        if n:
            player(c, x, 26 - h, '#c9cbe0', tone, 0, (-5, 7), (5, 7), cpu=1)
        else:
            player(c, x - 9, 26 - h, BLU, BLU, 0, (-4, 8), (4, 8), skin='#c98a62')
            player(c, x + 11, 26 - h, PUR, PUR, 0, (-4, 8), (4, 8), face=-1)
    if u >= 1:
        y = -31 + 2 * math.sin(t * 6)
        c.box(X - 9, y, 18, 5, '#1c1a3a')
        c.box(X - 9, y + 9, 18, 5, '#1c1a3a')
        c.box(X - 8, y + 1, 16, 3, '#ffffff')
        c.box(X - 8, y + 10, 16, 3, '#ffffff')


def alarm(c, t, count):
    """The guard of the alarm wears a blindfold: he sees the counter and nothing else."""
    X = 3000
    c.box(X - 200, -300, 400, 600, '#3a1430')
    c.dither(X - 200, -300, 400, 330, '#5c1f3f', 1)
    flash = count and int(t * 6) % 2
    if flash:
        c.dither(X - 200, -300, 400, 330, '#a42a44', 0)
    c.box(X - 200, 22, 400, 300, '#22102a')
    c.box(X - 200, 22, 400, 3, '#8d4a6a')
    c.box(X - 78, -96, 88, 52, '#1c1a3a')                                          # the only thing that is counted
    c.box(X - 75, -93, 82, 46, '#0f2a1c')
    c.text('REPLIES', X - 34, -89, 1, '#5cff9a')
    c.text('TO YOU', X - 34, -79, 1, '#5cff9a')
    c.text('00', X - 34, -67, 2, RED_ if int(t * 4) % 2 else '#ff9a8a')
    c.box(X + 18, -96, 64, 52, '#1c1a3a')                                          # the window to WHO is painted over
    c.box(X + 21, -93, 58, 46, '#4b4a72')
    c.text('WHO?', X + 50, -74, 1, '#7a78a8')
    for k in range(5):
        c.line(X + 21 + k * 13, -48, X + 30 + k * 13, -93, '#2e2c5c', 3)
    c.line(X + 21, -92, X + 78, -48, RED_, 3)
    c.line(X + 78, -92, X + 21, -48, RED_, 3)
    c.disc(X + 52, -8, 17, '#1c1a3a')                                              # the bell
    c.disc(X + 52, -8, 15, YEL if not flash else '#fff3b0')
    c.disc(X + 47, -13, 4, '#fff3b0')
    c.disc(X + 52, -8, 3, '#8a5a10')
    if count:
        k = 3 * math.sin(t * 60)
        c.line(X + 52, 14, X + 52 + k, 6, '#c9cbe0', 3)
        for n in range(3):
            v = (t * 3 + n / 3) % 1
            for s in (-1, 1):
                c.box(X + 52 + s * (20 + 12 * v), -8 - 9 + 9 * n, 3, 3, YEL)
    hit = count and int(t * 5) % 2
    player(c, X - 22, 22, '#3fae7a', '#2a7a58', 0, (-5, 8), (15, 9 if hit else 1), face=1)
    c.box(X - 30, -8, 16, 5, PAPER_)                                                # blindfold
    c.box(X - 34, -7, 4, 2, PAPER_)
    c.box(X - 35, -4, 3, 4, PAPER_)
    c.box(X - 4, 4 + (3 if hit else 0), 20, 7, RED_)
    c.box(X - 4, 4 + (3 if hit else 0), 20, 2, '#ff9a8a')
    c.box(X - 8, 9, 28, 13, '#8d92bd')
    c.box(X - 8, 9, 28, 2, '#d5d8f2')


def wall(c, t, n, fade):
    """120 small screens; above them the sting, first tall, then smaller."""
    X = 4000
    c.box(X - 200, -300, 400, 700, '#124a52')
    c.dither(X - 200, -300, 400, 700, '#175a62', 1)
    for k in range(120):
        x, y = X - 84 + (k % 15) * 11.3, -10 + (k // 15) * 8.6
        on = k < n
        c.box(x, y, 9, 6, '#0a2a30' if not on else '#ffd23f' if (k * 7 + int(t * 6)) % 11 else '#fff3b0')
        if on:
            c.box(x + 1, y + 1, 7, 1, '#fff3b0')
    top = mix(68, 30, eo(fade))
    c.box(X - 86, -17, 172, 3, '#d5f2ec')
    pts = [(X - 82, -18)]
    for k in range(83):
        u = k / 82
        now = 68 * (1 - ss((u - .42) / .5) * .56)
        v = now if u < .42 else mix(68, now, eo(fade)) if fade > 0 else 0
        if u > .42 and u > .42 + .58 * eo(fade):
            break
        rise = ss(u / .16) * cl(n / 60)
        pts.append((X - 82 + 164 * u, -18 - v * rise - 1.5 * math.sin(u * 40 + t * 8) * rise))
    pts.append((pts[-1][0], -18))
    c.poly(pts, RED_)
    for a, b in zip(pts[1:-1], pts[2:-1]):
        c.line(*a, *b, '#ffd0c4', 2)
    return top


def cliff(c, t, x, gone):
    """The ball rolls over the edge; you stop."""
    X = 5000
    c.box(X - 300, 0, 318, 300, '#b4703c')
    r = np.random.default_rng(2)
    for a, b, d in r.random((40, 3)):
        c.box(X - 300 + 312 * a, 10 + 180 * b, 3 + 6 * d, 2 + 3 * d, '#96572c' if d > .5 else '#cc8a50')
    c.box(X - 300, 0, 318, 6, '#3fae3a')
    c.box(X - 300, 0, 318, 3, '#7fe04c')
    c.box(X + 18, 0, 300, 300, '#1c1a3a')
    c.box(X + 18, 0, 300, 24, '#2f4a86')
    c.dither(X + 18, 24, 300, 14, '#2f4a86', 0)
    c.dither(X + 18, 38, 300, 14, '#2f4a86', 1)
    for k in range(12):                                                             # spikes, as in every game
        c.poly([(X + 22 + k * 12, 86), (X + 28 + k * 12, 66), (X + 34 + k * 12, 86)], '#c9cbe0')
        c.line(X + 28 + k * 12, 66, X + 31 + k * 12, 84, '#7d80a8', 1)
    c.box(X + 18, 86, 300, 200, '#7d80a8')
    c.box(X - 26, -34, 3, 34, '#8d5630')
    c.box(X - 40, -44, 32, 15, '#1c1a3a')
    c.box(X - 38, -42, 28, 11, '#d08a54')
    c.text('STOP', X - 24, -40, 1, '#ffffff')


# --- the film ---------------------------------------------------------------------------------------------
def headline(f, text, y=52, tone='#ffffff', low='#ffd23f', s=3, k=1.):
    """Pixel letters that drop in. y in screen pixels of the small canvas (180 by 320)."""
    if f.clean or k <= 0:
        return
    f.over.append((text, y - 26 * (1 - eo(k)) ** 2, tone, low, s))


def show(f, c):
    """The canvas, then the letters on their own canvas so that they never change size."""
    f.img = c.big()
    if f.over:
        o = Px(90, 160, 6)
        o.a[:] = 1
        for text, y, tone, low, s in f.over:
            while s > 1 and 6 * len(text) * s > 176:
                s -= 1
            if callable(text):
                continue
            o.text(text, 90, y, s, tone, NIGHT_, low=low)
        layer = o.big()
        m = (layer != 1).any(2)
        f.img[m] = layer[m]
    f.img = cv2.multiply(f.img, screen(), scale=1 / 255)
    f.x = None


def quiet(f, k=1.):
    headline(f, 'THEY WENT', 19, '#ffffff', '#cfd8ff', 3, k=k)
    headline(f, 'QUIET', 44, '#ffffff', '#ff8fae', 4, k=k)


def draw(f):
    i, t, q = f.i, f.t, f.q
    f.over = []
    k_ = lambda late, d=.16: cl((t - late) / d)
    if i == 0:                                                                     # you, close up, while the tank in your chest runs dry
        u = cl(t / q[0][1])
        c = Px(90, 160, 6)
        leave(f, c, t, mix(.80, .10, eo(u)), gone=ss((t - cue(q, 0)) / 2.4))
        quiet(f)
        show(f, c)
    elif i == 12:
        c = Px(90, 160, 6)
        v = f.since(12)
        leave(f, c, t, mix(.10, .80, ss(v / 1.3)), glow=1 - ss(v / .8))
        headline(f, 'NOT TOO', 19, '#ffffff', '#ffd23f', 3, k=k_(q[12][0] + .05))
        headline(f, 'MUCH', 44, '#ffffff', '#ffd23f', 4, k=k_(q[12][0] + .3))
        show(f, c)
    elif i == 1:
        late = cue(q, 1)
        k = ss((t - late + .2) / .4)
        c = Px(1000 + mix(4, 0, k), -34, mix(9.0, 8.4, k) + .1 * f.since(1))
        kitchen(c, t, t > late - .1)
        headline(f, 'NOT A WORD', 38, '#ffffff', '#9fc4ff', 3, k=k_(q[1][0] + .1)) if t < late - .1 else headline(f, 'NO PROOF', 38, '#ffffff', '#ffd23f', k=k_(late - .1))
        show(f, c)
    elif i == 2:
        late = cue(q, 2)
        c = Px(0, -22, mix(8.0, 7.7, f.k(2, 0, 1.4)))
        sky(c, t)
        lawn(c, t)
        for n, (x, tone, cap, d) in enumerate(((-58, BLU, BLU, .0), (58, PUR, PUR, .2), (0, YEL, RED_, .4))):
            u = cl(f.since(2, d) / .30)
            if u > 0:
                y = -140 * (1 - u) ** 2 if u < 1 else 0
                hop = 0 if u < 1 else -abs(5 * math.sin((t - q[2][0]) * 6 + n))
                player(c, x, y + hop, tone, cap, 0, (-4, 6 if u >= 1 else -12), (4, 6 if u >= 1 else -12), face=-1 if x > 0 else 1, skin=('#c98a62', '#f0cba8', '#e8b088')[n])
                if u >= 1 and x == 0:
                    c.text('YOU', x, -52 + hop, 1, YEL, NIGHT_)
        v = t - late
        if v > -.2:
            y = -140 + 71 * eo(cl((v + .2) / .4)) + 3 * math.sin(t * 6)
            ball(c, 0, y - 3, t, 8)
        headline(f, '3 PLAYERS' if v < -.1 else '1 BALL', 38, k=k_(q[2][0] + .1) if v < -.1 else k_(late - .1))
        show(f, c)
    elif i == 3:
        a, b = q[3][0], q[3][1]
        one, two = a + .55, b - .35
        c = Px(0, -24, 8.1)
        sky(c, t)
        lawn(c, t)
        L, R, me = (-54, -34), (54, -34), (0, -44)
        if t < one:
            p = toss(cl((t - a + .1) / (one - a + .1)), L, me, 26)
        elif t < one + .14:
            p = me
        elif t < one + .14 + (two - one) * .42:
            p = toss((t - one - .14) / ((two - one) * .42), me, R, 22)
        elif t < two:
            s_ = one + .14 + (two - one) * .42
            p = toss((t - s_) / (two - s_), R, me, 26)
        else:
            p = me
        got = min(abs(t - one), abs(t - two)) < .28 or t > two
        jump = 5 * max(0, 1 - min(abs(t - one), abs(t - two)) / .22)
        player(c, -54, 0, BLU, BLU, 0, (-1, -12) if t < a + .2 else (-5, 8), (1, -12) if t < a + .2 else (5, 8), skin='#c98a62')
        player(c, 54, 0, PUR, PUR, 0, (-5, 8), (5, 8), skin='#f0cba8', face=-1)
        player(c, 0, -jump, YEL, RED_, 0, (3, -15) if got else (-5, 7), (-3, -15) if got else (5, 7))
        ball(c, p[0], p[1] - jump, t)
        for h in (one, two):
            v = t - h
            if 0 < v < .5:
                for n in range(10):
                    an = 2 * math.pi * n / 10
                    c.box(46 * v * math.cos(an) - 1, -48 + 46 * v * math.sin(an), 3, 3, YEL if n % 2 else '#ffffff')
        n = int(t > one) + int(t > two)
        headline(f, 'YOUR TURN!' if n == 0 else 'ONCE' if n == 1 else 'TWICE', 38, k=1 if n == 0 else k_(one if n == 1 else two, .12))
        show(f, c)
    elif i == 4:
        late = cue(q, 4)
        bx, by = rally(t)[0]
        far = ss((t - late) / .5)
        c = Px(mix(bx * .45, 0, far), -24, mix(9.4, 7.8, far))
        sky(c, t, .45 * far)
        lawn(c, t, .3 * far)
        look = 1 if bx > 0 else -1
        reach = by < -58 and abs(bx) < 22
        player(c, 0, -3 if reach else 0, YEL, RED_, 0, (2 * look, -14) if reach else (-5, 8), (2 * look, -14) if reach else (5, 8), face=look, head=0 if reach else 2 * far)
        others(c, t)
        headline(f, 'OVER YOU' if t < late else 'AND AGAIN', 38, k=k_(q[4][0] + .1) if t < late else k_(late))
        show(f, c)
    elif i == 5:
        u = cl(f.since(5, .2) / .9)
        c = Px(0, mix(-20, 36, ss(u)), mix(7.6, 6.0, ss(u)))
        sky(c, t, .6)
        lawn(c, t, .3)
        shake = int(3 * math.sin(t * 60) * (0 < u < 1))
        if u > 0:
            h = int(66 * ss(u))                                                          # the ground is dug away from the top
            keep = c.a.copy()
            plant(c, t, [.9, .9, .9, .9], .1, False)
            y1 = c.xy(0, 12 + h)[1]
            c.a[max(0, y1):] = keep[max(0, y1):]
            if u < 1:
                for m in range(9):
                    c.box(-84 + m * 21 + shake, 10 + h - 4 * (m % 2), 13, 5, '#8a4f2a')
                r = np.random.default_rng(int(t * 20))
                for a, b in r.random((26, 2)):
                    c.box(-88 + 176 * a, 6 + h - 34 * b, 3, 3, ('#b4703c', '#96572c', '#3fae3a')[int(3 * b)])
        player(c, shake, 0, YEL, RED_, 0, (-3, 9), (3, 9), head=2)
        others(c, t)
        headline(f, 'DIG', 30, k=k_(q[5][0] + .05), s=4)
        show(f, c)
    elif i == 6:
        starts = [q[6][0] + v * (cue(q, 6) - q[6][0]) for v in (.0, .30, .58)] + [cue(q, 6) + .02]
        n = sum(t >= s for s in starts)
        level = [mix(.92, .10, ss((t - s) / 1.5)) for s in starts]
        last = ss((t - cue(q, 6) - .7) / .5)
        x = [-63.5, -21, 21.5, 64][max(0, n - 1)]
        c = Px(mix(x * .42, 0, last), mix(40, 24, last), mix(7.6, 6.0, last))
        sky(c, t, .6)
        lawn(c, t, .3)
        plant(c, t, level, .25 + .75 * n / 4 * (.6 + .4 * (int(t * 5) % 2)))
        player(c, 0, 0, YEL, RED_, 0, (-3, 9), (3, 9), head=2)
        others(c, t)
        name = ('BELONGING', 'CONTROL', 'ESTEEM', 'MEANING')[max(0, n - 1)]
        headline(f, name, 30, '#ffffff', TANKS[max(0, n - 1)][1], k=k_(starts[max(0, n - 1)], .12))
        show(f, c)
    elif i == 7:
        late = cue(q, 7)
        flip = t > late + .55
        glitch = late + .15 < t < late + .60
        c = Px(0, mix(-20, -24, ss((t - late) / .5)), mix(7.3, 7.8, ss((t - late) / .5)))
        sky(c, t, .6)
        lawn(c, t, .3)
        player(c, 0, 0, YEL, RED_, 0, (-5, -9) if flip else (-3, 9), (5, -9) if flip else (3, 9), head=0 if flip else 2)
        others(c, t, 1. if flip or glitch and int(t * 22) % 2 else 0.)
        if not flip:                                                                       # a scientist walks in
            u = ss(f.since(7) / .7)
            X = mix(-108, -30, u)
            player(c, X, 0, '#ffffff', '#ffffff', t * 12 * (u < 1), (-4, 8), (9, -5), hair='#8a5a2a', skin='#f0cba8')
            c.box(X + 12, -36, 9, 11, PAPER_)
        c.a[:] = c.a if not glitch else np.roll(c.a, int(5 * math.sin(t * 90)), 1)
        if glitch:
            for m in range(5):
                y = int((t * 900 + m * 61) % c.h)
                c.a[y:y + 5] = np.roll(c.a[y:y + 5], 14, 1)
        headline(f, 'THE TRUTH' if t < late + .2 else 'JUST CODE', 38, '#ffffff', '#ffd23f' if t < late + .2 else '#5cff9a', k=k_(q[7][0] + .1) if t < late + .2 else k_(late + .2))
        show(f, c)
    elif i == 8:
        c = Px(2000, -20, mix(7.1, 7.4, f.k(8, 0, 1.6)))
        bars(c, t, cl(f.since(8, .02) / .8))
        headline(f, 'SAME PAIN', 30, '#ffffff', '#ff8a7a', k=k_(q[8][0] + .65))
        show(f, c)
    elif i == 9:
        late = cue(q, 9)
        k = ss((t - late + .2) / .4)
        c = Px(3000 + mix(36, -3, k), mix(-20, -26, k), mix(8.4, 7.6, k))
        alarm(c, t, t > late - .1)
        headline(f, 'WHO? NO IDEA' if t < late - .1 else '0 REPLIES', 34, '#ffffff', '#ff8a7a', k=k_(q[9][0] + .1) if t < late - .1 else k_(late - .1))
        show(f, c)
    elif i == 10:
        late = cue(q, 10)
        if t < late:                                                                         # back at the table: one sentence, once
            c = Px(996, -36, 9.0 - .1 * f.since(10))
            kitchen(c, t, False, 'I NOTICED.', eo(cl((t - q[10][0] - .45) / .16)))
            headline(f, 'SAY IT ONCE', 38, k=k_(q[10][0] + .05), s=3)
            show(f, c)
            return
        a, b = late, q[10][1]
        hold = a + .55 * (b - a)
        u = cl((t - a + .1) / (hold - a + .1))
        x = 5000 + mix(-60, 4, u)
        v = max(0., t - a + .1)
        bx, by = 5000 + mix(-30, 24, cl(v / (hold - a) * 1.15)), -6 - abs(12 * math.sin(v * 7)) * (1 - cl(v / (hold - a) * 1.15))
        fall = max(0., t - a + .1 - (hold - a) / 1.15)
        if fall > 0:
            bx, by = 5024 + 26 * fall, -6 + 150 * fall * fall
        c = Px(5000 + mix(-20, 8, ss(u)), -12, mix(8.0, 8.8, ss(u)))
        sky(c, t, 0, 0)
        cliff(c, t, x, fall)
        if by < 84:
            ball(c, bx, by, t)
        stop = t > hold
        player(c, x, 0, YEL, RED_, t * 16 * (not stop), (-9, -6) if stop else (6, 3), (9, -6) if stop else (9, 0))
        if stop:
            for m in range(4):
                w = cl((t - hold) / .4)
                c.box(x - 10 - 9 * m * w, -3 - 5 * w * (m % 2), 4, 3, '#e6d2b0')
        headline(f, 'LET IT GO', 38, k=k_(hold, .14))
        show(f, c)
    else:
        late = q[11][0]
        u = cl((t - late + .1) / .6)
        v = max(0., t - late - .4)
        c = Px(6000, 24, mix(6.5, 6.1, u))
        sky(c, t, 0, 0)
        lawn(c, t, 0, 5600, 6400)
        c.ox -= 6000                                                                  # the same room under the lawn, full again
        plant(c, t, [mix(.25, .95, ss((v + .2) / .9))] * 4, 0, False)
        c.ox += 6000
        x = 6000 + mix(-110, 0, eo(u))
        friends = ((5942, '#ff8a3c', '#ff8a3c', '#8d5a3c', 1), (6058, '#20c4b0', '#20c4b0', '#f0cba8', -1))
        if v > 0:
            k, w = divmod(v / .52, 1)
            path = [((5942, -34), (6000, -44)), ((6000, -44), (6058, -34)), ((6058, -34), (6000, -44)), ((6000, -44), (5942, -34))][int(k) % 4]
            p = toss(w, *path, 24)
            mine = (path[1][0] == 6000 and w > .6) or (path[0][0] == 6000 and w < .3)
        else:
            p, mine = (5942, -34), False
        for n, (fx, tone, cap, skin, face) in enumerate(friends):
            hop = -abs(4 * math.sin(t * 7 + n))
            near = abs(p[0] - fx) < 20
            player(c, fx, hop, tone, cap, 0, (-2, -13) if near else (-7, -8), (2, -13) if near else (7, -8), skin=skin, face=face)
        player(c, x, -3 if mine else 0, YEL, RED_, t * 14 * (u < 1), (3, -15) if mine else (-6, -6 if u >= 1 else 6), (-3, -15) if mine else (6, -6 if u >= 1 else 6))
        ball(c, *p, t)
        headline(f, 'YOUR TURN', 34, '#ffffff', '#7ce05a', k=k_(late + .1))
        show(f, c)


def cover(f):
    f.over, f.t = [], 1.0
    c = Px(90, 160, 6)
    leave(f, c, 1.0, .22, y=176, deep=96)
    f.img = c.big()
    o = Px(90, 160, 6)
    o.a[:] = 1
    o.text('THEY WENT', 90, 32, 3, '#ffffff', NIGHT_, low='#cfd8ff')
    o.text('QUIET', 90, 60, 5, '#ffffff', NIGHT_, low='#ff8fae')
    layer = o.big()
    m = (layer != 1).any(2)
    f.img[m] = layer[m]
    f.img = cv2.multiply(f.img, screen(), scale=1 / 255)


def sound(m):
    q, at = m.q, m.at
    m.score('earth', energy=0.)
    rate = 48000

    def chip(note, d=.12, duty=.5, fall=9.):
        n = int(d * rate)
        x = np.arange(n) / rate
        wave = np.where((440 * 2 ** ((note - 69) / 12) * x) % 1 < duty, 1., -1.)
        return wave * np.exp(-x * fall) * np.minimum(1, (n - np.arange(n)) / 300) * .30

    def sweep(a, b, d=.18, duty=.5):
        n = int(d * rate)
        x = np.linspace(0, 1, n)
        ph = np.cumsum(440 * 2 ** ((a + (b - a) * x - 69) / 12)) / rate
        return np.where(ph % 1 < duty, 1., -1.) * np.minimum(1, (1 - x) * 6) * .28

    happy = [[60, 64, 67, 72, 76, 72, 67, 64], [57, 60, 64, 69, 72, 69, 64, 60], [53, 57, 60, 65, 69, 65, 60, 57], [55, 59, 62, 67, 71, 67, 62, 59]]
    sad = [[57, 60, 64, 69, 64, 60, 57, 52], [53, 57, 60, 65, 60, 57, 53, 48], [50, 53, 57, 62, 57, 53, 50, 45], [52, 56, 59, 64, 59, 56, 52, 47]]
    beat, k = .125, 0
    while k * beat < m.seconds:                                                         # a little tune: it changes key when the ball stops coming
        t = k * beat
        low = t < q[2][0] or q[4][0] < t < q[11][0]
        bar = (sad if low else happy)[k // 16 % 4]
        if not (low and k % 2):
            m.put(m.music, chip(bar[k % 8] + (0 if low else 12), .14, .25 if low else .5), t, .16 if low else .15, (k % 3 - 1) * .3)
        if k % 4 == 0:
            m.put(m.music, chip(bar[0] - 12, .3, .5, 5), t, .24)
        if k % 8 == 4:
            m.put(m.music, m.noise(.05) * np.exp(-np.arange(int(.05 * rate)) / rate * 60), t, .05)
        k += 1
    throw = lambda t, g=.6, pan=0.: m.fx(sweep(64, 81, .22), t, g, pan)
    catch = lambda t, g=.6: (m.fx(chip(84, .09), t, g), m.fx(chip(91, .16), t + .07, g))
    m.fx(m.boom(1.8, 38), 0, .7)
    m.fx(sweep(74, 45, 1.6, .25), .05, .5, -.2)                                     # the tank runs out
    m.fx(m.rush(1.5, 400, 2200), .05, .4, -.2)
    for k in range(3):
        m.fx(m.knock(150), cue(q, 0) + .25 + .32 * k, .45, .6)                      # steps, away from you
    for k in range(int((q[1][1] - at(1)) / .5)):
        m.fx(m.tick(1400 if k % 2 else 1900), at(1) + .1 + .5 * k, .8, .5)
    m.fx(chip(55, .3, .25, 6), cue(q, 1) - .05, .5)
    for n in range(3):
        m.fx(sweep(50, 74, .16), at(2) + .03 + .2 * n, .6, (-.5, .5, 0)[n])
        m.fx(m.knock(160), at(2) + .30 + .2 * n, .6)
    m.fx(chip(88, .3), cue(q, 2) + .05, .7)
    one, two = q[3][0] + .55, q[3][1] - .35
    throw(at(3), .5, -.4)
    catch(one, .9)
    throw(one + .2, .4, .4)
    catch(two, .9)
    t = math.ceil(q[4][0] / .86) * .86
    while t < q[5][0]:
        throw(t + .1, .45, .5 * (-1) ** int(round(t / .86)))
        t += .86
    for k in range(9):
        m.fx(m.rush(.09, 400, 3000), at(5) + .2 + k * .10, .7)
        m.fx(m.knock(100 + 12 * (k % 3)), at(5) + .2 + k * .10, .6)
    m.fx(m.boom(1.8, 40), at(5) + 1.1, .9)
    first = cue(q, 6)
    for n, v in enumerate((.0, .30, .58, None)):
        t = first + .02 if v is None else at(6) + v * (first - at(6))
        m.fx(sweep(76 - 3 * n, 52 - 3 * n, .8, .25), t, .55, n * .4 - .6)
        m.fx(m.rush(.8, 500, 2600), t, .35, n * .4 - .6)
    late = cue(q, 7) + .3
    for k in range(4):
        m.fx(m.knock(300), at(7) + .1 + .16 * k, .3, -.4)
    for k in range(6):
        m.fx(chip(60 + (k * 17) % 31, .06, .12), late - .12 + k * .07, .7, (-1) ** k * .5)
    m.fx(sweep(90, 60, .3, .12), late + .28, .6)
    m.fx(sweep(48, 72, .75), at(8) + .05, .55)
    m.fx(m.boom(1.6, 46), at(8) + .85, .8)
    m.fx(chip(48, .5, .5, 4), at(8) + .85, .6)
    late = cue(q, 9)
    for k in range(int((q[9][1] + .2 - late) / .2)):
        m.fx(chip(81 if k % 2 else 76, .17, .5, 3), late - .1 + k * .2, .55, .4)
        if k % 2:
            m.fx(m.knock(140), late - .1 + k * .2, .5, -.2)
    for k in range(2):
        m.fx(chip(76 + 5 * k, .1), at(10) + .45 + .1 * k, .6)
    late = cue(q, 10)
    hold = late + .55 * (q[10][1] - late)
    for k in range(3):
        m.fx(m.knock(220), late + k * (hold - late) / 3, .4)
    m.fx(m.rush(.3, 1500, 7000), hold, .8)
    m.fx(sweep(84, 40, .7), hold + .02, .5, .4)
    k = 0
    while at(11) + .4 + k * .52 < q[11][1] + .3:
        throw(at(11) + .4 + k * .52, .35, (-.4, .4)[k % 2])
        catch(at(11) + .85 + k * .52, .5)
        k += 1
    for n in range(4):
        m.fx(chip((72, 76, 79, 84)[n], .2), at(11) + .05 + .1 * n, .6)
    m.fx(sweep(50, 74, 1.1, .25), at(12) + .05, .4)
