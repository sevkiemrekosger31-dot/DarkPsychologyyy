"""A sorting machine for people, cut open lengthwise. Units are feet, y = 0 is the quay; the canal lies in front, at y = -5."""
import functools
import math

import cv2
import numpy as np

from studio.cut import H, RED, W, WHITE, Art, cl, cloud_plate, eo, mix, ss
from studio.mind import curve, figure

ID = 'spam-filter-for-victims'
TOPIC = 'Why scam emails sound absurd'
KIND = 'inside the trick'
OBJECT = 'a sieve that sorts victims'
TITLE = 'Why Scam Emails Sound So Ridiculous'
ABOUT = ('The absurd story is not a mistake, it is a sieve. It makes every doubter leave, so the scammer spends his time only on the one who stays. '
         'This is the economic explanation of one researcher, Cormac Herley of Microsoft Research (2012), not a survey of real scammers. '
         'It is about unbelievable stories, not about bad spelling, and convincing scams exist too. The machine is a picture of his argument.')
TAGS = ['Dark Psychology', 'Scam Alert', 'Phishing', 'Online Scams', 'Psychology Facts']
SOURCES = [
    ('A tale that repels nearly everybody lets the most promising targets select themselves (Cormac Herley, Microsoft Research, 2012)', 'https://www.microsoft.com/en-us/research/publication/why-do-nigerian-scammers-say-they-are-from-nigeria/'),
    ('Sending costs almost nothing per person; the work begins with the reply; people who answer and never pay are the expensive mistake', 'https://www.andrew.cmu.edu//course/18-330/2020s/reading/CormacWhyFromNigeria.pdf'),
    ('It is a model with stated assumptions, not a measurement of real scammers', 'https://www.andrew.cmu.edu//course/18-330/2020s/reading/CormacWhyFromNigeria.pdf'),
]
LINES = [
    ('That *scam email* sounds ridiculous|*on purpose.*', None, .30),
    ('A dying stranger. A trunk of *gold.*|And only *you* can help.', None, .26),
    ('You laugh. You *delete* it.', None, .36),
    ("But you didn't see through it.|It *let* you through.", None, .80),
    ('*Sending* that story|costs him almost nothing.', None, .22),
    ('*Talking* to you|is what eats his night.', None, .36),
    ("So the one who laughs|is not his problem.", None, .20),
    ('His problem is the one who writes back|and *never pays.*', None, .32),
    ('So he builds a *sieve.*|The wilder the story, the wider the holes.', None, .26),
    ('One drop of *doubt,*|and down you go.', None, .50),
    ('Until somebody *stays.*', None, .74),
    ('And for that one,|he has *all night.*', None, .62),
    ("That's how one *Microsoft researcher*|explains it.", None, .26),
    ('So never write back.|Not even as a *joke.*', None, .24),
    ("Some scams don't sound *silly* at all.", None, .26),
    ("But when one *does,*|don't feel too *clever.*", None, .16),
]
PAPER, COPPER, TEAL = '#f1e4c8', '#c8703a', '#0b3a44'
MESH, RX, RY = 38., 26.5, 4.3                                              # the sieve: height, half width, half depth
YOU = dict(top='#e2cfa8', legs='#3a2a26', hair='#6b2f1c', coat=True)
COATS = [('#2f6f78', '#12282e'), ('#8d4a2c', '#2a1a16'), ('#46606a', '#15242a'), ('#a9824a', '#2b2018'), ('#5b7f72', '#18302c'), ('#6e4636', '#1f1513')]

# half width of the outer copper skin at every height
SKIN = [(0, 31), (14, 31), (28, 31), (31, 30.2), (38, 31.6), (46, 32.4), (54, 30.6), (59, 25.5), (62, 18), (65, 12.8), (69, 11.4), (73, 13.0), (79, 19.5), (85, 28.5), (89.5, 36.5), (92, 41)]


def skin(y, wall=0.):
    ys, xs = zip(*SKIN)
    return float(np.interp(y, ys, xs)) - wall * (1 + .55 * (62 < y < 92))


@functools.lru_cache(None)
def edge(y0, y1, wall=0., side=1):
    pts = [p for p in curve([(x, y) for y, x in SKIN], 10, False) if y0 <= p[1] <= y1]
    pts = [(skin(y0), y0)] + pts + [(skin(y1), y1)]
    return [(side * (x - wall * (1 + .55 * (62 < y < 92))), y) for x, y in pts]


def room(y0, y1, wall=0.):
    return edge(y0, y1, wall, -1) + edge(y0, y1, wall, 1)[::-1]


def rivets(p, pts, r=.26, light='#f2b27a'):
    for x, y in pts:
        p.disc(x + .06, y - .08, r * 1.15, '#3a180c', .7)
        p.disc(x, y, r, '#b9632f')
        p.disc(x - r * .3, y + r * .3, r * .42, light)


def hatch(p, pts, step=1.1):
    """The cut face of a wall: bright metal with diagonal lines."""
    xs, ys = [q[0] for q in pts], [q[1] for q in pts]
    p.poly(pts, p.shade(min(xs), 0, max(xs), 0, [(0, '#ffb673'), (.5, '#e98a48'), (1, '#c9652f')]), edge='#4a1f0e', ew=.22)
    with p.clip(pts):
        for k in np.arange(min(xs) - (max(ys) - min(ys)), max(xs), step):
            p.line([(k, min(ys)), (k + max(ys) - min(ys), max(ys))], '#a14a1f', .13, .55)


# --- the night around it ----------------------------------------------------------------
@functools.lru_cache(None)
def city():
    def paint(p):
        r = np.random.default_rng(5)
        for depth, tone, lit, base in ((0, '#0c3b45', '#e8a860', 34), (1, '#082b34', '#ffbe70', 20), (2, '#051d25', '#ffc880', 8)):
            x = -110.
            while x < 110:
                w, h = r.uniform(7, 15), base + r.uniform(-6, 15)
                p.box(x, -6, x + w, h, tone)
                if r.random() < .5:
                    p.poly([(x - .6, h), (x + w / 2, h + r.uniform(3, 7)), (x + w + .6, h)], tone)
                else:
                    p.box(x + w * .2, h, x + w * .2 + 1.6, h + 4.5, tone)
                for a in np.arange(x + 1.3, x + w - 1.6, 2.5):
                    for b in np.arange(2, h - 2, 3.6):
                        if r.random() < .30:
                            p.box(a, b, a + 1.1, b + 1.7, lit, .30 + .22 * depth)
                x += w + r.uniform(-.5, 2.5)
        p.box(-110, -6, 110, 0, '#04161c')
    return Art(-110, -6, 110, 62, 9, paint, grain=.03)


@functools.lru_cache(None)
def sky_noise(q):
    return cv2.resize(cloud_plate(7, 4), (W // q, H // q), interpolation=cv2.INTER_AREA)


def night(f, flash=0.):
    f.sky([(-30, '#031318'), (10, '#0c3f49'), (60, '#0a303a'), (150, '#041a21'), (260, '#020d12')])
    q = 4                                                                    # clouds are soft: a quarter of the size is enough
    m = np.float32([[1.35, 0, (-190 + 90 * math.sin(f.t * .11) - f.cx * 1.2) / q], [0, 1.35, (-330 + (f.cy - 50) * 2.0) / q]])
    c = cv2.warpAffine(sky_noise(q), m, (W // q, H // q), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    k = np.clip((c - .46) * 2.2, 0, 1)[..., None] * np.float32([74, 62, 26]) * (1 + 2.4 * flash)
    f.img = cv2.add(f.img, cv2.resize(k.clip(0, 255).astype(np.uint8), (W, H), interpolation=cv2.INTER_LINEAR))
    f.art(city(), f.cx * .35, -2 + (f.cy - 50) * .12)


def envelope(p, x, y, w=4., turn=0., flip=1., k=1., open_=False, a=1.):
    """Email, on paper: a small envelope with a red seal. flip squashes it as it tumbles, k is its light."""
    h = w * .64
    with p.at(x, y, turn, max(.12, abs(flip)), sx=1):
        tone = tuple(v * k for v in (.945, .894, .784))
        p.box(-w / 2, -h / 2, w / 2, h / 2, tone, a, edge=tuple(v * .55 * k for v in (.72, .55, .36)), ew=w * .025)
        if flip > 0:
            p.line([(-w / 2, h / 2), (0, -h * .06), (w / 2, h / 2)], tuple(v * k for v in (.62, .47, .30)), w * .03, a)
            p.disc(0, -h * .02, w * .075, tuple(v * k for v in (.80, .20, .12)), a)
        else:
            for n in range(3):
                p.line([(-w * .2, h * (.1 - .15 * n)), (w * (.22 - .1 * (n == 2)), h * (.1 - .15 * n))], tuple(v * k for v in (.55, .45, .34)), w * .025, a)


def storm(f, front, n=640, seed=2, k=1.):
    """A slow tornado of letters that ends in the mouth of the machine."""
    r = np.random.default_rng(seed)
    with f.world() as p:
        for a, b, c, d in r.random((n, 4)):
            u = (b + f.t * (.060 + .02 * c)) % 1
            y = mix(196, 86, u ** .8)
            rad = mix(82, 25, u ** .62) * (.62 + .42 * c)
            if u > .9:
                rad *= 1 - .6 * (u - .9) / .1
            q = 2 * math.pi * (round(a * 3) / 3 + .20 * (a * 7 % 1 - .5)) + f.t * (.7 + 1.3 * u) + u * 8
            depth = math.sin(q)
            if (depth < 0) != front:
                continue
            x, y = rad * math.cos(q), y + depth * rad * .17
            sx, sy = f.px(x, y)
            if not (-60 < sx < W + 60 and -60 < sy < H + 60):
                continue
            near = .5 - .5 * depth
            envelope(p, x, y, (2.2 + 1.7 * d) * (.7 + .6 * near), 360 * d + f.t * 80 * (d - .5), math.cos(f.t * (2 + 3 * d) + 9 * a), k * (.30 + .60 * near + .2 * (y < 110) * near))


def water(f, level=-5.):
    """The canal: the picture above the line comes back upside down, darker and rippled."""
    f._bake()
    s = int(f.px(0, level)[1])
    if s >= H - 4 or s < 60:
        return
    h = H - s
    n = (h + 1) // 2                                                          # half size is plenty for moving water
    small = cv2.resize(f.img[max(0, s - h - 8):s], None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA)
    ys, xs = np.mgrid[0:n, 0:W // 2].astype(np.float32) * 2
    amp = 3 + ys * .035
    src = min(s, h + 8) - 2 - ys * .92 + np.sin(ys * (.30 - .16 * ys / h) + f.t * 3.4) * amp * .5
    sx = xs + np.sin(ys * .23 + f.t * 2.6 + np.sin(xs * .012) * 2) * amp
    m = cv2.remap(small, sx / 2, np.clip(src / 2, 0, small.shape[0] - 1), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    fade = np.linspace(.62, .16, n, dtype=np.float32)[:, None, None]
    img = (m * fade + np.float32([30, 24, 5]) * (1 - fade)).clip(0, 255).astype(np.uint8)
    f.img = np.ascontiguousarray(np.vstack([f.img[:s], cv2.resize(img, (W, h), interpolation=cv2.INTER_LINEAR)]))


# --- the machine ------------------------------------------------------------------------
@functools.lru_cache(None)
def back():
    """Everything behind the moving parts: the inside of the copper."""
    def paint(p):
        # funnel, seen from the inside
        p.disc(0, 92, 40.4, '#7a3b1e', squash=.11)
        inner = room(66, 92, 1.6)
        g = p.shade(-40, 0, 40, 0, [(0, '#2c110a'), (.22, '#7c3a1c'), (.42, '#d88445'), (.55, '#b3622f'), (.8, '#5a2813'), (1, '#220d08')])
        p.poly(inner, g)
        p.disc(0, 92, 38.6, g, squash=.11)
        with p.clip(inner + [(-38, 97), (38, 97)][::-1]):
            for y in (71, 75.5, 80, 84.5, 89):
                w = skin(y)
                arc = [(w * math.cos(u), y + w * .11 * math.sin(u)) for u in np.linspace(0, math.pi, 40)]
                p.line(arc, '#3a180c', .34, .8)
                p.line([(x, q + .3) for x, q in arc], '#ffb673', .10, .5)
                rivets(p, arc[2:-2:3], .2)
            for u in np.linspace(.12, .88, 9):                              # plates
                c = math.cos(u * math.pi)
                p.line([(c * skin(y), y + skin(y) * .11 * math.sin(u * math.pi)) for y in np.linspace(66, 92, 14)], '#4a2010', .22, .7)
        # glass chamber
        inner = room(30, 66, 1.6)
        p.poly(inner, p.shade(0, 66, 0, 30, [(0, '#0a2d35'), (.45, '#115763'), (.8, '#0d434e'), (1, '#07262d')]), .90)
        with p.clip(inner):
            for y in (42, 51):
                arc = [((skin(y) - 1.6) * math.cos(u), y + 3.2 * math.sin(u)) for u in np.linspace(0, math.pi, 40)]
                p.line(arc, '#0a2a30', 1.0)
                p.line([(x, q + .3) for x, q in arc], '#5f3a24', .30)
            for u in np.linspace(-78, 78, 10):
                s_ = math.sin(math.radians(u))
                pts = [((skin(y) - 1.6) * s_, y + 3.0 * math.cos(math.radians(u)) * .4) for y in np.linspace(31, 62, 24)]
                p.line(pts, '#4a2412', .95)
                p.line([(x - .22, y) for x, y in pts], '#c8773f', .22, .8)
            for u in (-58, -22, 14, 50):                                    # light on the panes
                s0, s1 = (math.sin(math.radians(u + k)) for k in (2.5, 8))
                for a, b in ((43.5, 50), (52.6, 58)):
                    p.poly([((skin(a) - 2) * s0, a), ((skin(a) - 2) * s1, a), ((skin(b) - 2) * s1 + 1.4, b), ((skin(b) - 2) * s0 + 1.4, b)], '#7fd6d8', .12)
        # neck
        p.poly(room(63, 72, 1.6), p.shade(-11, 0, 11, 0, [(0, '#140a08'), (.4, '#4a2415'), (1, '#0e0706')]))
        # the drop below the sieve
        p.box(-29.4, 0, 3.6, 33, p.shade(0, 33, 0, 0, [(0, '#082b33'), (1, '#04161b')]))
        p.box(-29.4, 27, 29.4, 33, '#07262d')
        for x in np.arange(-28, 3, 5.2):
            p.box(x, 0, x + 4.7, 33, '#0c3a44', .55)
            rivets(p, [(x + .5, y) for y in np.arange(2, 32, 2.6)], .16, '#7fb9b8')
        for a, b in (((-29, 20), (3, 8)), ((-29, 8), (3, 20))):
            p.line([a, b], '#0a2a31', 1.5)
            p.line([(a[0], a[1] + .4), (b[0], b[1] + .4)], '#2f7680', .22)
        arch = [(-25, -4), (-25, 4)] + [(-15 + 10 * math.cos(u), 4 + 6 * math.sin(u)) for u in np.linspace(math.pi, 0, 20)] + [(-5, -4)]
        p.poly(arch, p.shade(0, 10, 0, -4, [(0, '#04141a'), (1, '#2b8d96')]), edge='#7a4426', ew=.8)
        # press room over the office
        p.box(6.4, 17.6, 29.4, 28.6, p.shade(0, 28, 0, 18, [(0, '#1a0f0c'), (1, '#3a1d12')]))
        for x in np.arange(8, 29, 3):
            p.line([(x, 18), (x, 28)], '#12090a', .3)
        # office
        p.box(6.4, 1.4, 29.4, 16.4, p.shade(0, 16, 0, 1, [(0, '#5a3018'), (.55, '#8a4c26'), (1, '#54290f')]))
        for x in np.arange(6.4, 29.4, 2.3):                                 # panelling
            p.box(x + .2, 2, x + 2.1, 7.2, '#3f1f0e', .8)
            p.box(x + .45, 2.3, x + 1.85, 6.9, '#6b371a')
        p.box(6.4, 7.4, 29.4, 7.9, '#b06a35')
        p.box(8.4, 9.2, 14.2, 14.8, '#2c150a', edge='#b06a35', ew=.3)        # window with a blind
        p.box(8.8, 9.6, 13.8, 14.4, '#0f4d58')
        for y in np.arange(9.8, 14.4, .55):
            p.line([(8.8, y), (13.8, y)], '#d79a5a', .15, .75)
        p.box(23.6, 8.8, 28.8, 9.2, '#b06a35')                               # shelf with files
        r = np.random.default_rng(4)
        x = 23.9
        while x < 28.2:
            w, h = r.uniform(.35, .75), r.uniform(1.7, 2.7)
            p.box(x, 9.2, x + w, 9.2 + h, ['#2f6f78', '#a83a22', '#d9b77a', '#54707a'][int(r.random() * 4)], edge='#2a130a', ew=.06)
            x += w + .05
    return Art(-44, -4, 44, 98, 28, paint, grain=.045, seed=3)


@functools.lru_cache(None)
def front():
    """The cut walls and everything bolted to the outside."""
    def paint(p):
        # outgoing pipe on the right
        for w, c in ((5.0, '#3a180c'), (4.4, '#a85628'), (2.6, '#d6803f'), (.8, '#ffc48a')):
            dx = {5.0: 0, 4.4: 0, 2.6: -.5, .8: -1.1}[w]
            p.line(curve([(30, 22.5 + dx * .4), (34.8 + dx, 23.4), (36.6 + dx, 27), (36.6 + dx, 40), (36.6 + dx, 62), (38.4 + dx, 72), (46 + dx, 80), (47.4 + dx, 90), (47.4 + dx, 100)], 12, False), c, w, round_=False)
        for y in (30, 42, 54):
            p.box(33.6, y - .9, 39.6, y + .9, '#8a431f', edge='#3a180c', ew=.2, r=.3)
            rivets(p, [(34.6, y), (36.6, y), (38.6, y)], .28)
            p.box(31, y - .4, 34, y + .4, '#6a3016')
        p.poly([(44.4, 97.5), (50.4, 97.5), (52.2, 103), (42.6, 103)], p.shade(42, 0, 52, 0, [(0, '#8a431f'), (.4, '#ffb673'), (1, '#6a3016')]), edge='#3a180c', ew=.25)
        # walls
        for s_ in (-1, 1):
            for y0, y1 in ((0, 29.5), (29.5, 61.5), (61.5, 92)):
                hatch(p, edge(y0, y1, 0, s_) + edge(y0, y1, 1.6, s_)[::-1])
        for s_ in (-1, 1):                                                  # rolled lip
            p.disc(s_ * 40.2, 92.2, 1.5, '#ffb673', edge='#4a1f0e', ew=.25)
            p.disc(s_ * 40.2, 92.2, .7, '#8a431f')
        # floors, trays and the wall between the drop and the office
        hatch(p, [(3.4, 0), (6.6, 0), (6.6, 27.2), (3.4, 28.4)])
        hatch(p, [(3.4, 28.4), (3.4, 26.6), (30, 30.6), (30, 32.4)])
        hatch(p, [(-30, 32.4), (-30, 30.6), (-24, 26.8), (-23, 27.8)])
        hatch(p, [(6.6, 16.4), (29.6, 16.4), (29.6, 17.8), (6.6, 17.8)])
        hatch(p, [(3.4, 0), (31, 0), (31, 1.5), (3.4, 1.5)])
        # flanges with bolts and lamps
        for y, w in ((29.6, 33.4), (61.6, 21.5)):
            for s_ in (-1, 1):
                x0, x1 = s_ * (skin(y) - 1.9), s_ * w
                p.box(min(x0, x1), y - 1.1, max(x0, x1), y + 1.1, p.shade(0, y + 1, 0, y - 1, [(0, '#ffc48a'), (.5, '#c56a34'), (1, '#6a3016')]), edge='#3a180c', ew=.2, r=.3)
        # plinth
        p.box(-34.5, -1.8, -26, 1.4, p.shade(0, 1, 0, -2, [(0, '#c56a34'), (1, '#4a1f0e')]), edge='#2a0f07', ew=.2)
        p.box(-4.4, -1.8, 34.5, 1.4, p.shade(0, 1, 0, -2, [(0, '#c56a34'), (1, '#4a1f0e')]), edge='#2a0f07', ew=.2)
        rivets(p, [(x, -.2) for x in np.arange(-3, 34, 2.4)] + [(x, -.2) for x in (-33, -30.6, -28.2)], .3)
        # bracket and bearing of the flywheel
        p.poly([(-31, 24), (-31, 34), (-40, 41), (-40, 38.6)], '#7a3b1e', edge='#2a0f07', ew=.25)
        p.poly([(-31.6, 27), (-31.6, 31.4), (-37.4, 37)], '#04161b')
        # ladder and a gallery with a rail
        for x in (31.9, 33.7):
            p.line([(x, 0), (x, 29)], '#8a5a3a', .3)
        for y in np.arange(1, 29, 1.2):
            p.line([(31.9, y), (33.7, y)], '#8a5a3a', .22)
        p.box(-31.5, 60.8, -18, 61.5, '#8a431f', edge='#2a0f07', ew=.15)
        for x in np.arange(-31, -18, 2.1):
            p.line([(x, 61.5), (x, 65.6)], '#c56a34', .22)
        for y in (63.6, 65.6):
            p.line([(-31.3, y), (-18.2, y)], '#e98a48', .28)
        # gauges
        for x, y, r in ((-26.5, 55, 0), (9, 63.8, 0)):
            if r:
                p.disc(x, y, r, '#fff')
    return Art(-44, -4, 56, 106, 28, paint, grain=.035, seed=8)


def cog(p, x, y, r, turn, teeth=16, tone='#b9632f', dark='#4a1f0e', spokes=5):
    for k in range(teeth):
        u = turn + 2 * math.pi * k / teeth
        with p.at(x, y, math.degrees(u)):
            p.poly([(r * .94, -r * .10), (r * 1.13, -r * .06), (r * 1.13, r * .06), (r * .94, r * .10)], tone, edge=dark, ew=r * .02)
    p.disc(x, y, r, tone, edge=dark, ew=r * .04)
    p.disc(x, y, r * .78, '#04161b')
    for k in range(spokes):
        u = turn + 2 * math.pi * k / spokes
        p.line([(x, y), (x + r * .82 * math.cos(u), y + r * .82 * math.sin(u))], tone, r * .13)
    p.disc(x, y, r * .78, None, edge=dark, ew=r * .03)
    p.disc(x, y, r * .24, '#ffb673', edge=dark, ew=r * .03)


def shake(t):
    return .45 * math.sin(t * 13), .22 * math.cos(t * 13)


HOLES = [(x + (2.35 if n % 2 else 0), y) for n, y in enumerate(np.arange(-20, 21, 5.0)) for x in np.arange(-23.5, 24, 4.7) if math.hypot((x + (2.35 if n % 2 else 0)) / 24.4, y / 23) < 1]


def sieve(p, t, part, lit=0., x0=0., wide=1.):
    """A round pan seen from a little above. part 'back' is the mesh and the far rim, 'front' the near rim."""
    dx, dy = shake(t)
    y = MESH + dy
    k = RY / RX
    if part == 'back':
        with p.at(dx, y, 0, k, sx=1):
            p.disc(0, 0, RX, '#3a180c')
            p.disc(0, 0, RX - .5, p.shade(-26, 20, 26, -20, [(0, '#e0a063'), (.5, '#a45c30'), (1, '#6a3218')]))
            if lit > 0:
                p.lamp(x0, 0, 19, '#ffdf9a', lit)
            for hx, hy in HOLES:
                p.disc(hx, hy + .5, 1.72 * wide, '#ffcf96', .55)
                p.disc(hx, hy, 1.66 * wide, '#03151a')
        rim = [(dx + RX * math.cos(u), y + RY * math.sin(u)) for u in np.linspace(0, math.pi, 50)]
        p.line([(a, b + 1.0) for a, b in rim], '#5a2813', 2.0, round_=False)
        p.line([(a, b + 1.9) for a, b in rim], '#ffb673', .32, round_=False)
    else:
        rim = [(dx + RX * math.cos(u), y + RY * math.sin(u)) for u in np.linspace(math.pi, 2 * math.pi, 60)]
        band = rim + [(a, b - 2.2) for a, b in rim[::-1]]
        p.poly(band, p.shade(-26, 0, 26, 0, [(0, '#5a2813'), (.3, '#ffbe80'), (.5, '#cf7439'), (1, '#54240f')]), edge='#2a0f07', ew=.2)
        p.line(rim, '#ffd2a0', .28)
        rivets(p, [(a, b - 1.1) for a, b in rim[3:-3:4]], .24)
        for s_ in (-1, 1):                                                  # springs
            q = [(s_ * (26.6 + .9 * (n % 2)) + dx * (1 - n / 9), mix(y - 1.8, 31.6, n / 9)) for n in range(10)]
            p.line(q, '#ffc48a', .4)


def flywheel(p, t):
    dx, dy = shake(t)
    x, y, u = -38.5, 40.5, t * 3.2
    cog(p, x - 5.6, y - 9.6, 3.6, -u * 2 + .2, 10, '#8a5a3a')
    cog(p, x, y, 6.6, u, 20)
    a, b = x + 3.4 * math.cos(t * 13), y + 3.4 * math.sin(t * 13)
    p.line([(a, b), (-26 + dx, MESH + dy - .8)], '#2a0f07', 1.3)
    p.line([(a, b), (-26 + dx, MESH + dy - .8)], '#ffc48a', .75)
    p.disc(a, b, .9, '#ffd9ae', edge='#3a180c', ew=.2)


def feeder(p, t):
    """The paddle wheel in the neck."""
    u = -t * 2.2
    p.disc(0, 67.4, 7.8, '#0d0706')
    for k in range(6):
        with p.at(0, 67.4, math.degrees(u) + 60 * k):
            p.poly([(.8, -.55), (7.6, -.3), (7.6, .3), (.8, .55)], '#c8773f', edge='#3a180c', ew=.15)
    p.disc(0, 67.4, 1.8, '#ffb673', edge='#3a180c', ew=.25)


def press(p, t):
    """Rollers that print the story and blow it into the pipe."""
    for x, y, r, s_ in ((12, 23.2, 2.4, 1), (17, 23.8, 2.7, -1), (22, 23.2, 2.4, 1)):
        cog(p, x, y, r, t * 4 * s_, 14, '#a85628')
    for k in range(4):
        u = (t * .9 + k / 4) % 1
        envelope(p, mix(8, 32, u), 20.4, 2.6, 0, 1, .9)


def lamp_on(p, x, y, r=1., sway=0., glow=1.):
    """A tin lamp on two chains; its light falls on the mesh."""
    lx = x + 8 * math.sin(sway)
    for s_ in (-1, 1):
        p.line([(lx, y + 2.2 * r), (s_ * 15, 61.4)], '#2a130a', .3)
        p.line([(lx, y + 2.2 * r), (s_ * 15, 61.4)], '#a8643a', .12, dash=[.5, .4])
    with p.at(lx, y, math.degrees(sway)):
        if glow > 0:
            g = p.shade(0, 0, 0, -18, [(0, '#ffe0a0', cl(.50 * glow)), (1, '#ffc46a', .03)])
            p.poly([(-2.4 * r, 0), (2.4 * r, 0), (10 * r, -15.5), (-10 * r, -15.5)], g)
            p.lamp(0, -.2, 8 * r, '#ffd890', cl(.62 * glow))
        p.poly([(-.7 * r, 2.2 * r), (.7 * r, 2.2 * r), (2.9 * r, 0), (-2.9 * r, 0)], '#a85628', edge='#3a180c', ew=.18)
        p.disc(0, -.1, .9 * r, '#fff3cf')


def human(p, n, x, y, h=7., t=0., letter=True, arms=None, lean=0., turn=0., **kw):
    top, legs = COATS[n % len(COATS)]
    look = dict(top=top, legs=legs, hair=['#1c0f0c', '#5a3018', '#c9b08a', '#2a1a14'][n % 4], coat=n % 3 == 0, long_hair=n % 4 == 1)
    look.update(kw)
    face = look.pop('face', 1 if n % 2 else -1)
    with p.at(x, y, turn):
        figure(p, 0, 0, h, face=face, lean=lean, arms=arms or ((-30, 28), (-60, 5)), skin='#e6c3a0', **look)
        if letter:
            envelope(p, face * h * .27, h * .74, h * .30, 8 * face, 1, 1.05)


def glider(p, n, x, y, h, t, sway=0., **kw):
    """Somebody who fell through: the letter is now a parachute."""
    with p.at(x, y, 13 * math.sin(t * 2.2 + n) + sway):
        for s_ in (-1, 1):
            p.line([(s_ * h * .20, h * 1.02), (s_ * h * .36, h * 1.40)], '#e8d9b8', h * .012)
        human(p, n, 0, 0, h, letter=False, arms=((62, 78), (112, 100)), step=.35 * math.sin(t * 3 + n), **kw)
        w = h * .80
        top = curve([(-w / 2, h * 1.38), (-w * .3, h * 1.56), (0, h * 1.63), (w * .3, h * 1.56), (w / 2, h * 1.38), (0, h * 1.47)], 6)
        p.poly(top, '#f1e4c8', edge='#8a6a44', ew=h * .012)
        p.line([(-w / 2, h * 1.38), (0, h * 1.50), (w / 2, h * 1.38)], '#b08a5a', h * .012)
        p.disc(0, h * 1.52, h * .036, '#cc3320')


def pour(f, p, n=26, seed=9, avoid=None):
    """Everybody who doubted, on the way down to the water."""
    r = np.random.default_rng(seed)
    for k, (a, b, c, d) in enumerate(r.random((n, 4))):
        u = (b + f.t * .20 * (.8 + .4 * c)) % 1
        y = mix(30, -6, u)
        x = mix(mix(-20, 18, a), mix(-23, -8, a), ss((33 - y) / 9)) + 1.2 * math.sin(f.t * 1.7 + k)
        if avoid:                                                          # room for the one the story is about
            d = x - avoid[0]
            x = avoid[0] + math.copysign(max(abs(d), 8 * ss(1.4 - abs(y - avoid[1]) / 12)), d)
        if k % 3:
            glider(p, k, x, y, 5.0, f.t)
        else:
            envelope(p, x, y, 3.0, 360 * d + f.t * 120, math.cos(f.t * 4 + 9 * a), .8)


def crowd(f, p, density=1., rate=.16, seed=5, h=7., skip=None):
    """The mesh at work: they land on a letter, read, doubt, and drop through a hole."""
    r = np.random.default_rng(seed)
    dx, dy = shake(f.t)
    rows = sorted(range(len(HOLES)), key=lambda n: -HOLES[n][1])
    draws = r.random((len(HOLES), 4))
    for n in rows:
        a, b, c, d = draws[n]
        if c > density or skip and skip(HOLES[n]):
            continue
        hx, hy = HOLES[n][0] + dx, MESH + dy + HOLES[n][1] * RY / RX
        u = (b + f.t * rate * (.8 + .5 * d)) % 1
        if u < .16:                                                       # comes down on its letter
            q = 1 - u / .16
            y = hy + 26 * q ** 1.3
            envelope(p, hx, y, 4.6, 14 * math.sin(f.t * 5 + n), .34, .95)
            human(p, n, hx, y + .3, h, letter=False, arms=((30, 60), (150, 120)))
        elif u < .62:
            joke = u > .42 and d > .4
            bob = .22 * abs(math.sin(f.t * 15 + n)) if joke else 0
            human(p, n, hx, hy + bob, h, lean=-7 * joke * abs(math.sin(f.t * 7 + n)))
        elif u < .74:
            q = (u - .62) / .12
            with p.clip([(hx - 9, hy - .24), (hx + 9, hy - .24), (hx + 9, hy + 20), (hx - 9, hy + 20)]):
                human(p, n, hx, hy - 9 * q ** 1.6, h, letter=False, arms=((70, 85), (110, 95)))
            envelope(p, hx + 2.5 * math.sin(n), hy + 4 + 6 * q, 2.4, 200 * q, math.cos(9 * q), .95, a=1 - q)


def clock(p, x, y, r, t, speed=1.):
    p.disc(x, y, r * 1.14, '#7a3b1e', edge='#2a0f07', ew=r * .08)
    p.disc(x, y, r, '#fff1d2')
    for k in range(12):
        u = k * math.pi / 6
        p.line([(x + r * .82 * math.cos(u), y + r * .82 * math.sin(u)), (x + r * .93 * math.cos(u), y + r * .93 * math.sin(u))], '#3a180c', r * .06)
    for q, n, w in ((-t * speed, .78, .07), (-t * speed / 12 + 1, .5, .11)):
        p.line([(x, y), (x + r * n * math.cos(q), y + r * n * math.sin(q))], '#2a0f07', r * w)
    p.disc(x, y, r * .09, '#b3301c')


MAN = dict(top='#24424a', legs='#141b1f', hair='#120c0a', skin='#d9b08a')


@functools.lru_cache(None)
def den():
    """The scammer's room, drawn finer than the rest because the camera goes in."""
    def paint(p):
        p.box(6.4, 1.4, 29.6, 16.6, p.shade(0, 16, 0, 1, [(0, '#4a2614'), (.55, '#84471f'), (1, '#54290f')]))
        for x in np.arange(6.4, 29.4, 2.3):                                 # panelling
            p.box(x + .2, 2, x + 2.1, 7.2, '#3f1f0e', .8)
            p.box(x + .45, 2.3, x + 1.85, 6.9, '#6b371a')
            p.line([(x + .45, 6.9), (x + 1.85, 6.9)], '#a8643a', .06)
        for x in np.arange(7.4, 29.4, 1.15):                                # striped wallpaper
            p.box(x, 7.9, x + .5, 16.4, '#5a2f17', .5)
        p.box(6.4, 7.4, 29.6, 7.9, '#b06a35', edge='#3a180c', ew=.05)
        p.box(8.2, 9.0, 14.4, 15.0, '#2c150a', edge='#b06a35', ew=.3)        # window with a blind
        p.box(8.8, 9.6, 13.8, 14.4, p.shade(0, 14, 0, 9, [(0, '#0b3a44'), (1, '#1b7480')]))
        p.disc(12.6, 13.2, .7, '#ffe9bd')
        for y in np.arange(9.8, 14.4, .5):
            p.line([(8.8, y), (13.8, y)], '#d79a5a', .13, .7)
        p.line([(9.6, 9.6), (9.6, 14.4)], '#8a5a3a', .05)
        p.box(22.6, 11.0, 29.2, 11.4, '#b06a35', edge='#3a180c', ew=.05)     # shelf with files
        r = np.random.default_rng(4)
        x = 22.9
        while x < 28.4:
            w, h = r.uniform(.35, .7), r.uniform(1.7, 2.7)
            p.box(x, 11.4, x + w, 11.4 + h, ['#2f6f78', '#a83a22', '#d9b77a', '#54707a'][int(r.random() * 4)], edge='#2a130a', ew=.05)
            p.box(x + w * .25, 11.4 + h * .6, x + w * .75, 11.4 + h * .8, '#f1e4c8', .8)
            x += w + .04
        for x, y, t_ in ((15.4, 9.4, -6), (16.6, 9.0, 5), (20.6, 9.2, 4), (21.6, 9.0, -5)):   # notes on the wall
            with p.at(x, y, t_):
                p.box(-.45, -.55, .45, .55, '#f1e4c8', edge='#8a6a44', ew=.03)
                for q in (.25, 0, -.25):
                    p.line([(-.3, q), (.28, q)], '#8a6a44', .04)
                p.disc(0, .48, .07, '#cc3320')
        p.line([(7.4, 1.5), (7.4, 8.6)], '#2a130a', .22)                     # coat stand
        for s_ in (-1, 1):
            p.line([(7.4, 8.2), (7.4 + s_ * .55, 8.7)], '#2a130a', .14)
        p.poly(curve([(7.0, 8.4), (7.9, 8.3), (8.3, 5.2), (7.9, 3.6), (7.0, 3.6), (6.7, 5.2)], 6), '#1a2f36')
        p.box(6.4, 1.4, 29.6, 1.75, '#2a130a')
        # desk
        p.box(15.6, 5.5, 28.6, 6.2, p.shade(0, 6.2, 0, 5.4, [(0, '#e09a58'), (1, '#8a4a22')]), edge='#2a130a', ew=.1)
        p.box(16.2, 1.6, 16.9, 5.5, '#6b371a', edge='#2a130a', ew=.08)
        p.box(23.6, 1.6, 28.2, 5.5, '#6b371a', edge='#2a130a', ew=.08)
        for y in (1.9, 3.7):
            p.box(24.0, y, 27.8, y + 1.5, '#8a4a22', edge='#2a130a', ew=.07)
            p.disc(25.9, y + .75, .18, '#ffc48a')
    return Art(6, 1, 30, 17, 58, paint, grain=.04, seed=5)


def cash(p, x, y, k):
    """An old cash register; k slides out the drawer. There is nothing in it."""
    p.box(x - 2.0, y, x + 2.0, y + 1.05, '#8a431f', edge='#2a0f07', ew=.08)
    p.poly([(x - 1.8, y + 1.05), (x + 1.8, y + 1.05), (x + 1.45, y + 2.5), (x - 1.45, y + 2.5)], p.shade(0, y + 2.5, 0, y + 1, [(0, '#e98a48'), (1, '#a14a1f')]), edge='#2a0f07', ew=.08)
    for a in range(5):
        for b in range(3):
            p.disc(x - 1.1 + .55 * a, y + 1.35 + .38 * b, .14, '#fff1d2', edge='#2a0f07', ew=.03)
    p.box(x - 1.15, y + 2.5, x + 1.15, y + 3.75, '#5a2813', edge='#ffb673', ew=.09, r=.2)
    p.box(x - .85, y + 2.7, x + .85, y + 3.55, '#fff1d2')
    p.disc(x, y + 3.12, .27, None, edge='#b3301c', ew=.15, squash=1.25)
    if k > 0:
        d = 1.5 * eo(k)
        p.poly([(x - 1.85, y + .85), (x + 1.85, y + .85), (x + 2.15, y + .85 - d), (x - 2.15, y + .85 - d)], '#2a0f07', edge='#c56a34', ew=.09)
        for q in (-.5, .5):
            p.line([(x + q * 1.25, y + .85), (x + q * 1.45, y + .85 - d)], '#c56a34', .08)
        p.box(x - 2.2, y + .85 - d - .75, x + 2.2, y + .85 - d, p.shade(0, y, 0, y - 2, [(0, '#e98a48'), (1, '#8a431f')]), edge='#2a0f07', ew=.08)
        p.disc(x, y + .5 - d, .16, '#ffd9ae')


def office(f, p, speed=1., typing=1., till=None, pile=3, slump=0., cups=1):
    """Everything in this room costs him time."""
    t = f.t
    p.lamp(18, 10, 14, '#ffc46a', .30)
    clock(p, 18.5, 13.2, 1.9, t, speed)
    p.box(10.2, 1.7, 10.6, 9.6, '#2a130a', r=.1)
    p.box(10.2, 4.1, 13.8, 4.7, '#2a130a', r=.1)
    p.box(13.4, 1.7, 13.8, 4.2, '#2a130a')
    k = 7 * math.sin(t * 19) * typing
    arms = ((mix(-30, 6, slump) + k, mix(6, 112, slump) + k), (mix(-42, -4, slump) - k, mix(9, 116, slump) - k))
    figure(p, 12.0, 1.7, 10.0, sit=True, arms=arms, lean=5 + 7 * slump + .8 * math.sin(t * 2.1), hat='#0e1a1e', **MAN)
    p.box(16.6, 6.2, 19.4, 6.42, '#9fb4b4', edge='#2a130a', ew=.05)            # laptop
    p.poly([(19.1, 6.4), (19.45, 6.4), (20.7, 8.8), (20.35, 8.8)], '#5a6f72', edge='#2a130a', ew=.05)
    p.lamp(18.6, 7.8, 3.0, '#8fe8e4', .5 + .08 * math.sin(t * 23))
    p.line([(22.3, 6.2), (22.3, 9.0), (21.2, 10.1)], '#b9632f', .2)            # lamp
    p.poly([(20.4, 10.7), (22.0, 10.0), (21.6, 8.9), (19.3, 9.8)], '#e98a48', edge='#3a180c', ew=.08)
    p.poly([(21.3, 9.1), (19.6, 9.7), (16.6, 6.2), (22.0, 6.2)], '#ffe0a0', .25)
    p.lamp(20.4, 9.2, 4.6, '#ffd890', .55)
    for n in range(cups):                                                      # one coffee after another
        x = 16.1 + .0 * n if n == 0 else 23.0 + .9 * (n - 1)
        if n == 0:
            continue
        p.box(x - .3, 6.2, x + .3, 6.95, '#f1e4c8', edge='#54290f', ew=.05, r=.08)
        p.line([(x + .3, 6.75), (x + .5, 6.6), (x + .3, 6.4)], '#f1e4c8', .08)
    r = np.random.default_rng(2)
    for n in range(int(pile)):                                                 # answers waiting for him
        col_ = n % 3
        envelope(p, (26.9, 24.6, 25.8)[col_] + .3 * (r.random() - .5), 6.4 + .27 * (n // 3) + .03 * col_, 2.0, 7 * (r.random() - .5), .26, 1.02 - .10 * (n % 2))
    if till is not None:
        cash(p, 26.0, 6.2, till)


def lamps(f, p, guard=True):
    for n, (x, y) in enumerate([(s_ * w, y) for y, w in ((31.6, 33), (63.4, 20.6)) for s_ in (-1, 1)]):
        p.lamp(x, y, 5.5, '#ffc46a', .55 + .15 * math.sin(f.t * 7 + n))
        p.disc(x, y, .75, '#fff0c8')
    if guard:
        human(p, 1, -24 + 2.5 * math.sin(f.t * .8), 61.5, 6.4, letter=False, arms=((-60, -40), (-95, -90)), step=.4 * math.sin(f.t * 6), top='#20343a', legs='#141b1f', coat=False,
          face=1 if math.cos(f.t * .8) > 0 else -1)


def inside(f, density=.62, rate=.16, lamp=1., skip=None, desk=None, hero=None, below=None, rain=1., wide=1., spot=0., sway=None, dim=0., guard=True, avoid=None):
    """The machine with everything in it, from the back wall to the front wall. hero(p) draws on the mesh, below(p) under it."""
    lo, hi = f.cy - (H - f.mid) / f.z, f.cy + f.mid / f.z
    f.art(back())
    if lo < 16 and hi > 2:
        f.art(den())
    with f.world() as p:
        r = np.random.default_rng(6)
        if hi > 68:
            for a, b, c, d in r.random((54, 4)):                               # sliding down the funnel
                u = (b + f.t * .5 * (.8 + .4 * c)) % 1
                y = mix(93, 71, u)
                envelope(p, (skin(y) - 5) * (2 * a - 1), y + 3 * (1 - abs(2 * a - 1)), 3.2 + d, 360 * d + f.t * 120 * (d - .5), math.cos(f.t * 4 + 9 * a), .92)
        if hi > 58:
            feeder(p, f.t)
        for a, b, c, d in r.random((int(16 * rain), 4)):
            u = (b + f.t * .9) % 1
            envelope(p, mix(-7, 7, a) * (1 + u), mix(62, 50, u), 3., 360 * d + f.t * 200, math.cos(f.t * 6 + 9 * a), .9)
        flywheel(p, f.t)
        if lo < 30:
            pour(f, p, avoid=avoid)
            if below:
                below(p)
            press(p, f.t)
            if lo < 16:
                office(f, p, **(desk or {}))
    if hi > 31 and lo < 70:
        sway = .07 * math.sin(f.t * 1.7) if sway is None else sway
        with f.world() as p:
            sieve(p, f.t, 'back', .5 * lamp, spot, wide)
            crowd(f, p, density, rate, skip=skip)
        if dim > 0:
            f.veil('#02141a', dim)
        with f.world() as p:
            lamp_on(p, spot, 51.5, 1.25, sway, lamp)
            if hero:
                hero(p)
            sieve(p, f.t, 'front')
    f.art(front())
    with f.world() as p:
        lamps(f, p, guard)


def spout(f, p, k=1., n=70):
    r = np.random.default_rng(11)
    p.lamp(47.4, 104, 11, '#ffb060', .5 * k)
    for a, b, c, d in r.random((int(n * k), 4)):
        u = (b + f.t * .8) % 1
        x, y = 47.4 - 60 * u * u * (.4 + .8 * a) + 15 * (c - .5) * u ** .6, 102.5 + 66 * u * (.6 + .6 * d) - 8 * u * u
        envelope(p, x, y, 1.9 + 1.9 * u, 360 * d + f.t * 300, math.cos(f.t * 7 + 9 * a), .95)


@functools.lru_cache(None)
def stones():
    def paint(p):
        p.box(-120, -5, 120, 0, '#10363d')
        r = np.random.default_rng(2)
        for n, y in enumerate(np.arange(-5, 0, 1.25)):
            for x in np.arange(-120 - (n % 2) * 2.4, 120, 4.8):
                v = .75 + .5 * r.random()
                p.box(x + .1, y + .08, x + 4.7, y + 1.17, (.085 * v, .25 * v, .28 * v), r=.2)
        p.box(-120, -.5, 120, .3, '#2c6a72')
        p.line([(-120, .3), (120, .3)], '#6fb6b4', .14, .7)
        p.box(-25, -5, -5, .3, p.shade(0, 0, 0, -5, [(0, '#0c3a44'), (1, '#2b8d96')]), edge='#7a4426', ew=.5)
    return Art(-120, -5, 120, .5, 16, paint, grain=.05)


def boats(f, p, n=16, seed=4, y=-9.4, speed=4.4, big=1., x0=-15):
    """Whoever fell through floats home on the letter."""
    r = np.random.default_rng(seed)
    rows = sorted((c, a, d, k) for k, (a, c, d) in enumerate(r.random((n, 3))))
    for c, a, d, k in rows:
        q = (a * 90 + f.t * speed * (.7 + .5 * d)) % 90
        side = -1 if k % 2 else 1
        boat(p, f.t, k, x0 + side * q, y - 9 * c, (1 + .5 * c) * big, side)


def boat(p, t, k, x, y, s=1., side=1, laugh=0., **kw):
    y += .3 * math.sin(t * 2.4 + k)
    p.disc(x, y - .3, 4.2 * s, '#02141a', .55, squash=.16)
    envelope(p, x, y, 6.6 * s, 3 * math.sin(t * 2 + k), .36, .92)
    up = 25 * math.sin(t * (15 if laugh else 3) + k)
    human(p, k, x, y + .25 + laugh * .15 * abs(math.sin(t * 15)), 5.2 * s, letter=False, face=side, arms=((40 + up, 80), (-60 - up * .5, -50)), lean=-6 * laugh * abs(math.sin(t * 7)), sit=True, **kw)


def quay(f, boat_=16, extra=None):
    if f.px(0, -5)[1] >= H - 4:
        return
    f.art(stones())
    water(f)
    with f.world() as p:
        p.lamp(-15, -6, 14, '#59d0d0', .35)
        boats(f, p, boat_)
        if extra:
            extra(p)


def rush_by(f, n=9, seed=21, speed=1.5, k=1., up=False):
    """Big letters close to the lens."""
    r = np.random.default_rng(seed)
    with f.world() as p:
        for a, b, c, d in r.random((n, 4)):
            u = (b + f.t * speed * (.7 + .5 * c)) % 1
            u = 1 - u if up else u
            sx, sy = mix(-80, W + 80, a), mix(-200, H + 200, u)
            envelope(p, f.cx + (sx - W / 2) / f.z, f.cy - (sy - f.mid) / f.z, (190 + 160 * d) / f.z, 360 * d + f.t * 90 * (d - .5), math.cos(f.t * 3 + 9 * a), .5 * k, a=.92)


def whole(f, density=.62, flash=0., storm_n=640, extra=None, **kw):
    """The complete picture: night, storm, machine, canal."""
    night(f, flash)
    storm(f, False, storm_n)
    inside(f, density, **kw)
    storm(f, True, storm_n)
    with f.world() as p:                                                       # letters shot out of the pipe
        spout(f, p)
    quay(f, extra=extra)


# --- the letter itself ---------------------------------------------------------------------
@functools.lru_cache(None)
def letter():
    """What is inside: the wildest story in the world. Units: 40 wide, 46 high."""
    def paint(p):
        p.box(0, 0, 40, 46, p.shade(0, 46, 40, 0, [(0, '#fff6e0'), (.6, '#f3e3c2'), (1, '#dcc391')]), edge='#8a6a44', ew=.3)
        p.line([(0, 23), (40, 23)], '#cdb48a', .3, .8)
        c = p.c
        def words(text, x, y, size, tone):
            c.save()
            c.translate(x, y)
            c.scale(1, -1)
            c.select_font_face('Anton')
            c.set_font_size(size)
            c.set_source_rgba(*tone)
            c.move_to(0, 0)
            c.show_text(text)
            c.restore()
        words('DEAR FRIEND,', 3, 38.6, 6.0, (.16, .07, .05, 1))
        r = np.random.default_rng(3)
        for y in (35, 32.8):
            x = 3.
            while x < 36:
                w = r.uniform(1.6, 5)
                p.line([(x, y), (min(37, x + w), y)], '#4a3426', .55, .75)
                x += w + 1.1
        # the trunk of gold
        p.lamp(20, 20, 19, '#ffcf40', .75)
        for k in range(14):
            u = math.pi * (k + .5) / 14
            p.poly([(20, 18), (20 + 19 * math.cos(u - .06), 18 + 15 * math.sin(u - .06)), (20 + 19 * math.cos(u + .06), 18 + 15 * math.sin(u + .06))], '#ffd45a', .22)
        lid = [(9, 19), (31, 19), (32.4, 25), (28, 28.4), (12, 28.4), (7.6, 25)]
        p.poly(lid, p.shade(0, 28, 0, 19, [(0, '#8a4a22'), (1, '#4a2310')]), edge='#2a130a', ew=.4)
        for x in (12.5, 27.5):
            p.line([(x, 19), (x, 28.2)], '#e0a040', 1.1)
        for n, (a, b) in enumerate(r.random((90, 2))):
            x = 10 + 20 * a
            p.disc(x, 16.2 + 3.8 * b * math.sin(math.pi * a) + 1.4 * b, 1.05, ['#ffd24a', '#ffe79a', '#f0b030'][n % 3], edge='#a86a14', ew=.14)
        p.box(9, 8.4, 31, 17, p.shade(0, 17, 0, 8, [(0, '#a85a2a'), (1, '#5a2a12')]), edge='#2a130a', ew=.4)
        for x in (12.5, 27.5):
            p.box(x - .7, 8.4, x + .7, 17, '#e0a040', edge='#6a4010', ew=.12)
        p.box(9, 15.4, 31, 16.6, '#e0a040', edge='#6a4010', ew=.12)
        p.box(18.4, 12.6, 21.6, 16.8, '#ffd24a', edge='#6a4010', ew=.2, r=.5)
        p.disc(20, 14.9, .55, '#2a130a')
        p.poly([(19.7, 14.8), (20.3, 14.8), (20.5, 13.3), (19.5, 13.3)], '#2a130a')
        for y in (5.4, 3.2):
            x = 3.
            while x < 34 - (y < 4) * 14:
                w = r.uniform(1.6, 5)
                p.line([(x, y), (x + w, y)], '#4a3426', .55, .75)
                x += w + 1.1
    return Art(-1, -1, 41, 47, 20, paint, grain=.03)


def open_letter(f, x, y, s, turn, k):
    """A huge envelope in front of the lens; k pulls the story out of it."""
    w, h = 46., 30.
    with f.world() as p:
        with p.at(x, y, turn, s):
            p.lamp(0, 16, 46, '#ffcf60', .55 * k)
            p.poly([(-w / 2, h / 2), (0, h / 2 + 20 * (2 * k - 1 if k < .5 else 1) * (1 if k > .5 else -1) * (1 if k > .5 else 1)), (w / 2, h / 2)] if k > .5 else [(-w / 2, h / 2), (0, h / 2 + .1), (w / 2, h / 2)], '#cdb68e', edge='#8a6a44', ew=.4)
            p.box(-w / 2, -h / 2, w / 2, h / 2, '#a98d60', edge='#8a6a44', ew=.4)
    a = math.radians(turn)
    up = mix(-h / 2 + 1, -h / 2 + 15, eo((k - .4) / .6)) if k > .4 else None
    if up is not None:
        f.art(letter(), x - math.sin(a) * up * s, y + math.cos(a) * up * s, turn, s, pivot=(20, 0))
    with f.world() as p:
        with p.at(x, y, turn, s):
            p.poly([(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (0, -2.5), (-w / 2, h / 2)], p.shade(0, h / 2, 0, -h / 2, [(0, '#fff3d6'), (1, '#dcc597')]), edge='#8a6a44', ew=.4)
            p.line([(-w / 2, -h / 2), (-3, -1)], '#b99a68', .4)
            p.line([(w / 2, -h / 2), (3, -1)], '#b99a68', .4)
            if k < .5:
                q = 1 - k * 2
                p.poly([(-w / 2, h / 2), (0, h / 2 - 20 * q), (w / 2, h / 2)], '#efe0bd', edge='#8a6a44', ew=.4)
                seal(p, 0, h / 2 - 19.4 * q, 4.4)
            else:
                p.disc(0, -3, 0, '#fff')


def seal(p, x, y, r):
    """Red wax with the sign of an email."""
    r_ = np.random.default_rng(1)
    p.poly(curve([(x + r * (1 + .10 * r_.normal()) * math.cos(u), y + r * (1 + .10 * r_.normal()) * math.sin(u)) for u in np.linspace(0, 2 * math.pi, 14, endpoint=False)], 5), '#b3261a', edge='#6a120c', ew=r * .07)
    p.disc(x, y, r * .76, None, edge='#e0604a', ew=r * .06)
    p.disc(x, y, r * .20, None, edge='#ffd9c8', ew=r * .11)
    p.line([(x + r * .5 * math.cos(u), y + r * .5 * math.sin(u)) for u in np.linspace(-.9, 5.0, 40)], '#ffd9c8', r * .11)
    p.line([(x + r * .24, y + r * .2), (x + r * .24, y - r * .12), (x + r * .34, y - r * .28), (x + r * .31 * 1.35, y - r * .3)], '#ffd9c8', r * .11)


# --- the same machine as a plan ----------------------------------------------------------------
@functools.lru_cache(None)
def plan():
    """Only the outlines of the machine, for the page on which it is explained."""
    a, b, c = back(), front(), den()
    size = (56 + 44, 106 + 4)
    k, w, h = 12, 100 * 12, 110 * 12
    lay = np.zeros((h, w, 4), np.float32)
    for art in (a, c, b):
        x0, _, x1, y1 = art.box
        img = cv2.resize(art.levels[0], (int((x1 - x0) * k), int((y1 - art.box[1]) * k)), interpolation=cv2.INTER_AREA).astype(np.float32)
        u, v = int((x0 + 44) * k), int((106 - y1) * k)
        part = lay[v:v + img.shape[0], u:u + img.shape[1]]
        img = img[:part.shape[0], :part.shape[1]]
        part *= 1 - img[:, :, 3:] / 255
        part += img
    grey = cv2.GaussianBlur(lay[:, :, :3].mean(2) + .35 * lay[:, :, 3], (0, 0), 1.1).astype(np.uint8)
    line = cv2.Canny(grey, 26, 70)
    soft = cv2.max(line, cv2.GaussianBlur(line, (0, 0), 1.0) * 2)
    out = np.dstack([cv2.convertScaleAbs(soft, alpha=v) for v in (.98, .93, .80)] + [soft])
    twin = object.__new__(Art)
    twin.box, twin.ppf, twin.levels = (-44, -4, 56, 106), k, Art._pyramid(out)
    _ = size
    return twin


def blueprint(f):
    f.sky([(-60, '#07305a'), (60, '#0b4a86'), (170, '#062a50')])
    with f.world() as p:
        lo, hi = f.cy - 1000 / f.z, f.cy + 940 / f.z
        for n, v in enumerate(np.arange(-60, 62, 4)):
            p.line([(v, lo), (v, hi)], '#7fc0f0', .07 if n % 5 else .16, .35)
        for n, v in enumerate(np.arange(math.floor(lo / 4) * 4, hi, 4)):
            p.line([(-60, v), (62, v)], '#7fc0f0', .07 if n % 5 else .16, .35)
    f.art(plan())
    with f.world() as p:
        ink = '#e4f4ff'
        r = np.random.default_rng(3)
        for a, b, c, d in r.random((60, 4)):
            u = (b + f.t * .22) % 1
            with p.at((2 * a - 1) * mix(48, 26, u), mix(150, 88, u), 360 * d + 60 * f.t * (d - .5)):
                p.box(-1.6, -1, 1.6, 1, None, edge=ink, ew=.16)
                p.line([(-1.6, 1), (0, -.1), (1.6, 1)], ink, .16)
        dx, dy = shake(f.t)
        for q in (0, -2.2):
            p.disc(dx, MESH + dy + q, RX, None, edge=ink, ew=.26, squash=RY / RX)
        for hx, hy in HOLES:
            p.disc(hx + dx, MESH + dy + hy * RY / RX, 1.5, None, edge=ink, ew=.10, squash=.16)
        for k in range(20):
            u = f.t * 3.2 + k * math.pi / 10
            p.line([(-38.5 + 5 * math.cos(u), 40.5 + 5 * math.sin(u)), (-38.5 + 7.2 * math.cos(u), 40.5 + 7.2 * math.sin(u))], ink, .3)
        p.disc(-38.5, 40.5, 5, None, edge=ink, ew=.25)
        p.line([(-60, -2), (62, -2)], ink, .3)                                 # the ground and the canal
        for x in np.arange(-60, 62, 2.2):
            p.line([(x, -4.4), (x + 2, -2)], ink, .12, .7)
        p.line([(-60, -5), (62, -5)], ink, .16)
        for n, y in enumerate(np.arange(-12, -52, -4.5)):
            p.line([(x, y + .6 * math.sin(x * .5 + n + f.t * 2)) for x in np.arange(-60, 62, 1.)], ink, .16, .5 - .04 * n)
        for s_, x, y in ((1, -22, -17), (-1, 20, -26), (1, -34, -34)):
            x += s_ * f.t * 1.5
            p.box(x - 4, y - 2.2, x + 4, y + 2.2, '#0a3f73', edge=ink, ew=.22)
            p.line([(x - 4, y + 2.2), (x, y - .4), (x + 4, y + 2.2)], ink, .2)
            p.disc(x, y + 5.6, 1.1, None, edge=ink, ew=.22)
            p.line([(x, y + 4.5), (x, y + 2.2)], ink, .4)


# --- the story ----------------------------------------------------------------------------------
HERO = (2.35, -15.)                                                            # the hole under your feet
STAY = (0., -10.)


def spot_of(hole, t):
    dx, dy = shake(t)
    return hole[0] + dx, MESH + dy + hole[1] * RY / RX


def split_at(q, i, n=1):
    """When the n-th caption of a line begins."""
    parts = [len(c.replace('*', '')) + 3 for c in LINES[i][0].split('|')]
    return q[i][0] + (q[i][1] - q[i][0]) * sum(parts[:n]) / sum(parts)


def near(hole, r=6.5, front_=True):
    """Leave room around somebody important, and never stand in front of them."""
    return lambda h: abs(h[0] - hole[0]) < r and h[1] <= hole[1] + 5


def draw(f):
    i, t, q = f.i, f.t, f.q
    if i == 0:
        z = 9.7 + .45 * f.k(0, 0, 3)
        f.view(2, 45.5, z)
        whole(f, flash=max(0, 1 - abs(t - .55) / .22) + .7 * max(0, 1 - abs(t - .95) / .16))
        f.bloom(.8, 165)
        f.big(0, 'RIDICULOUS', 270, 190, WHITE, delay=-.3)
        f.big(0, 'ON PURPOSE', 470, 190, '#ffb35c', delay=-.3)
    elif i == 1:
        a, b = q[1][0], split_at(q, 1)
        k = ss((t - a - .12) / .75)
        f.view(0, mix(139, 131, f.k(1, 0, 3.4)), 13.4)
        night(f)
        storm(f, False)
        inside(f, 0)
        storm(f, True, k=.8)
        rush_by(f, 5, k=.9)
        fall = 1 - eo((t - a + .1) / .5)
        open_letter(f, 1.0 * math.sin(t * 1.3), f.cy - 10 + 50 * fall, .98, -4 + 3 * math.sin(t * 1.9) + 60 * fall, k)
        f.bloom(.42, 185)
        if t > b:
            f.big(1, 'ONLY YOU', 360, 210, '#ffb35c', delay=b - a + .05)
    elif i in (2, 3):
        go = split_at(q, 3) - .06
        u = t - go
        hx, hy = spot_of(HERO, t)
        toss = f.since(2, .85 * (q[2][1] - q[2][0]) - .45)
        yy = hy if u < 0 else hy - 28 * u ** 1.4 if u < .36 else hy - 28 * .36 ** 1.4 - 8.0 * (u - .36)
        xx = hx - 11 * ss((u - .25) / 1.3) if u > 0 else hx
        cx, cy, z = f.track([(2, (2.4, 41.5, 40)), ((2, .6), (2.4, 41.2, 45)), (3, (2.4, 41.6, 41))], .8)
        if u > -.1:
            k = ss((u + .1) / .6)
            cy, z, cx = mix(cy, yy + 4.5, k), mix(z, 33, k), mix(cx, xx + 1, k)
        f.view(cx, cy, z)
        joke = i == 2

        def hero(p):
            if u > .36:
                return
            if u < 0:
                bob = .22 * abs(math.sin(t * 16)) * joke
                if joke:
                    arms = ((-25, 40), (-50, 20)) if toss < 0 else ((60 - 90 * ss(toss / .25), 50 - 60 * ss(toss / .25)), (-60, -40))
                else:                                                          # proud, hands on the hips
                    arms = ((-128, -28), (-52, -150))
                human(p, 0, hx, hy + bob, 7.6, letter=joke and toss < 0, face=1, lean=-8 * joke * abs(math.sin(t * 8)), arms=arms, **YOU)
                if joke and toss > 0:
                    envelope(p, hx + 2.5 + 11 * toss, hy + 6 + 9 * toss - 20 * toss * toss, 2.6, -500 * toss, math.cos(9 * toss), 1.)
            else:
                with p.clip([(hx - 9, hy - .24), (hx + 9, hy - .24), (hx + 9, hy + 20), (hx - 9, hy + 20)]):
                    human(p, 0, hx, yy, 7.6, letter=False, face=1, arms=((70, 85), (112, 95)), **YOU)

        def below(p):
            if u > .26:
                glider(p, 0, xx, yy, 7.6, t, **YOU)
        night(f)
        inside(f, .62, .16, skip=near(HERO, 7.6), hero=hero, below=below, spot=2.35, sway=.02 * math.sin(t * 2), dim=.42 * (1 - ss((u - .2) / .4)), rain=.4, avoid=(xx, yy) if u > .1 else None)
        if u > .4:
            rush_by(f, 4, speed=1.1, k=1.3, up=True)
        f.bloom(.75, 170)
        if joke:
            for n, (x, y, s_) in enumerate(((-6.4, 47, 95), (7.8, 50.6, 120), (9.4, 44, 85), (-5.6, 51.6, 110))):
                kk = f.k(2, .05 + .16 * n, .12)
                f.label('HA', x + .2 * math.sin(t * 15 + n), y + .35 * abs(math.sin(t * 9 + n)), s_ * (1.3 - .3 * kk), WHITE if n % 2 else '#ffb35c', kk)
        elif u < 0:
            f.big(3, 'SMART, RIGHT?', 430, 150, WHITE, delay=.1)
        else:
            f.big(3, 'IT LET YOU GO', 400, 170, '#ffb35c', delay=go - q[3][0])
    elif i == 4:
        go = ss((f.since(4) - .15) / 1.25)
        x = mix(20, 41, ss(go * 1.5))
        y = mix(21, 106, go ** 1.3)
        f.view(x, y, mix(27, 14.5, ss(go * 1.3)))
        night(f)
        storm(f, False)
        inside(f, .5)
        storm(f, True)
        with f.world() as p:
            spout(f, p, 1, 190)
        quay(f)
        f.bloom(.75, 170)
        f.big(4, 'ALMOST FREE', 420, 170, WHITE, delay=.95)
    elif i == 5:
        cx, cy, z = f.track([(5, (18.4, 10.4, 35)), ((5, .2), (18.2, 9.4, 45.5))], 1.6)
        f.view(cx, cy, z)
        night(f)
        inside(f, 0, desk=dict(speed=9, pile=3 + 10 * f.k(5, .1, 2.0), cups=1 + int(3 * f.k(5, .3, 1.5))))
        quay(f, 0)
        f.bloom(.6, 178)
        f.big(5, 'HIS TIME', 400, 200, '#ffb35c', delay=.25)
    elif i == 6:
        f.view(-15 + 1.6 * f.since(6), 3.6, 24.5)

        def friend(p):
            boat(p, t, 0, -20 + 5.0 * f.since(6), -9.4, 2.0, 1, 1., **YOU)
        night(f)
        inside(f, .6)
        quay(f, 13, friend)
        f.bloom(.7, 172)
        f.big(6, 'NOT HIS PROBLEM', 440, 150, WHITE, delay=.1)
    elif i == 7:
        late = split_at(q, 7)
        k = ss((t - late + .1) / .7)
        f.view(mix(18.6, 19.2, k), mix(9.6, 9.0, k), mix(43, 47.5, k))
        night(f)
        inside(f, 0, desk=dict(speed=16, pile=0, typing=1 - k, slump=k, till=ss((t - late - .25) / .28), cups=1))
        r = np.random.default_rng(12)
        with f.world() as p:                                                   # and still they write
            for a, b, c, d in r.random((22, 4)):
                v = (b + t * .55) % 1
                envelope(p, mix(8, 23.4, a), mix(18, 1.6, v), 1.7, 360 * d + t * 150 * (d - .5), math.cos(t * 4 + 9 * a), .95)
            for n in range(int(7 + 16 * f.k(7, 0, 3))):
                envelope(p, 7.6 + (n * 2.37) % 15.4, 1.75 + .16 * (n // 7), 1.9, 9 * math.sin(n * 7), .28, .95)
        quay(f, 0)
        f.bloom(.6, 178)
        if t < late:
            f.big(7, 'WRITES BACK', 400, 170, WHITE, delay=.4)
        else:
            f.big(7, 'NEVER PAYS', 400, 190, RED, delay=late - q[7][0] + .1)
    elif i == 8:
        late = split_at(q, 8)
        w = ss((t - late - .2) / 1.0)
        cx, cy, z = f.track([(8, (0, 49, 13.5)), ((8, .05), (0, 41.5, 19.0))], 1.0)
        f.view(cx, cy, z + .7 * w)
        f.shake(3 * w)
        night(f)
        storm(f, False)
        inside(f, .96, mix(.16, .20, w), rain=2, wide=mix(.62, 1.22, w))
        f.bloom(.75, 172)
        f.big(8, 'THE SIEVE', 400, 200, '#ffb35c') if t < late else f.big(8, 'WIDER HOLES', 400, 170, WHITE, delay=late - q[8][0] + .1)
    elif i == 9:
        hit = q[9][0] + .55
        late = split_at(q, 9) + .05
        cast = [((-7.05, -15.), hit, late), ((2.35, -15.), hit + .30, late + .22), ((-2.35, -15.), hit + .15, late + .44), ((7.05, -15.), hit + .45, late + .62)]
        f.view(0, mix(42.6, 40.6, f.k(9, late - q[9][0], 1.2)), 37 + 2 * f.k(9, 0, 2.5))

        def hero(p):
            for n, (hole, wet, drop) in enumerate(cast):
                hx, hy = spot_of(hole, t)
                v = t - drop
                if v < .45:
                    with p.clip([(hx - 9, hy - .24), (hx + 9, hy - .24), (hx + 9, hy + 30), (hx - 9, hy + 30)]) if v > 0 else p.at(0, 0):
                        human(p, n + 2, hx, hy - 34 * max(0, v) ** 1.7, 7.4, letter=v < -.2 and t < wet + .2, face=1 if n % 2 else -1,
                              arms=((70, 85), (110, 95)) if v > 0 else ((20, 100), (-70, -60)) if t > wet else None, lean=-5 * (t > wet) * (v < 0))
                w = t - wet
                if -.45 < w < 0:                                                # the drop
                    y = hy + 7.8 + 30 * (w / -.45) ** 1.0
                    p.poly(curve([(hx, y + 2.4), (hx + .85, y + .5), (hx, y - .25), (hx - .85, y + .5)], 8), '#8fe8f0', edge='#e8ffff', ew=.12)
                    p.lamp(hx, y + .6, 3.4, '#8fe8f0', .5)
                elif 0 <= w < .5:
                    for s_ in range(7):
                        u = math.pi * (s_ + .5) / 7
                        p.disc(hx + 7 * w * math.cos(u), hy + 7.8 + 9 * w * math.sin(u) - 16 * w * w, .28 * (1 - w), '#8fe8f0')
        night(f)
        inside(f, .5, .12, skip=near((0, -15), 10.5), hero=hero, dim=.40, rain=.4)
        for n, (hole, wet, drop) in enumerate(cast):
            hx, hy = spot_of(hole, t)
            f.label('?', hx, hy + 9.4 + 1.2 * ss((t - wet) / .3), 130, '#a8f0f4', ss((t - wet) / .12) * (1 - ss((t - drop - .1) / .2)))
        f.bloom(.75, 172)
        if t > late:
            f.big(9, 'DOWN YOU GO', 420, 170, '#a8f0f4', delay=late - q[9][0])
    elif i in (10, 11):
        come = ss(f.since(11, .05) / 1.1) if i == 11 else 0
        sit = ss(f.since(11, 1.15) / .35) if i == 11 else 0
        cx, cy, z = f.track([(10, (0, 48.5, 17)), ((10, .05), (0, 43.4, 31)), (11, (3.6, 42.6, 34.5))], 1.4)
        f.view(cx, cy, z)
        hx, hy = spot_of(STAY, 0)

        def hero(p):
            p.disc(hx, hy - .1, 3.2, '#02141a', .5, squash=.17)
            human(p, 1, hx, hy, 7.4, face=1, letter=True, lean=.8 * math.sin(t * 1.6), top='#b9d4de', legs='#22323a', hair='#2a1a14', coat=True, long_hair=False)
            if i == 11:
                x = mix(25, 10.4, come)
                p.lamp(x, hy + 7, 9, '#ffb060', .25)
                if sit < .5:
                    figure(p, x, hy - .3, 8.6, face=-1, step=.8 * math.sin(t * 10) * (come < 1), arms=((-40, 0), (-100, -95)), hat='#0e1a1e', **MAN)
                    with p.at(x - 3.6, hy + 2.8, -20 * (1 - come)):
                        chair(p, 0, 0)
                else:
                    chair(p, x + .2, hy - .3)
                    figure(p, x, hy - .3, 8.6, face=-1, sit=True, arms=((-30, 22 + 5 * math.sin(t * 3)), (-62, 0)), lean=10, hat='#0e1a1e', **MAN)
        night(f)
        inside(f, 0, lamp=1.25, hero=hero, rain=0, sway=.03 * math.sin(t * 1.3), dim=.30)
        f.bloom(.8, 168)
        if i == 10:
            f.big(10, 'ONE STAYS', 400, 190, WHITE, delay=.15)
        else:
            f.big(11, 'ALL NIGHT', 400, 200, '#ffb35c', delay=.75)
    elif i == 12:
        f.view(3 - .4 * f.since(12), 46.5, 10.2 + .25 * f.since(12))
        blueprint(f)
        for n, (text, x, y, to) in enumerate((('THE STORY', 0, 82, 0), ('YOUR DOUBT', 0, 43.5, 0), ('HIS TIME', 17.8, 21.6, 0))):
            k = f.k(12, .25 + .35 * n, .2)
            f.label(text, x, y, 92 if n < 2 else 74, '#ffd98a', k)
        f.big(12, 'ONE EXPLANATION', 340, 140, WHITE, delay=.1, sub='C. Herley, Microsoft Research, 2012')
    elif i == 13:
        late = split_at(q, 13)
        hole = (-2.35, -15.)
        hx, hy = spot_of(hole, t)
        u = t - late - .55
        f.view(mix(-1, -2, f.k(13, 0, 1)), 42.0 - 2.2 * ss((u + .2) / .7), 40 + 2 * f.since(13))

        def hero(p):
            tear = ss((t - late + .15) / .3)
            if u < .5:
                yy = hy - 34 * max(0, u) ** 1.7 + (2.2 * math.sin(math.pi * cl((u + .30) / .30)) if u < 0 else 0)
                with p.clip([(hx - 12, hy - .24), (hx + 12, hy - .24), (hx + 12, hy + 30), (hx - 12, hy + 30)]):
                    if tear < .3:
                        k = 8 * math.sin(t * 22)
                        human(p, 0, hx, yy, 7.6, letter=False, face=1, arms=((-22 + k * .3, 25 + k), (-50, 30)), **YOU)
                        envelope(p, hx + 2.7, yy + 5.0, 3.0, -8, 1., 1.05)
                        p.line([(hx + 2.4 + k * .04, yy + 5.5), (hx + 3.6 + k * .04, yy + 7.6)], '#2f6f78', .22)     # the pen
                        p.line([(hx + 3.0, yy + 6.6), (hx + 3.6 + k * .04, yy + 7.6)], '#f1e4c8', .34)
                    else:
                        human(p, 0, hx, yy, 7.6, letter=False, face=1, arms=((30 + 40 * (u > 0), 60), (150 - 40 * (u > 0), 120)), **YOU)
            if tear > .3:
                w = t - late + .06
                for s_ in (-1, 1):
                    for n in range(4):
                        envelope(p, hx + s_ * (1.6 + 5 * w + n * .5), hy + 6.2 + (3 - n) * w * 3 - 9 * w * w, 1.3, 300 * w * s_ + 50 * n, math.cos(7 * w + n), 1.)
        night(f)
        inside(f, .6, .15, skip=near(hole, 7), hero=hero, dim=.38, rain=.4, spot=-2.35, lamp=1 - .4 * ss((t - late) / .3))
        f.bloom(.75, 172)
        if t < late:
            f.big(13, "DON'T REPLY", 410, 190, RED, delay=.1)
        else:
            f.big(13, 'WALK OUT', 410, 200, '#a8f0f4', delay=late - q[13][0] + .45)
    elif i == 14:
        cx, cy, z = f.track([(14, (-38, 68, 19)), ((14, .05), (-41.5, 67, 25))], 1.8)
        f.view(cx, cy, z)
        night(f)
        storm(f, False)
        inside(f, .5, guard=False)
        with f.world() as p:
            angler(p, t)
        f.bloom(.4, 205)
        f.big(14, 'SOME LOOK PERFECT', 380, 150, WHITE, delay=.3)
    else:
        u = ss(f.since(15) / (f.scene.total - q[15][0] - .22))
        f.view(mix(-41.5, 2, u), mix(67, 45.5, u) + 10 * math.sin(math.pi * u), math.exp(mix(math.log(25), math.log(9.7), u)))
        whole(f, guard=False)
        with f.world() as p:
            angler(p, t)
        f.bloom(mix(.4, .8, u), mix(205, 165, u))


def angler(p, t):
    """The same man, on the gallery, with better bait."""
    s_ = .8 * math.sin(t * 1.4)
    figure(p, -27.5, 61.5, 9.4, face=-1, arms=((-12, 18), (-30, 12)), hat='#0e1a1e', **MAN)
    tip = (-44, 85 + s_)
    p.line(curve([(-29.6, 67.6), (-34, 74.5), (-39, 81), tip], 8, False), '#2a130a', .55)
    p.line(curve([(-29.6, 67.6), (-34, 74.5), (-39, 81), tip], 8, False), '#e98a48', .26)
    x, y = -44 + 1.1 * math.sin(t * 1.4 + .6), 66 + s_
    p.line([tip, (x, y + 9.6)], '#e4f4ff', .12)
    p.lamp(x, y, 21, '#bfe4f4', .26)
    with p.at(x, y, 3.5 * math.sin(t * 1.4 + .3)):
        p.line(curve([(0, 9.6), (0, 7.2), (.2, 5.0), (1.5, 4.2), (2.3, 5.2), (2.1, 6.2)], 8, False), '#cfd8dc', .5)
        p.poly([(-9.6, -6), (9.6, -6), (9.6, 6), (-9.6, 6)], p.shade(0, 6, 0, -6, [(0, '#dfe8ec'), (1, '#b4c6ce')]), edge='#6d8792', ew=.2)
        p.line([(-9.6, 6), (0, -.8), (9.6, 6)], '#7f9aa6', .24)
        p.box(-9.6, -6, 9.6, -5.0, '#1f5f9a')
        p.disc(0, -.6, 2.5, '#1f5f9a', edge='#0f3b66', ew=.18)                 # a padlock, so it must be safe
        p.box(-1.15, -2.0, 1.15, -.35, '#ffffff', r=.2)
        p.line([(-.75, -.4)] + [(.75 * math.cos(u), .05 + .75 * math.sin(u)) for u in np.linspace(math.pi, 0, 12)] + [(.75, -.4)], '#ffffff', .34)
        u = (t * .55) % 1.6                                                    # a gleam runs over it
        if u < 1:
            with p.clip([(-9.6, -6), (9.6, -6), (9.6, 6), (-9.6, 6)]):
                p.poly([(-13 + 26 * u, -6), (-10.5 + 26 * u, -6), (-7 + 26 * u, 6), (-9.5 + 26 * u, 6)], '#ffffff', .60)
        p.line(curve([(1.5, 4.2), (2.3, 5.2), (2.1, 6.2)], 8, False), '#cfd8dc', .5)
        p.line([(2.1, 6.2), (1.5, 5.4)], '#cfd8dc', .32)


def chair(p, x, y):
    """Seen from the side, the back on the right."""
    for a, b in (((-1.5, 2.6), (-1.6, 0)), ((1.3, 2.6), (1.5, 0)), ((1.3, 2.6), (1.7, 6.2))):
        p.line([(x + a[0], y + a[1]), (x + b[0], y + b[1])], '#8a5a3a', .42)
    p.line([(x - 1.7, y + 2.6), (x + 1.5, y + 2.6)], '#b9632f', .6)


def cover(f):
    f.t = 1.3
    f.view(0, 47.2, 14.4, 1130)
    whole(f, density=0, hero=lambda p: human(p, 2, STAY[0], spot_of(STAY, 0)[1], 11.5, face=1, letter=True, top='#b9d4de', legs='#22323a', hair='#2a1a14', coat=True), lamp=1.4, rain=0)
    f.bloom(.8, 165)
    f.s.text('MADE TO', 540, 270, 215, WHITE, outline=.07, fit=1000)
    f.s.text('LOSE YOU', 540, 500, 235, (1, .70, .36), outline=.07, fit=1000)


def sound(m):
    m.score('tension')
    at, q = m.at, m.q
    m.fx(m.boom(2.4, 40), .02, .9)
    m.fx(m.rush(at(1) + .4, 250, 2600), 0, .5)
    m.fx(m.crack(), .42, .4)
    for k in range(int(at(14) * 2)):                                           # the flywheel never stops
        m.fx(m.knock(96), k * .5 + .1, .16, -.5)
    m.fx(m.whoosh(.6, 300, 3000, False), at(1) - .15, .6)
    m.fx(m.rush(.5, 1800, 7000), at(1) + .2, .4)
    for k in range(7):
        m.fx(m.bell(1.1, 880 * 2 ** ((0, 4, 7, 12, 16, 19, 24)[k] / 12)), at(1) + .75 + k * .07, .16, k * .15 - .5)
    m.fx(m.boom(1.6), split_at(q, 1) + .05, .6)
    for k in range(6):
        m.fx(m.knock(330 + 40 * (k % 3)), at(2) + .06 + k * .15, .28, (k % 3 - 1) * .5)
    m.fx(m.whoosh(.35, 700, 4000), at(2) + .85 * (q[2][1] - q[2][0]) - .45, .4, .4)
    go = split_at(q, 3) - .06
    m.fx(m.clank(170), go, .8)
    m.fx(m.whoosh(1.3, 200, 3600, False), go + .02, .8)
    m.fx(m.boom(2, 38), go + .05, .7)
    m.fx(m.rush(1.4, 300, 2400), at(4) + .1, .7)
    for k in range(16):
        m.fx(m.tick(900 + 60 * k), at(4) + .15 + k * .085, .2, k / 8 - 1)
    for k in range(int((q[5][1] - q[5][0]) * 11)):
        m.fx(m.tick(2300 if k % 3 else 1700), at(5) + k / 11, .22, -.2)
    m.fx(m.bell(1.2, 1046), at(5) + .25, .22, .3)
    m.fx(m.rush(q[6][1] - q[6][0] + .3, 200, 900), at(6), .4)
    for k in range(4):
        m.fx(m.knock(420 + 50 * (k % 2)), at(6) + .15 + k * .14, .22, -.3)
    late = split_at(q, 7)
    for k in range(5):
        m.fx(m.rush(.16, 1500, 6000), at(7) + .1 + k * .33, .3, k * .4 - .8)
    m.fx(m.bell(1.6, 1318), late + .25, .5)
    m.fx(m.clank(240), late + .27, .6)
    m.fx(m.boom(1.8, 36), late + .34, .7)
    m.fx(m.groan(1.8, 70, 95), at(8) + .05, .6)
    for k in range(9):
        m.fx(m.clank(300 + 22 * k), split_at(q, 8) + .2 + k * .1, .16, (k % 3 - 1) * .6)
    hit = at(9) + .55
    for k in range(4):
        m.fx(m.ping(88 - 3 * k, .7), hit + .15 * k, .4, k * .4 - .6)
        m.fx(m.whoosh(.35, 300, 2500, False), split_at(q, 9) + .05 + .2 * k, .5, k * .4 - .6)
        m.fx(m.knock(140), split_at(q, 9) + .05 + .2 * k, .5, k * .4 - .6)
    m.fx(m.boom(2.6, 32), at(10) + .05, .8)
    m.fx(m.heart(), at(10) + .5, .8)
    for k in range(5):
        m.fx(m.knock(110), at(11) + .1 + k * .22, .5, .6 - .1 * k)
    m.fx(m.groan(.6, 180, 150), at(11) + 1.15, .5, .2)
    m.fx(m.whoosh(.5, 500, 5000), at(12) - .12, .5)
    for k in range(3):
        m.fx(m.ping(79 + 5 * k, .9), at(12) + .25 + .35 * k, .3, k * .5 - .5)
    for k in range(6):
        m.fx(m.rush(.09, 2500, 8000), at(13) + .1 + k * .13, .3, .1)
    late = split_at(q, 13)
    m.fx(m.rush(.3, 1200, 8000), late - .1, .8)
    m.fx(m.whoosh(.7, 300, 3500, False), late + .5, .6)
    for k in range(12):
        m.fx(m.tick(1250), at(14) + .1 + k * .06, .22, -.4)
    m.fx(m.ping(91, 1.6), at(14) + .5, .3)
    m.fx(m.whoosh(max(.8, m.seconds - at(15)), 200, 4200), at(15), .7)
