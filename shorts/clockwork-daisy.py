"""A stained-glass window at night. You pull petals from a daisy, and every pull winds the clockwork in its heart.

Every shape is a pane: a flat colour between lead lines, lit from behind by one light that wanders. kiln() adds the streaks of the glass and that light.
Units: ten pixels at the usual distance. The heart of the flower is at (4, 17), the ground at y = -40.
"""
import functools
import math

import cv2
import numpy as np

from studio.cut import C, H, W, Art, cl, col, eo, mix, ss
from studio.mind import curve, mix_hex

ID = 'clockwork-daisy'
TOPIC = 'Uncertainty and romantic attraction'
KIND = 'inside the trick'
OBJECT = 'a stained-glass daisy with clockwork in its heart'
TITLE = 'Why You Want the One Who Keeps You Guessing'
ABOUT = ('Not knowing whether somebody likes you keeps them on your mind. In a 2011 study by Erin Whitchurch, Timothy Wilson and Daniel Gilbert, 47 women at one university were most drawn to men '
         'whose interest was left open. It was a small study with invented profiles. Six studies published in 2018 by Gurit Birnbaum, Harry Reis and colleagues found the opposite: '
         'people desired those who were clearly interested in them more. The daisy is a picture.')
TAGS = ['Dark Psychology', 'Mixed Signals', 'Dating Psychology', 'Overthinking', 'Psychology Facts']
SOURCES = [
    ('47 women; men who liked them best, about average, or uncertain; the uncertain group was the most attracted', 'https://www.eurekalert.org/news-releases/713616'),
    ('The original paper: uncertain women also thought about the men more often than women who knew they were liked best; the profiles were fictitious', 'https://dtg.sites.fas.harvard.edu/Whitchurch%20et%20al%20(2011).pdf'),
    ('Six studies (2018): certainty about the interest of the other person raised desire, uncertainty lowered it', 'https://www.sciencedaily.com/releases/2018/06/180608003206.htm'),
    ('Harry Reis on the idea that keeping people guessing works', 'https://www.rochester.edu/newscenter/relationships-uncertainty-are-you-really-in-to-me-323512/'),
]
LINES = [
    ('*Maybe* they like you.|That *maybe* keeps you up.', None, .28),
    ('One petal says *yes.*|The next says *no.*', None, .28),
    ('But look in the middle.|Every pull winds a *spring.*', None, .32),
    ('So you pull *again.*|And you think of them *more.*', None, .30),
    ('In a small study, *forty-seven* women|looked at profiles of men.', None, .26),
    ('Some heard: he likes you *best.*|Some heard: *maybe.*', None, .30),
    ('The *maybes* won.', None, .62),
    ('Then came *six* newer studies.|And *maybe* lost.', None, .30),
    ('People wanted the one|who clearly wanted *them.*', None, .32),
    ('Guessing keeps you *busy.*|It never keeps you *warm.*', None, .30),
    ('So put the flower down,|and *ask.*', None, .16),
]

LEAD, LEADL = '#0c0a18', '#6f6b8c'
RUBY, AMBER, GOLDG, EMER, COBALT, VIOLET, OPAL, ROSE = '#d3173f', '#f08a1c', '#ffc93c', '#1f9d5f', '#1f4fd0', '#6c2fb8', '#fbf4e2', '#f26a8d'
SKINS = ('#f3c49a', '#c98a5c')
HX, HY, HR = 4., 17., 12.5                                                        # the heart of the flower
GROUND = -40.
N = 13                                                                            # petals


# --- glass ------------------------------------------------------------------------------------
@functools.lru_cache(None)
def texture():
    """Streaks, waves and small bubbles of hand-made glass."""
    r = np.random.default_rng(8)
    a = cv2.resize(r.normal(size=(W // 90, H // 14)).astype(np.float32).T, (W, H), interpolation=cv2.INTER_CUBIC) * .05
    b = cv2.resize(r.normal(size=(H // 120, W // 60)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC) * .09
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    c = .045 * np.sin(x * .022 + 2.2 * np.sin(y * .006) + y * .011)
    g = 1 + a + b + c
    for u, v, s in zip(r.uniform(0, W, 420), r.uniform(0, H, 420), r.uniform(1.5, 4, 420)):
        cv2.circle(g, (int(u), int(v)), int(s), 1.28, 1, cv2.LINE_AA)
    return np.clip(g, .6, 1.45)


def kiln(f, x, y, reach=60., low=.50, high=1.28, warm=0., bloom=.62):
    """Light from behind: a soft sun or moon at (x, y), and the texture of the panes."""
    f._bake()
    sx, sy = f.px(x, y)
    yy, xx = np.mgrid[0:H:8, 0:W:8].astype(np.float32)
    d = ((xx - sx) ** 2 + (yy - sy) ** 2) / (reach * f.z) ** 2
    k = low + (high - low) * np.exp(-d)
    k = cv2.resize(k, (W, H), interpolation=cv2.INTER_LINEAR) * texture()
    tint_ = np.float32([1 - .22 * warm, 1 - .03 * warm, 1 + .10 * warm])
    f.img = np.clip(f.img.astype(np.float32) * k[..., None] * tint_, 0, 255).astype(np.uint8)
    f.bloom(bloom, 178)


def pane(p, pts, c, w=.75, a=1.):
    """One piece of glass in its lead."""
    p.c.set_line_join(C.LINE_JOIN_ROUND)
    p.poly(pts, c, a)
    p.poly(pts, None, a, edge=LEAD, ew=w)


def word(p, text, x, y, size, colour, a=1., turn=0., lead=.10):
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
    c.set_line_join(C.LINE_JOIN_ROUND)
    if lead:
        c.set_source_rgba(*col(LEAD, a))
        c.set_line_width(size * lead * 2)
        c.stroke_preserve()
    c.set_source_rgba(*col(colour, a))
    c.fill()
    c.restore()


PAL = dict(night=('#5470e8', '#3b46c4', '#2c2f9c', '#241f78', '#1a1658', '#120f42'), study=('#3fc9b0', '#1fa08e', '#157a78', '#115e68', '#0d4655', '#0a3244'),
           dawn=('#ffd36b', '#ffab5c', '#f57f6c', '#dd5a82', '#a83f8c', '#6c2f86'), ember=('#b7406a', '#8c2a6a', '#641f63', '#461a55', '#301344', '#1f0d33'))


@functools.lru_cache(None)
def sky_glass(kind, cx, cy, seed=1, star=True):
    """Background panes in rings around the light."""
    def paint(p):
        r = np.random.default_rng(seed)
        p.box(-90, -130, 90, 130, LEAD)
        tones = PAL[kind]
        radii = [6, 24, 38, 54, 72, 92, 116, 150, 190]
        count = [10, 14, 18, 22, 24, 28, 30, 32]
        for n, (r0, r1, k) in enumerate(zip(radii, radii[1:], count)):
            off = r.random() * 6
            edge0 = lambda a, n=n: radii[n] * (1 + .035 * math.sin(a * 5 + n))
            edge1 = lambda a, n=n: radii[n + 1] * (1 + .035 * math.sin(a * 5 + n + 1))
            cuts = np.sort((np.arange(k) + .35 * r.random(k)) / k * 2 * math.pi + off)
            for a0, a1 in zip(cuts, np.append(cuts[1:], cuts[0] + 2 * math.pi)):
                us = np.linspace(a0, a1, 7)
                q = [(cx + edge0(a) * math.cos(a), cy + edge0(a) * math.sin(a)) for a in us] + [(cx + edge1(a) * math.cos(a), cy + edge1(a) * math.sin(a)) for a in us[::-1]]
                c = mix_hex(tones[min(n, 5)], tones[min(n + 1, 5)], r.random())
                c = mix_hex(c, VIOLET if kind in ('night', 'ember') else COBALT if kind == 'study' else ROSE, .28 * r.random())
                c = tuple(cl(v * (.84 + .34 * r.random())) for v in c)
                pane(p, q, c, .7)
                if star and n > 1 and r.random() < .16:                                # a small star set into the pane
                    m = (a0 + a1) / 2
                    x, y = cx + (r0 + r1) / 2 * math.cos(m), cy + (r0 + r1) / 2 * math.sin(m)
                    s = 1.3 + 1.5 * r.random()
                    pane(p, [(x + s * (1 if j % 2 == 0 else .36) * math.cos(j * math.pi / 4), y + s * (1 if j % 2 == 0 else .36) * math.sin(j * math.pi / 4)) for j in range(8)], GOLDG, .4)
    return Art(-88, -125, 88, 125, 9, paint)


def meadow(p, t, tone=EMER, seed=4, y=GROUND):
    """Panes of grass along the bottom."""
    r = np.random.default_rng(seed)
    for row, (d, c) in enumerate(((5, '#1c7a5a'), (0, tone), (-9, '#14614f'), (-22, '#0f4a48'), (-38, '#0b3540'))):
        xs = np.linspace(-90, 90, 15 + row)
        top = [(x, y + d + 2.4 * math.sin(x * .07 + row * 2)) for x in xs]
        for (x0, y0), (x1, y1) in zip(top, top[1:]):
            k = .8 + .4 * r.random()
            pane(p, [(x0, y0), (x1, y1), (x1 + 2 * (row % 2), y1 - 26), (x0 + 2 * (row % 2), y0 - 26)], tuple(cl(v * k) for v in col(c)[:3]), .7)


# --- the flower -----------------------------------------------------------------------------------
def petal(p, x, y, a, r0=11., r1=35., w=6.6, tone=OPAL, s=1., k=1.):
    """A petal in two panes, its root at (x, y), pointing along a (degrees)."""
    with p.at(x, y, a, s):
        left = curve([(r0, 0), (r0 + 4, w * .55), (mix(r0, r1, .62), w), (r1 - 2.2, w * .62), (r1, 0)], 7, False)
        right = [(u, -v) for u, v in left]
        pane(p, left, tuple(cl(v * 1.0) for v in col(tone, k)[:3]), .8, k)
        pane(p, right, tuple(cl(v * .86) for v in col(tone)[:3]), .8, k)
        p.line([(r0 + 1, 0), (r1 - 1, 0)], LEADL, .2, .7 * k)


def cog(p, x, y, r, turn, n=10, tone='#e0982e'):
    q = []
    for k in range(n):
        a = turn + k * 2 * math.pi / n
        d = math.pi / n
        for e, v in ((-.62, .84), (-.38, 1.12), (.38, 1.12), (.62, .84)):
            q.append((x + r * v * math.cos(a + d * e), y + r * v * math.sin(a + d * e)))
    pane(p, q, tone, .55)
    p.disc(x, y, r * .64, '#3a1846', edge=LEAD, ew=.45)
    for k in range(5):
        a = turn + k * 2 * math.pi / 5
        p.line([(x, y), (x + r * .68 * math.cos(a), y + r * .68 * math.sin(a))], LEAD, r * .30)
        p.line([(x, y), (x + r * .72 * math.cos(a), y + r * .72 * math.sin(a))], tone, r * .17)
    p.disc(x, y, r * .22, RUBY, edge=LEAD, ew=.4)


def heart_(p, x, y, r, tone=RUBY, a=1., w=.7):
    pts = [(x + r * .0625 * 16 * math.sin(u) ** 3, y + r * .0625 * (13 * math.cos(u) - 5 * math.cos(2 * u) - 2 * math.cos(3 * u) - math.cos(4 * u))) for u in np.linspace(0, 2 * math.pi, 40, endpoint=False)]
    pane(p, pts, tone, w, a)
    p.line([(x, y + r * .31), (x - r * .2, y - r * .2), (x, y - r * 1.0)], LEAD, w * .7, a)


def works(p, x, y, r, turn, wind, t=0., open_=1.):
    """The heart of the flower, its yellow cap taken off: cogs, a pawl, and the spring that every pull winds tighter."""
    p.disc(x, y, r, '#2a0f3a', edge=LEAD, ew=1.0)
    p.lamp(x, y, r, '#ff8a2a', .25 + .35 * wind)
    with p.clip([(x + r * .98 * math.cos(a), y + r * .98 * math.sin(a)) for a in np.linspace(0, 6.283, 50)]):
        cog(p, x - .56 * r, y + .42 * r, .46 * r, -turn * 1.3, 11)
        cog(p, x + .60 * r, y + .52 * r, .36 * r, turn * 1.7 + .2, 9, '#c9782a')
        cog(p, x + .58 * r, y - .56 * r, .42 * r, -turn * 1.4, 10)
    c = (x - .02 * r, y - .16 * r)                                                    # the spring
    R = .56 * r
    p.disc(*c, R * 1.08, '#3b1246', edge=LEAD, ew=.7)
    turns = mix(2.4, 5.0, wind)
    outer = mix(.98, .74, wind) * R
    pts = []
    for u in np.linspace(0, 1, int(turns * 26)):
        a = turn + u * turns * 2 * math.pi
        n = mix(.14 * R, outer, u ** .9)
        pts.append((c[0] + n * math.cos(a), c[1] + n * math.sin(a)))
    thick = mix(.070, .044, wind) * r
    p.line(pts, LEAD, thick + .032 * r)
    p.line(pts, mix_hex('#ffd25a', '#ff5a2a', wind), thick)
    p.line([pts[-1], (c[0] + R * 1.02 * math.cos(turn + turns * 2 * math.pi), c[1] + R * 1.02 * math.sin(turn + turns * 2 * math.pi))], '#ffd25a', thick)
    p.disc(*c, .13 * r, GOLDG, edge=LEAD, ew=.5)
    for k in range(18):                                                               # the yellow cap, cut away on the right
        a0, a1 = math.radians(20 * k + 1), math.radians(20 * k + 19)
        if k in (0, 1, 17) and open_ > .5:
            continue
        g = .85 + .15 * math.sin(k * 2.2)
        pane(p, [(x + n * math.cos(a), y + n * math.sin(a)) for n, a in ((r * .99, a0), (r * 1.26, a0), (r * 1.26, a1), (r * .99, a1))], tuple(cl(v * g) for v in col(AMBER if k % 2 else GOLDG)[:3]), .55)


def stem(p, x=HX, y=HY, bottom=GROUND - 4):
    mid = [(x, y - 10), (x + 3, mix(y, bottom, .45)), (x - 2, bottom)]
    line = curve(mid, 10, False)
    left, right = [(a - 1.3, b) for a, b in line], [(a + 1.3, b) for a, b in line]
    pane(p, left + right[::-1], '#35b36b', .7)
    for d, v, n in ((1, .50, 20), (-1, .74, 16)):
        x0, y0 = line[int(v * (len(line) - 1))]
        up = curve([(x0, y0), (x0 + d * n * .45, y0 + 7.5), (x0 + d * n, y0 + 6)], 7, False)
        low = curve([(x0 + d * n, y0 + 6), (x0 + d * n * .6, y0 + .4), (x0, y0)], 7, False)
        pane(p, up + [(x0 + d * n * .5, y0 + 3.4)], '#2fa866', .6)
        pane(p, low + [(x0 + d * n * .5, y0 + 3.4)], '#17795a', .6)


def angle_of(k):
    return 90 + 360 * (k + .5) / N


def daisy(p, t, gone=(), turn=0., wind=.3, sway=0., tones=None, x=HX, y=HY, s=1., with_stem=True):
    """The flower. gone: petals that are already pulled."""
    if with_stem:
        stem(p, x, y)
    with p.at(x, y, sway, s):
        for k in list(range(0, N, 2)) + list(range(1, N, 2)):
            if k not in gone:
                breathe = .5 * math.sin(t * 2 + k)
                petal(p, 0, 0, angle_of(k) + breathe, tone=(tones or {}).get(k, OPAL if k % 2 else '#e9eefc'), w=7.0)
        works(p, 0, 0, HR, turn, wind, t)


# --- people --------------------------------------------------------------------------------------------
def limb(p, a, b, w0, w1, tone):
    d = math.hypot(b[0] - a[0], b[1] - a[1]) or 1
    nx, ny = -(b[1] - a[1]) / d, (b[0] - a[0]) / d
    pane(p, [(a[0] + nx * w0, a[1] + ny * w0), (b[0] + nx * w1, b[1] + ny * w1), (b[0] - nx * w1, b[1] - ny * w1), (a[0] - nx * w0, a[1] - ny * w0)], tone, .7)


def saint(p, x, y, h, robe=RUBY, robe2='#8f1038', skin=SKINS[0], hair='#3a1a14', face=1, arms=((40, 62), (-20, 20)), lean=0., long=True, halo=None, legs='#27357e', step=0.):
    """A plain person of glass, faceless. Arms: (upper, lower) in degrees, 0 forward, 90 up."""
    ray = lambda q, deg, n: (q[0] + n * math.cos(math.radians(deg)), q[1] + n * math.sin(math.radians(deg)))
    s = h / 50.
    with p.at(x, y, lean * face, s, sx=s * face):
        if halo:
            p.disc(0, 43.5, 9.6, halo, edge=LEAD, ew=.8)
            for k in range(10):
                a = k * math.pi / 5
                p.line([(6 * math.cos(a), 43.5 + 6 * math.sin(a)), (9.6 * math.cos(a), 43.5 + 9.6 * math.sin(a))], LEAD, .5)
        def arm(pair, tone):
            q = (0, 33.)
            e = ray(q, pair[0], 9.5)
            w = ray(e, pair[1], 9.)
            limb(p, q, e, 2.7, 2.3, tone)
            limb(p, e, w, 2.3, 1.8, tone)
            p.disc(*ray(w, pair[1], 1.6), 1.9, skin, edge=LEAD, ew=.6)
        arm(arms[1], robe2)
        for d in (-1, 1):
            k = d * (2.3 + 6 * step)
            limb(p, (d * 1.8, 18), (k, 2), 2.2, 1.7, legs)
            pane(p, [(k - 2, 0), (k + 4.6, 0), (k + 3.4, 2.6), (k - 2, 3)], AMBER, .6)
        front = curve([(0, 37), (4.4, 36), (6.2, 30), (4.8, 23), (8.2, 10), (0, 9)], 6, False)
        back = curve([(0, 37), (-4.4, 36), (-6.2, 30), (-4.8, 23), (-8.2, 10), (0, 9)], 6, False)
        pane(p, front, robe, .7)
        pane(p, back, robe2, .7)
        pane(p, [(-5, 24.4), (5, 24.4), (5, 21.8), (-5, 21.8)], GOLDG, .5)
        pane(p, [(-1.6, 36), (1.8, 36), (1.6, 39.5), (-1.4, 39.5)], skin, .5)
        if long:
            pane(p, curve([(-4.6, 47), (0, 50.4), (2, 46), (-2, 38), (-5, 30.5), (-8, 33), (-7, 41)], 6), hair, .7)
        p.disc(.4, 43.6, 5.2, skin, edge=LEAD, ew=.7, squash=1.1)
        pane(p, curve([(-5.3, 42.5), (-5, 47.6), (0, 50.2), (5, 48.2), (5.5, 45.4), (1, 46.6), (-2.6, 43.2)], 6), hair, .6)
        arm(arms[0], robe)


def lancet(p, x, y, w, h, tone, frame='#2a2440', lit=1., ring=True):
    """A pointed window; its floor is at y."""
    def arch(d):
        a, top = w / 2 + d, y + h - w * .9
        left = [(x - a, y - d)] + [(x - a + 2 * a - 2 * a * math.cos(u), top + 2 * a * math.sin(u) * .98) for u in np.linspace(0, math.pi / 3, 14)]
        return left + [(2 * x - q, v) for q, v in left[::-1]]
    if ring:
        p.poly(arch(2.0), frame, edge=LEAD, ew=.8)
    q = arch(0)
    p.poly(q, tone)
    return q


# --- time -------------------------------------------------------------------------------------------------
def cue(q, i, n=1):
    w = [len(x.replace('*', '')) + 3 for x in LINES[i][0].split('|')]
    return q[i][0] + (q[i][1] - q[i][0]) * sum(w[:n]) / sum(w)


YOU = dict(x=-25, y=GROUND - 1, h=47, robe=RUBY, robe2='#8f1038')
START_GONE = (3,)


def puller(p, t, k, lean=0.):
    """You, one hand on the stem side, the other at a petal. k 0: hand at the flower, 1: pulled back."""
    saint(p, **YOU, arms=((mix(48, 34, k), mix(40, 98, k)), (-30, 8)), lean=mix(-2, 5, k) + lean)


def loose(p, t, n=7, a=1., seed=2, tones=(OPAL, '#e9eefc'), x0=-52, x1=52, top=70., bottom=-52., speed=.10):
    """Petals in the air."""
    r = np.random.default_rng(seed)
    for b, c, d, e in r.random((n, 4)):
        u = (b + t * speed * (.7 + .6 * d)) % 1
        petal(p, mix(x0, x1, c) + 5 * math.sin(t * 1.3 + 9 * d), mix(top, bottom, u), 360 * e + 60 * math.sin(t * 1.1 + b * 9), 0, 20, 5.4, tones[int(e * 9) % len(tones)], .62, a)


def draw(f):
    i, t, q = f.i, f.t, f.q
    moon = lambda: (HX + 3 * math.sin(t * .7), HY + 3 * math.cos(t * .6))
    if i in (0, 1):
        late = cue(q, i)
        if i == 0:
            f.view(*f.track([(0, (0, 7, 10.0)), ((0, late - q[0][0]), (1, 9, 10.6))], 1.2))
        else:
            f.view(*f.track([(1, (-6, 9, 11.6)), ((1, late - q[1][0] - .1), (-7, 6, 12.6))], .6))
        f.art(sky_glass('night', HX, HY))
        pulls = [(.12, 4)] if i == 0 else [(q[1][0] + .12, 5), (late - .05, 2)]
        turned = sum(eo((t - a) / .4) for a, _ in pulls if t > a)
        gone = set(START_GONE) | ({4} if i == 1 else set()) | {k for a, k in pulls if t > a + .05}
        with f.world() as p:
            meadow(p, t)
            hot = max([1 - abs(t - a - .1) / .3 for a, _ in pulls] + [0])
            loose(p, t, 5)
            daisy(p, t, gone, turned * .9 + .25 * t, .30 + .12 * turned + .25 * (i == 1), 2.5 * hot * math.sin(t * 30) * .5 + 1.2 * math.sin(t * 1.6),
                  {5: '#ffd873', 2: '#8cb8ff'} if i == 1 else None)
            reach = max([ss((t - a) / .3) for a, _ in pulls if t > a] + [0]) if i == 0 else ss((t - q[1][0] - .12) / .3) * (1 - ss((t - late + .35) / .25)) + ss((t - late + .05) / .3)
            puller(p, t, reach)
            for a, k in pulls:
                u = t - a - .05
                if u > 0:
                    b = math.radians(angle_of(k))
                    sx, sy = HX + 22 * math.cos(b), HY + 22 * math.sin(b)
                    if i == 0:
                        ex, ey = -21, 20
                        x, y = mix(sx, ex, eo(u / .5)), mix(sy, ey, eo(u / .5)) - 3.2 * max(0, u - .6) ** 1.6
                        petal(p, x, y, 130 + 60 * eo(u / .5) + 40 * max(0, u - .6), -11, 12, 6.6, OPAL)
                    elif u < (late - q[1][0] - .15 if k == 5 else 9):
                        x, y = mix(sx, -20, eo(u / .35)), mix(sy, 32, eo(u / .35)) + .5 * math.sin(t * 5)
                        petal(p, x, y, mix(angle_of(k), 180, eo(u / .35)), -17, 17, 10.5, '#ffd34d' if k == 5 else '#5f9dff')
                        word(p, 'YES' if k == 5 else 'NO', x, y, 11, OPAL, ss((u - .12) / .1))
        kiln(f, *moon(), 52, .46, 1.34)
        if i == 0:
            f.big(0, 'MAYBE?', 290, 235, '#ffe7a8', delay=-.5)
    elif i in (2, 3):
        late = cue(q, i)
        if i == 2:
            f.view(*f.track([(2, (HX, HY - 2, 17)), ((2, .5), (HX, HY + 1.2, 32)), ((2, late - q[2][0]), (HX, HY + 2.2, 35))], .9))
            beats = [late + .05 + k * .32 for k in range(4)]
        else:
            f.view(*f.track([(3, (1, 10, 10.6)), ((3, late - q[3][0]), (1, 14, 13.0))], 1.0))
            beats = [q[3][0] - .1 + k * .24 for k in range(40)]
        n = sum(eo((t - a) / .18) for a in beats if t > a)
        kick = max([1 - (t - a) / .16 for a in beats if 0 < t - a < .16] + [0])
        wind = cl(.3 + .15 * n) if i == 2 else cl(.86 + .05 * math.sin(t * 9))
        f.art(sky_glass('night', HX, HY))
        if i == 3:                                                                    # the nights go round: moon, sun, moon
            a = t * 2.4
            with f.world() as p:
                for d, tone in ((0, '#f4f0d8'), (math.pi, '#ffb03a')):
                    x, y = HX + 46 * math.cos(a + d), HY + 50 * math.sin(a + d)
                    p.disc(x, y, 7, tone, edge=LEAD, ew=.8)
                    for k in range(8):
                        b = k * math.pi / 4 + t
                        p.line([(x + 7.5 * math.cos(b), y + 7.5 * math.sin(b)), (x + 11 * math.cos(b), y + 11 * math.sin(b))], tone, 1.0)
        gone = {(int(n) * 5 + 3) % N, (int(n) * 5 + 8) % N, (int(n) * 5) % N} if i == 3 else {3, 4, 5, 2}
        with f.world() as p:
            meadow(p, t)
            daisy(p, t, gone, n * .75, wind, 1.6 * kick)
            if i == 3:
                puller(p, t, .5 + .5 * math.cos((t - q[3][0]) * 2 * math.pi / .24))
                loose(p, t, 17, seed=6, speed=.42)
        if i == 2:
            with f.world() as p:
                p.lamp(HX, HY - 2, 9, '#ff9a3a', .25 + .3 * kick)
        kiln(f, HX, HY, 52 if i == 3 else 18, .46, 1.34, bloom=.55)
        if i == 2:
            f.big(2, 'IT WINDS UP', 285, 200, '#ffb84a', delay=late - q[2][0])
        else:
            f.big(3, 'AGAIN', 285, 230, '#ffe7a8', delay=late - q[3][0] - .1)
    elif i == 4:
        late = cue(q, 4)
        f.view(0, mix(2, 5, f.k(4, 0, 2.)), mix(9.4, 10.3, f.k(4, 0, 2.4)))
        f.art(sky_glass('study', 0, 6, 3, False))
        u = cl((t - q[4][0] + .15) / (q[4][1] - q[4][0] - .5))
        with f.world() as p:
            rose(p, t, 0, 6, u)
        kiln(f, 0, 6, 56, .42, 1.3)
        f.big(4, '47 WOMEN', 272, 215, '#ffffff', delay=.1)
    elif i in (5, 6):
        late = cue(q, 5)
        won = f.k(6, .05, .45) if i == 6 else 0
        f.view(mix(0, 9, won), mix(4, 5, won), mix(10.0, 11.4, won) + .2 * f.since(i))
        f.art(sky_glass('study', 0, 6, 3, False))
        a = ss((t - q[5][0]) / .3) * (1 - .72 * ss((t - late + .1) / .3))
        b = ss((t - late + .05) / .3)
        with f.world() as p:
            for side, lit, tone in ((-1, a, ('#8c1638', '#ff5a70')), (1, b, ('#3a2a8c', '#b78aff'))):
                x = 25.5 * side
                lancet(p, x, -38, 40, 86, mix_hex(tone[0], tone[1], .18 + .82 * lit), lit=lit)
                for k in range(5):                                                     # rays behind the man in the window
                    an = math.radians(30 + 30 * k)
                    p.line([(x, 8), (x + 34 * math.cos(an), 8 + 34 * math.sin(an))], LEAD, .6) if k != 2 else None
                saint(p, x, -37, 46, COBALT if side < 0 else '#e08a2a', '#16307c' if side < 0 else '#9a5416', SKINS[side > 0], '#2a1712', -side, ((-52, 20), (-110, -96)) if side > 0 else ((20, 60), (-64, -40)), long=False, legs='#2a2a4a')
                if side < 0:
                    heart_(p, x + 11.5, 13 + .6 * math.sin(t * 5), 6.5, RUBY)
                else:
                    k = 1 + .06 * math.sin(t * 7)
                    word(p, '?', x - 2, 29, 21 * k, GOLDG, b, 0, .07)
                    saint_shade(p, x, t)
        kiln(f, 25.5 if b > .5 else -25.5, 6, mix(34, 46, won), .42, mix(1.28, 1.5, won))
        if i == 5:
            if t < late:
                f.big(5, 'LIKES YOU BEST', 285, 180, '#ff9db0', delay=.15)
            else:
                f.big(5, 'MAYBE', 285, 230, '#ffd76a', delay=late - q[5][0])
        else:
            f.big(6, 'MAYBE WON', 285, 205, '#ffd76a', delay=.1)
    elif i == 7:
        late = cue(q, 7)
        f.view(0, 5, mix(9.6, 10.3, f.k(7, 0, 2.6)))
        f.art(sky_glass('ember', 0, 6, 5))
        with f.world() as p:
            for n in range(6):
                x, y = (-33, 0, 33)[n % 3], (11, -37)[n // 3]
                k = ss((t - q[7][0] - .07 * n) / .2)
                flip = ss((t - late - .10 - .07 * n) / .22)
                lancet(p, x, y, 27, 45, mix_hex('#3a1a4e', mix_hex('#7a5ae0', '#ffb04a', flip), k))
                s = abs(math.cos(math.pi * flip))
                if flip < .5:
                    word(p, '?', x, y + 19, 23 * max(.05, s) * k, GOLDG, k, 0, .06)
                else:
                    heart_(p, x, y + 21, 10.5 * max(.05, s), RUBY)
        kiln(f, 0, 6, 60, mix(.45, .62, ss((t - late) / .4)), 1.3)
        f.big(7, '6 STUDIES', 272, 205, '#ffffff', delay=.1) if t < late else f.big(7, 'MAYBE LOST', 272, 200, '#ff8a9c', delay=late - q[7][0])
    elif i == 8:
        late = cue(q, 8)
        f.view(0, mix(4, 7, f.k(8, 0, 1.6)), mix(10.4, 11.6, f.k(8, .0, 2.0)))
        f.art(sky_glass('dawn', 0, 12, 7, False))
        k = ss((t - late + .15) / .4)
        with f.world() as p:
            p.disc(0, 12, 15 + .5 * math.sin(t * 3), '#fff0b0', edge=LEAD, ew=.9)
            for n in range(14):
                a = n * math.pi / 7 + t * .2
                pane(p, [(16.4 * math.cos(a - .16), 12 + 16.4 * math.sin(a - .16)), ((23 + 2 * k) * math.cos(a), 12 + (23 + 2 * k) * math.sin(a)), (16.4 * math.cos(a + .16), 12 + 16.4 * math.sin(a + .16))], GOLDG, .6)
            meadow(p, t, '#2fae62', 6)
            near = mix(6, 0, k)
            saint(p, -19 - near * .4, GROUND - 1, 52, RUBY, '#8f1038', face=1, arms=((mix(-50, 18, k), mix(-10, 24, k)), (-60, -40)), lean=mix(0, 2, k))
            saint(p, 19 + near, GROUND - 1, 54, COBALT, '#16307c', SKINS[1], '#1d1210', -1, ((12 + 4 * math.sin(t * 5), 20), (-8, 8)), lean=4, long=False, legs='#2a2a4a')
            if k > .02:
                heart_(p, 0, 13, mix(.2, 9.5, k) * (1 + .05 * math.sin(t * 8)), RUBY, 1, .7 * k)
        kiln(f, 0, 12, 60, .62, 1.22, .5)
        f.big(8, 'SURE WINS', 285, 210, '#ffffff', delay=late - q[8][0] + .05)
    elif i == 9:
        late = cue(q, 9)
        cold = ss((t - late + .1) / .5)
        f.view(*f.track([(9, (2, 8, 13.0)), ((9, late - q[9][0]), (-4, 3, 10.6))], .9))
        f.art(sky_glass('night', HX, HY))
        with f.world() as p:
            meadow(p, t)
            daisy(p, t, set(range(N)) - {int(t * 5) % N, int(t * 5 + 4) % N}, t * 6, .9)
            saint(p, -25, GROUND - 1, 45, mix_hex(RUBY, '#4a5a9c', cold * .7), mix_hex('#8f1038', '#2c3670', cold * .7), arms=((mix(60, -35, cold), mix(70, 130, cold)), (mix(20, -30, cold), mix(60, 140, cold))), lean=mix(0, 6, cold))
            loose(p, t, 13, seed=9, speed=.3, tones=(OPAL, '#a9c6ff'))
            if cold > 0:
                for a, b, c in np.random.default_rng(3).random((46, 3)):                 # snow of glass
                    u = (b + t * .22 * (.6 + c)) % 1
                    x, y, s = mix(-56, 56, a) + 3 * math.sin(t + 9 * c), mix(74, -50, u), .7 + .9 * c
                    p.poly([(x, y + s), (x + s, y), (x, y - s), (x - s, y)], '#dbeaff', cold, edge=LEAD, ew=.25)
        kiln(f, HX, HY, mix(50, 30, cold), mix(.48, .38, cold), 1.3)
        f.big(9, 'BUSY', 285, 235, '#ffb84a', delay=.1) if t < late else f.big(9, 'NOT WARM', 285, 210, '#a9d2ff', delay=late - q[9][0])
    else:
        late = cue(q, 10)
        k = ss((t - q[10][0]) / (late - q[10][0]))
        go = ss((t - late + .2) / .6)
        f.view(*f.track([(10, (-6, 0, 11.5)), ((10, late - q[10][0] - .2), (2, 7, 11.4))], .8))
        f.art(sky_glass('dawn', 0, 12, 7, False))
        with f.world() as p:
            p.disc(0, 14, 15, '#fff0b0', edge=LEAD, ew=.9)
            meadow(p, t, '#2fae62', 6)
            bend = math.sin(math.pi * min(1, k)) * (1 - go)
            with p.at(mix(-14, -33, k), mix(-6, GROUND + 3, eo(k)), mix(20, 82, k), .52):    # the flower goes into the grass
                with p.at(0, 0):
                    pane(p, [(-1.3, 0), (1.3, 0), (1.3, -40), (-1.3, -40)], '#35b36b', .9)
                    for n in range(0, N):
                        if n not in (3, 4, 7, 9):
                            petal(p, 0, 0, angle_of(n), w=7.0, tone=OPAL if n % 2 else '#e9eefc')
                    works(p, 0, 0, HR, 2., mix(.5, .05, k))
            saint(p, mix(-20, -14, go), GROUND - 1, 52, RUBY, '#8f1038', face=1, arms=((mix(mix(10, -58, k), 22, go), mix(mix(30, -60, k), 40, go)), (-70, -50)), lean=26 * bend + 2, step=.4 * math.sin(t * 9) * (0 < go < 1))
            saint(p, 23, GROUND - 1, 54, COBALT, '#16307c', SKINS[1], '#1d1210', -1, ((mix(-70, -20, go), mix(-60, 10, go)), (-100, -96)), lean=0, long=False, legs='#2a2a4a')
            if go > 0:                                                                # a pane of speech
                with p.at(-4, 33, 0, .5 + .5 * eo(go)):
                    box = [(-21, -7.5), (-10, -7.5), (-11, -13.5), (-4, -7.5), (21, -7.5), (21, 7.5), (-21, 7.5)]
                    pane(p, box, OPAL, 1.)
                    word(p, 'DO YOU?', 0, 0, 10.5, RUBY, 1, 0, .035)
        kiln(f, 0, 14, 60, .62, 1.22, .5)
        f.big(10, 'JUST ASK', 272, 215, '#ffffff', delay=late - q[10][0])


def saint_shade(p, x, t):
    """The uncertain man stays half hidden behind a dark pane."""
    for k in range(3):
        y = -30 + k * 12 + 1.5 * math.sin(t * 2 + k)
        p.poly([(x - 20, y), (x + 20, y + 4), (x + 20, y + 9), (x - 20, y + 5)], '#8f7ad8', .30, edge=LEAD, ew=.4)


def rose(p, t, x, y, u):
    """A rose window with forty-seven panes, one for each woman."""
    p.disc(x, y, 47.5, '#2b2545', edge=LEAD, ew=1.2)
    cells = []
    for count, r0, r1 in ((20, 31.5, 46), (16, 18.5, 30.5), (11, 6.5, 17.5)):
        for k in range(count):
            cells.append((k * 2 * math.pi / count + r0 * .1, math.pi / count, r0, r1))
    tones = (RUBY, '#f0a02c', '#3f7bf0', '#8a46d8', '#e8588a', '#27a877')
    for n, (a, d, r0, r1) in enumerate(cells):
        k = cl(mix(7, 48, u) - n)
        us = np.linspace(a - d * .93, a + d * .93, 8)
        q = [(x + r0 * math.cos(v), y + r0 * math.sin(v)) for v in us] + [(x + r1 * math.cos(v), y + r1 * math.sin(v)) for v in us[::-1]]
        pane(p, q, mix_hex('#1d2138', tones[n % 6], k), .8)
        m = (r0 + r1) / 2 - .6
        with p.at(x + m * math.cos(a), y + m * math.sin(a), 0, 1.06 if r0 > 10 else .74):   # a plain bust
            pane(p, curve([(-3.5, -3.6), (-2.4, -.8), (0, -.2), (2.4, -.8), (3.5, -3.6)], 4, False), mix_hex('#30354e', OPAL, k), .4)
            pane(p, curve([(-2.1, 2.0), (0, 4.9), (2.1, 2.0), (2.5, -1.0), (-2.5, -1.0)], 5), mix_hex('#20243a', '#4a2418', k), .35)
            p.disc(0, 1.9, 1.65, mix_hex('#30354e', SKINS[n % 2], k), edge=LEAD, ew=.35, squash=1.1)
    p.disc(x, y, 5.6, GOLDG, edge=LEAD, ew=.9)
    heart_(p, x, y, 3.6, RUBY)


def cover(f):
    f.t = .5
    f.view(0, 8, 10.4, 1130)
    f.art(sky_glass('night', HX, HY))
    with f.world() as p:
        meadow(p, .5)
        loose(p, .5, 4)
        daisy(p, .5, {3, 4}, 1.0, .7)
        puller(p, .5, 1)
        petal(p, -24, 21, 165, -11, 12, 6.6, OPAL)
        p.lamp(HX, HY, 15, '#ff8a2a', .4)
    kiln(f, HX, HY, 50, .46, 1.4, bloom=.7)
    f.s.text('LOVES ME?', 540, 392, 220, col('#ffffff')[:3], outline=.09, fit=980)
    f.s.text('WOUND UP', 540, 612, 220, col('#ffb84a')[:3], outline=.09, fit=980)


def sound(m):
    m.score('dream', energy=.9)
    q, at = m.q, m.at
    pull = lambda t, g=.5, pan=-.2: (m.fx(m.rush(.12, 1800, 9000), t, g, pan), m.fx(m.tick(1500), t + .08, g * .7), m.fx(m.tick(1900), t + .14, g * .5))
    chime = lambda t, n, g=.3, pan=0.: m.fx(m.bell(1.4, n), t, g, pan)
    chime(0, 784, .35)
    pull(.14, .7)
    for k in range(int((at(2) - .2) * 4)):
        m.fx(m.tick(1250 if k % 2 else 1000), .3 + k / 4, .13, .2)
    pull(at(1) + .14, .8)
    chime(at(1) + .25, 1047, .32, -.3)
    late = cue(q, 1)
    pull(late - .03, .8)
    chime(late + .08, 622, .34, -.3)
    m.fx(m.whoosh(.6, 250, 3200), at(2) - .1, .5)
    late = cue(q, 2)
    for k in range(4):
        t0 = late + .05 + k * .32
        pull(t0, .5)
        for j in range(4):
            m.fx(m.clank(900 + 120 * j + 60 * k), t0 + .03 * j, .14)
        m.fx(m.groan(.28, 150 + 40 * k, 190 + 40 * k), t0, .4)
    for k in range(int((q[3][1] - at(3)) / .24)):
        t0 = at(3) - .1 + k * .24
        pull(t0, .34, (-1) ** k * .3)
        m.fx(m.clank(1000 + 30 * k), t0 + .05, .10)
    for k in range(24):
        chime(at(4) + .05 + k * (q[4][1] - at(4) - .5) / 24, (784, 880, 988, 1175, 1318, 1568)[(k * 5) % 6], .10, math.sin(k * 2.1) * .6)
    chime(at(5) + .1, 988, .34, -.5)
    late = cue(q, 5)
    m.fx(m.whoosh(.35, 300, 3000), late - .2, .4, .3)
    chime(late, 740, .34, .5)
    m.fx(m.boom(1.4, 54), at(6) + .1, .6)
    for k in range(3):
        chime(at(6) + .1 + .1 * k, (740, 932, 1109)[k], .22, .4)
    late = cue(q, 7)
    for n in range(6):
        m.fx(m.knock(240 + 20 * n), at(7) + .07 * n, .28, (n % 3 - 1) * .5)
        chime(late + .12 + .07 * n, (523, 587, 659, 784, 880, 1047)[n], .2, (n % 3 - 1) * .5)
    m.fx(m.clank(170), late + .05, .6)
    m.fx(m.whoosh(.9, 300, 4200), at(8) - .1, .45)
    for k in range(4):
        chime(cue(q, 8) - .1 + .09 * k, (523, 659, 784, 1047)[k], .26, k * .25 - .4)
    m.fx(m.heart(), cue(q, 8) + .2, .6)
    for k in range(int((cue(q, 9) - at(9)) * 9)):
        m.fx(m.tick(1100 + (k % 4) * 150), at(9) + k / 9, .26, (-1) ** k * .3)
    m.fx(m.rush(1.9, 500, 2600), cue(q, 9) - .2, .32)
    m.fx(m.whoosh(.5, 300, 1800, False), at(10), .4, -.3)
    m.fx(m.knock(120), cue(q, 10) - .25, .5, -.3)
    chime(cue(q, 10) + .1, 1047, .3)
    chime(cue(q, 10) + .25, 1318, .26)
