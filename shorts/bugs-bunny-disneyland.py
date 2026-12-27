"""An amusement park at dusk, cut open like an ant farm: under it lies the archive of a childhood. Units: feet, the ground is y = 0."""
import functools
import math

import cv2
import numpy as np

from studio.cut import C, GOLD, H, W, WHITE, Art, Frame, cl, eo, mix, ss, tint
from studio.mind import curve, mix_hex

ID = 'bugs-bunny-disneyland'
TOPIC = 'Planted memories'
KIND = 'inside the trick'
OBJECT = 'an archive with a forged card'
TITLE = 'How a Fake Ad Slipped Into Childhood Memories'
ABOUT = ('People read an invented ad about shaking hands with Bugs Bunny at Disneyland, a park where he could never have been. Later, some of them remembered it. '
         'Most did not, and researchers still argue about the size of such effects: a 2025 re-analysis of a similar study found no completely false memory in it. '
         'None of this says that people who report abuse are wrong. The archive and its clerk are a picture, not anatomy.')
TAGS = ['Psychology', 'False Memory', 'Dark Psychology', 'Memory', 'Advertising', 'Elizabeth Loftus']
SOURCES = [
    ('120 people in four groups; 30% of those who read the fake ad, and 40% of those who also saw a cardboard rabbit, later said they remembered or knew they had met him', 'https://www.washington.edu/news/2001/06/11/i-tawt-i-taw-a-bunny-wabbit-at-disneyland-new-evidence-shows-false-memories-can-be-created/'),
    ('It could not have happened: the rabbit belongs to Warner Bros., not to Disney', 'https://www.washington.edu/news/2001/06/11/i-tawt-i-taw-a-bunny-wabbit-at-disneyland-new-evidence-shows-false-memories-can-be-created/'),
    ('A 2025 re-analysis argues that false memories are much harder to plant than often claimed', 'https://www.ucl.ac.uk/news/2025/jan/implanting-false-memories-much-harder-claimed-court'),
]
LINES = [
    ("You shook *Bugs Bunny's* hand|at Disneyland. *He was never there.*", None, .26),
    ("He's a *Warner Brothers* rabbit.|Wrong company. *Wrong park.*", None, .24),
    ('But in one study, people read|a *fake ad* about that handshake.', None, .26),
    ('Later, *thirty percent*|said they remembered him, or just *knew.*', None, .24),
    ('Add a *cardboard rabbit* to the room?|*Forty percent.*', None, .28),
    ("Most weren't fooled. Some were.|The reason is *downstairs.*", None, .22),
    ('Picture an *archive* under your childhood,|and one very tired *clerk.*', None, .24),
    ('He asks if a memory is *vivid.*|He forgets to ask *who sent it.*', None, .24),
    ('Then a *glossy ad* slides in|between your birthday and your first *bike.*', None, .16),
    ('And he stamps it: *real.*', None, .52),
    ('No hypnosis. No villain.|Just a page of *advertising.*', None, .30),
    ('When somebody *hands* you a memory,|ask for a photo, a message, *a date.*', None, .28),
    ('Otherwise, the clerk just reads you|*the card:*', None, .06),
]
ENDING = .16

PINK, CYAN, LILAC, YEL, CREAM = '#ff5fa8', '#4fe0ff', '#b98cff', '#ffd83d', '#fff0dc'
BRASS, NIGHT = '#e0a85c', '#1a0b33'


def when(q, i, word):
    """The second at which a word of line i is spoken, estimated from its place in the line."""
    text = LINES[i][0].replace('*', '').replace('|', ' ')
    a, b = q[i]
    return a + (b - a) * text.lower().index(word.lower()) / len(text)


def word(p, text, x, y, size, colour, a=1., align='c', turn=0., edge=None, ew=.1):
    """Lettering that belongs to the drawn world."""
    c = p.c
    c.save()
    c.translate(x, y)
    c.rotate(math.radians(turn))
    c.scale(1, -1)
    c.select_font_face('Anton', C.FONT_SLANT_NORMAL, C.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)
    w = c.text_extents(text)[4]
    c.move_to(-w / 2 if align == 'c' else 0, 0)
    c.text_path(text)
    if edge is not None:
        c.set_source_rgba(*rgb(edge), a)
        c.set_line_width(ew * size)
        c.set_line_join(C.LINE_JOIN_ROUND)
        c.stroke_preserve()
    c.set_source_rgba(*rgb(colour), a)
    c.fill()
    c.restore()


def rgb(c):
    return tuple(int(c[k:k + 2], 16) / 255 for k in (1, 3, 5)) if isinstance(c, str) else c[:3]


def light(p, pts, colour, wide, k=1.):
    """Light along an edge, soft towards the inside. Use inside a clip."""
    for w in np.linspace(wide, wide * .12, 12):
        p.line(pts, colour, w, .07 * k)
    p.line(pts, colour, wide * .08, .9 * k)


def sign(f, text, y, size, t0, t1, colour='#fff4dc', turn=-3., fit=950):
    """A fairground headline: thick painted letters, tilted like a board, popping up between two times."""
    t = f.t
    if f.clean or not t0 <= t < t1:
        return
    k = (t - t0) / .24
    a, s = ss(k * 2.2) if t0 > 0 else 1., 1 + .30 * (1 - eo(k)) * math.cos(min(1, k) * 5)
    a *= 1 - ss((t - t1 + .12) / .12)
    x, c = f.s, f.s.c
    size = min(size, size * fit / max(1, x.width(text, size)))
    c.save()
    c.translate(W / 2, y)
    c.rotate(math.radians(turn + .5 * math.sin(t * 2.3)))
    c.scale(s, s)
    c.push_group()
    x.font(size)
    w = c.text_extents(text)[4]
    c.set_line_join(C.LINE_JOIN_ROUND)
    for d in range(17, -1, -1):
        c.move_to(-w / 2 + d * .55, d * 1.05)
        c.text_path(text)
        c.set_source_rgba(*(rgb('#1a0633') if d > 13 else rgb('#a3176f') if d > 1 else rgb('#2a0a48')), 1)
        c.set_line_width(size * (.13 if d > 13 else .075))
        c.stroke()
    c.move_to(-w / 2, 0)
    c.text_path(text)
    g = C.LinearGradient(0, -size * .85, 0, 0)
    top = rgb(colour)
    g.add_color_stop_rgba(0, *[mix(v, 1, .55) for v in top], 1)
    g.add_color_stop_rgba(.55, *top, 1)
    g.add_color_stop_rgba(1, *[v * q for v, q in zip(top, (1, .80, .78))], 1)
    c.set_source(g)
    c.fill()
    c.pop_group_to_source()
    c.paint_with_alpha(a)
    c.restore()


# --- small things ------------------------------------------------------------------
def bulbs(p, a, b, sag, n, t, r=.12, seed=0, tones=(PINK, YEL, CYAN, CREAM), glow=1.):
    """A string of lights between two points."""
    pts = [(mix(a[0], b[0], u), mix(a[1], b[1], u) - 4 * sag * u * (1 - u)) for u in np.linspace(0, 1, n + 1)]
    p.line(pts, '#12071f', r * .35)
    for k, (x, y) in enumerate(pts[1:-1]):
        on = .55 + .45 * math.sin(t * 5 + k * 2.1 + seed)
        c = tones[(k + seed) % len(tones)]
        p.lamp(x, y - r, r * 6, rgb(c), .42 * on * glow)
        p.disc(x, y - r * 1.2, r, mix_hex(c, '#ffffff', .45 * on), squash=1.25)


def wheel(p, x, y, r, t, n=10, lit=0., k=1., cabins=True):
    """A ferris wheel. lit: how many of its cabins glow gold."""
    for s in (-1, 1):
        p.line([(x, y), (x + s * r * .52, y - r * 1.32)], '#2a1458', r * .055)
        p.line([(x, y), (x + s * r * .52, y - r * 1.32)], '#7d56c9', r * .018)
    p.line([(x - r * .30, y - r * .76), (x + r * .30, y - r * .76)], '#2a1458', r * .03)
    for q, w, c in ((1., .030, '#8a5fe0'), (.93, .014, '#5a3aa8'), (.52, .014, '#5a3aa8')):
        p.disc(x, y, r * q, None, edge=c, ew=r * w)
    for j in range(n * 2):
        u = t * .16 + math.pi * j / n
        p.line([(x + r * .08 * math.cos(u + .5), y + r * .08 * math.sin(u + .5)), (x + r * math.cos(u), y + r * math.sin(u))], '#6d49bf', r * .008)
        v = u + math.pi / n
        p.line([(x + r * .52 * math.cos(u), y + r * .52 * math.sin(u)), (x + r * .93 * math.cos(v), y + r * .93 * math.sin(v))], '#4a2f94', r * .007)
    for j in range(n * 6):
        u = t * .16 + math.pi * j / n / 3
        c = (PINK, CYAN, CREAM)[(j + int(t * 6)) % 3]
        on = .5 + .5 * math.sin(t * 7 - j * .55)
        p.lamp(x + r * math.cos(u), y + r * math.sin(u), r * .055, rgb(c), .5 * on * k)
        p.disc(x + r * math.cos(u), y + r * math.sin(u), r * .011, mix_hex(c, '#ffffff', .6 * on))
    p.disc(x, y, r * .10, '#ff5fa8', edge='#3a1458', ew=r * .02)
    p.disc(x, y, r * .05, CREAM)
    if not cabins:
        return
    for j in range(n):
        u = t * .16 + 2 * math.pi * j / n + math.pi / 2
        cx, cy, s = x + r * math.cos(u), y + r * math.sin(u), r * .115
        g = cl(lit - (j * 3 % n))
        sway = 5 * math.sin(t * 1.7 + j)
        with p.at(cx, cy, sway, s):
            if g:
                p.lamp(0, -1.1, 3.6, rgb(YEL), .75 * g)
            p.line([(0, 0), (0, -.4)], '#d9c4ff', .10)
            p.poly([(-.95, -.55), (.95, -.55), (.6, -.12), (-.6, -.12)], mix_hex(PINK if j % 2 else CYAN, YEL, g), edge='#2a1050', ew=.08)
            p.box(-.8, -1.42, .8, -.55, mix_hex('#2b1458', '#fff3b0', g))
            p.disc(0, -1.02, .20, mix_hex('#170a30', '#6b3a10', g))
            p.poly(curve([(-.36, -1.45), (-.30, -1.22), (.30, -1.22), (.36, -1.45)], 6), mix_hex('#170a30', '#6b3a10', g))
            if g > .5:
                p.line([(.2, -1.3), (.55, -.82 + .1 * math.sin(t * 11 + j))], '#6b3a10', .13)
            p.poly(curve([(-.95, -1.36), (.95, -1.36), (.7, -2.05), (-.7, -2.05)], 6), mix_hex(PINK if j % 2 else CYAN, YEL, g), edge='#2a1050', ew=.08)
            for q in (-.8, .8):
                p.line([(q, -1.4), (q, -.5)], '#d9c4ff', .08)


def tent(p, x, y, w, h, a=PINK, b=CREAM, n=8, dark=0.):
    a, b = mix_hex(a, '#241048', dark), mix_hex(b, '#241048', dark)
    p.box(x - w * .42, y, x + w * .42, y + h * .52, mix_hex('#4a1a5e', '#241048', dark))
    for k in range(n):
        u, v = -1 + 2 * k / n, -1 + 2 * (k + 1) / n
        c = a if k % 2 else b
        shade = .62 + .38 * (1 - abs(u + v) / 2) if k < n / 2 else .55 + .25 * (1 - abs(u + v) / 2)
        p.poly([(x + u * w * .42, y), (x + v * w * .42, y), (x + v * w * .42, y + h * .52), (x + u * w * .42, y + h * .52)], tint(c, shade * .72))
        p.poly([(x + u * w / 2, y + h * .5), (x + v * w / 2, y + h * .5), (x + v * w * .06, y + h * .92), (x + u * w * .06, y + h * .92)], tint(c, shade))
        p.disc(x + (u + v) * w / 4, y + h * .5, w / n / 2, tint(c, shade * .9))
    p.poly([(x - w * .10, y), (x + w * .10, y), (x + w * .03, y + h * .45), (x - w * .03, y + h * .45)], mix_hex('#ffb35a', '#241048', dark))
    p.line([(x, y + h * .9), (x, y + h * 1.1)], '#e6d2ff', w * .012)
    p.poly([(x, y + h * 1.1), (x + w * .10, y + h * 1.055), (x, y + h * 1.01)], mix_hex(CYAN, '#241048', dark))


def drawers(p, x0, y0, x1, y1, nx, ny, tone, seed, open_=.05, gap=.06):
    """A wall of card drawers, each with a label and a brass pull; a few stand open."""
    r = np.random.default_rng(seed)
    p.box(x0, y0, x1, y1, tint(tone, .22))
    w, h = (x1 - x0) / nx, (y1 - y0) / ny
    late = []
    for i in range(nx):
        for j in range(ny):
            c, x, y = tint(tone, .72 + .42 * r.random()), x0 + i * w, y0 + j * h
            if r.random() < open_:
                late.append((x, y, c))
                p.box(x + gap * w, y + gap * h, x + w - gap * w, y + h - gap * h, tint(tone, .10))
                continue
            front(p, x + gap * w, y + gap * h, w * (1 - 2 * gap), h * (1 - 2 * gap), c)
    for x, y, c in late:
        for k in range(5):
            p.box(x + w * (.12 + .02 * k), y + h * .3, x + w * (.86 - .02 * k), y + h * (1.02 - .06 * k), mix_hex('#cdb8e8', '#ffffff', k / 5))
        p.box(x - w * .02, y - h * .34, x + w * 1.02, y - h * .24, '#0a0416', .5)
        front(p, x - w * .01, y - h * .26, w * 1.02, h * .92, tuple(min(1, v * 1.22) for v in c))


def front(p, x, y, w, h, c):
    p.box(x, y, x + w, y + h, p.shade(0, y + h, 0, y, [(0, tuple(min(1, v * 1.28) for v in c)), (.12, c), (1, tuple(v * .66 for v in c))]), r=h * .08)
    p.box(x + w * .27, y + h * .52, x + w * .73, y + h * .82, '#f1e2ea', .92)
    p.line([(x + w * .34, y + h * .67), (x + w * .62, y + h * .67)], '#6d4a86', h * .04, .8)
    p.box(x + w * .37, y + h * .20, x + w * .63, y + h * .33, BRASS, r=h * .06)
    p.line([(x + w * .39, y + h * .31), (x + w * .61, y + h * .31)], '#fff0c8', h * .03, .9)


def tube(p, pts, w=.55):
    """A pneumatic tube of glass with brass collars."""
    p.line(pts, '#1a3560', w * 1.18, .85)
    p.line(pts, '#2f8fc0', w, .38)
    p.line([(x - w * .24, y + w * .16) for x, y in pts], '#c8f6ff', w * .12, .85)
    p.line([(x + w * .30, y - w * .20) for x, y in pts], '#7fdcff', w * .06, .6)
    for (a, b), (c, d) in zip(pts, pts[1:]):
        n = max(1, int(math.hypot(c - a, d - b) / 6))
        for k in range(n):
            u, turn = (k + .5) / n, math.degrees(math.atan2(d - b, c - a))
            with p.at(mix(a, c, u), mix(b, d, u), turn):
                p.box(-w * .22, -w * .66, w * .22, w * .66, p.shade(0, w * .6, 0, -w * .6, [(0, '#fff0c8'), (.3, BRASS), (1, '#6a3f1e')]))


def along(pts, u):
    """The point a share u of the way along a path, and its direction."""
    d = [math.hypot(c - a, e - b) for (a, b), (c, e) in zip(pts, pts[1:])]
    s = cl(u) * sum(d)
    for (a, b), (c, e), n in zip(pts, pts[1:], d):
        if s <= n:
            return mix(a, c, s / n), mix(b, e, s / n), math.degrees(math.atan2(e - b, c - a))
        s -= n
    (a, b), (c, e) = pts[-2:]
    return c, e, math.degrees(math.atan2(e - b, c - a))


def capsule(p, pts, u, w=.40, forged=False):
    x, y, turn = along(pts, u)
    with p.at(x, y, turn, w):
        if forged:
            p.lamp(0, 0, 4.5, rgb(YEL), .8)
        p.box(-1.1, -.42, 1.1, .42, YEL if forged else '#ff9ccb', r=.2)
        p.box(-1.25, -.5, -.8, .5, BRASS, r=.12)
        p.box(.8, -.5, 1.25, .5, BRASS, r=.12)
        p.line([(-.7, .22), (.7, .22)], '#ffffff', .1, .8)


# --- the handshake, the forged ad ---------------------------------------------------
def mitt(p, x, y, turn=0., s=1., grip=1., flip=1):
    """A plain white costume hand that points to +x. grip 0: fingers spread to wave."""
    with p.at(x, y, turn, s, sx=s * flip):
        for tone, grow in (('#7a6bb8', .05), ('#ffffff', 0.)):
            p.poly(curve([(-.42, -.24 - grow), (-.08, -.33 - grow), (.26, -.30 - grow), (.34 + grow, 0), (.26, .30 + grow), (-.08, .32 + grow), (-.42, .24 + grow)], 8), tone)
            for k, (yy, n) in enumerate(((.21, .60), (.07, .68), (-.07, .66), (-.21, .55))):
                fan = (1 - grip) * (1.5 - k) * 17
                q = math.radians(fan - 8 * grip)
                p.line([(.18, yy), (.18 + (n - .18) * math.cos(q), yy + (n - .18) * math.sin(q))], tone, .150 + 2 * grow)
            p.line([(-.04, .24), (mix(-.02, .14, grip), .50), (mix(.02, .34, grip), mix(.72, .50, grip))], tone, .17 + 2 * grow)
        for yy in (.14, 0, -.14):
            p.line([(.20, yy), (.42, yy + .02)], '#b7a9e6', .022)
        p.poly(curve([(-.42, -.22), (0, -.31), (.26, -.29), (.30, -.20), (0, -.20), (-.42, -.12)], 6), '#cfc4f2')
        p.box(-.60, -.31, -.36, .31, p.shade(0, .3, 0, -.3, [(0, '#ff9ccb'), (1, '#c93a86')]), r=.09)
        p.disc(-.48, .0, .055, CREAM)


def handshake(p, x, y, s, sleeve='#3ab7dd', skin='#e9b493'):
    """A small hand in a big glove; the same emblem on every copy of the ad."""
    with p.at(x, y, 0, s):
        p.line([(1.5, .02), (.95, 0)], '#7b3fd0', .62, round_=False)
        p.line([(-1.5, -.16), (-.75, -.08)], sleeve, .48, round_=False)
        p.line([(-.82, -.08), (-.05, 0)], tint(skin, .8), .40)
        p.line([(-.82, -.05), (-.05, .02)], skin, .34)
        mitt(p, .28, .0, 0, 1.05, 1, -1)
        p.line([(-.42, .10), (-.18, .28), (.02, .27)], tint(skin, .8), .15)
        p.line([(-.42, .11), (-.18, .29), (.02, .28)], skin, .115)


def paint_page(p):
    """The invented ad, 60 by 80."""
    p.box(0, 0, 60, 80, '#fffbe8')
    q = [(3, 13), (57, 13), (57, 77), (3, 77)]
    p.poly(q, '#ffc81f')
    with p.clip(q):
        for k in range(24):
            a, b = 2 * math.pi * k / 24, 2 * math.pi * (k + .5) / 24
            p.poly([(30, 39), (30 + 80 * math.cos(a), 39 + 80 * math.sin(a)), (30 + 80 * math.cos(b), 39 + 80 * math.sin(b))], '#ffe566')
        for k, (x, y, r_) in enumerate(((9, 54, 1.7), (52, 55, 2.1), (8, 27, 1.9), (53, 22, 1.5), (47, 60, 1.1), (14, 20, 1.2))):
            star(p, x, y, r_ * 1.6, '#ffffff')
        p.disc(30, 38, 20, '#ff5fa8', edge='#fffbe8', ew=1.4)
        p.disc(30, 38, 17.4, p.shade(0, 56, 0, 20, [(0, '#8d4be0'), (1, '#4a1a94')]))
    with p.clip([(30 + 17.4 * math.cos(u), 38 + 17.4 * math.sin(u)) for u in np.linspace(0, 2 * math.pi, 50)]):
        p.lamp(30, 38, 18, (1, .8, .5), .6)
        handshake(p, 30, 38, 12.2)
    word(p, 'REMEMBER THE DAY', 30, 68.8, 7.3, '#c0156e')
    word(p, 'YOU SHOOK HIS HAND?', 30, 61.0, 6.2, '#4a1a94')
    p.box(3, 3, 57, 13, '#c0156e')
    word(p, 'VISIT THE PARK TODAY', 30, 5.6, 6.0, '#fffbe8')
    p.poly([(0, 0), (60, 0), (60, 80), (0, 80)], None, edge='#e8d9b0', ew=.6)


def star(p, x, y, r, c, a=1.):
    p.poly([(x + (r if k % 2 == 0 else r * .42) * math.sin(math.pi * k / 5), y + (r if k % 2 == 0 else r * .42) * math.cos(math.pi * k / 5)) for k in range(10)], c, a)


@functools.lru_cache(None)
def page():
    return Art(-1, -1, 61, 81, 14, paint_page)


def sheen(p, t, x0=0., y0=0., x1=60., y1=80., speed=.45):
    """The light that slides over glossy paper."""
    with p.clip([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]):
        w, u = x1 - x0, (t * speed) % 1.6 - .3
        x = x0 + u * w * 1.3
        for d, a in ((0, .34), (.16, .16)):
            p.poly([(x + d * w, y0), (x + d * w + w * .13, y0), (x + d * w + w * .43, y1), (x + d * w + w * .30, y1)], '#ffffff', a)


# --- the street where it never happened (S1, S2, S11) --------------------------------
GATE = 14.2


@functools.lru_cache(None)
def backdrop():
    """Far park, 0..40 wide, painted soft and hazy."""
    def paint(p):
        r = np.random.default_rng(4)
        for x, w, h, a in ((3, 7, 5.4, '#8c3aa0'), (35, 8, 6.2, '#7a3aa8'), (22, 6.4, 4.8, '#a8449c'), (12, 5, 4.2, '#6a3aa8')):
            tent(p, x, 0, w, h, a, '#e0a0d0', 8, .46)
        pts = [(x, 2.2 + 3.2 * math.sin(x * .42) ** 2 + 1.6 * math.sin(x * .19 + 1)) for x in np.linspace(-2, 42, 120)]         # roller coaster
        for x, y in pts[::3]:
            p.line([(x, 0), (x, y)], '#4a2486', .07)
        for a, b in zip(pts[::3], pts[3::3]):
            p.line([(a[0], a[1] * .4), (b[0], b[1] * .8)], '#4a2486', .05)
        p.line(pts, '#3a1a70', .26)
        p.line([(x, y + .08) for x, y in pts], '#ff8fc4', .07)
        for k in range(60):
            x, y = 40 * r.random(), .3 + 2.6 * r.random() ** 2
            c = (PINK, CYAN, CREAM, '#ffb35a')[k % 4]
            p.lamp(x, y, .6, rgb(c), .55)
            p.disc(x, y, .07, c)
    return Art(-2, -.2, 42, 9, 46, paint)


TOYS = 7


def soil(p, x0, y0, x1, y1, seed, s=1., top='#4b2163', low='#170a2c'):
    """Earth in section: layers, stones, roots, and small things a child has lost."""
    r = np.random.default_rng(seed)
    p.box(x0, y0, x1, y1, p.shade(0, y1, 0, y0, [(0, top), (.35, '#331549'), (1, low)]))
    for k in range(5):
        y = y1 - (y1 - y0) * (.18 + .17 * k)
        p.poly([(x0, y)] + [(x, y + s * .18 * math.sin(x * .9 / s + k * 2) + s * .1 * math.sin(x * 2.3 / s + k)) for x in np.linspace(x0, x1, 90)] + [(x1, y), (x1, y - s * .16), (x0, y - s * .16)],
               ('#5f2c78', '#241038', '#52256c', '#1d0c30', '#40195a')[k], .55)
    for _ in range(int((x1 - x0) * (y1 - y0) * 1.1 / s ** 2)):
        x, y, q = x0 + (x1 - x0) * r.random(), y0 + (y1 - y0) * r.random(), s * (.03 + .13 * r.random() ** 3)
        c = ('#6d3d86', '#8a5a9c', '#3a1a52', '#54306e')[r.integers(4)]
        p.disc(x, y, q, c, .8, squash=.7)
        p.disc(x - q * .25, y + q * .2, q * .45, '#b58acb', .35, squash=.6)


def toy(p, k, x, y, s, turn=0.):
    with p.at(x, y, turn, s):
        if k == 0:                                         # a marble
            p.disc(0, 0, .5, p.shade(-.4, .4, .4, -.4, [(0, '#c8fbff'), (.5, '#36b6e0'), (1, '#1a4a90')]))
            p.line(curve([(-.3, -.1), (0, .15), (.3, -.05)], 6, False), PINK, .12)
        elif k == 1:                                       # a toy car
            p.poly(curve([(-.9, -.1), (-.8, .2), (-.4, .25), (-.2, .55), (.3, .55), (.5, .25), (.9, .15), (.9, -.12)], 6), PINK)
            p.poly([(-.14, .28), (-.06, .46), (.22, .46), (.36, .28)], '#c8fbff')
            for q in (-.5, .5):
                p.disc(q, -.16, .22, '#1a0b33', edge='#d9c4ff', ew=.06)
        elif k == 2:                                       # an old key
            p.disc(-.5, 0, .28, None, edge=BRASS, ew=.13)
            p.line([(-.22, 0), (.8, 0)], BRASS, .13)
            p.line([(.55, 0), (.55, -.25)], BRASS, .12)
            p.line([(.76, 0), (.76, -.2)], BRASS, .12)
        elif k == 3:                                       # a park ticket
            p.box(-.8, -.35, .8, .35, '#ffc7e0', r=.06)
            p.line([(.35, -.35), (.35, .35)], '#a84a86', .04, dash=[.08, .08])
            star(p, -.25, 0, .22, '#c0156e')
        elif k == 4:                                       # a small shoe
            p.poly(curve([(-.7, -.25), (-.7, .4), (-.35, .42), (-.1, .1), (.6, .02), (.8, -.2), (.7, -.3)], 6), CYAN)
            p.line([(-.72, -.3), (.8, -.3)], CREAM, .12)
        elif k == 5:                                       # a spinning top
            p.poly([(0, -.7), (.6, .1), (-.6, .1)], LILAC)
            p.box(-.6, .1, .6, .25, '#ff9ccb')
            p.line([(0, .25), (0, .7)], CREAM, .12)
        else:                                              # a button
            p.disc(0, 0, .5, '#8fe8ff', edge='#2a6a9a', ew=.08)
            for q in ((-.13, -.13), (.13, -.13), (-.13, .13), (.13, .13)):
                p.disc(*q, .07, '#1a0b33')


@functools.lru_cache(None)
def street():
    """The pavement in section with the roof of the archive under it, feet."""
    def paint(p):
        soil(p, -7, -2.75, 24, -.16, 8, .9)
        r = np.random.default_rng(2)
        for x in np.arange(-6.5, 24, 1.9):                                         # roots
            a = x + r.random()
            pts = [(a, -.1)]
            for k in range(6):
                pts.append((pts[-1][0] + r.normal() * .22, pts[-1][1] - .12 - .14 * r.random()))
            p.line(curve(pts, 5, False), '#8a5a7c', .045, .8)
        for n, (k, x, y, s, a) in enumerate(((3, -2.7, -.72, .42, 14), (0, 3.3, -.70, .34, 0), (1, .5, -.86, .44, -8), (4, 9.4, -.8, .42, 12), (2, 11.8, -.75, .42, -20), (5, 15.4, -.82, .42, 25), (6, 18.6, -.7, .34, 0), (3, 20.6, -.8, .42, -9))):
            toy(p, k, x, y, s, a)
        p.box(-7, -.17, 24, 0, p.shade(0, 0, 0, -.17, [(0, '#f0a8d8'), (.3, '#a85ab8'), (1, '#5a2a7a')]))
        for x in np.arange(-7, 24, .8):
            p.line([(x, 0), (x, -.17)], '#4a1f66', .02)
        p.box(-7, -3.05, 24, -2.62, p.shade(0, -2.62, 0, -3.05, [(0, '#c9a0e8'), (.25, '#7a4fb0'), (1, '#3a1f66')]))     # roof of the archive
        for x in np.arange(-6.6, 24, .62):
            p.disc(x, -2.83, .045, '#e8d2ff')
        for n, x in enumerate(np.arange(-7, 24, 4.4)):
            tone = ('#d9559a', '#3f9fce', '#8a5ae0')[n % 3]
            drawers(p, x + .16, -8, x + 4.24, -3.05, 6, 9, tone, n + 3, .06)
            p.box(x - .16, -8, x + .16, -3.05, p.shade(x - .16, 0, x + .16, 0, [(0, '#3a1f66'), (.4, '#b48ae0'), (1, '#2a124a')]))
            p.lamp(x + 2.2, -3.2, 2.6, (1, .86, .62), .55)
            p.disc(x + 2.2, -3.16, .10, CREAM)
    return Art(-7, -8, 24, .02, 112, paint, grain=.03)


def kid(p, x, y, h, reach=0., t=0., balloon=True, up=0.):
    """A child in profile, faceless. reach: the arm is held out to shake a hand; up: the arm waves."""
    skin, shirt, dark = '#eeb795', '#2fb4dc', '#1b6f9c'
    if balloon:
        q = (x - .34 * h + .02 * h * math.sin(t * 1.5), y + 1.52 * h + .012 * h * math.sin(t * 2.1))
        p.line(curve([(x - .20 * h, y + .52 * h), (x - .24 * h, y + .9 * h), (q[0], q[1] - .20 * h)], 8, False), '#f6e3ff', .007 * h)
        p.disc(q[0], q[1], .17 * h, p.shade(q[0] - .1 * h, q[1] + .1 * h, q[0] + .1 * h, q[1] - .15 * h, [(0, '#ffb3d6'), (.4, '#ff5fa8'), (1, '#a81f72')]), squash=1.18)
        p.poly([(q[0] - .02 * h, q[1] - .23 * h), (q[0] + .02 * h, q[1] - .23 * h), (q[0], q[1] - .19 * h)], '#c93a86')
        p.disc(q[0] - .06 * h, q[1] + .08 * h, .035 * h, '#ffffff', .75, squash=1.5)
    with p.at(x, y, 0, h):
        p.line([(-.02, .56), (-.15, .50), (-.20, .53)], dark, .072)                     # far arm with the string
        p.disc(-.205, .535, .038, tint(skin, .85))
        for s, k in ((-1, .82), (1, 1.)):
            p.line([(.035 * s, .30), (.055 * s, .05)], tint(skin, k), .075)
            p.line([(.055 * s, .10), (.055 * s, .05)], tint('#ffffff', k), .078)
            p.poly(curve([(.055 * s - .05, .0), (.055 * s - .05, .075), (.055 * s + .03, .075), (.055 * s + .12, .03), (.055 * s + .11, 0)], 6), tint('#ff5fa8', k))
        p.poly(curve([(-.115, .46), (.115, .46), (.13, .27), (.01, .255), (-.125, .27)], 6), '#5a35b8')
        body = curve([(-.10, .70), (.07, .70), (.125, .60), (.125, .44), (-.125, .44), (-.13, .60)], 8)
        p.poly(body, shirt)
        with p.clip(body):
            for yy in (.47, .54, .61, .68):
                p.box(-.2, yy, .2, yy + .028, CREAM)
            light(p, [(-.14, .42), (-.135, .60), (-.10, .72)], PINK, .06)
            p.box(.03, .4, .2, .8, '#0c2a5a', .16)
        p.poly(curve([(-.20, .66), (-.10, .70), (-.09, .47), (-.20, .46)], 7), '#ffb35a', edge='#a8562a', ew=.008)       # satchel
        p.line([(-.13, .69), (.05, .69)], '#a8562a', .02)
        p.box(-.035, .68, .035, .76, tint(skin, .8))
        p.disc(.012, .855, .125, skin, squash=1.05)                                      # head, then hair and cap
        p.disc(.135, .845, .022, skin)
        p.poly(curve([(-.128, .80), (-.13, .90), (-.06, .985), (.05, .985), (.10, .94), (.02, .93), (-.03, .86), (-.05, .76)], 8), '#5a2a44')
        p.poly(curve([(-.125, .90), (-.09, .98), (.0, 1.02), (.09, .985), (.122, .915), (0, .925)], 8), '#ff5fa8')
        p.line([(.08, .925), (.215, .915)], '#c93a86', .028)
        p.disc(-.03, .845, .026, tint(skin, .86))
        a = math.radians(mix(-74, 6, reach) + up * 100)
        ex, ey = .02 + .17 * math.cos(a), .645 + .17 * math.sin(a)
        b = a + math.radians(10 + 22 * up)
        hx, hy = ex + .17 * math.cos(b), ey + .17 * math.sin(b)
        p.line([(.02, .645), (ex, ey)], dark, .094)
        p.line([(.02, .65), (ex, ey)], shirt, .080)
        p.line([(ex, ey), (hx, hy)], skin, .056)
        p.disc(hx + .015 * math.cos(b), hy + .015 * math.sin(b), .040, skin)


def suit(p):
    """The park's mascot from behind: a big plush costume with a zip. Nobody in particular. Height 1, feet at 0."""
    for s in (-1, 1):
        p.line([(.09 * s, .22), (.10 * s, .06)], '#c98ae0', .13)
        p.poly(curve([(.10 * s - .10, 0), (.10 * s - .10, .06), (.10 * s, .09), (.10 * s + .10, .06), (.10 * s + .10, 0)], 8), '#8a4ab0')
    coat = curve([(-.13, .56), (.13, .56), (.21, .44), (.225, .28), (.20, .13), (.03, .15), (0, .24), (-.03, .15), (-.20, .13), (-.225, .28), (-.21, .44)], 10)
    p.poly(coat, p.shade(-.2, 0, .2, 0, [(0, '#2a7fc0'), (.5, '#39b8dd'), (1, '#1f5f9c')]))
    with p.clip(coat):
        light(p, [(-.225, .1), (-.225, .30), (-.21, .45), (-.13, .57)], PINK, .08)
        light(p, [(.21, .1), (.232, .30), (.215, .46), (.13, .58)], '#c8fbff', .05)
        p.line([(0, .56), (0, .2)], '#1a4a80', .010)
        for yy in (.30, .37):
            p.line([(-.24, yy + .012), (.24, yy + .012)], '#ff9ccb', .020)
    for s in (-1, 1):                                                                   # shoulder pads
        p.poly(curve([(.10 * s, .56), (.17 * s, .57), (.235 * s, .50), (.215 * s, .455), (.13 * s, .50)], 8), '#ff5fa8')
        for k in range(5):
            p.line([(s * (.165 + .017 * k), .472 - .004 * k), (s * (.170 + .017 * k), .435)], BRASS, .010)
    p.line([(.19, .50), (.285, .60), (.275, .735)], '#2a7fc0', .092)                    # the arm that waves
    p.line([(-.19, .50), (-.27, .44), (-.36, .452)], '#2a7fc0', .092)                    # the arm that shakes
    p.line([(-.19, .515), (-.27, .455), (-.35, .467)], '#58cdf0', .025)
    b = curve([(-.19, .68), (-.175, .80), (-.09, .875), (.09, .875), (.175, .80), (.19, .68), (.12, .565), (-.12, .565)], 12)
    p.poly(b, p.shade(-.2, .8, .2, .6, [(0, '#ffc7e6'), (.5, '#e79ad6'), (1, '#9a5ac8')]))
    with p.clip(b):
        light(p, b[:60], '#fff0fa', .05, .8)
        r = np.random.default_rng(5)
        for x, y, q in r.random((420, 3)):                                              # plush
            x, y = -.2 + .4 * x, .56 + .33 * y
            p.line([(x, y), (x + .010 * (q - .5), y - .016)], '#fff0fa' if q > .6 else '#a862b8', .0035, .55)
    p.line(curve([(0, .872), (.006, .76), (0, .62), (0, .56)], 8, False), '#7a3a9a', .012)          # the zip
    for yy in np.arange(.575, .86, .016):
        p.line([(-.008, yy), (.010, yy)], '#f0dcff', .0045)
    p.box(-.009, .60, .013, .645, BRASS, r=.005)
    p.poly(curve([(-.10, .855), (.10, .855), (.115, .985), (-.115, .985)], 5), '#5a35b8')           # a bandsman's hat
    p.box(-.108, .862, .108, .885, BRASS)
    p.poly(curve([(-.115, .975), (.115, .975), (.115, .995), (-.115, .995)], 5), '#8a5ae0')
    p.poly(curve([(0, .97), (.05, 1.06), (.02, 1.15), (-.045, 1.10), (-.035, 1.02)], 8), '#ff5fa8')


GONE = [(-.13, .08), (-.225, .14), (-.225, .30), (-.20, .42), (-.33, .42), (-.33, .50), (-.24, .52), (-.19, .62), (-.19, .74), (-.12, .85), (-.115, .99), (.115, .99), (.12, .85), (.19, .74), (.2, .66),
        (.25, .74), (.32, .73), (.33, .60), (.24, .48), (.225, .30), (.225, .14), (.13, .08)]


@functools.lru_cache(None)
def costume():
    return Art(-.45, -.01, .45, 1.17, 760, suit)


def dusk(f, k=0.):
    """k 0: the warm dusk, 1: closing time."""
    s = lambda a, b: mix_hex(a, b, k)
    cy, z = f.cy, 115 / f.z
    f.sky([(cy - 9 * z, s('#ff9ac0', '#1b3a6a')), (cy - 1.2 * z, s('#ffa0b8', '#2a4a8a')), (cy + .8 * z, s('#e55fae', '#2f3a86')), (cy + 3.6 * z, s('#7a35a8', '#1c1a56')), (cy + 6.2 * z, s('#2c1668', '#0c0a2a')), (cy + 9 * z, '#0c0a2a')], .75)


def far(f, k=0., lit=True):
    """The distant park, sliding slower than the street."""
    with f.world() as p:
        x = f.cx * .72
        p.lamp(x + 1, 1.5, 7, (1, .62, .72) if k < .5 else (.3, .55, 1), .45)
        wheel(p, x + 1.2, 4.55, 3.15, f.t, k=1 - .75 * k)
    f.art(backdrop(), f.cx * .60 - 8.4, .0, scale=.42, tone=None if k < .02 else (1 - .45 * k, 1 - .35 * k, 1 - .05 * k))
    if k:
        f.veil('#0a1440', .22 * k)


MX, MH = 1.72, 5.35


def lane(f, here=1., fall=None, night=0., child=True):
    """The street. here: the mascot is solid (1) or only a dotted gap (0); fall: seconds since its glove dropped."""
    t = f.t
    with f.world() as p:
        for x in (-4.6, 5.6, 9.4, 19.2):                                                  # lamp posts with strings of light
            p.line([(x, 0), (x, 7.4)], '#2a1050', .16)
            p.line([(x - .04, 0), (x - .04, 7.4)], '#a86ad8', .04)
            p.disc(x, 7.45, .17, CREAM)
            p.lamp(x, 7.45, 1.6, (1, .8, .7), .5 * (1 - .5 * night))
        for a, b in ((-4.6, 5.6), (5.6, 9.4), (9.4, 19.2)):
            bulbs(p, (a, 7.35), (b, 7.35), .9 if b - a > 5 else .4, int((b - a) * 2.2), t, .075, int(a) % 3, glow=1 - .6 * night)
            bulbs(p, (a, 5.9), (b, 6.3), .8 if b - a > 5 else .3, int((b - a) * 1.8), t, .06, int(a + 1) % 3, glow=1 - .6 * night)
    f.art(street(), tone=None if not night else (1 - .5 * night, 1 - .42 * night, 1 - .1 * night))
    with f.world() as p:
        p.disc(-1.5, .02, 1.1, '#3a0f4a', .4, squash=.07)
        if here > 0 or fall is not None:
            p.disc(MX, .02, 1.5, '#3a0f4a', .4 * max(here, .25), squash=.07)
    if here > 0:
        f.art(costume(), MX, 0, turn=1.2 * math.sin(t * 3.1), scale=MH, a=here)
        with f.world() as p:
            mitt(p, MX + .275 * MH, .79 * MH, 82 + 16 * math.sin(t * 8), .92, 0) if here > .5 else None
    if here < 1 and fall is not None:
        with f.world() as p:
            pts = curve([(MX + x * MH, y * MH) for x, y in GONE], 7)
            a = (1 - here) * (.75 + .25 * math.sin(t * 6))
            p.poly(pts, '#c8fbff', .10 * (1 - here))
            p.line(pts + pts[:1], '#ffffff', .055, a, dash=[.17, .14])
    shake = .055 * math.sin(t * 9)
    if child:
        with f.world() as p:
            kid(p, -1.86, 0, 4.0, 1., t)
    with f.world() as p:
        hx, hy = MX - .405 * MH, .463 * MH
        if fall is None:
            mitt(p, hx, hy + shake, 0, .98, 1, -1)
            p.line([(hx - .36, hy + .10 + shake), (hx - .16, hy + .27 + shake), (hx + .02, hy + .25 + shake)], '#eeb795', .115)
        else:
            u = fall / .55
            y = hy - 2.3 * min(1, u) ** 2 if u < 1 else hy - 2.3 + .22 * abs(math.sin((fall - .55) * 9)) * math.exp(-(fall - .55) * 4)
            mitt(p, hx + .5 * min(1, u), max(.33, y), 70 * min(1, u) + 18 * (u > 1), .98, 1, -1)


def gate(f):
    """The entrance: an arch of bulbs, a turnstile, a red light."""
    t, no = f.t, f.t > when(f.q, 1, 'Wrong company')
    wrong = f.t > when(f.q, 1, 'Wrong park')
    with f.world() as p:
        for x in (GATE - 3.7, GATE + 3.7):                                               # pillars
            p.box(x - .5, 0, x + .5, 6.4, p.shade(x - .5, 0, x + .5, 0, [(0, '#ff8fc4'), (.35, '#d9559a'), (1, '#6a2070')]), edge='#3a1050', ew=.05)
            for k in range(8):
                p.poly([(x - .5, .3 + k * .8), (x + .5, .7 + k * .8), (x + .5, 1.05 + k * .8), (x - .5, .65 + k * .8)], CREAM, .85)
            p.box(x - .62, 0, x + .62, .35, '#5a2a86')
            p.box(x - .62, 6.3, x + .62, 6.62, '#5a2a86')
            p.disc(x, 7.0, .42, p.shade(x - .3, 7.3, x + .3, 6.7, [(0, '#c8fbff'), (1, '#2a86c0')]))
            p.lamp(x, 7.0, 1.7, (.4, .9, 1), .45)
        board = [(GATE - 3.6, 5.0), (GATE + 3.6, 5.0), (GATE + 3.6, 6.5)] + [(GATE + 3.6 * math.cos(u), 6.5 + 1.15 * math.sin(u)) for u in np.linspace(0, math.pi, 24)] + [(GATE - 3.6, 6.5)]
        p.poly(board, p.shade(0, 7.6, 0, 5, [(0, '#5a2a9c'), (1, '#2a1050')]), edge=BRASS, ew=.10)
        n = 40
        for k in range(n):
            u = k / n
            x, y, _ = along(board + board[:1], u)
            on = (k + int(t * 10)) % 4 < 2
            c = '#ff6a5a' if no else CREAM
            p.lamp(x, y, .42, rgb(c), .55 * on)
            p.disc(x, y, .085, c if on else '#7a4a5a')
        flick = 1. if wrong and (f.t - when(f.q, 1, 'Wrong park') > .3 or int(t * 24) % 2) else 0.
        word(p, 'WELCOME' if not wrong else 'WRONG PARK', GATE, 5.42, 1.45 if not wrong else 1.42, mix_hex('#b98cff', '#ff5a4a', flick) if wrong else '#ffd6ec', edge='#1a0b33', ew=.10)
        if flick:
            p.lamp(GATE, 6, 3.6, (1, .25, .2), .5)
        p.box(GATE - 3.2, 0, GATE + 3.2, 4.95, '#2a1050', .30)                             # shade under the arch
        post = GATE + 1.15                                                                # turnstile
        p.box(post - .42, 0, post + .42, 2.55, p.shade(post - .4, 0, post + .4, 0, [(0, '#e8d8ff'), (.4, '#9a7ad0'), (1, '#4a2a86')]), edge='#2a1050', ew=.04, r=.12)
        p.box(post - .5, 2.45, post + .5, 2.72, BRASS, r=.08)
        p.box(post - .26, 1.55, post + .22, 1.68, '#120620')
        lamp_ = '#ff3a3a' if no else '#4affc0'
        p.lamp(post, 3.0, 1.5 + .4 * math.sin(t * 14) * no, rgb(lamp_), .9)
        p.disc(post, 2.98, .24, lamp_, edge='#2a1050', ew=.04)
        kick = 7 * math.sin(t * 38) * math.exp(-(t - when(f.q, 1, 'Wrong company')) * 7) if no else 0
        for a in (180, 128, 232):
            u = math.radians(a + kick)
            p.line([(post - .40, 1.9), (post - .40 + 1.5 * math.cos(u), 1.9 + 1.5 * math.sin(u))], '#4a2a86', .20)
            p.line([(post - .40, 1.92), (post - .40 + 1.5 * math.cos(u), 1.92 + 1.5 * math.sin(u))], '#f0e2ff', .10)
        p.disc(post - .42, 1.9, .24, BRASS, edge='#4a2a14', ew=.04)
        push = ss((t - f.q[1][0] - .32) / .40) - .55 * ss((t - when(f.q, 1, 'Wrong company')) / .25)                  # the glove offers a ticket
        gx = mix(GATE - 7.5, GATE - 1.35, push)
        gy = 3.25 + .05 * math.sin(t * 5)
        p.line([(gx - 9, gy - 1.5), (gx - .55, gy - .06)], '#1f5f9c', .52, round_=False)
        p.line([(gx - 9, gy - 1.32), (gx - .55, gy + .12)], '#58cdf0', .10, round_=False)
        with p.at(gx + .62, gy + .46, 12):
            p.box(-.2, -.42, 1.75, .42, '#fff4d8', edge='#a8622a', ew=.03, r=.05)
            p.box(-.1, -.34, 1.38, .34, None, edge='#c93a86', ew=.03)
            word(p, 'WARNER BROS.', .64, -.02, .27, '#4a1a94')
            word(p, 'ADMIT ONE', .64, -.26, .17, '#c0156e')
            p.line([(1.48, -.42), (1.48, .42)], '#a8622a', .025, dash=[.06, .05])
        mitt(p, gx, gy, 10, 1.0, 1)


# --- the page in people's hands ------------------------------------------------------
def readers(f):
    """Rows of people on benches with the same glossy page; units of the page."""
    t = f.t
    f.view(30, 38, mix(11.0, 11.7, ss(f.since(2) / 3.2)), 840)
    f.sky([(-45, '#14082a'), (0, '#3a1a6a'), (40, '#8a3a94'), (75, '#4a2484'), (110, '#0c0a2a')])
    r = np.random.default_rng(6)
    with f.world() as p:
        for a, b, c in r.random((46, 3)):                                                  # lights far out of focus
            q = (PINK, CYAN, '#ffb35a', LILAC)[int(c * 4)]
            p.disc(-12 + 84 * a + math.sin(t + 9 * b), 46 + 56 * b, 1.4 + 2.6 * c, q, .16 + .12 * math.sin(t * 2 + 20 * a))
        for row, (y, s, k) in enumerate(((58, 15, .30), (47, 19, .16), (33, 25, 0))):
            n = 7 - row
            for i in range(n):
                x = 30 + (i - (n - 1) / 2) * s * .92 + 2.5 * math.sin(row * 2 + i)
                d = mix_hex(('#7a3ac0', '#2a6ab0', '#b03a86')[(i + row) % 3], '#5a2a7c', k + .2)
                hd = mix_hex(('#e9b493', '#a86a52', '#f3cdb0', '#7a4a44')[(i * 3 + row) % 4], '#5a2a7c', k)
                nod = .02 * math.sin(t * 1.3 + i * 2 + row)
                with p.at(x, y, 0, s):
                    p.poly(curve([(-.36, -.9), (-.33, -.10), (-.10, .04), (.10, .04), (.33, -.10), (.36, -.9)], 7), d)
                    p.box(-.06, 0, .06, .14, tint_rgb(hd, .8))
                    p.disc(0, .24 + nod, .15, hd, squash=1.15)
                    p.poly(curve([(-.165, .20 + nod), (-.15, .38 + nod), (0, .44 + nod), (.15, .38 + nod), (.165, .20 + nod), (.10, .31 + nod), (-.10, .31 + nod)], 8), mix_hex(('#2a1030', '#5a2a44', '#c98a4a')[(i + 2 * row) % 3], '#5a2a7c', k))
                    p.lamp(0, -.08, .42, rgb(YEL), .45)
                    p.poly([(-.17, -.32), (.17, -.32), (.19, -.02), (-.19, -.02)], mix_hex('#ffd83d', '#a86a9a', k * .6))
                    p.disc(0, -.18, .07, '#c0156e')
            p.box(-14, y - s * .62, 74, y - s * .52, mix_hex('#c98ae0', '#5a2a7c', k), .9)
    turn = 1.6 * math.sin(t * 1.4)
    with f.world() as p:                                                                       # the lap of the one who reads
        p.box(-30, -62, 90, -8, p.shade(0, -8, 0, -62, [(0, '#5a2a86'), (1, '#1c0c3a')]))
        for k in range(9):
            p.line([(30 + (k - 4) * 9, -8), (30 + (k - 4) * 26, -62)], '#7a45a8', .5, .7)
        for k in range(5):
            p.line([(-30, -11 - k * k * 2.6), (90, -11 - k * k * 2.6)], '#7a45a8', .5, .7)
        for s in (-1, 1):
            leg = curve([(30 + s * 13, -62), (30 + s * 11, -38), (30 + s * 14, -25), (30 + s * 26, -23), (30 + s * 35, -34), (30 + s * 44, -62)], 9)
            p.poly(leg, p.shade(30 + s * 10, 0, 30 + s * 42, 0, [(0, '#2a3a8c'), (.5, '#3f63c4'), (1, '#26307a')]))
            with p.clip(leg):
                light(p, leg[9:45], '#ffb8dc', 5, .7)
                p.line(curve([(30 + s * 24, -24), (30 + s * 27, -42), (30 + s * 30, -62)], 8, False), '#1f2a6a', .5)
        p.lamp(30, 36, 62, rgb(YEL), .42)
        with p.at(30, 40, turn):
            p.box(-29, -43, 33, 37, '#0a0420', .45, r=1)
    f.art(page(), 30, 40, turn=turn, pivot=(30, 40))
    with f.world() as p:
        with p.at(30, 40, turn):
            with p.at(-30, -40):
                sheen(p, t)
                for s, x in ((1, 0), (-1, 60)):                                            # two hands hold it
                    with p.at(x, 6, 0, 1, sx=s):
                        p.line([(-16, -20), (-1.5, -2)], '#7b3fd0', 11)
                        p.line([(-2, -3), (1, 3)], '#e9b493', 9)
                        for k in range(4):
                            p.line([(-1.4, 8 - 3.4 * k), (.6, 7.6 - 3.4 * k)], '#c98a6c', 3.7)
                            p.line([(-1.6, 8.3 - 3.4 * k), (.2, 7.9 - 3.4 * k)], '#e9b493', 3.0)
                        p.line([(-1, -3), (3.6, 2.6), (5.6, 6.6)], '#c98a6c', 4.3)
                        p.line([(-1, -2.7), (3.4, 2.9), (5.2, 6.8)], '#f0c0a2', 3.4)


def tint_rgb(c, k):
    return tuple(cl(v * k) for v in rgb(c))


# --- the park above and the archive below, one world, feet -----------------------------
DUCT = [(-22, 4.2), (-22, -11), (-24.6, -14), (-24.6, -26.5), (-20, -28.6), (-5.4, -28.6), (-4.2, -29.6), (-4.2, -33.6)]
DUCT2 = [(27, -9.5), (27, -27), (24, -30), (24, -45), (27, -48), (27, -86)]
DUCT3 = [(-28.6, -43), (-28.6, -60), (-25, -63), (-25, -86)]


@functools.lru_cache(None)
def fair():
    """What stands on the ground, x -40..40."""
    def paint(p):
        for x, w, h, a, d in ((-33, 17, 14, '#8c3aa0', .5), (34, 18, 15, '#4a58c0', .5), (-17, 14, 11, '#ff5fa8', .22), (21, 15, 12, '#39b8dd', .22)):
            tent(p, x, 0, w, h, a, '#ffd9ec', 10, d)
        r = np.random.default_rng(1)
        for x in (-29, -10.5, 11, 29.5):                                                   # little trees and bins
            p.box(x - .3, 0, x + .3, 3, '#3a1a50')
            for k in range(26):
                a, b, c = r.random(3)
                p.disc(x - 2.2 + 4.4 * a, 3 + 4.2 * b, .7 + .6 * c, ('#2a6a8a', '#35889c', '#214f7a')[k % 3])
        for x in (-25.5, 26):                                                               # stalls
            p.box(x - 2.4, 0, x + 2.4, 2.8, '#7a2f8c', edge='#2a1050', ew=.15)
            p.box(x - 2.2, 2.8, x + 2.2, 6, '#ffb35a')
            for k in range(6):
                p.poly([(x - 3 + k, 6), (x - 2 + k, 6), (x - 2.2 + k * .88, 7.8), (x - 3 + .4 + k * .88, 7.8)], CREAM if k % 2 else '#ff5fa8')
                p.disc(x - 2.5 + k, 6, .5, CREAM if k % 2 else '#ff5fa8')
    return Art(-44, -.1, 44, 18, 26, paint)


def slab(p, x0, y0, x1, y1):
    p.box(x0, y0, x1, y1, p.shade(0, y1, 0, y0, [(0, '#e0c4ff'), (.22, '#8f66cc'), (1, '#3f2270')]))
    for x in np.arange(x0 + .6, x1, 1.3):
        p.disc(x, (y0 + y1) / 2, (y1 - y0) * .10, '#e8d2ff', .8)


def pillar(p, x, y0, y1, w=1.1):
    p.box(x - w / 2, y0, x + w / 2, y1, p.shade(x - w / 2, 0, x + w / 2, 0, [(0, '#3a1f66'), (.35, '#c39cf0'), (1, '#2a124a')]))


def ladder(p, x, y0, y1, w=1.1, tone='#ffcf8a'):
    for s in (-1, 1):
        p.line([(x + s * w / 2, y0), (x + s * w / 2 * .82, y1)], tone, .16)
    for y in np.arange(y0 + .7, y1, .95):
        p.line([(x - w / 2, y), (x + w / 2, y)], tone, .12)


def hall(p, x0, y0, x1, y1, tone, seed, nx, ny, text=None, lamps=2):
    """One room of the archive: back wall of drawers, a cornice with a name, hanging lamps."""
    p.box(x0, y0, x1, y1, p.shade(0, y1, 0, y0, [(0, tint(tone, .55)), (1, tint(tone, .30))]))
    top = y1 - 2.2
    drawers(p, x0 + .5, y0 + .5, x1 - .5, top - .3, nx, ny, tone, seed)
    p.box(x0 + .3, top - .3, x1 - .3, top + .1, BRASS)
    if text:
        w = min(x1 - x0 - 2, len(text) * 1.02 + 1.4)
        c = (x0 + x1) / 2
        p.box(c - w / 2, top - .35, c + w / 2, top + 1.75, '#2a1050', edge=BRASS, ew=.18, r=.3)
        word(p, text, c, top + .02, 1.62, CREAM)
    for k in range(lamps):
        x = mix(x0, x1, (k + .5) / lamps)
        if text and abs(x - (x0 + x1) / 2) < 2.2:
            continue
        p.line([(x, y1), (x, y1 - 1.3)], '#1a0b33', .12)
        p.poly([(x - .9, y1 - 2.1), (x + .9, y1 - 2.1), (x + .3, y1 - 1.3), (x - .3, y1 - 1.3)], '#ff5fa8')
        p.poly([(x - .8, y1 - 2.1), (x + .8, y1 - 2.1), (x + 4.2, y0 + .5), (x - 4.2, y0 + .5)], p.shade(0, y1 - 2, 0, y0, [(0, '#fff0c8', .30), (1, '#fff0c8', 0)]))
        p.disc(x, y1 - 2.15, .34, '#fff6dc')
        p.lamp(x, y1 - 2.2, 3.4, (1, .85, .6), .6)


@functools.lru_cache(None)
def archive():
    """The cut: soil, walls, four floors of drawers, and the clerk's room in the middle."""
    def paint(p):
        soil(p, -40, -97, 40, -.5, 5, 3.2)
        r = np.random.default_rng(12)
        for x in np.arange(-38, 39, 4.3):                                                  # roots and lost things
            pts = [(x + r.random() * 2, -.5)]
            for k in range(7):
                pts.append((pts[-1][0] + r.normal() * .7, pts[-1][1] - .4 - .6 * r.random()))
            p.line(curve(pts, 5, False), '#8a5a7c', .16, .85)
        for n, (k, x, y, a) in enumerate(((3, -15.5, -4.4, 14), (1, -5, -4.6, -8), (4, 5.4, -4.3, 12), (0, 12.5, -5.1, 0), (2, 18.5, -3.6, -24), (5, -28.5, -4.2, 25), (6, 25, -5, 0), (1, 34, -22, 60), (0, -35, -31, 0), (4, 35, -48, -40), (3, -35.4, -58, 70))):
            toy(p, k, x, y, 1.35, a)
        p.box(-40, -.55, 40, 0, p.shade(0, 0, 0, -.55, [(0, '#f0a8d8'), (.3, '#a85ab8'), (1, '#5a2a7a')]))
        p.box(-31.6, -90, 31.6, -7.0, '#24104a', edge='#120622', ew=.5)                     # outer wall in section
        p.box(-31.3, -89.7, 31.3, -7.2, p.shade(-31, 0, 31, 0, [(0, '#a878dc'), (.5, '#7a4fb8'), (1, '#4f3490')]))
        for y in np.arange(-89, -7.3, 1.1):
            for x in (-30.9, -30.1, 30.3, 31.0):
                p.box(x - .35, y, x + .33, y + .95, '#5a3896', .5)
        p.box(-29.6, -88.6, 29.6, -8.6, '#0e0620')
        hall(p, -29.6, -21.4, -2.4, -8.6, '#3f9fce', 1, 13, 8, 'SUMMERS', 3)
        hall(p, -1.3, -21.4, 29.6, -8.6, '#d9559a', 2, 15, 8, 'BIRTHDAYS', 3)
        hall(p, 13.2, -40, 29.6, -22.6, '#7a56dc', 3, 8, 11, 'FRIENDS', 1)
        hall(p, -29.6, -40, -13.2, -22.6, '#7a56dc', 4, 8, 11, 'PETS', 1)
        hall(p, -29.6, -59, 1.4, -41.2, '#c04a9c', 5, 15, 12, None, 3)
        hall(p, 2.5, -59, 29.6, -41.2, '#3484c0', 6, 13, 12, None, 3)
        hall(p, -29.6, -88.6, 29.6, -60.2, '#5a3ab0', 7, 28, 19, None, 5)
        for y0, y1 in ((-22.6, -21.4), (-41.2, -40), (-60.2, -59)):
            slab(p, -29.6, y0, 29.6, y1)
        slab(p, -31.3, -8.6, 31.3, -7.2)
        pillar(p, -1.85, -21.4, -8.6)
        pillar(p, 1.95, -59, -41.2)
        for x in (-12.6, 12.6):
            pillar(p, x, -40, -22.6, 1.3)
        for x in (-14.5, 14.5):
            pillar(p, x, -88.6, -60.2, 1.4)
        for x, y0, y1 in ((-19.5, -21.4, -11.6), (14.5, -21.4, -11.8), (21.6, -40, -27), (-9.5, -59, -44), (18, -59, -44), (-5, -88.6, -64), (22, -88.6, -66)):
            ladder(p, x, y0, y1)
        for x, y, s in ((8.4, -21.4, 1.5), (-26.8, -40, 1.7), (-20, -59, 1.8), (9.4, -59, 1.6), (-24, -88.6, 2.2), (4, -88.6, 2.4), (-15.6, -40, 1.2)):      # crates of paper
            for k in range(3):
                p.box(x + k * s * .1, y + k * s, x + s * 1.5 + k * s * .1, y + s * .94 + k * s, ('#ff9ccb', '#8fe0ff', '#c9a0f0')[k], edge='#2a1050', ew=.12)
                p.box(x + k * s * .1 + s * .4, y + k * s + s * .3, x + k * s * .1 + s * 1.1, y + k * s + s * .62, CREAM)
        for pts in (DUCT[:6], DUCT2, DUCT3):
            tube(p, pts, .95)
    return Art(-40, -97, 40, .02, 36, paint, grain=.03)


@functools.lru_cache(None)
def bureau():
    """The clerk's room, painted finer because the camera comes close: x -12..12, y -40..-22.6."""
    def paint(p):
        p.box(-12, -40, 12, -22.6, p.shade(0, -22.6, 0, -40, [(0, '#3c1a66'), (.5, '#6a2a80'), (1, '#4a1c62')]))
        for x in np.arange(-12, 12, .9):                                                   # striped paper on the wall
            p.box(x, -36.6, x + .42, -22.6, '#ff9ccb', .10)
        p.lamp(-1, -30.5, 12, (1, .66, .62), .55)
        drawers(p, -11.6, -39.6, -6.6, -26.4, 5, 15, '#3f9fce', 21, .05)
        p.box(-11.8, -26.4, -6.4, -26, BRASS)
        drawers(p, 7.4, -39.6, 11.6, -25.0, 4, 16, '#d9559a', 22, .06)
        p.box(7.2, -25.0, 11.8, -24.6, BRASS)
        for y in (-27.2, -29.4):                                                           # shelves of boxes behind him
            p.box(-1.6, y - .14, 3.4, y, BRASS)
            for k in range(6):
                x = -1.45 + k * .8
                p.box(x, y, x + .7, y + 1.1 + .2 * (k * 7 % 3), ('#8fe0ff', '#ff9ccb', '#b98cff', '#ffc7e0')[k * 5 % 4], edge='#2a1050', ew=.03)
                p.box(x + .15, y + .35, x + .55, y + .62, CREAM)
        for x, y, w, h, pic in ((-4.9, -31.6, 1.5, 1.9, 0), (-2.7, -31.0, 1.3, 1.3, 1), (3.55, -32.3, 1.1, 1.4, 2), (-3.3, -28.3, 1.2, 1.5, 3)):     # framed days
            p.box(x - .05, y - .10, x + w + .10, y + h, '#2a0c44', .45)
            p.box(x, y, x + w, y + h, p.shade(x, y + h, x + w, y, [(0, '#fff0c8'), (.4, BRASS), (1, '#7a4a1e')]))
            p.box(x + .10, y + .10, x + w - .10, y + h - .10, '#ffe9f4')
            q = (x + .18, y + .18, x + w - .18, y + h - .18)
            p.box(*q, p.shade(0, q[3], 0, q[1], [(0, ('#7a3ac0', '#3f9fce', '#8a5ae0', '#d9559a')[pic]), (1, ('#ff9ac0', '#c8fbff', '#ffc7e0', '#ffb35a')[pic])]))
            mx = (q[0] + q[2]) / 2
            if pic == 0:
                wheel(p, mx, y + h * .55, w * .27, 1.2, k=.3, cabins=False)
            elif pic == 1:
                tent(p, mx, q[1], .8, .72, PINK, CREAM, 6)
            elif pic == 2:
                p.disc(mx, y + h * .60, .20, '#ff5fa8', squash=1.2)
                p.line([(mx, y + h * .44), (mx + .05, q[1])], '#fff0fa', .02)
            else:
                toy(p, 1, mx, y + h * .36, .30)
                p.disc(mx + .2, y + h * .68, .10, CREAM)
        p.box(-12, -40, 12, -39.5, '#2a1050')
        for x in np.arange(-12, 12, 1.4):
            p.box(x, -39.62, x + 1.3, -39.42, '#8a5ab8')
        p.box(-3.1, -39.5, 3.0, -34.95, p.shade(0, -35, 0, -39.5, [(0, '#8a3f7c'), (1, '#40184c')]), edge='#2a0c34', ew=.06)     # the high desk
        for x in (-2.75, -.75, 1.2):
            p.box(x, -39.0, x + 1.65, -35.5, '#5e2460', edge='#a85a9c', ew=.05)
            p.box(x + .2, -38.8, x + 1.45, -35.7, p.shade(0, -35.7, 0, -38.8, [(0, '#74307a'), (1, '#4a1a54')]))
        p.box(-3.4, -35.0, 3.3, -34.72, p.shade(0, -34.7, 0, -35, [(0, '#ffc7e0'), (.4, '#c9709c'), (1, '#6a2a60')]))
        p.box(4.0, -39.5, 6.6, -38.6, '#2a1050', edge=BRASS, ew=.07)                         # the high striker
        p.box(4.62, -38.6, 5.98, -25.6, p.shade(4.6, 0, 6, 0, [(0, '#2a1050'), (.5, '#5a2a9c'), (1, '#1a0b33')]), edge=BRASS, ew=.07)
        for k in range(13):
            y = -38 + k * .92
            p.line([(4.72, y), (4.98, y)], CREAM, .05)
            p.line([(5.62, y), (5.88, y)], CREAM, .05)
        p.box(5.2, -38.4, 5.4, -25.8, '#0e0620')
        tube(p, DUCT[4:], .62)
        p.poly(curve([(-4.75, -33.5), (-3.65, -33.5), (-3.45, -34.3), (-4.95, -34.3)], 5), BRASS, edge='#6a3f1e', ew=.05)
        p.line([(-1.0, -22.6), (-1.0, -25.2)], '#1a0b33', .07)
    return Art(-12, -40, 12, -22.6, 118, paint, grain=.03)


def clerk(p, x, y, t, busy=0., look=0., arm=None, nap=0., card=None):
    """The clerk behind his desk; y is the desk top. arm: where his right hand is, relative to (x, y)."""
    breath, bow = .025 * math.sin(t * 2.2), -.10 - .12 * nap + .04 * math.sin(t * 1.1)
    with p.at(x, y, 0, 1):
        waist = curve([(-.95, 0), (-.92, .75 + breath), (-.52, 1.22 + breath), (.52, 1.22 + breath), (.92, .75 + breath), (.95, 0)], 9)
        p.poly(waist, '#f6e6f4')
        with p.clip(waist):
            for k in np.arange(-1, 1, .16):
                p.line([(k, 0), (k * .9, 1.3)], '#c9a0dc', .03)
            p.poly([(-.62, 0), (-.50, 1.3), (-.12, .95), (0, .35), (.12, .95), (.50, 1.3), (.62, 0)], '#5a35b8')
            light(p, [(-.97, 0), (-.94, .75), (-.54, 1.24)], CYAN, .22)
            light(p, [(.97, 0), (.94, .75), (.54, 1.24)], '#ff8a5a', .22)
        for k in (.18, .45, .72):
            p.disc(0, k * .55, .035, BRASS)
        p.poly([(-.20, 1.14), (0, 1.06), (-.20, .96)], '#ff5fa8')                             # bow tie
        p.poly([(.20, 1.14), (0, 1.06), (.20, .96)], '#ff5fa8')
        hy = 1.78 + breath + bow
        hx = .10 * look
        p.box(hx * .5 - .15, 1.10, hx * .5 + .15, 1.5, '#c98a7c')
        p.disc(hx, hy, .46, p.shade(-.3, 2.2, .4, 1.4, [(0, '#f6cdb4'), (.6, '#e0a48e'), (1, '#a86a7c')]), squash=1.13)
        for s in (-1, 1):                                                                   # tufts, ears
            p.disc(hx + .46 * s, hy - .04, .10, '#d99a88')
            p.poly(curve([(hx + .40 * s, hy + .24), (hx + .56 * s, hy + .22), (hx + .62 * s, hy + .02), (hx + .52 * s, hy - .10), (hx + .44 * s, hy + .02)], 7), '#efe2ff')
        g = .20
        for s in (-1, 1):                                                                   # glasses with the lamp in them
            p.disc(hx + s * g + .05 * look, hy - .02 - .04 * nap, .155, '#3a1a5a', edge=BRASS, ew=.035)
            p.disc(hx + s * g + .05 * look, hy - .02 - .04 * nap, .135, '#b8f2ff', .75)
            p.line([(hx + s * g - .06 + .05 * look, hy - .08), (hx + s * g + .05 + .05 * look, hy + .05)], '#ffffff', .035, .9)
            p.box(hx + s * g - .16 + .05 * look, hy + .02 - .05 * nap, hx + s * g + .16 + .05 * look, hy + .14, '#e0a48e')      # heavy lids
            p.line([(hx + s * g - .15 + .05 * look, hy + .02 - .05 * nap), (hx + s * g + .15 + .05 * look, hy + .02 - .05 * nap)], '#7a3f4c', .03)
        p.line([(hx - .05 + .05 * look, hy), (hx + .05 + .05 * look, hy)], BRASS, .03)
        p.disc(hx + .07 * look, hy - .16, .075, '#d98a7c')
        for s in (-1, 1):
            p.poly(curve([(hx + .06 * look, hy - .22), (hx + s * .18, hy - .20), (hx + s * .32, hy - .31), (hx + s * .15, hy - .32), (hx + .06 * look, hy - .28)], 6), '#efe2ff')
        p.poly(curve([(hx - .47, hy + .20), (hx - .30, hy + .40), (hx + .30, hy + .40), (hx + .47, hy + .20), (hx + .62 + .1 * look, hy + .13), (hx + .1 * look, hy + .05), (hx - .62 + .1 * look, hy + .13)], 9), '#1fa8a0', .92)      # visor
        p.line(curve([(hx - .47, hy + .22), (hx, hy + .29), (hx + .47, hy + .22)], 8, False), '#7af0e0', .05)
        ax, ay = arm if arm else (-.95 + .12 * busy * math.sin(t * 9), .10 + .05 * busy * math.sin(t * 13))
        for s, (qx, qy) in ((-1, (ax, ay)), (1, (.98, .10))):
            ex, ey = mix(s * .82, qx, .5) + s * .34, mix(.98, qy, .5) - .22
            for w, c in ((.36, '#c9a0dc'), (.31, '#f6e6f4')):
                p.line([(s * .74, .98 + breath), (ex, ey), (qx, qy)], c, w)
            p.line([(mix(s * .74, ex, .42), mix(.98, ey, .42) + .14), (mix(s * .74, ex, .58), mix(.98, ey, .58) - .12)], '#ff5fa8', .09)
            p.disc(qx, qy, .17, '#e9ab92')
            for k in range(3):
                p.line([(qx - .10 + .10 * k, qy - .02), (qx - .12 + .11 * k, qy - .15)], '#e9ab92', .085)


def striker(p, k, t):
    """The puck of the high striker; k 1 rings the bell."""
    y = mix(-38.1, -26.3, k)
    for j in range(13):
        yy = -37.9 + j * .92
        on = yy < y
        c = (CYAN, PINK, '#ff9a4a')[min(2, j // 5)]
        p.disc(5.3, yy, .20, c if on else '#3a1f66')
        if on:
            p.lamp(5.3, yy, .75, rgb(c), .55)
    p.box(4.85, y - .14, 5.75, y + .14, CREAM, edge='#2a1050', ew=.05, r=.07)
    ring = .12 * math.sin(t * 60) * (k > .97)
    p.disc(5.3 + ring, -25.0, .62, p.shade(4.9, -24.5, 5.8, -25.6, [(0, '#fff0c8'), (.4, YEL if k > .97 else BRASS), (1, '#7a4a1e')]))
    p.disc(5.3 + ring, -25.55, .12, '#7a4a1e')
    if k > .97:
        p.lamp(5.3, -25, 3.4, rgb(YEL), .8)


def lantern(p, t):
    """The one lamp over his desk, and the clock on the wall."""
    p.disc(2.35, -31.0, .62, '#2a0c44', .45)
    p.disc(2.3, -30.9, .62, p.shade(1.8, -30.4, 2.8, -31.4, [(0, '#fff0c8'), (.4, BRASS), (1, '#7a4a1e')]))
    p.disc(2.3, -30.9, .50, CREAM)
    for k in range(12):
        u = math.pi * k / 6
        p.line([(2.3 + .40 * math.sin(u), -30.9 + .40 * math.cos(u)), (2.3 + .46 * math.sin(u), -30.9 + .46 * math.cos(u))], '#4a1a74', .03)
    for n, w, v in ((.24, .06, .12), (.38, .035, 1.4)):
        p.line([(2.3, -30.9), (2.3 + n * math.sin(t * v + 2), -30.9 + n * math.cos(t * v + 2))], '#4a1a74', w)
    q = 4 * math.sin(t * 1.3)
    with p.at(-1.0, -25.1, q):
        p.poly([(-1.35, -1.0), (1.35, -1.0), (3.6, -9.6), (-3.6, -9.6)], p.shade(0, -1, 0, -9.6, [(0, '#fff0c8', .38), (1, '#ffb35a', .0)]))
        p.poly([(-1.3, -.95), (1.3, -.95), (.4, 0), (-.4, 0)], p.shade(-1.3, 0, 1.3, 0, [(0, '#1f8f9c'), (.4, '#5af0e0'), (1, '#125a6a')]), edge='#0a2a3a', ew=.04)
        p.disc(0, -1.02, .34, '#fff8e2')
        p.lamp(0, -1.1, 3.2, (1, .85, .55), .75)


def dig(f, crowd=None, lit=0., wheel_=True):
    """Everything above and below ground, with whatever the line needs."""
    t = f.t
    f.sky([(-100, '#0c0620'), (-1, '#ff9ac0'), (5, '#ffa0b8'), (16, '#e55fae'), (33, '#7a35a8'), (52, '#2c1668'), (80, '#0c0a2a')], .75 if f.cy > -14 else 0)
    top = f.cy + f.mid / f.z
    if top > 0:
        with f.world() as p:
            p.lamp(0, 8, 46, (1, .6, .7), .4)
            if wheel_:
                wheel(p, 0, 27.5, 20, t, lit=lit)
        f.art(fair())
        with f.world() as p:
            for a, b, s in ((-40, -12, 3), (-12, 12, 2.6), (12, 40, 3)):
                bulbs(p, (a, 14.5), (b, 14.5), s, 13, t, .24, int(a) % 3)
    f.art(archive())
    if f.z > 11 and f.cy - (H - f.mid) / f.z < -22 and top > -42:
        f.art(bureau())


def shift(f):
    """The office at work, for the views in which nothing special happens there."""
    t = f.t
    with f.world() as p:
        striker(p, .16 + .12 * math.sin(t * 2.4), t)
        clerk(p, .55, -34.8, t, busy=1., nap=.6 + .4 * math.sin(t * 1.4))
        lantern(p, t)
        pile(p)
        capsule(p, DUCT[4:], (t * .5) % 1, .42)


def pile(p):
    # his clock runs, his pile never shrinks
    for k in range(9):
        p.box(1.75 + .05 * math.sin(k * 2.4), -34.72 + .16 * k, 3.0 + .05 * math.sin(k * 2.4), -34.60 + .16 * k, ('#ffe3f0', '#d6f4ff', '#e6d0ff')[k % 3], edge='#6a4a9c', ew=.02)


def flow(f, forged=None):
    """Capsules in the tubes, moths of paper, blinking lamps in the wide cut."""
    t = f.t
    with f.world() as p:
        for k in range(3):
            capsule(p, DUCT2, (t * .16 + k / 3) % 1, .62)
            capsule(p, DUCT3, (t * .13 + k / 3 + .2) % 1, .62)
        for k in range(2):
            capsule(p, DUCT[:6], (t * .22 + k / 2) % 1, .62)
        r = np.random.default_rng(3)
        for a, b, c in r.random((16, 3)):                                                  # tiny lights going on and off
            if math.sin(t * (1 + c) + 40 * a) > .3:
                p.lamp(-28 + 56 * a, -86 + 76 * b, 1.6, (1, .86, .6), .5)


# --- a stage with ten people ------------------------------------------------------------
def stand(p, x, y, h, on, t, n):
    """A plain visitor, seen from the front. on: she is sure she met him, and her hand goes up."""
    skin = mix_hex(('#e9b493', '#a86a52', '#f3cdb0', '#8a5a4c', '#d99a78')[n % 5], '#ffe9a0', .25 * on)
    coat = mix_hex(('#4a58c0', '#7a3ac0', '#2a7fa8', '#8c3a90', '#5a4ab8')[(n * 2) % 5], '#ffc21f', on)
    with p.at(x, y, 0, h):
        if on:
            p.lamp(0, .6, .72, rgb(YEL), .55 * on)
        for s in (-1, 1):
            p.line([(.05 * s, .42), (.058 * s, .04)], '#2a1650', .088)
            p.line([(.05 * s, .02), (.08 * s, .02)], '#120622', .05)
        p.line([(-.13, .74), (-.17, .58), (-.15, .45)], tuple(v * .75 for v in coat), .06)
        p.disc(-.15, .43, .028, skin)
        p.poly(curve([(-.09, .81), (.09, .81), (.145, .72), (.12, .40), (-.12, .40), (-.145, .72)], 7), coat)
        wave = .035 * math.sin(t * 9 + n) * on
        hand = (mix(.15, .24 + wave, on), mix(.45, 1.06, on))
        el = (mix(.17, .245, on), mix(.58, .82, on))
        p.line([(.13, .745), el, hand], tuple(v * (.75 + .25 * on) for v in coat), .06)
        p.disc(hand[0], hand[1] + .02 * on, .032, skin)
        p.line([(0, .79), (0, .85)], tuple(v * .85 for v in skin), .06)
        p.disc(0, .915, .073, skin, squash=1.14)
        p.poly(curve([(-.083, .90), (-.072, .985), (0, 1.012), (.072, .985), (.083, .90), (.05, .955), (-.05, .955)], 7), ('#2a1030', '#5a2a44', '#c98a4a', '#170a20')[n % 4])


def cutout(p, x, y, h, up=1.):
    """The cardboard figure in the room, from behind: brown board, a strut, tape. up 0: lying flat."""
    with p.at(x, y, 0, h, sx=h):
        p.c.scale(1, max(.02, up))
        shape = curve([(-.20, .0), (-.24, .30), (-.20, .52), (-.25, .68), (-.18, .88), (0, .96), (.18, .88), (.25, .68), (.20, .52), (.34, .66), (.40, .84), (.48, .82), (.45, .62), (.26, .38), (.24, .30), (.20, 0)], 8)
        p.poly([(q + .025, w - .008) for q, w in shape], '#4a2430')
        p.poly(shape, p.shade(-.2, 1, .3, 0, [(0, '#dca070'), (.5, '#b8794e'), (1, '#8a5236')]), edge='#ffe0b8', ew=.012)
        with p.clip(shape):
            for k in np.arange(-.3, .5, .028):
                p.line([(k, 0), (k, 1)], '#8a5236', .004, .5)
            p.box(-.3, .42, .5, .465, '#f0d6a8', .8)
        p.poly([(-.05, .74), (.05, .74), (.12, 0), (-.12, 0)], '#a0643f', edge='#5a3020', ew=.01)
        p.poly([(-.03, .66), (.03, .66), (.07, .08), (-.07, .08)], '#c98a5c')
        word(p, 'BACK', 0, .22, .062, '#5a3020')


def stage(f, lit, up=1., crowd=True):
    """The bandstand with ten visitors, in the same world as the wheel."""
    t = f.t
    with f.world() as p:
        for x in (-9.4, 9.4):                                                                # posts and roof edge
            p.box(x - .3, 0, x + .3, 17, p.shade(x - .3, 0, x + .3, 0, [(0, '#ff9ccb'), (1, '#7a2f8c')]))
        for y0, y1, x in ((0, 1.1, 10.4), (1.1, 3.4, 9.6)):
            p.box(-x, y0, x, y1, p.shade(0, y1, 0, y0, [(0, '#8a5ae0'), (1, '#3a1a70')]), edge='#1a0b33', ew=.08)
            p.box(-x, y1 - .22, x, y1, '#ffc7e6')
            for k in range(26):
                xx = -x + (k + .5) * 2 * x / 26
                on = (k + int(t * 8)) % 3 == 0
                p.disc(xx, (y0 + y1) / 2 - .05, .14, CREAM if on else '#a86ad8')
                if on:
                    p.lamp(xx, (y0 + y1) / 2, .7, (1, .85, .6), .5)
        bulbs(p, (-9.4, 16.2), (9.4, 16.2), 1.6, 16, t, .15, 1)
        order = (7, 2, 5, 0)
        for n in range(10):
            row, i = (0, n) if n < 5 else (1, n - 5)
            x = ((-7.1, -3.7, -.3, 3.3, 6.9), (-8.0, -5.2, 4.1, 6.3, 8.5))[row][i]
            stand(p, x, 3.4 if row == 0 else 1.1, 6.1, cl(lit - order.index(n)) if n in order else 0., t, n)
        if up > 0:
            p.disc(-1.0, -.0, 3.0, '#1a0b33', .5, squash=.06)
            cutout(p, -1.1, -.35, 7.0, up)


# --- the drawer CHILDHOOD (line 8), units are an arbitrary 100 wide ------------------------
@functools.lru_cache(None)
def cabinet():
    def paint(p):
        drawers(p, -70, -110, 70, 110, 5, 9, '#4a58c8', 31, 0, .035)
    return Art(-70, -110, 70, 110, 14, paint, grain=.03)


def card(p, x, y, w, h, tab, tabx, paper, pic, t):
    p.box(x - w / 2 + 1, y - 1.2, x + w / 2 + 1, y + h - 1.2, '#0a0420', .35, r=1.5)
    p.box(x - w / 2 + tabx, y + h - 1, x - w / 2 + tabx + 25, y + h + 7, paper, r=1.6)
    p.box(x - w / 2, y, x + w / 2, y + h, p.shade(0, y + h, 0, y, [(0, tint(paper, 1.06)), (1, tint(paper, .82))]), r=1.5)
    word(p, tab, x - w / 2 + tabx + 12.5, y + h + 1.4, 4.6, '#4a1a74')
    for k in range(3):
        p.line([(x + 5, y + h - 9 - 5 * k), (x + w / 2 - 6, y + h - 9 - 5 * k)], '#a88ac0', .7, .7)
    q = (x - w / 2 + 17, y + h - 17)
    p.box(q[0] - 13, q[1] - 12, q[0] + 13, q[1] + 12, '#ffffff', edge='#c9a0dc', ew=.4)
    p.box(q[0] - 11.6, q[1] - 10.6, q[0] + 11.6, q[1] + 10.6, '#8fd8f0' if pic == 'bike' else '#ffb8da')
    if pic == 'cake':
        p.box(q[0] - 8, q[1] - 8, q[0] + 8, q[1] - 1, '#c05a9c', r=1)
        p.box(q[0] - 8, q[1] - 3, q[0] + 8, q[1], CREAM, r=1)
        for k in range(5):
            xx = q[0] - 6 + 3 * k
            p.line([(xx, q[1]), (xx, q[1] + 4)], CYAN, 1.0)
            p.lamp(xx, q[1] + 5.6, 3, (1, .8, .3), .7)
            p.disc(xx, q[1] + 5.4 + .3 * math.sin(t * 13 + k), .75, '#fff0a0', squash=1.6)
    else:
        for s in (-1, 1):
            p.disc(q[0] + 5.6 * s, q[1] - 4.5, 4, None, edge='#4a1a74', ew=.9)
            for k in range(6):
                u = t * 3 + k * math.pi / 3
                p.line([(q[0] + 5.6 * s, q[1] - 4.5), (q[0] + 5.6 * s + 4 * math.cos(u), q[1] - 4.5 + 4 * math.sin(u))], '#7a5a9c', .3)
        p.line([(q[0] - 5.6, q[1] - 4.5), (q[0] - 2.5, q[1] + 3), (q[0] + 4, q[1] + 3), (q[0], q[1] - 4.5), (q[0] - 5.6, q[1] - 4.5)], '#e0357c', 1.2)
        p.line([(q[0] + 5.6, q[1] - 4.5), (q[0] + 3.4, q[1] + 5.6), (q[0] + 6, q[1] + 6)], '#e0357c', 1.2)
        p.line([(q[0] - 4.5, q[1] + 4.6), (q[0] - 1.2, q[1] + 4.6)], '#4a1a74', 1.4)
        p.line([(q[0], q[1] - 4.5), (q[0] - 3, q[1] + 4)], '#e0357c', 1.0)


def drawer(f):
    t, u = f.t, f.since(8)
    f.view(mix(3, -1, ss(u / 3)), mix(-21, -23, ss(u / 3.2)), mix(10.2, 10.9, ss(u / 3.2)))
    f.img[:] = 0
    f.art(cabinet(), tone=(.52, .46, .62))
    drop = eo((t - when(f.q, 8, 'slides') + .28) / .75)
    with f.world() as p:
        p.lamp(0, 12, 78, (1, .5, .8), .40)
        p.box(-50, -40, 50, 30, '#0a0420')                                                    # the open drawer, its inside
        for s in (-1, 1):
            p.poly([(47 * s, 24), (50 * s, 30), (50 * s, -40), (47 * s, -40)], '#8a6ae0')
        far_ = [(k, 10 + 1.5 * k) for k in range(4)]
        for k, y in far_[::-1]:
            p.box(-44 + k, y - 30, 44 - k, y + 14, mix_hex('#7a5ab0', '#3a2270', k / 4), edge='#24104a', ew=.4, r=1.4)
            p.box(-40 + 20 * ((k * 3) % 4), y + 13, -20 + 20 * ((k * 3) % 4), y + 19, mix_hex('#7a5ab0', '#3a2270', k / 4), r=1.2)
        part = 2.2 * ss((drop - .1) / .5)
        card(p, 0, -28 + part, 84, 45, 'BIRTHDAY', 5, '#ffe3f0', 'cake', t)
        p.lamp(4, mix(60, 0, drop), 60, rgb(YEL), .62 * drop)
    y = mix(74, -34, drop) + (0 if drop < 1 else .3 * math.sin(t * 7))
    f.art(page(), 11, y, turn=mix(-9, -2.5, drop), scale=.70, pivot=(30, 0))
    with f.world() as p:
        with p.at(11, y, mix(-9, -2.5, drop), .70):
            with p.at(-30, 0):
                sheen(p, t, speed=.8)
        card(p, 0, -46 - part, 84, 45, 'FIRST BIKE', 6, '#d6f4ff', 'bike', t)
        for k in range(2):
            p.box(-43 - k, -60 - 4 * k, 43 + k, -27 - 4 * k, ('#e6d0ff', '#ffd0e4')[k], edge='#6a4a9c', ew=.4, r=1.4)
        p.box(-55, -104, 55, -36, p.shade(0, -36, 0, -104, [(0, '#b48cff'), (.06, '#7a5ae0'), (1, '#3a2494')]), edge='#160a34', ew=.8, r=2.5)    # its front
        p.box(-51, -100, 51, -40, None, edge='#a88cff', ew=.7, r=2)
        p.box(-26, -58.5, 26, -42.5, CREAM, edge=BRASS, ew=1.6, r=1.5)
        word(p, 'CHILDHOOD', 0, -55.6, 11, '#4a1a74')
        p.box(-14, -79, 14, -72, BRASS, r=3)
        p.line([(-12, -73.4), (12, -73.4)], '#fff0c8', 1.1)


# --- the stamp ---------------------------------------------------------------------------
def stamping(f):
    t, hit = f.t, when(f.q, 9, 'real') - .02
    after = t - hit
    f.view(0, 0, mix(9.6, 11.2, ss(f.since(9) / 1.4)) + .5 * ss(after / .8))
    if after > 0:
        f.shake(26 * max(0, 1 - after / .35))
    f.sky([(-100, '#2a0c40'), (0, '#8a3a86'), (40, '#5a2470'), (100, '#1a0b33')])
    with f.world() as p:
        for x in np.arange(-60, 60, 13):                                                       # planks of the desk
            p.box(x, -100, x + 12.5, 100, p.shade(x, 0, x + 12.5, 0, [(0, '#8a3f84'), (.5, '#74306f'), (1, '#54204f')]))
            p.line(curve([(x + 4, -100), (x + 5.5, -30), (x + 3, 20), (x + 5, 100)], 10, False), '#5e2460', .4)
        p.lamp(0, 5, 80, (1, .75, .5), .55)
        p.box(-34, -38, 37, 55, '#200a30', .45, r=1)
    f.art(page(), 0, 10, turn=-4, scale=1.12, pivot=(30, 40))
    with f.world() as p:
        with p.at(0, 10, -4, 1.12):
            with p.at(-30, -40):
                sheen(p, t, speed=.7)
        if after > 0:
            with p.at(1, 12, 11, 1.12 + .08 * math.exp(-after * 9)):
                p.box(-37, -15, 37, 15, '#f4fdff', .80, r=3)
                for q, w in ((0, 2.6), (3.6, .9)):
                    p.box(-37 + q, -15 + q, 37 - q, 15 - q, None, edge='#0b7fa0', ew=w, r=3)
                word(p, 'REAL', 0, -9.4, 25, '#0b7fa0')
                r = np.random.default_rng(2)
                for a, b, c in r.random((60, 3)):                                              # worn rubber
                    p.disc(-36 + 72 * a, -14 + 28 * b, .2 + .45 * c, '#f4fdff', .8)
        lift = eo(max(0, after - .07) / .30) if after > 0 else 1 - ss((t - hit + .20) / .20)
        if lift < 1 or after < .8:                                                             # the big stamp itself, in the clerk's fist
            with p.at(mix(1, 48, lift), mix(12, 92, lift), 11 + 14 * lift, 1 + .25 * lift):
                p.box(-39 + 3, -17 - 5 * lift, 39 + 3, 17 - 5 * lift, '#12041e', .35, r=3)
                p.box(-39, -17, 39, 17, p.shade(0, 17, 0, -17, [(0, '#e0a0ff'), (.2, '#a05ad0'), (1, '#4a1f7a')]), edge='#24104a', ew=.8, r=3)
                p.box(-33, -11, 33, 11, None, edge='#e8c4ff', ew=.6, r=2)
                p.disc(0, 0, 11, p.shade(-8, 8, 8, -8, [(0, '#fff0c8'), (.4, BRASS), (1, '#7a4a1e')]), edge='#4a2a14', ew=.7)
                p.line([(20, 60), (6, 14)], '#f6e6f4', 22)
                p.line([(12, 32), (20, 27)], '#ff5fa8', 6)
                p.disc(1, 2, 12.5, '#e9ab92')
                for k in range(4):
                    p.line([(-8 + 5.4 * k, 7), (-9.6 + 5.6 * k, -7)], '#c98a74', 5.4)
                    p.line([(-8.3 + 5.4 * k, 7), (-10 + 5.6 * k, -6.6)], '#f0b89e', 4.4)
        if 0 < after < .5:
            for k in range(18):
                a = 2 * math.pi * k / 18
                q0, q1 = 40 + 90 * after, 48 + 150 * after
                p.line([(q0 * math.cos(a), q0 * .7 * math.sin(a)), (q1 * math.cos(a), q1 * .7 * math.sin(a))], '#ffffff', 1.1, .8 * (1 - after * 2))


# --- closing time: nobody there, only paper (line 10) ----------------------------------------
def leaflet(p, x, y, turn, s, flip):
    with p.at(x, y, turn, s, sx=s * flip):
        p.lamp(0, 0, 1.6, rgb(YEL), .35)
        p.box(-.38, -.5, .38, .5, '#fffbe8')
        p.box(-.34, -.36, .34, .46, '#ffc81f')
        p.disc(0, .0, .22, '#ff5fa8')
        p.disc(0, .0, .15, '#5a2494')
        p.box(-.34, -.46, .34, -.36, '#c0156e')


def closing(f):
    t, u = f.t, f.since(10)
    ad = when(f.q, 10, 'just a page')
    cx, cy, z = f.track([(10, (2.6, 3.0, 88)), ((10, .1), (3.6, 2.0, 100)), ((10, ad - f.q[10][0] - .1), (4.4, -.35, 150))], 1.5)
    f.view(cx, cy, z)
    dusk(f, 1.)
    far(f, 1.)
    with f.world() as p:
        for x in (-4.6, 5.9, 9.4):
            p.line([(x, 0), (x, 7.4)], '#1a0b3a', .16)
            p.disc(x, 7.45, .17, '#c8f2ff')
            p.lamp(x, 7.45, 2.2, (.5, .85, 1), .5)
            p.poly([(x - .2, 7.4), (x + .2, 7.4), (x + 2.4, 0), (x - 2.4, 0)], p.shade(0, 7.4, 0, 0, [(0, '#bff2ff', .22), (1, '#bff2ff', .03)]))
        bulbs(p, (-4.6, 7.35), (5.9, 7.35), .9, 23, t, .075, 1, glow=.35)
        bulbs(p, (5.9, 7.35), (9.4, 7.35), .4, 8, t, .075, 1, glow=.35)
    f.art(street(), tone=(.62, .70, .96))
    with f.world() as p:
        x = 1.1                                                                               # an empty bench
        for y in (1.25, 1.75, 2.2, 2.6):
            p.box(x - 1.7, y - .13, x + 1.7, y + .13, p.shade(0, y + .13, 0, y - .13, [(0, '#7ad0e8'), (1, '#2a5a94')]))
        for s in (-1.35, 1.35):
            p.line([(x + s, 0), (x + s, 2.75)], '#12103a', .13)
            p.line([(x + s, 1.25), (x + s - .5, .9), (x + s - .5, 0)], '#12103a', .10)
        q = 4.4                                                                               # the mouth of the tube, and its way down
        p.box(q - .72, -2.75, q + .72, 0, '#12062a', .55)
        tube(p, [(q, .55), (q, -8)], .92)
        p.poly(curve([(q - .5, .5), (q - .62, .95), (q - 1.15, 1.35), (q + 1.15, 1.35), (q + .62, .95), (q + .5, .5)], 8), p.shade(q - 1, 0, q + 1, 0, [(0, '#8a5a2a'), (.35, '#ffe2a8'), (1, '#8a5226')]), edge='#4a2a14', ew=.04)
        p.disc(q, 1.33, 1.13, '#0c0622', edge=BRASS, ew=.09, squash=.20)
        fall_ = (t * .55) % 1
        for k in range(3):
            v = (t * .5 + k / 3) % 1
            if v < .45:                                                                       # one page after the other is swallowed
                w = v / .45
                leaflet(p, q + (1 - w) ** 1.5 * (2.2 if k % 2 else -2.4), 1.2 + 2.6 * (1 - w) ** 1.2, 320 * (1 - w) * (1 if k % 2 else -1), .82 * (1 - .45 * w ** 3), 1)
            else:
                w = (v - .45) / .55
                leaflet(p, q, mix(.45, -7.6, w), 90, .74, 1)
        r = np.random.default_rng(9)
        for a, b, c in r.random((15, 3)):                                                       # the wind has the rest
            v = (a + t * (.16 + .10 * b)) % 1
            leaflet(p, -5 + 16 * v, .5 + 5.6 * b + .7 * math.sin(t * 2 + 9 * a), 360 * v * (1 + b) + 40 * math.sin(t * 3 + 8 * c), .42 + .34 * c, math.cos(t * 3 + 12 * a) or .1)


# --- three things that can answer (line 11) ----------------------------------------------------
def evidence(f):
    t, u = f.t, f.since(11)
    f.view(mix(-3, 3, ss(u / 4)), mix(13, 11, ss(u / 4)), 10.4)
    f.img[:] = 0
    f.art(cabinet(), tone=(.40, .80, .92))
    marks = [when(f.q, 11, w) - .08 for w in ('photo', 'message', 'a date')]
    with f.world() as p:
        p.box(-70, -120, 70, 110, '#04142c', .42)
        p.box(-70, -120, 70, -34, p.shade(0, -34, 0, -120, [(0, '#3f9fce'), (.03, '#1f5a86'), (.09, '#123a5e'), (1, '#081a34')]))
        for k in range(12):                                                                    # floorboards running away
            p.line([(-66 + 12 * k, -36), (-190 + 34.5 * k, -120)], '#0a2444', .8)
        p.lamp(0, 20, 85, (.5, .95, 1), .5)
        for x in (-60, 60):
            p.disc(x, 52, 3, BRASS)
        rope = [(mix(-62, 62, v), 44 - 4 * 7 * v * (1 - v)) for v in np.linspace(0, 1, 40)]
        p.line(rope, '#0a1a34', 1.0)
        p.line([(x, y + .25) for x, y in rope], '#fff0dc', .5)
        for k, (x, y) in enumerate(rope[2::3]):
            c = (PINK, CREAM, CYAN)[k % 3]
            on = .5 + .5 * math.sin(t * 5 + k * 1.7)
            p.lamp(x, y - 1.6, 7, rgb(c), .4 * on)
            p.disc(x, y - 1.8, 1.0, mix_hex(c, '#ffffff', .5 * on), squash=1.3)
        fade = ss((t - marks[0] + .2) / .4)                                                     # the ad arrives in somebody's hand, then steps back
    if fade < 1:
        f.art(page(), 0, mix(-50, 22, eo(u / .5)), turn=5 - 3 * u, scale=.86, pivot=(30, 40), a=1 - fade)
        with f.world() as p:
            y = mix(-50, 22, eo(u / .5))
            p.line([(46, y - 110), (26, y - 36)], '#7b3fd0', 15, 1 - fade)
            for k in range(4):
                p.line([(12 + 5 * k, y - 36 + k), (11 + 5 * k, y - 25 + k)], '#e9b493', 5, 1 - fade)
    with f.world() as p:
        for n, (x, m) in enumerate(zip((-30.5, 1.2, 31.5), marks)):
            k = (t - m) / .30
            if k <= 0:
                continue
            s = 1.06 * eo(k) * (1 + .12 * math.sin(min(1, k) * math.pi))
            y = 44 - 7 * (1 - (x / 62) ** 2)
            swing = 7 * math.exp(-(t - m) * 2.2) * math.sin((t - m) * 9) + 1.4 * math.sin(t * 1.9 + n * 2)
            with p.at(x, y, swing, max(.01, s)):
                p.lamp(0, -28, 40, (.6, 1, 1), .28)
                if n == 0:                                                                       # the photo: the child, and nobody else
                    p.box(-14.5, -46, 14.5, -2, '#04101f', .4)
                    p.box(-15, -45, 14, -1, '#fffaf2')
                    q = [(-13, -36), (12, -36), (12, -3), (-13, -3)]
                    p.poly(q, p.shade(0, -3, 0, -36, [(0, '#6a35a8'), (.7, '#ff9ac0'), (1, '#c86ab0')]))
                    with p.clip(q):
                        wheel(p, 3, -14, 9, t, k=.5, cabins=False)
                        p.box(-14, -36, 14, -31.5, '#7a3f94')
                        kid(p, -5.5, -33.5, 20, 1, t, False)
                    word(p, 'JUST YOU', -.5, -43.6, 5.4, '#4a1a74')
                elif n == 1:                                                                    # the message
                    p.box(-10.5, -47, 12, -2, '#04101f', .4, r=3)
                    p.box(-11.5, -46, 11, -1, '#1a1440', edge='#8fe0ff', ew=.8, r=3)
                    p.box(-9.6, -42.5, 9.1, -4.4, p.shade(0, -4, 0, -43, [(0, '#e9fbff'), (1, '#b8e4f6')]), r=1.4)
                    for y0, a, b, c in ((-9.5, -8.4, 4, '#ffffff'), (-17.5, -3.6, 7.9, '#ff9ccb'), (-25.5, -8.4, 5.4, '#ffffff'), (-33.5, -1, 7.9, '#ff9ccb')):
                        g = eo((t - m - .1 - (-9.5 - y0) * .012) / .2)
                        if g > 0:
                            p.box(a, y0 - 5.4, mix(a, b, g), y0 + .4, c, edge='#7ab0cc', ew=.25, r=1.8)
                            p.line([(a + 1.6, y0 - 1.7), (mix(a, b, g) - 1.8, y0 - 1.7)], '#7a6a9c', .7)
                            p.line([(a + 1.6, y0 - 3.6), (mix(a, b, g * .7) - 1.2, y0 - 3.6)], '#7a6a9c', .7)
                else:                                                                           # the date
                    p.box(-13, -45, 14, -2, '#04101f', .4)
                    p.box(-14, -44, 13, -1, '#fffaf2', r=1)
                    p.box(-14, -11, 13, -1, '#ff5fa8', r=1)
                    for q in (-8, 7):
                        p.disc(q, -2, 1.3, '#1a1440')
                    word(p, 'JULY', -.5, -9.3, 7.4, '#fffaf2')
                    for r_ in range(4):
                        for c_ in range(6):
                            p.box(-12.4 + c_ * 4.1, -19 - r_ * 6.2, -9.2 + c_ * 4.1, -14.3 - r_ * 6.2, '#d9c9ea', r=.5)
                    g = cl((t - m - .15) / .3)
                    p.line([(1.6 + 4.2 * math.cos(v), -29.2 + 4.0 * math.sin(v)) for v in np.linspace(1.2, 1.2 + 6.6 * g, 26)], '#e0356a', 1.1)
                p.box(-1.1, -3.4, 1.1, 2.4, '#ffcf8a', edge='#7a4a1e', ew=.25, r=.4)              # a clothes peg


# --- the first picture, kept as a photograph for the end ------------------------------------------
_still = {}


def opening_view(f, u=0.):
    f.view(mix(.30, .16, u), mix(2.34, 2.40, u), mix(112, 117, u))


def still(scene):
    if scene.name not in _still:
        g = Frame(scene, 0., 60)
        opening_view(g)
        dusk(g)
        far(g)
        lane(g)
        g.bloom(.55, 178)
        _still[scene.name] = g.done()
    return _still[scene.name]


def inset(f, img, x, y, w, turn=0., a=1.):
    """Lay a finished picture into the world: centre (x, y), width w."""
    f._bake()
    sx, sy = f.px(x, y)
    k, r = w * f.z / W, math.radians(-turn)
    m = np.float32([[k * math.cos(r), -k * math.sin(r), 0], [k * math.sin(r), k * math.cos(r), 0]])
    m[:, 2] = np.float32([sx, sy]) - m[:, :2] @ np.float32([W / 2, MIDY])
    src = cv2.resize(img, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA) if k < .5 else img
    if k < .5:
        m[:, :2] *= 2
    layer = cv2.warpAffine(src, m, (W, H), flags=cv2.INTER_LINEAR)
    mask = cv2.warpAffine(np.full(src.shape[:2], 255, np.uint8), m, (W, H), flags=cv2.INTER_LINEAR)
    back = cv2.multiply(f.img, cv2.merge([255 - mask] * 3), scale=1 / 255)
    f.img = cv2.add(back, layer)


MIDY = H / 2
CARD = (-1.45, -32.05)                                                                             # where he holds the card up


def reading(f):
    """He lifts the card into the light, and we fall into its picture."""
    t, (a, b) = f.t, f.q[12]
    lift = eo((t - a + .05) / .55)
    end = f.scene.total
    dive = ss((t - (a + (b - a) * .42)) / (end - .20 - (a + (b - a) * .42)))
    w = 1.95
    x, y = CARD[0], mix(-36.0, CARD[1], lift)
    z = math.exp(mix(math.log(172), math.log(W / w), dive ** 1.1))
    sx = mix(-.45, x, ss(dive * 2.2))
    sy = mix(-32.35, y, ss(dive * 2.2))
    f.view(sx, sy, z, mix(930, MIDY, dive))
    dig(f)
    with f.world() as p:
        striker(p, 0, t)
        lantern(p, t)
        clerk(p, .95, -34.8, t, look=-.8, arm=(-1.35, .75 + .5 * lift), nap=.5)
        pile(p)
        h = w * H / W
        p.lamp(x, y, 3.2, rgb(YEL), .55)
        p.box(x - w / 2 - .10 + .06, y - h / 2 - .44, x + w / 2 + .16, y + h / 2 + .04, '#12041e', .4)
        p.box(x - w / 2 - .10, y - h / 2 - .40, x + w / 2 + .10, y + h / 2 + .10, '#ffd83d', r=.05)
        word(p, 'REAL', x + .05, y - h / 2 - .33, .30, '#0b7fa0', turn=3)
    inset(f, still(f.scene), x, y, w)
    if dive < .55:
        with f.world() as p:
            for k in range(3):                                                                     # his fingers on the edge
                p.line([(x + w / 2 + .20, y - .75 + .17 * k), (x + w / 2 - .06, y - .72 + .17 * k)], '#e9ab92', .15)


# --- all lines ---------------------------------------------------------------------------------------
def draw(f):
    i, t, q = f.i, f.t, f.q
    if i <= 1:
        gone = when(q, 0, 'he was never') + .10
        u = ss(t / 2.2)
        if i == 0:
            opening_view(f, u)
        else:
            k = ss((f.since(1) + .15) / .55)
            f.view(mix(.16, GATE - .3, k), mix(2.40, 2.95, k), mix(117, 104, k) + 5 * ss(f.since(1) / 3))
        dusk(f)
        far(f)
        after = t - gone
        here = 1 - ss(after / .22)
        lane(f, here, None if after < 0 else after)
        if i == 1:
            gate(f)
        if 0 < after < .16:
            f.veil('#ffffff', .75 * (1 - after / .16))
        f.bloom(.55, 178)
        sign(f, 'YOU MET HIM', 425, 215, -1, gone)
        sign(f, 'NEVER THERE', 425, 215, gone, q[1][0] - .1, '#ffd84a', 2.5)
    elif i == 2:
        readers(f)
        f.bloom(.35, 205)
        sign(f, 'A FAKE AD', 300, 175, when(q, 2, 'people'), q[3][0] - .1, turn=-2)
    elif i == 3:
        go = when(q, 3, 'thirty')
        f.view(0, mix(18.6, 17.4, ss(f.since(3) / 3)), mix(21.0, 23.0, ss(f.since(3) / 3.4)))
        lit = 3 * cl((t - go) / .8)
        dig(f, lit=lit)
        f.bloom(.5, 178)
        n = int(round(30 * eo((t - go) / .3)))
        if t > go - .05:
            sx, sy = f.px(0, 27.5)
            k = eo((t - go) / .25)
            f.s.dot(sx, sy, 232 * k, (.10, .03, .22), .86)
            f.s.ring(sx, sy, 232 * k, (1, .85, .29), .9, 9)
            sign(f, f'{n}%', sy + 85, 235, go - .05, q[4][0] - .08, '#ffd84a', 0)
    elif i in (4, 5):
        go = when(q, 4, 'forty')
        fall_ = when(q, 5, 'the reason')
        if i == 4:
            f.view(0, mix(5.6, 6.3, ss(f.since(4) / 2.6)), mix(48, 53, ss(f.since(4) / 2.8)))
        else:
            k = ss((t - fall_ + .1) / 1.35)
            f.view(0, mix(6.3, -20.5, k), mix(53, 40, math.sin(k * math.pi / 2)))
        dig(f)
        if f.cy < 0:
            shift(f)
        lit = 3 * cl((f.since(4) + .1) / .3) + cl((t - go) / .3)
        up = ss((t - when(q, 4, 'cardboard') + .12) / .28) if i == 4 else 1
        stage(f, lit, up * (1 + .08 * math.sin(min(1, up) * math.pi)))
        if i == 5 and t > fall_:
            with f.world() as p:
                for k in range(16):                                                                   # speed lines of the drop
                    x = -12 + 24 * ((k * .618) % 1)
                    y = f.cy + ((k * .37 + t * 2.2) % 1 - .5) * 46
                    p.line([(x, y), (x, y + 5)], '#ffffff', .05, .35 * math.sin(math.pi * cl((t - fall_) / 1.2)))
        f.bloom(.45, 182)
        if i == 4:
            sign(f, '30%', 520, 225, q[4][0] - .05, go, turn=0)
            sign(f, '40%', 520, 290, go, q[5][0] - .06, '#ffd84a', 0)
        else:
            sign(f, '6 OF 10: NO', 500, 180, q[5][0] - .05, when(q, 5, 'some were') - .04)
            sign(f, '4 OF 10: YES', 500, 180, when(q, 5, 'some were') - .04, fall_ + .05, '#ffd84a', 2.5)
    elif i in (6, 7):
        go = when(q, 6, 'and one very')
        if i == 6:
            cx, cy, z = f.track([(6, (0, -20.5, 19)), ((6, .1), (0, -25, 15.4)), ((6, go - q[6][0] - .05), (.4, -31.2, 66))], 1.0)
            z *= 1 + .03 * ss(f.since(6) / 3)
        else:
            cx, cy, z = f.track([(7, (.6, -31.4, 90)), ((7, .1), (1.6, -31.9, 118)), ((7, when(q, 7, 'he forgets') - q[7][0]), (-1.05, -32.55, 190))], .7)
        f.view(cx, cy, z)
        dig(f, wheel_=i == 6)
        if i == 6:
            flow(f)
        vivid = when(q, 7, 'vivid')
        who = when(q, 7, 'who sent')
        ring = eo((t - vivid + .32) / .32) if i == 7 else .16 + .12 * math.sin(t * 2.4)
        with f.world() as p:
            striker(p, ring, t)
            clerk(p, .55, -34.8, t, busy=1. if i == 6 else 0, look=(.9 if ring > .5 and t < who - .4 else -.8) if i == 7 else 0., nap=.6 + .4 * math.sin(t * 1.4) if i == 6 else .2,
                  arm=None if i == 6 else (-1.15, .30 + .04 * math.sin(t * 5)))
            lantern(p, t)
            pile(p)
            if i == 6:
                capsule(p, DUCT[4:], (t * .5) % 1, .42)
        if i == 7:
            y = mix(-33.9, -34.0, 1)
            with f.world() as p:
                p.lamp(-1.75, -33.8, 3.2, rgb(YEL), .5)
            k = eo((f.since(7) + .05) / .35)
            f.art(page(), -1.62, mix(-34.9, -33.72, k), turn=6 + 1.5 * math.sin(t * 2), scale=.0235, pivot=(30, 40))
            with f.world() as p:
                with p.at(-1.62, mix(-34.9, -33.72, k), 6 + 1.5 * math.sin(t * 2), .0235):
                    with p.at(-30, -40):
                        sheen(p, t, speed=.6)
                p.disc(-.72, -34.42, .17, '#e9ab92')
                for j in range(3):
                    p.line([(-.80 + .02 * j, -34.36 + .10 * j), (-.98 + .02 * j, -34.33 + .10 * j)], '#e9ab92', .09)
                sw = 10 * math.sin(t * 2.6)                                                            # the tag nobody reads
                with p.at(-2.32, -33.05, sw - 8):
                    p.line([(0, 0), (0, -.34)], '#fff0dc', .02)
                    p.poly([(-.70, -.98), (.70, -.98), (.70, -.48), (.20, -.34), (-.20, -.34), (-.70, -.48)], '#fff4e2', edge='#a8622a', ew=.025)
                    p.disc(0, -.44, .045, '#4a1a74')
                    word(p, 'FROM:', -.38, -.80, .22, '#4a1a74')
                    p.line([(-.12, -.80), (.60, -.80)], '#4a1a74', .02)
                    if t > who - .15 and int(t * 5) % 2:
                        p.poly([(-.74, -1.02), (.74, -1.02), (.74, -.30), (-.74, -.30)], None, edge='#ff3a5a', ew=.05)
        f.bloom(.42, 188)
        sign(f, 'VIVID!', 640, 215, vivid - .1, when(q, 7, 'he forgets') + .1, '#ffd84a', 5)
        sign(f, 'FROM WHO?', 470, 190, who - .15, q[8][0] - .08, turn=-2)
    elif i == 8:
        drawer(f)
        f.bloom(.35, 200)
    elif i == 9:
        stamping(f)
        f.bloom(.35, 205)
    elif i == 10:
        closing(f)
        f.bloom(.5, 170)
        ad, vil = when(q, 10, 'just a page'), when(q, 10, 'no villain')
        sign(f, 'NO HYPNOSIS', 440, 195, q[10][0] - .05, vil)
        sign(f, 'NO VILLAIN', 440, 205, vil, ad, turn=2.5)
        sign(f, 'JUST AN AD', 440, 215, ad, q[11][0] - .08, '#ffd84a')
    elif i == 11:
        evidence(f)
        f.bloom(.4, 195)
        sign(f, 'ASK FOR PROOF', 420, 175, when(q, 11, 'ask for') - .05, q[12][0] - .08, turn=-2)
    else:
        reading(f)
        f.bloom(.42 + .13 * cl(f.since(12)), 188) if f.z < 400 else None


def cover(f):
    f.view(0, -20.2, 16.2, 1010)
    dig(f, lit=0)
    flow(f)
    shift(f)
    with f.world() as p:
        p.box(-31.6, -90, 31.6, -7, '#1a0640', .34)
        p.lamp(0, -36, 30, rgb(YEL), .7)
    f.art(page(), 0, -34.5, turn=-7, scale=.50, pivot=(30, 40))
    with f.world() as p:
        with p.at(0, -34.5, -7, .50):
            with p.at(-30, -40):
                sheen(p, .75)
        with p.at(1, -38, 12, .46):
            p.box(-37, -15, 37, 15, '#ffffff', .82, r=3)
            for q, w in ((0, 2.6), (3.6, .9)):
                p.box(-37 + q, -15 + q, 37 - q, 15 - q, None, edge='#0b7fa0', ew=w, r=3)
            word(p, 'REAL', 0, -9.4, 25, '#0b7fa0')
    f.bloom(.45, 188)
    sign(f, 'IT NEVER', 330, 250, -1, 9, fit=930)
    sign(f, 'HAPPENED', 560, 270, -1, 9, '#ffd84a', fit=980)


def sound(m):
    q, at = m.q, lambda i, w: when(m.q, i, w)
    m.score('carnival', energy=.9, quiet=((at(10, 'no villain'), at(10, 'just a page')),))
    m.fx(m.crowd(3.2), 0, .22)
    m.fx(m.bell(1.2, 1046), .02, .22, .3)
    gone = at(0, 'he was never') + .10
    m.fx(m.whoosh(.35, 500, 6000), gone - .30, .5)
    m.fx(m.crack(), gone, .22)
    m.fx(m.boom(1.6, 42), gone, .7)
    m.fx(m.knock(150), gone + .55, .6)
    m.fx(m.knock(170), gone + .82, .25)
    m.fx(m.whoosh(.6, 300, 3500), m.at(1) - .2, .45, .4)
    m.fx(m.clank(300), at(1, 'wrong company'), .6, .2)
    m.fx(m.alarm(.45, 330), at(1, 'wrong company') + .02, .7, .2)
    for k in range(3):
        m.fx(m.tick(900), at(1, 'wrong park') + k * .09, .4)
    m.fx(m.alarm(.5, 262), at(1, 'wrong park') + .05, .7)
    m.fx(m.whoosh(.5, 1200, 7000), m.at(2) - .1, .35)
    m.fx(m.ping(91, 1.3), at(2, 'fake ad'), .35, -.2)
    m.fx(m.ping(95, 1.3), at(2, 'fake ad') + .09, .30, .2)
    for k in range(3):
        m.fx(m.bell(1.1, 784 * 2 ** (k * 4 / 12)), at(3, 'thirty') + k * .24, .34, k * .4 - .4)
    m.fx(m.whoosh(.35, 200, 1800, False), at(4, 'cardboard') - .2, .5)
    m.fx(m.knock(120), at(4, 'cardboard') + .12, .8)
    m.fx(m.bell(1.3, 1568), at(4, 'forty'), .42)
    fall_ = at(5, 'the reason')
    m.fx(m.whoosh(1.4, 180, 3200, False), fall_ - .05, .7)
    m.fx(m.rumble(1.8, 100), fall_, .5)
    m.fx(m.boom(2, 38), m.at(6) - .02, .6)
    for k in range(9):
        m.fx(m.tick(700 + 60 * (k % 3)), m.at(6) + .15 + k * .21, .22, (-1) ** k * .6)
    m.fx(m.rush(1.1, 500, 2600), at(6, 'and one very') - .2, .28)
    vivid = at(7, 'vivid')
    m.fx(m.knock(140), vivid - .32, .8)
    m.fx(m.whoosh(.32, 400, 5200), vivid - .32, .45, .4)
    m.fx(m.bell(1.8, 1318), vivid, .55, .4)
    m.fx(m.ping(62, 1.4), at(7, 'who sent'), .45)
    m.fx(m.ping(61, 1.4), at(7, 'who sent') + .28, .4)
    m.fx(m.rush(.8, 700, 4200), at(8, 'slides') - .3, .4)
    m.fx(m.knock(210), at(8, 'slides') + .42, .6)
    m.fx(m.ping(84, 1.), at(8, 'birthday'), .3, -.4)
    for k in range(4):
        m.fx(m.tick(2100), at(8, 'bike') - .2 + k * .06, .3, .4)
    hit = at(9, 'real') - .02
    m.fx(m.boom(2.2, 40), hit, 1.)
    m.fx(m.knock(95), hit, 1.)
    m.fx(m.clank(170), hit + .02, .5)
    m.fx(m.rush(q[10][1] - m.at(10) + .3, 250, 1400), m.at(10) - .1, .30)
    m.fx(m.boom(1.8, 36), at(10, 'no villain'), .6)
    m.fx(m.whoosh(.7, 400, 4000, False), at(10, 'just a page') - .1, .5)
    m.fx(m.rush(1.0, 900, 5000), at(10, 'advertising'), .3)
    m.fx(m.whoosh(.4, 900, 4000), m.at(11) - .1, .3)
    for k, w in enumerate(('photo', 'message', 'a date')):
        m.fx(m.knock(330 + 60 * k), at(11, w) - .08, .6, k * .5 - .5)
        m.fx(m.ping(76 + 4 * k, 1.2), at(11, w) - .05, .34, k * .5 - .5)
    m.fx(m.tick(1200), m.at(12), .4)
    m.fx(m.whoosh(1.0, 250, 3600), m.at(12) + .8, .5)
