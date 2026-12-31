"""A red desert, and an hourglass as tall as a tower. Its side is cut open: a night shift carries the sand back up, bucket by bucket.

Units: the hourglass is 100 high and stands at x = 0 on y = 0. Everything is drawn like an old travel poster: hot sky, long shadows, turquoise glass.
"""
import functools
import math

import numpy as np

from studio.cut import C, Art, cl, col, eo, mix, ss
from studio.mind import curve, mix_hex

ID = 'sale-timer-hourglass'
TOPIC = 'Fake countdown timers in online shops'
KIND = 'everyday trap'
OBJECT = 'an hourglass with a crew that carries the sand back up'
TITLE = 'The Sale Timer Hits Zero. Then It Starts Over.'
ABOUT = ('Princeton researchers crawled about 11,000 shopping websites and found countdown timers on 361 of them. On 140, the timer was deceptive: it reset, or the offer '
         'stayed valid after zero. Some timers are honest, and from the outside they look the same. In 2026 the mattress company Emma Sleep admitted, in a UK case, that it had '
         'used misleading countdown timers. The crew inside the hourglass is a picture.')
TAGS = ['Dark Psychology', 'Dark Patterns', 'Online Shopping', 'Countdown Timer', 'Consumer Tips']
SOURCES = [
    ('About 11,000 shopping sites crawled; 393 countdown timers on 361 websites, 157 of them deceptive on 140 websites, because they reset or the offer stayed valid (Mathur et al., 2019)', 'https://arxiv.org/pdf/1907.07032'),
    ('Project page: an offer that is still valid after its hour-long timer expires', 'https://webtransparency.cs.princeton.edu/dark-patterns'),
    ('Emma Sleep admitted misleading countdown timers; High Court order of 22 May 2026', 'https://www.gov.uk/government/news/court-endorses-cma-action-as-emma-sleep-agrees-to-change-sales-practices'),
]
LINES = [
    ("You're racing a clock|that *starts over.*", None, .26),
    ('The sale ends in *nine minutes.*|Your hands speed up.', None, .26),
    ('So walk around the *back*|of the hourglass.', None, .38),
    ("There's a crew in there. Bucket by bucket,|the sand goes *back up.*", None, .30),
    ('Princeton researchers sent a program|through *eleven thousand* shopping sites.', None, .24),
    ('They found countdown timers|on *361* of them.', 'They found countdown timers on three hundred sixty-one of them.', .24),
    ('And on *140,*|the clock was bluffing.', 'And on one hundred forty, the clock was bluffing.', .30),
    ('Some hit *zero*|and simply began again.', None, .24),
    ('Some hit zero,|and the deal just *stayed.*', None, .30),
    ("The others may be honest. That's the trouble.|From outside, they look the *same.*", None, .28),
    ('And while you watch the sand,|nobody is watching the *price.*', None, .32),
    ('In 2026, a mattress company *admitted*|its timers were misleading.', 'In twenty twenty-six, a mattress company admitted its timers were misleading.', .30),
    ('So let one run *out.*|On purpose.', None, .30),
    ('Come back tomorrow. Same price?|Then it was never a *deadline.*', None, .30),
    ('And if the sand *jumps*|back to the top...', None, .08),
]
PLUM, WINE, RUST, SAFFRON, SAND, CREAM, AQUA, DEEPA = '#3a1230', '#6d1a2e', '#b8351f', '#f4a52c', '#ffcf6b', '#fff0cf', '#39c6c0', '#0f6f78'
WOOD, WOODL, WOODD = '#8a3b22', '#c96a35', '#4d1b1c'
HOURS = dict(noon=('#d23a22', '#f4752f', '#ffcf6a', '#f2a534', '#a83a1e'), dusk=('#4b1650', '#c92f55', '#ff9d4a', '#d9742c', '#5e1a30'), night=('#150b30', '#3b1a5a', '#8a2f66', '#6b2f58', '#1c0c26'))


def cue(q, i, n=1):
    """When the caption after the n-th break of line i begins."""
    w = [len(p.replace('*', '')) + 3 for p in LINES[i][0].split('|')]
    return q[i][0] + (q[i][1] - q[i][0]) * sum(w[:n]) / sum(w)


def word(p, text, x, y, size, colour=CREAM, a=1., turn=0., fit=None, align='c'):
    if not text or a <= 0:
        return
    c = p.c
    c.save()
    c.translate(x, y)
    c.rotate(math.radians(turn))
    c.select_font_face('Anton', C.FONT_SLANT_NORMAL, C.FONT_WEIGHT_NORMAL)
    c.set_font_size(100)
    w = c.text_extents(text)[4]
    if fit:
        size = min(size, 100 * fit / w)
    c.scale(size / 100, -size / 100)
    c.move_to(-w / 2 if align == 'c' else 0, 0)
    c.set_source_rgba(*col(colour, a))
    c.show_text(text)
    c.restore()


# --- poster lettering: cream letters standing on a deep, sun-baked side ---------------------------------------
def poster(f, i, text, y=330, size=190, front=CREAM, side=WINE, delay=.05, until=None, end=None):
    if f.clean:
        return
    t0, j = f.q[i][0] + delay, i if until is None else until
    t1 = end if end else f.q[j + 1][0] - .06 if j + 1 < len(f.q) else f.total + 1
    if not t0 <= f.t < t1:
        return
    s = f.s
    size = min(size, size * 960 / s.width(text, size))
    u = (f.t - t0) / .26 if t0 > .1 else 9
    k = eo(u) if u < 1 else 1
    c = s.c
    c.save()
    c.translate(540, y)
    c.scale(1, max(.02, k * (1 + .18 * math.sin(math.pi * cl(u)))))          # letters stand up out of the sand
    x = -s.width(text, size) / 2
    s.font(size)
    for d in range(int(size * .13), 0, -2):
        c.move_to(x + d * .8, d)
        c.set_source_rgba(*col(mix_hex(side, '#120414', d / (size * .13) * .5)))
        c.show_text(text)
    c.move_to(x, 0)
    c.text_path(text)
    c.set_source_rgba(*col(PLUM))
    c.set_line_width(size * .05)
    c.set_line_join(C.LINE_JOIN_ROUND)
    c.stroke_preserve()
    c.set_source_rgba(*col(front))
    c.fill()
    c.restore()


# --- the desert ---------------------------------------------------------------------------------------------------
def mesa(p, x, y, w, h, tone, light, seed=1, foot=1.5):
    r = np.random.default_rng(seed)
    top = [(x - w / 2 + w * u, y + h * (1 - .05 * r.random())) for u in np.linspace(0, 1, 7)]
    pts = [(x - w * .5 * foot, y), (x - w * .54, y + h * .42)] + [(x - w * .5, y + h * .46)] + top + [(x + w * .5, y + h * .46), (x + w * .54, y + h * .42), (x + w * .5 * foot, y)]
    p.poly(pts, tone)
    with p.clip(pts):
        for k in range(5):                                                       # layers of rock
            v = y + h * (.50 + .11 * k)
            p.line([(x - w, v), (x + w, v + .4 * r.normal())], light, h * .018, .55)
        p.poly([(x - w, y), (x - w * .28, y), (x - w * .34, y + h * 1.1), (x - w, y + h * 1.1)], light, .55)
        for k in range(9):
            u = x - w * .3 + w * .8 * r.random()
            p.line([(u, y + h), (u + w * .02, y + h * (.5 + .3 * r.random()))], PLUM, w * .012, .25)


def cactus(p, x, y, h, tone='#2d6a4f', dark='#174536'):
    w = h * .15
    for pts in ([(x, y), (x, y + h)], [(x, y + h * .42), (x - h * .24, y + h * .42), (x - h * .24, y + h * .74)], [(x, y + h * .30), (x + h * .22, y + h * .30), (x + h * .22, y + h * .58)]):
        p.line(pts, PLUM, w * 1.35)
        p.line(pts, dark, w)
        p.line([(a - w * .16, b) for a, b in pts], tone, w * .5)


@functools.lru_cache(None)
def far():
    def paint(p):
        for n, (x, w, h) in enumerate(((-150, 34, 26), (-104, 20, 38), (-62, 30, 20), (66, 26, 34), (104, 44, 24), (150, 18, 40), (188, 34, 22), (-190, 26, 30))):
            mesa(p, x, 0, w, h, '#c9412a', '#f0713a', n + 1)
        p.box(-220, -6, 220, 1.0, '#c9412a')
    return Art(-220, -6, 220, 46, 7, paint, grain=.03)


@functools.lru_cache(None)
def near():
    def paint(p):
        for n, (x, w, h) in enumerate(((-88, 26, 48), (92, 34, 56), (-142, 40, 30), (148, 30, 38))):
            mesa(p, x, 0, w, h, '#8f2620', '#cf4b2c', n + 21)
        p.box(-220, -6, 220, .8, '#8f2620')
    return Art(-220, -6, 220, 64, 8, paint, grain=.04)


@functools.lru_cache(None)
def dunes():
    def paint(p):
        for n, (y, a, tone, light) in enumerate(((0, 2.4, '#f6b03c', '#ffd98a'), (-12, 3.4, '#ee972f', '#ffc765'), (-28, 4.6, '#dd7a28', '#f6a83e'), (-50, 6., '#c25a22', '#e08a30'), (-78, 7, '#9c3f1f', '#c4622a'))):
            top = [(x, y + a * math.sin(x * .021 + n * 2.1) + a * .5 * math.sin(x * .053 + n)) for x in np.arange(-200, 201, 4.)]
            p.poly([(-200, -130)] + top + [(200, -130)], tone)
            p.line(top, light, .9)
            for k in range(1, 6):                                                # ripples blown by the wind
                p.line([(x, v - k * (2. + n * .5) - .6 * math.sin(x * .09 + k)) for x, v in top], light, .3, .42 - .06 * k)
    return Art(-200, -130, 200, 12, 8, paint, grain=.03)


def desert(f, a='noon', b='noon', k=0., sun=(0, 58), size=34, stars=0.):
    """Sky, sun, two rows of mesas and the dunes; a and b are hours of the day, k mixes them. Far things move less."""
    tones = [mix_hex(u, v, k) for u, v in zip(HOURS[a], HOURS[b])]
    tones = [tuple(t) for t in tones]
    f.sky([(f.cy - 1000 / f.z, tones[4]), (0, tones[2]), (46, tones[1]), (130, tones[0])], stars)
    dark = 1 - .62 * ((a == 'night') * (1 - k) + (b == 'night') * k) - .22 * ((a == 'dusk') * (1 - k) + (b == 'dusk') * k)
    tone = (min(1, dark + .12), dark, min(1, dark + .1)) if dark < .999 else None
    with f.world() as p:
        if sun:
            x, y = sun[0] + f.cx * .55, sun[1]
            p.lamp(x, y, size * 2.6, (1, .85, .45), .5)
            p.disc(x, y, size, '#ffe9a6')
            p.disc(x, y, size * .93, '#fff6d6')
    f.art(far(), f.cx * .45, 0, tone=tone)
    f.art(near(), f.cx * .22, -1, tone=tone)
    f.art(dunes(), 0, 0, tone=tone)


# --- the hourglass ------------------------------------------------------------------------------------------------------
HALF = np.array(curve([(1.7, 50), (3.4, 53.5), (11, 58.5), (20, 65), (25.6, 74), (26.4, 83), (24.4, 89.5), (21.5, 93)], 10, False))


def width(y):
    d = 50 + abs(y - 50)
    return float(np.interp(d, HALF[:, 1], HALF[:, 0]))


def outline(lo, hi, n=70, inset=0.):
    ys = np.linspace(lo, hi, n)
    return [(-width(y) + inset, y) for y in ys] + [(width(y) - inset, y) for y in ys[::-1]]


def sand(p, u, t, flow=1.):
    """u: how much has run down, 0 to 1."""
    top, low = mix(86, 51.5, u ** .72), mix(8.5, 37, u ** .8)
    if u < .985:
        dip = min(6., (top - 51) * .7) * flow
        w = width(top)
        ys = np.linspace(51, top, 16)
        pts = [(-width(y) + .5, y) for y in ys] + [(x, top - dip * (1 - abs(x / w) ** 1.3)) for x in np.linspace(-w + .6, w - .6, 14)] + [(width(y) - .5, y) for y in ys[::-1]]
        p.poly(pts, p.shade(-26, 0, 26, 0, [(0, '#ffd26c'), (.55, SAFFRON), (1, '#c96a22')]))
        p.line([(x, top - dip * (1 - abs(x / w) ** 1.3)) for x in np.linspace(-w + .6, w - .6, 14)], '#fff0bf', .8)
    if u > .01:
        hump = 7.5 * min(1, u * 4) * min(1, (1.25 - u) * 2)
        w = width(low)
        ys = np.linspace(7.2, low, 16)
        pts = [(-width(y) + .5, y) for y in ys] + [(x, low + hump * (1 - abs(x / w)) ** 1.2) for x in np.linspace(-w + .6, w - .6, 15)] + [(width(y) - .5, y) for y in ys[::-1]]
        p.poly(pts, p.shade(-26, 0, 26, 0, [(0, '#ffd26c'), (.55, SAFFRON), (1, '#c96a22')]))
        p.line([(x, low + hump * (1 - abs(x / w)) ** 1.2) for x in np.linspace(-w + .6, w - .6, 15)], '#fff0bf', .8)
    if flow > 0 and u < .985:
        end = low + 6
        p.line([(0, 52), (.15 * math.sin(t * 9), end)], '#ffe08a', 1.5 * flow)
        r = np.random.default_rng(3)
        for a, b, c in r.random((16, 3)):
            v = (a + t * 1.9) % 1
            p.disc((b - .5) * 2.6, mix(50, end, v), .28 + .3 * c, '#fff0bf')


def glass(p, u, t, flow=1.):
    p.poly(outline(7, 93), p.shade(-27, 0, 27, 0, [(0, '#8feadf'), (.35, AQUA), (1, DEEPA)]), .62)
    sand(p, u, t, flow)
    edge = outline(7, 93)
    p.poly(edge, None, edge=PLUM, ew=1.9)
    p.poly(edge, None, edge='#c9fff6', ew=.7)
    for s in (1, -1):                                                            # reflections
        q = [(-width(y) + 3.2 + .02 * (y - 72) ** 2 * .4, y) for y in np.linspace(64, 86, 12)]
        p.line([(x, y if s > 0 else 100 - y) for x, y in q], '#f2fffb', 1.7, .8)
    p.line([(17.5, 70), (19.5, 78)], '#f2fffb', .9, .5)


def cap(p, y, up=1):
    p.box(-37, y, 37, y + 7, p.shade(0, y + 7, 0, y, [(0, WOODL), (.5, WOOD), (1, WOODD)]), edge=PLUM, ew=.9, r=1.6)
    p.line([(-35, y + 5.3), (35, y + 5.3)], SAFFRON, .7)
    p.line([(-35, y + 1.7), (35, y + 1.7)], SAFFRON, .5, .7)


def pillar(p, x):
    p.box(x - 2.2, 6, x + 2.2, 94, p.shade(x - 2, 0, x + 2, 0, [(0, WOODL), (.6, WOOD), (1, WOODD)]), edge=PLUM, ew=.7)
    for y in (14, 32, 50, 68, 86):
        p.box(x - 3.2, y - 2, x + 3.2, y + 2, p.shade(x - 3, 0, x + 3, 0, [(0, SAND), (.5, SAFFRON), (1, '#a8601f')]), edge=PLUM, ew=.6, r=1.2)


def board(p, text, y=109, lit=1., red=False, x=0., s=1.):
    """The countdown on top."""
    with p.at(x, y, 0, s):
        for k in (-14, 14):
            p.line([(k, -10), (k, -4)], PLUM, 2.4)
        p.box(-25, -7.5, 25, 9.5, PLUM, edge=SAFFRON, ew=1.0, r=2)
        tone = '#ff5a3a' if red else '#7ff5e6'
        if lit > 0:
            p.lamp(0, 1, 26, col(tone)[:3], .28 * lit)
        word(p, text, 0, -4.4, 14.4, tone, .25 + .75 * lit)


def frame(p, u, t, text=None, flow=1., red=False, lit=1., tower_=True, right=True):
    p.poly([(-37, 1), (37, 1), (96, -9), (30, -9)], PLUM, .22)                    # long shadow
    cap(p, 0)
    if right:
        pillar(p, 31)
    glass(p, u, t, flow)
    pillar(p, -31)
    cap(p, 93)
    if text:
        board(p, text, red=red, lit=lit)


# --- people: small, plain, with a hard hat -----------------------------------------------------------------------------------
SKINS = ('#e9b184', '#a9683f', '#f0c79c', '#7d4a2e')


def worker(p, x, y, h, t, pose='shovel', face=1, tone='#f07a2c', skin=0, hat=SAND):
    sw = math.sin(t)
    with p.at(x, y, 0, h, sx=h * face):
        for k in (-1, 1):
            p.line([(0, .46), (k * .07 + .02, .24), (k * .10, .03)], PLUM, .135)
            p.line([(0, .46), (k * .07 + .02, .24), (k * .10, .03)], '#2b5c74', .095)
            p.line([(k * .10 - .01, .025), (k * .10 + .07, .025)], PLUM, .07)
        lean = 14 * sw if pose == 'shovel' else 6 * sw
        with p.at(0, .46, -lean, 1):
            p.line([(0, 0), (0, .27)], PLUM, .27)
            p.line([(0, 0), (0, .27)], tone, .225)
            p.line([(-.10, .10), (.10, .10)], '#fff0a8', .05)
            p.disc(0, .47, .10, PLUM)
            p.disc(0, .47, .083, SKINS[skin])
            p.poly(curve([(-.11, .49), (-.09, .58), (0, .62), (.09, .58), (.115, .49)], 5, False), hat, edge=PLUM, ew=.018)
            p.line([(-.12, .49), (.16, .49)], PLUM, .035)
            if pose == 'shovel':
                a, b = (.26, .10 + .10 * sw), (.12, .20)
                p.line([(.02, .34 + .05 * sw), (.62, -.20 + .30 * cl(sw))], PLUM, .055)
                p.line([(.02, .34 + .05 * sw), (.62, -.20 + .30 * cl(sw))], WOODL, .03)
                p.poly([(.56, -.18 + .3 * cl(sw)), (.72, -.10 + .3 * cl(sw)), (.78, -.28 + .3 * cl(sw)), (.62, -.32 + .3 * cl(sw))], '#d9e2e4', edge=PLUM, ew=.02)
                if sw > .1:
                    p.disc(.68, -.12 + .3 * cl(sw), .07, SAFFRON, squash=.6)
                hands = (a, b)
            elif pose == 'run':
                hands = ((.30, .16 + .12 * sw), (.26, .30 - .12 * sw))
            else:
                hands = ((.30, .30 + .12 * sw), (.24, .16 + .12 * sw))
            for q in hands:
                p.line([(0, .24), (q[0] * .55, q[1] * .5 + .02), q], PLUM, .105)
                p.line([(0, .24), (q[0] * .55, q[1] * .5 + .02), q], tone, .07)
                p.disc(*q, .038, SKINS[skin])


def bucket(p, x, y, full, turn=0., s=1.):
    with p.at(x, y, turn, s):
        if full:
            p.disc(0, 2.0, 2.6, '#ffd977', squash=.6, edge=PLUM, ew=.35)
        p.poly([(-2.8, 2.2), (2.8, 2.2), (2.1, -2.6), (-2.1, -2.6)], p.shade(-3, 0, 3, 0, [(0, '#7ff0e2'), (1, DEEPA)]), edge=PLUM, ew=.55)
        p.line([(-2.7, .6), (2.7, .6)], '#c9fff6', .4)


def tower(p, t, run=1.):
    """The side of the hourglass nobody is meant to see: a bucket lift, three floors, a crew."""
    p.box(29, 0, 64, 100, p.shade(29, 0, 64, 0, [(0, WOOD), (1, WOODD)]), edge=PLUM, ew=1.0, r=1.5)
    p.box(31.5, 3, 61.5, 96.5, p.shade(0, 96, 0, 3, [(0, '#7a2438'), (1, '#40102a')]), edge=PLUM, ew=.8)
    for y in (34, 66):                                                            # floors
        p.box(47, y - 2, 61.5, y, WOODL, edge=PLUM, ew=.5)
    for y in np.arange(8, 95, 6.5):                                               # planks behind
        p.line([(32, y), (61, y)], '#8f3044', .3, .6)
    for x, y in ((56, 29), (56, 61), (56, 92)):
        p.lamp(x, y - 2, 17, (1, .78, .36), .55)
        p.line([(x, y + 3.4), (x, y)], PLUM, .4)
        p.disc(x, y - .8, 1.4, '#fff3b8', edge=PLUM, ew=.35)
    # the lift
    for x in (36, 44):
        p.line([(x, 11), (x, 88)], PLUM, 1.5)
        p.line([(x, 11), (x, 88)], '#e0a05a', .7)
    for y, d in ((11, 1), (88, 1)):
        p.disc(40, y, 5.6, SAFFRON, edge=PLUM, ew=.8)
        for k in range(5):
            a = -t * 1.6 * run + k * 2 * math.pi / 5
            p.line([(40, y), (40 + 4.2 * math.cos(a), y + 4.2 * math.sin(a))], PLUM, .8)
        p.disc(40, y, 1.4, CREAM, edge=PLUM, ew=.4)
    loop, n = 2 * 77 + 2 * math.pi * 4, 13
    for k in range(n):
        s = (k / n * loop + t * 15 * run) % loop
        arc = math.pi * 4
        if s < 77:
            bucket(p, 36, 11 + s, True)
        elif s < 77 + arc:
            a = math.pi - (s - 77) / 4
            bucket(p, 40 + 4 * math.cos(a), 88 + 4 * math.sin(a), s < 77 + arc * .4, -(180 - math.degrees(a)))
        elif s < 154 + arc:
            bucket(p, 44, 88 - (s - 77 - arc), False, 180)
        else:
            a = -(s - 154 - arc) / 4
            bucket(p, 40 + 4 * math.cos(a), 11 + 4 * math.sin(a), False, 180 - math.degrees(-a))
    # the chute into the upper glass, and the hole in the lower one
    p.poly([(38, 96), (38, 91.6), (17, 88.4), (17, 92.4)], WOODL, edge=PLUM, ew=.7)
    r = np.random.default_rng(5)
    if run > 0:
        p.line([(35, 94.6), (18, 91.6)], SAND, 1.8)
        for a, b in r.random((9, 2)):
            v = (a + t * 1.6) % 1
            p.disc(17.4 - 1.5 * v + b, 91 - 9 * v * v, .5, '#ffe08a')
    p.poly([(23, 13), (33, 8.6), (33, 4.6), (22, 8.4)], WOODL, edge=PLUM, ew=.7)
    p.poly([(31.6, 3), (54, 3), (47, 6.6), (39, 10.4), (33, 8.4)], p.shade(32, 0, 54, 0, [(0, '#ffd26c'), (1, '#d9862a')]), edge=PLUM, ew=.5)
    worker(p, 56.5, 3, 17, t * 5.2 * run, 'shovel', -1, '#f07a2c', 0)
    worker(p, 54, 34, 17, t * 5.2 * run + 2, 'pull', -1, '#ff5a4a', 1, '#7ff0e2')
    worker(p, 54, 66, 17, t * 5.2 * run + 4, 'pull', -1, '#f4b02c', 3)
    p.line([(48.4, 41.5), (44.4, 41.5 + 1.5 * math.sin(t * 5.2 * run + 2))], PLUM, 1.1)


@functools.lru_cache(None)
def facade():
    """What the shopper sees: a handsome wooden front with a sign."""
    def paint(p):
        p.box(28, -1, 65, 101, p.shade(28, 0, 65, 0, [(0, WOODL), (.5, WOOD), (1, '#6d2a1e')]), edge=PLUM, ew=1.0, r=1.5)
        for x in np.arange(31.5, 64, 5.4):
            p.line([(x, 1), (x, 99)], WOODD, .5, .8)
        for y in (5, 95):
            p.box(28, y - 2.4, 65, y + 2.4, SAFFRON, edge=PLUM, ew=.6)
            for x in np.arange(31, 64, 6.):
                p.disc(x, y, .9, PLUM)
        p.poly(curve([(46.5, 86), (58, 82), (58, 64), (46.5, 58), (35, 64), (35, 82)], 8), CREAM, edge=PLUM, ew=.9)
        word(p, 'HURRY', 46.5, 68.6, 8.6, RUST, fit=19)
        word(p, 'SALE', 46.5, 40, 13, SAND)
        word(p, 'ENDS', 46.5, 26, 13, SAND)
        word(p, 'SOON', 46.5, 12, 13, SAND)
    return Art(26, -2, 67, 102, 14, paint, grain=.06)


def shopper(p, x, y, h, t, face=1, cart=True, fast=1.):
    """Always the same person: aqua hoodie, bag. Runs."""
    sw = math.sin(t * 13 * fast)
    with p.at(x, y + abs(sw) * .03 * h, 0, h, sx=h * face):
        for k in (-1, 1):
            a = sw * k
            knee, foot = (.13 * a + .06, .25), (.26 * a - .02, .04 + .10 * max(0, -a))
            p.line([(0, .48), knee, foot], PLUM, .145)
            p.line([(0, .48), knee, foot], '#f3e2bd' if k > 0 else '#cdb68e', .10)
            p.line([(foot[0] - .02, foot[1] - .01), (foot[0] + .08, foot[1])], RUST, .06)
        with p.at(0, .46, -13, 1):
            p.line([(0, .02), (0, .28)], PLUM, .28)
            p.line([(0, .02), (0, .28)], '#1fa8a4', .235)
            p.disc(.01, .47, .108, PLUM)
            p.disc(.01, .47, .09, SKINS[0])
            p.poly(curve([(-.10, .44), (-.10, .55), (0, .60), (.09, .57), (.06, .52), (-.03, .52), (-.05, .43)], 5), '#40142c')
            for k in (-1, 1):
                q = (.30, .22 + .03 * k)
                p.line([(0, .25), (.14, .13), q], PLUM, .11)
                p.line([(0, .25), (.14, .13), q], '#1fa8a4' if k > 0 else '#15807f', .075)
                p.disc(*q, .04, SKINS[0])
        if cart:
            p.line([(.27, .62), (.36, .60), (.42, .28), (.86, .28)], PLUM, .045)
            p.poly([(.37, .58), (1.0, .64), (.90, .32), (.43, .32)], '#fff0cf', .35, edge=PLUM, ew=.03)
            for k in range(5):
                p.line([(.47 + .10 * k, .32), (.45 + .125 * k, .60)], PLUM, .018)
            r = np.random.default_rng(4)
            for n, (a, b, c) in enumerate(r.random((6, 3))):
                bx, by, bw = .42 + .10 * n, .56 + .10 * b + .02 * math.sin(t * 26 + n), .13 + .05 * c
                p.box(bx, by, bx + bw, by + bw, (RUST, SAFFRON, AQUA, CREAM, '#ff7a5a', SAND)[n], edge=PLUM, ew=.02)
            for q in (.50, .84):
                p.disc(q, .18, .055, PLUM)
                p.disc(q, .18, .022, SAND)


def clock(left):
    left = max(0, left)
    return f'{int(left // 60):02d}:{int(left % 60):02d}'


def full(f, u, text, t, red=False, flow=1., open_=1., crew=1., lit=1.):
    with f.world() as p:
        p.poly([(28, 1), (65, 1), (128, -10), (90, -10)], PLUM, .22)
        frame(p, u, t, text, flow, red, lit, right=False)
        if open_ > 0:
            tower(p, t, crew)
    if open_ < 1:                                                                  # the front falls away like a drawbridge
        f.art(facade(), 65, 0, turn=-88 * open_ ** 2, pivot=(65, 0), a=1 - ss((open_ - .8) / .2))


# --- the valley of eleven thousand clocks ---------------------------------------------------------------------------------------
SPOTS = None


def spots():
    """Rows of small hourglasses to the horizon; 361 carry a timer, 140 of those bluff."""
    global SPOTS
    if SPOTS is None:
        out, r = [], np.random.default_rng(8)
        for row in range(34):
            d = .74 * 1.115 ** row                                               # distance
            y, s = 40 - 128 / d, 11.5 / d
            n = int(150 / (s * 1.55)) + 1
            if s < .85:
                break
            for k in range(-n // 2, n // 2 + 1):
                x = (k + .5 * (row % 2)) * s * 1.55 + .1 * s * r.normal()
                if abs(x) < 74:
                    out.append((x, y, s, row))
        out = out[::-1]
        inside = [n for n, q in enumerate(out) if abs(q[0]) < 58 and -64 < q[1] < 38]
        lit = r.permutation(inside)[:361]
        SPOTS = out, set(lit.tolist()), set(lit[:140].tolist())
    return SPOTS


def mini(p, x, y, s, a, b, glow=0):
    if glow:
        p.box(x - s * .60, y - s * .10, x + s * .60, y + s * 1.10, a, .30, r=s * .2)
    p.poly([(x - s * .42, y + s), (x + s * .42, y + s), (x + s * .05, y + s * .5), (x + s * .42, y), (x - s * .42, y), (x - s * .05, y + s * .5)], a, edge=PLUM, ew=s * .06)
    p.poly([(x - s * .30, y + s * .04), (x + s * .30, y + s * .04), (x, y + s * .30)], b)
    p.line([(x - s * .5, y), (x + s * .5, y)], PLUM, s * .14)
    p.line([(x - s * .5, y + s), (x + s * .5, y + s)], PLUM, s * .14)


@functools.lru_cache(None)
def crowd_(which):
    def paint(p):
        rows, lit, bluff = spots()
        for n, (x, y, s, _) in enumerate(rows):
            if which == 0:
                p.poly([(x, y), (x + s * 1.4, y - s * .22), (x + s * .5, y - s * .1)], PLUM, .3)
                mini(p, x, y, s, '#c4694a', '#8a3a2c')
            elif which == 1 and n in lit:
                mini(p, x, y, s, '#8ffbee', '#ffffff', 1)
            elif which == 2 and n in bluff:
                mini(p, x, y, s * 1.25, '#ff4a2e', '#fff3c0', 1)
    return Art(-76, -140, 76, 56, 13, paint)


def valley(f, lit=0., bluff=0., rover=0.):
    f.sky([(-100, '#8a2f1f'), (-40, '#d9702a'), (36, '#f6b04a'), (41, '#ffd880'), (60, '#f4752f'), (110, '#c9301f')])
    with f.world() as p:
        p.lamp(0, 46, 70, (1, .9, .5), .6)
        p.disc(0, 47, 16, '#fff3c8')
        for n, (x, w, h) in enumerate(((-52, 22, 15), (-22, 12, 9), (34, 18, 12), (60, 16, 18))):
            mesa(p, x, 39.5, w, h, '#a8301f', '#d95530', n + 41)
        p.poly([(-90, 40.4), (90, 40.4), (90, -120), (-90, -120)], p.shade(0, 40, 0, -80, [(0, '#f6b04a'), (.4, '#e58a34'), (1, '#a8481f')]))
    f.art(crowd_(0))
    if lit > 0:                                                                    # evening falls, so that the lit clocks stand out
        with f.world() as p:
            p.box(-90, -140, 90, 40.4, '#2a0b28', (.62 + .14 * bluff) * cl(lit * 1.5))
    if lit > 0:
        f.art(crowd_(1), a=cl(lit), keep=(None, mix(-78, 78, cl(lit))) if lit < 1 else None, rough=3, tone=(1 - .5 * bluff,) * 3 if bluff else None)
    if bluff > 0:
        f.art(crowd_(2), a=cl(bluff * 2))


def robot(p, x, y, s, t):
    """The program: a small rover with a lamp, reading every clock."""
    with p.at(x, y + .4 * math.sin(t * 9), 0, s):
        p.poly([(5, 9), (60, 26), (60, -8)], p.shade(5, 0, 60, 0, [(0, '#fff6c8', .75), (1, '#fff6c8', 0)]))
        p.disc(0, -1, 9, PLUM, .3, squash=.25)
        for k in (-6, 0, 6):
            p.disc(k, 1.6, 2.7, PLUM)
            p.disc(k, 1.6, 1.1, SAND)
        p.box(-9, 3, 9, 13, p.shade(0, 13, 0, 3, [(0, '#fffaf0'), (1, '#c9a98a')]), edge=PLUM, ew=.9, r=2.4)
        p.box(-5, 13, 6, 21, p.shade(0, 21, 0, 13, [(0, '#7ff0e2'), (1, DEEPA)]), edge=PLUM, ew=.9, r=2.4)
        p.disc(3, 17, 2.2, '#fff6c8', edge=PLUM, ew=.6)
        p.line([(-2, 21), (-4, 26)], PLUM, .8)
        p.disc(-4, 26.6, 1.3, '#ff5a3a', edge=PLUM, ew=.4)
        word(p, '11K', 0, 5.6, 5.2, RUST)


def tag(p, x, y, w, text, turn=0., tone=CREAM, ink=RUST, sub=None):
    h = w * .62
    with p.at(x, y, turn, 1):
        p.line(curve([(0, h * .55), (w * .1, h * .95), (-w * .05, h * 1.4)], 6, False), PLUM, w * .02)
        for d, tone_ in ((w * .035, PLUM), (0, tone)):
            p.poly([(-w / 2 + d, -h / 2 - d), (w / 2 + d, -h / 2 - d), (w / 2 + d, h * .28 - d), (w * .3 + d, h * .55 - d), (-w * .3 + d, h * .55 - d), (-w / 2 + d, h * .28 - d)], tone_, edge=PLUM, ew=w * .016)
        p.disc(0, h * .40, w * .04, PLUM)
        word(p, text, 0, -h * (.34 if not sub else .40), h * .62, ink, fit=w * .84)
        if sub:
            word(p, sub, 0, h * .14, h * .17, PLUM, fit=w * .7)


def deckchair(p, x, y, s, t):
    with p.at(x, y, 0, s):
        p.line([(-1.02, -.02), (-.3, .52)], PLUM, .07)                              # the frame
        p.line([(.62, -.02), (-.62, .98)], PLUM, .085)
        p.line([(-.34, .42), (.58, .30)], PLUM, .085)
        p.line([(.55, .30), (.46, -.02)], PLUM, .07)
        p.line(curve([(-.60, .94), (-.36, .50), (-.10, .33), (.24, .34), (.58, .32)], 8, False), CREAM, .12)
        p.line(curve([(-.60, .94), (-.36, .50), (-.10, .33), (.24, .34), (.58, .32)], 8, False), RUST, .045)
        # the shopper lies back, legs crossed
        p.line([(-.02, .48), (.48, .60), (.86, .30)], PLUM, .20)
        p.line([(-.02, .48), (.48, .60), (.86, .30)], '#f3e2bd', .145)
        p.line([(.84, .30), (.94, .36)], RUST, .10)
        p.line([(-.02, .50), (-.36, .92)], PLUM, .33)
        p.line([(-.02, .50), (-.36, .92)], '#1fa8a4', .275)
        p.disc(-.50, 1.18, .155, PLUM)
        p.disc(-.50, 1.18, .13, SKINS[0])
        p.poly(curve([(-.62, 1.10), (-.66, 1.26), (-.52, 1.35), (-.40, 1.31), (-.46, 1.24), (-.55, 1.20)], 5), '#40142c')
        p.line([(-.47, 1.20), (-.36, 1.20)], PLUM, .07)                               # sunglasses
        p.line([(-.34, .92), (-.08, .72), (.12, .84 + .02 * math.sin(t * 2))], PLUM, .13)
        p.line([(-.34, .92), (-.08, .72), (.12, .84 + .02 * math.sin(t * 2))], '#15807f', .09)
        with p.at(.17, .93 + .02 * math.sin(t * 2)):
            p.poly([(-.08, .12), (.08, .12), (.055, -.10), (-.055, -.10)], '#ffe36a', edge=PLUM, ew=.025)
            p.line([(.02, .0), (.10, .26)], RUST, .025)


def parasol(p, x, y, h):
    p.line([(x, y), (x, y + h)], PLUM, h * .035)
    p.line([(x, y), (x, y + h)], CREAM, h * .016)
    n, w = 6, h * .62
    top = (x, y + h * 1.12)
    for k in range(n):
        a, b = -1 + 2 * k / n, -1 + 2 * (k + 1) / n
        arc = lambda u: (x + w * u, y + h * (.84 + .10 * (1 - u * u)))
        p.poly([top, arc(a), arc((a + b) / 2), arc(b)], RUST if k % 2 else CREAM, edge=PLUM, ew=h * .012)


def mattress(p, x, y, w, turn=0.):
    with p.at(x, y, turn, w):
        for d, tone in ((.03, PLUM), (0, '#fffaf0')):
            p.box(-.5 + d, -d, .5 + d, 1.5 - d, tone, edge=PLUM, ew=.022, r=.10)
        for a in np.arange(-.36, .4, .24):
            for b in np.arange(.16, 1.4, .24):
                p.line([(a - .10, b - .10), (a + .10, b + .10)], '#8fd8d2', .012)
                p.line([(a - .10, b + .10), (a + .10, b - .10)], '#8fd8d2', .012)
                p.disc(a, b, .017, AQUA)
        p.box(-.5, .0, .5, .055, AQUA, r=.02)
        p.box(-.5, 1.445, .5, 1.5, AQUA, r=.02)


# --- the film ----------------------------------------------------------------------------------------------------------------------
def draw(f):
    i, t, q = f.i, f.t, f.q
    late = cue(q, i) if '|' in LINES[i][0] else q[i][0]
    if i in (0, 14):
        jump = late - .02 if i == 0 else q[14][0] + .25
        k = ss((t - jump) / .75)
        u = mix(.86, .16, k) if i == 0 else mix(.97, .86, k)
        left = max(0, 3.6 - t * 2.6) if t < jump else mix(0, 599, k)
        if i == 14:
            u, left = mix(.98, .84, k), 0 if t < jump else 3
        f.view(mix(10, 8, ss(t / 3)), 52, mix(7.0, 7.4, ss(t / 3)) if i == 0 else mix(8.4, 7.0, ss(f.since(14) / 1.0)))
        f.shake(5 * max(0, 1 - abs(t - jump - .2) / .3) if i == 0 else 0)
        desert(f, sun=(-6, 62))
        full(f, u, clock(left), t, red=left < 9, crew=1)
        with f.world() as p:
            cactus(p, -56, -6, 26)
            shopper(p, -47, -17, 31, t)
            if i == 0 and 0 < k < 1:                                              # sand flies back up
                for a, b, c in np.random.default_rng(2).random((60, 3)):
                    v = cl(k * 1.5 - .5 * a)
                    p.disc((b - .5) * 34 * abs(1 - 2 * v) ** .8, mix(20, 78, v), .5 + .8 * c, '#ffe08a')
        f.puffs(-54, -15, 8, 6, 8, 3.2, '#ffd08a', .5, 1.2, -10, seed=2)
        f.bloom(.5, 205)
        if i == 0:
            poster(f, 0, 'NEVER ENDS', 330, 215, delay=-1)
        elif t > q[14][0] + .3:
            poster(f, 14, 'NEVER ENDS', 330, 215, delay=.3)
    elif i == 1:
        k = ss((t - late + .1) / .5)
        f.view(mix(-3, -40, k), mix(74, 4, k), mix(10.5, 13.0, k))
        desert(f, sun=(30, 70))
        with f.world() as p:
            frame(p, .22 + .02 * f.since(1), t, clock(540 - f.since(1) * 3), red=False)
        f.art(facade())
        with f.world() as p:
            for n in range(9):                                                    # speed lines
                y = -14 + n * 5.4
                v = (t * 2.6 + n * .37) % 1
                p.line([(4 - 100 * v, y), (-14 - 100 * v, y)], CREAM, .7, .8 * k)
            shopper(p, -50, -21, 38, t, fast=1.5)
            r = np.random.default_rng(6)
            for n in range(9):                                                     # things fly into the cart
                v = (t * 1.7 + n / 9) % 1
                a = r.random()
                x, y = mix(2, -24, v), mix(8 + 22 * a, 6, v) + 20 * math.sin(math.pi * v)
                with p.at(x, y, 300 * v + 60 * n):
                    p.box(-2.6, -2.6, 2.6, 2.6, (RUST, SAFFRON, AQUA, CREAM)[n % 4], edge=PLUM, ew=.5)
        f.puffs(-58, -20, 9, 7, 9, 3.6, '#ffd08a', .55, 1.3, -14, seed=3)
        f.bloom(.4, 215)
        poster(f, 1, '9 MINUTES', 330, 210, delay=.1, end=late - .05)
        poster(f, 1, 'FASTER!', 330, 220, front='#ffe08a', delay=late - q[1][0])
    elif i == 2:
        k = ss(f.since(2, .15) / 1.0)
        go = q[2][1] - .42
        f.view(mix(2, 40, k), mix(50, 50, k), mix(7.4, 9.0, k))
        desert(f, sun=(-6, 62))
        full(f, .3, clock(520 - f.since(2)), t, open_=eo(cl((t - go) / .75)))
        with f.world() as p:
            p.line([(26, -4), (66, -4)], PLUM, .01)
        f.bloom(.4, 215)
        poster(f, 2, 'THE BACK', 330, 200, delay=.35)
    elif i == 3:
        k = ss((t - late + .2) / .9)
        x, y, z = f.track([(3, (47, 21, 17.5)), ((3, .9), (45, 40, 15.5)), ((3, 1.9), (25, 82, 12.0))], 1.0)
        f.view(x, y, z)
        desert(f, sun=(-6, 62))
        full(f, .34, clock(510 - f.since(3)), t)
        f.bloom(.5, 200)
        poster(f, 3, 'NIGHT SHIFT', 330, 180, delay=.1, end=late - .05)
        poster(f, 3, 'BACK UP', 330, 210, front='#ffe08a', delay=late - q[3][0] + .1)
    elif i in (4, 5, 6):
        z = f.track([(4, (8.9, -6)), (5, (8.2, -8)), (6, (9.6, -10))], 1.2)
        f.view(0, z[1], z[0] + .12 * f.since(i))
        lit = 0 if i == 4 else cl(f.since(5, .1) / 1.1) if i == 5 else 1
        bl = 0 if i < 6 else cl(f.since(6, .15) / .3)
        valley(f, lit, bl)
        if i == 4:
            with f.world() as p:
                u = f.since(4) / max(.1, q[5][0] - q[4][0])
                robot(p, mix(-34, 12, u), mix(-40, -30, u), 1.55, t)
        if i == 6:
            f.shake(3)
        f.bloom(.7, 190)
        if i == 4:
            n = int(11000 * eo(cl((t - q[4][0] - .3) / max(.5, late + .5 - q[4][0]))))
            poster(f, 4, f'{n:,} SITES', 330, 190, delay=.1)
        elif i == 5:
            poster(f, 5, '361 TIMERS', 330, 200, front='#a9fff2', delay=.25)
        else:
            poster(f, 6, '140 BLUFFING', 330, 190, front='#ff7a55', delay=.12)
    elif i == 7:
        hit = q[7][0] + .62 * (late - q[7][0]) + .1
        k = ss((t - late + .1) / .75)
        f.view(0, 50, mix(8.4, 7.6, k))
        desert(f, sun=(0, 58), size=46)
        with f.world() as p:
            u = mix(.93, 1., cl((t - q[7][0]) / max(.1, hit - q[7][0]))) if k <= 0 else 1
            p.poly([(-37, 1), (37, 1), (96, -9), (30, -9)], PLUM, .22)
            with p.at(0, 50 + 9 * math.sin(math.pi * k), -180 * k):
                p.c.translate(0, -50)
                cap(p, 0)
                pillar(p, 31)
                pillar(p, -31)
                glass(p, u, t, 1 if k < .5 and u < 1 else 0)
                cap(p, 93)
            up = ss((t - late - .7) / .3)
            left = max(0, 2.9 - (t - q[7][0]) * 3) if k < .6 else 599 - (t - late)
            board(p, clock(left), 50 + 59 + 26 * math.sin(math.pi * k), red=k < .6)
        f.bloom(.5, 205)
        poster(f, 7, 'ZERO', 300, 230, front='#ff7a55', delay=.35, end=late - .05)
        poster(f, 7, 'AGAIN', 300, 230, delay=late - q[7][0] + .2)
    elif i == 8:
        f.view(mix(0, 6, f.k(8, 0, 2.5)), mix(48, 46, f.k(8, 0, 2)), mix(8.0, 8.6, f.k(8, 0, 2.5)))
        desert(f, 'noon', 'dusk', .75, sun=(-30, 34))
        with f.world() as p:
            frame(p, 1, t, '00:00', 0, True, lit=1 if t % .7 < .4 else .1)
            for n in range(7):                                                     # cobwebs in the empty half
                p.line(curve([(-20 + n * .8, 88 - n * 2.2), (0, 82 - n * 2.8), (20 - n * .8, 88 - n * 2.2)], 8, False), CREAM, .3, .5)
            k = eo((t - late + .1) / .3)
            if t > late - .1:
                tag(p, 22, 30 + 40 * (1 - k), 52, '50% OFF', 7 * math.sin(t * 3) * math.exp(-.3 * (t - late)) - 6, sub='STILL HERE')
            for n, x0 in enumerate((0, .55)):                                       # tumbleweeds
                v = (t * .28 + x0) % 1
                x, y = mix(-80, 86, v), 1 - 5 * n + 6 * abs(math.sin(v * 24))
                for m in range(7):
                    a = -v * 30 + m * .9
                    p.line([(x + 5.5 * math.cos(a), y + 5.5 * math.sin(a)), (x + 4 * math.cos(a + 1.9), y + 4 * math.sin(a + 1.9)), (x + 5.2 * math.cos(a + 3.4), y + 5.2 * math.sin(a + 3.4))], WOODD, .8)
        f.bloom(.5, 205)
        poster(f, 8, 'TIME IS UP', 290, 190, front='#ff7a55', delay=.1, end=late - .05)
        poster(f, 8, 'THE DEAL ISN\'T', 290, 180, delay=late - q[8][0])
    elif i == 9:
        k = ss((t - late + .15) / .6)
        f.view(0, mix(36, 34, k), mix(6.6, 7.6, k))
        desert(f, sun=(0, 66), size=40)
        for s in (-1, 1):
            x0 = s * 36
            with f.world() as p:
                with p.at(x0, 0, 0, .74):
                    p.poly([(-37, 1), (37, 1), (96, -9), (30, -9)], PLUM, .22)
                    cap(p, 0)
                    pillar(p, 31)
                    glass(p, .40 + .03 * f.since(9), t)
                    pillar(p, -31)
                    cap(p, 93)
                    board(p, clock(431 - f.since(9)))
                    p.box(-26, -24, 26, -6, CREAM, edge=PLUM, ew=1.4, r=3)
                    word(p, 'HONEST' if s < 0 else 'BLUFFING', 0, -21, 13, RUST, 1 - k, fit=44)
                    word(p, '?', 0, -22.6, 16, RUST, k)
        with f.world() as p:
            shopper(p, 0, -20, 24, .02 * math.sin(t * 3), cart=False, face=1 if math.sin(t * 2.4) > 0 else -1)
        f.bloom(.5, 205)
        poster(f, 9, 'WHICH ONE LIES?', 330, 170, delay=late - q[9][0] - .3)
    elif i == 10:
        k = ss((t - late + .2) / .7)
        f.view(mix(-6, 0, k), mix(52, 46, k), mix(9.6, 7.2, k))
        desert(f, sun=(-6, 62))
        with f.world() as p:
            up = eo(cl((t - late + .1) / 1.0))
            if up > 0:                                                             # the price rises behind the glass like a second sun
                n = int(mix(49, 89, cl((t - late - .1) / 1.2)))
                tag(p, 0, mix(20, 103, up), 78, f'${n}', 3 * math.sin(t * 5), tone=SAND)
            p.poly([(-37, 1), (37, 1), (96, -9), (30, -9)], PLUM, .22)
            with p.at(0, 0, 0, mix(1, .72, k)):
                frame(p, .45 + .03 * f.since(10), t)
            with p.at(-37, -66, 0, 96):                                              # you, from behind, staring at the stream
                p.poly(curve([(-.34, -.5), (-.30, .28), (-.12, .44), (.12, .44), (.30, .28), (.34, -.5)], 7), '#1fa8a4', edge=PLUM, ew=.03)
                p.line([(0, .40), (0, .52)], SKINS[0], .13)
                p.disc(.02, .66, .19, SKINS[0], edge=PLUM, ew=.028, squash=1.1)
                p.poly(curve([(-.18, .58), (-.21, .76), (-.10, .90), (.08, .91), (.19, .80), (.12, .77), (.02, .76), (-.01, .62), (-.10, .53)], 7), '#40142c', edge=PLUM, ew=.02)
            hx, hy = -18, 0
            for n in range(6):
                v = (t * .9 + n / 6) % 1
                p.disc(mix(hx, 0, v), mix(hy, 40 * mix(1, .8, k), v), .9, CREAM, math.sin(math.pi * v))
        f.bloom(.5, 215)
        poster(f, 10, 'EYES ON THE SAND', 300, 160, delay=.15, end=late - .05)
        poster(f, 10, 'NOT ON THE PRICE', 300, 160, front='#ffe08a', delay=late - q[10][0] + .1)
    elif i == 11:
        hit = late - .32
        f.view(0, mix(36, 34, f.k(11, 0, 2)), mix(9.2, 9.8, f.k(11, 0, 3)))
        f.shake(9 * max(0, 1 - (t - hit) / .35) if t > hit else 0)
        desert(f, 'noon', 'dusk', .35, sun=(24, 60))
        with f.world() as p:
            for x in (-46, -31, 31, 46):                                             # a courthouse in the sand
                p.box(x - 4, 4, x + 4, 62, p.shade(x - 4, 0, x + 4, 0, [(0, '#fff6df'), (1, '#c98a5a')]), edge=PLUM, ew=.8)
                p.box(x - 5.5, 58, x + 5.5, 64, CREAM, edge=PLUM, ew=.7)
                for d in (-1.8, .2, 2.2):
                    p.line([(x + d, 8), (x + d, 57)], '#d9a878', .6)
            p.box(-54, 64, 54, 71, CREAM, edge=PLUM, ew=.9)
            p.poly([(-56, 71), (56, 71), (0, 92)], '#ffe2ae', edge=PLUM, ew=1.0)
            word(p, '2026', 0, 74.5, 10.5, RUST)
            p.box(-60, -4, 60, 4, '#ffe2ae', edge=PLUM, ew=.9)
            p.box(-66, -11, 66, -4, '#f0b878', edge=PLUM, ew=.9)
            mattress(p, 0, 4, 34, 3 * math.sin(t * 2) * math.exp(-f.since(11)))
            board(p, clock(60 - f.since(11) * 20), 62, x=0, s=.62, red=True)
            k = cl((t - hit + .16) / .16)
            if t > hit - .16:
                with p.at(0, 30, 9, mix(1.9, 1, eo(k))):
                    p.box(-25, -6.4, 25, 7.6, '#fff6df', .94 * k, edge=RUST, ew=1.7, r=1.6)
                    word(p, 'ADMITTED', 0, -4.2, 13.0, RUST, k, fit=44)
        f.burst(0, 30, hit, 50, 80, '#ffd08a', .9, .9, seed=4, gravity=90, up=False)
        f.bloom(.4, 220)
        poster(f, 11, 'MISLEADING', 275, 180, front='#ff7a55', delay=late - q[11][0] + .45)
    elif i == 12:
        f.view(mix(-15, -14, f.k(12, 0, 2)), mix(26, 24, f.k(12, 0, 2)), mix(8.8, 9.2, f.k(12, 0, 2.5)))
        desert(f, 'dusk', sun=(-22, 24), size=30)
        with f.world() as p:
            with p.at(16, 4, 0, .62):
                frame(p, mix(.88, .99, cl(f.since(12) / 2)), t, clock(8 - f.since(12) * 3), red=True)
            parasol(p, -56, -22, 66)
            deckchair(p, -34, -19, 27, t)
        f.bloom(.6, 200)
        poster(f, 12, 'LET IT DIE', 310, 200, delay=.15)
    elif i == 13:
        u = cl(f.since(13) / max(.5, late - q[13][0]))
        day = u * 1.0
        ang = math.pi * (1.10 - 1.2 * ((day * 2) % 1))
        phase = day * 2 % 1
        a, b, k = ('dusk', 'night', ss(day / .35)) if day < .5 else ('night', 'noon', ss((day - .55) / .4))
        f.view(0, 44, mix(8.0, 8.6, u))
        desert(f, a, b, k, sun=(60 * math.cos(ang), 8 + 68 * math.sin(ang)) if day > .55 or day < .12 else None, size=20, stars=.9 * (1 - abs(day - .45) / .3) if abs(day - .45) < .3 else 0)
        with f.world() as p:
            if .12 <= day <= .6:                                                     # the moon crosses
                m = (day - .12) / .48
                x, y = mix(-62, 62, m), 66 + 24 * math.sin(math.pi * m)
                p.lamp(x, y, 26, (.8, .85, 1), .5)
                p.disc(x, y, 8, '#fdf6e0')
                p.disc(x + 3.4, y + 1.6, 6.8, mix_hex('#2a1348', '#3b1a5a', .5))
            for s, name in ((-1, 'TODAY'), (1, 'TOMORROW')):
                on = 1 if s < 0 else ss((day - .72) / .2)
                x = s * 31
                p.line([(x, -10), (x, 66)], PLUM, 4.6)
                p.line([(x - .7, -10), (x - .7, 66)], WOODL, 1.8)
                p.line([(x, 63), (x, 63)], PLUM, 4.6)
                with p.at(x, 36, 4 * math.sin(t * 2.4 + s), 1, sx=abs(math.cos(math.pi * on)) if s > 0 else 1):
                    tag(p, 0, 0, 50, '$49' if on > .5 else '?', 0, tone=CREAM if s < 0 else SAND, sub=name)
            k = ss((t - late) / .3)
            if k > 0:                                                                # an equals sign made of the two horizons
                for y in (32, 40):
                    p.line([(-4.6 * k, y), (4.6 * k, y)], CREAM, 3.4)
                    p.line([(-4.6 * k, y), (4.6 * k, y)], RUST, 2.2)
        f.bloom(.5, 205)
        poster(f, 13, 'SAME PRICE', 330, 200, front='#ffe08a', delay=late - q[13][0] - .5)


def cover(f):
    f.t = 1.35
    f.view(9, 42, 7.9, 1130)
    desert(f, sun=(-9, 66), size=38)
    full(f, .5, '00:03', 1.35, red=True)
    with f.world() as p:
        shopper(p, -44, -20, 34, 1.31)
    f.bloom(.6, 200)
    s = f.s
    c = s.c
    for text, y, size, front in (('IT REFILLS', 420, 260, CREAM),):
        size = min(size, size * 1000 / s.width(text, size))
        x = 540 - s.width(text, size) / 2
        s.font(size)
        for d in range(int(size * .14), 0, -2):
            c.move_to(x + d * .8, y + d)
            c.set_source_rgba(*col(mix_hex(WINE, '#120414', d / (size * .14) * .5)))
            c.show_text(text)
        c.move_to(x, y)
        c.text_path(text)
        c.set_source_rgba(*col(PLUM))
        c.set_line_width(size * .05)
        c.stroke_preserve()
        c.set_source_rgba(*col(front))
        c.fill()


def sound(m):
    q, at = m.q, m.at
    m.score('desert', energy=.9)
    hiss = lambda t, d, g=.4, pan=0.: m.fx(m.rush(d, 2500, 9000), t, g, pan)
    m.fx(m.boom(2, 42), 0, .8)
    for k in range(4):
        m.fx(m.ping(88, .25), .05 + .38 * k, .35)
    jump = cue(q, 0) - .02
    m.fx(m.whoosh(.8, 300, 6000), jump, .8)
    hiss(jump, .9, .5)
    for k in range(12):
        m.fx(m.tick(1900), at(1) + .1 + .22 * k, .35, .3)
        m.fx(m.knock(200 + 30 * (k % 3)), at(1) + .2 + .22 * k, .35, -.4)
    m.fx(m.whoosh(1.0, 200, 2400), at(2), .5)
    go = q[2][1] - .42
    m.fx(m.groan(.9, 120, 190), go, .7)
    m.fx(m.boom(1.8, 40), go + .6, .8)
    for k in range(int((q[3][1] - at(3)) / .30)):
        m.fx(m.clank(300 + 60 * (k % 3)), at(3) + .05 + .30 * k, .28, .3)
        hiss(at(3) + .15 + .30 * k, .18, .4, -.2)
    for k in range(int((q[4][1] - at(4)) / .12)):
        m.fx(m.ping(79 + (k * 7) % 12, .12), at(4) + .1 + .12 * k, .20, (k % 7 - 3) * .2)
    m.fx(m.rush(2.4, 120, 500), at(4), .3)
    for k in range(18):
        m.fx(m.ping(72 + k, .5), at(5) + .1 + .06 * k, .22, k / 9 - 1)
    m.fx(m.boom(2.2, 38), at(6) + .15, .9)
    m.fx(m.alarm(.9, 330), at(6) + .15, .8)
    m.fx(m.ping(60, 1.4), q[7][0] + .5, .6)
    late = cue(q, 7)
    m.fx(m.whoosh(.8, 200, 3000), late - .1, .9)
    m.fx(m.knock(80), late + .6, 1.)
    hiss(late + .6, .7, .5)
    m.fx(m.horn(.8, 98), at(8) + .1, .45)
    m.fx(m.whoosh(.4, 400, 3000), cue(q, 8) - .12, .5)
    m.fx(m.knock(150), cue(q, 8) + .1, .7)
    m.fx(m.rush(2.2, 200, 800), at(8), .3)
    for k in range(8):
        m.fx(m.tick(1300 if k % 2 else 1700), at(9) + .1 + .4 * k, .4, (-1) ** k * .6)
    hiss(at(10), 1.6, .35)
    late = cue(q, 10)
    m.fx(m.whoosh(1.2, 150, 2500), late - .1, .7)
    for k in range(8):
        m.fx(m.ping(67 + 2 * k, .3), late + .1 + .14 * k, .3)
    hit = cue(q, 11) - .32
    m.fx(m.knock(110), hit, 1.)
    m.fx(m.boom(1.8, 44), hit, .9)
    m.fx(m.crowd(1.6), hit + .2, .3)
    hiss(at(12), 1.6, .3)
    m.fx(m.bell(1.8, 660), at(12) + .3, .3)
    late = cue(q, 13)
    m.fx(m.whoosh(max(.8, late - at(13)), 150, 1800), at(13), .5)
    m.fx(m.ping(72, 1.2), late, .5, -.4)
    m.fx(m.ping(72, 1.2), late + .22, .5, .4)
    m.fx(m.whoosh(.9, 300, 6000), at(14) + .2, .8)
    hiss(at(14) + .2, 1., .5)
