"""A supermarket built on a record player: the aisles are the grooves, and the shoppers walk at the speed of the song.

Units: the record has a radius of 52 and lies at y = 0, seen at an angle (depth counts half). The player's front is cut open, y = -34 to -72.
Everything is 1980s Memphis design: hard shadows, squiggles, loud flat colours, no outlines.
"""
import functools
import math

import numpy as np

from studio.cut import C, Art, cl, col, eo, mix, ss
from studio.mind import curve, mix_hex

ID = 'supermarket-turntable'
TOPIC = 'Supermarket background music and shopping speed'
KIND = 'everyday trap'
OBJECT = 'a supermarket on a record player'
TITLE = 'The Supermarket Music Trick Everyone Quotes Has a Catch'
ABOUT = ('In 1980 Ronald Milliman changed the tempo of the music in one US supermarket for nine weeks. With slow music shoppers walked more slowly, and sales were 38 percent higher than with '
         'fast music. In 2024 researchers varied the tempo in 140 shops of a Dutch beauty chain and found no effect on total sales, only a rise among loyalty members. '
         'Different shops, different decades, so the question stays open. The turntable is a picture.')
TAGS = ['Dark Psychology', 'Supermarket Tricks', 'Shopping', 'Marketing Psychology', 'Psychology Facts']
SOURCES = [
    ('One supermarket, nine weeks in 1980: 127.53 against 108.93 seconds, $16,740.23 against $12,112.85 a day, 38.2 percent; shoppers were hardly aware of the music (Milliman, 1982)', 'https://www.academia.edu/57369350/Using_Background_Music_to_Affect_the_Behavior_of_Supermarket_Shoppers'),
    ('Field experiment in 140 shops, six weeks in 2024: no tempo effect on overall turnover, more sales among loyalty members (Krywuczky, Verlegh and Kocaman, 2025)', 'https://proceedings.emac-online.org/pdfs/A2025-126256.pdf'),
    ('A Swiss department store study found a smaller effect, and only for slow music in a minor key', 'https://core.ac.uk/download/159146252.pdf'),
]
LINES = [
    ("Your feet hear the store's *music.*|You barely do.", None, .28),
    ('Picture a supermarket|built on a *record player.*', None, .26),
    ('1980. One real supermarket.|Nine *weeks.*', 'Nineteen eighty. One real supermarket. Nine weeks.', .26),
    ('Some days, *fast* songs.|Other days, *slow* ones.', None, .28),
    ('Fast songs? One stretch took|109 seconds. Slow songs? *128.*', 'Fast songs? One stretch took one hundred nine seconds. Slow songs? One twenty-eight.', .28),
    ('And the cash registers?|*Thirty-eight* percent more.', None, .30),
    ('Slower feet. More shelves.|A *fuller* cart.', None, .30),
    ('Marketing blogs still *love*|that number.', None, .34),
    ('But lift the needle.|It was *one* store.', None, .50),
    ('In 2024, researchers tried it|in a *hundred and forty* shops.', 'In twenty twenty-four, researchers tried it in a hundred and forty shops.', .28),
    ("Overall, the sales|didn't *budge.*", None, .30),
    ('Only the loyalty-card regulars|bought a little *more.*', None, .28),
    ("So the music is no remote control.|It's a *nudge.* Sometimes.", None, .30),
    ('When a number sounds perfect,|ask how many *stores* it came from.', None, .30),
    ('Now bring a list, your own song,|and *listen.*', None, .08),
]
BLACK, WHITE, PINK, YELLOW, COBALT, MINT, LILAC, TOMATO, NAVY = '#17131f', '#fffdf7', '#ff4f91', '#ffd935', '#2f4bff', '#6fe3c4', '#bda6ff', '#ff5a36', '#231a52'
LOUD = (PINK, YELLOW, COBALT, MINT, TOMATO, LILAC)
TILT = .5


def cue(q, i, n=1):
    w = [len(p.replace('*', '')) + 3 for p in LINES[i][0].split('|')]
    return q[i][0] + (q[i][1] - q[i][0]) * sum(w[:n]) / sum(w)


def P(u, v, z=0.):
    return u, v * TILT + z


def word(p, text, x, y, size, colour=BLACK, a=1., turn=0., fit=None):
    if not text or a <= 0:
        return
    c = p.c
    c.save()
    c.translate(x, y)
    c.rotate(math.radians(turn))
    c.select_font_face('Anton', C.FONT_SLANT_NORMAL, C.FONT_WEIGHT_NORMAL)
    c.scale(1, -1)
    c.set_font_size(size)
    w = c.text_extents(text)[4]
    if fit and w > fit:
        c.set_font_size(size * fit / w)
        w = fit
    c.move_to(-w / 2, 0)
    c.set_source_rgba(*col(colour, a))
    c.show_text(text)
    c.restore()


def jive(f, i, text, y=320, size=200, tones=(WHITE,), shade=BLACK, delay=.05, end=None, still=False, beat=2.4):
    """Every letter is cut from its own coloured paper and jumps on the beat."""
    if f.clean and not still:
        return
    t0 = f.q[i][0] + delay
    t1 = end if end else f.q[i + 1][0] - .06 if i + 1 < len(f.q) else f.total + 1
    if not still and not t0 <= f.t < t1:
        return
    s, c = f.s, f.s.c
    size = min(size, size * 930 / s.width(text, size))
    s.font(size)
    x = 540 - s.width(text, size) / 2
    for k, ch in enumerate(text):
        w = c.text_extents(ch)[4]
        u = 9 if t0 < .1 or still else (f.t - t0 - .03 * k) / .16
        if u > 0 and ch != ' ':
            g = 1 if u > 1 else eo(u) * (1 + .3 * math.sin(math.pi * cl(u)))
            hop = 0 if still else 16 * max(0, math.sin(math.pi * (f.t * beat + k * .5))) ** 3
            c.save()
            c.translate(x + w / 2, y - size * .38 - hop)
            c.rotate(math.radians((4.5, -3.5, 2.5, -5, 3.5)[k % 5]))
            c.scale(g, g)
            for d in range(int(size * .085), 0, -2):
                c.move_to(-w / 2 + d, size * .38 + d)
                c.set_source_rgba(*col(shade))
                c.show_text(ch)
            c.move_to(-w / 2, size * .38)
            c.text_path(ch)
            c.set_line_join(C.LINE_JOIN_ROUND)
            c.set_source_rgba(*col(shade))
            c.set_line_width(size * .06)
            c.stroke_preserve()
            c.set_source_rgba(*col(tones[k % len(tones)]))
            c.fill()
            c.restore()
        x += w


# --- wallpaper of the decade ----------------------------------------------------------------------------------------------
def squiggle(p, x, y, w, n, h, tone, lw, turn=0.):
    with p.at(x, y, turn):
        pts = [(-w / 2 + w * k / (n * 2), h if k % 2 else -h) for k in range(n * 2 + 1)]
        p.line(pts, tone, lw)


@functools.lru_cache(None)
def confetti(a, b, c, seed):
    def paint(p):
        r = np.random.default_rng(seed)
        spots = []
        for k in range(400):
            x, y = -76 + 152 * r.random(), -132 + 264 * r.random()
            if all(math.hypot(x - u, y - v) > 17 for u, v in spots):
                spots.append((x, y))
        for k, (x, y) in enumerate(spots):
            turn, tone = 360 * r.random(), (a, b, c, BLACK)[k % 4]
            kind = k % 7
            if kind == 0:
                squiggle(p, x, y, 11, 3, 1.5, tone, 1.3, turn)
            elif kind == 1:
                with p.at(x, y, turn):
                    p.poly([(-3.4, -2.6), (3.4, -2.6), (0, 3.6)], tone)
            elif kind == 2:
                p.disc(x, y, 2.9, None, edge=tone, ew=1.3)
            elif kind == 3:
                for i in range(3):
                    for j in range(3):
                        p.disc(x + (i - 1) * 2.4, y + (j - 1) * 2.4, .62, tone)
            elif kind == 4:
                with p.at(x, y, turn):
                    p.box(-4.4, -1.0, 4.4, 1.0, tone)
            elif kind == 5:
                with p.at(x, y, turn):
                    pts = [(3.6 * math.cos(u), 3.6 * math.sin(u)) for u in np.linspace(0, math.pi, 14)]
                    p.poly(pts, tone)
            else:
                with p.at(x, y, turn):
                    p.line([(-2.8, 0), (2.8, 0)], tone, 1.2, round_=False)
                    p.line([(0, -2.8), (0, 2.8)], tone, 1.2, round_=False)
    return Art(-76, -132, 76, 132, 8, paint)


def room(f, ground, low, tones=(PINK, YELLOW, COBALT), seed=1, floor=None, drift=1.):
    """Colour, confetti that sways with the music, and a chequered floor if wanted."""
    f.sky([(f.cy - 1000 / f.z, low), (f.cy + 960 / f.z, ground)])
    s = 1.12
    f.art(confetti(*tones, seed), f.cx + 2.4 * math.sin(f.t * .9) * drift, f.cy + 5 + 2.0 * math.cos(f.t * .7) * drift, turn=2.5 * math.sin(f.t * .5) * drift, scale=s * 8.2 / f.z)
    if floor is not None:
        with f.world() as p:
            p.box(f.cx - 200, floor - 300, f.cx + 200, floor, low)
            for row in range(9):
                y1 = floor - 3.2 * row * (1 + row * .16)
                y0 = floor - 3.2 * (row + 1) * (1 + (row + 1) * .16)
                w = 9 * (1 + row * .22)
                for k in range(-12, 13):
                    if (k + row) % 2:
                        x = f.cx + k * w
                        p.poly([(x, y1), (x + w, y1), (x + w * 1.05 + (k * w) * .09, y0), (x + (k * w) * .09, y0)], BLACK, .92)


# --- people and carts ------------------------------------------------------------------------------------------------------------
SKIN, HAIR = ('#f2c29b', '#a8683f', '#ffd9b8', '#7a4a30'), (BLACK, '#8a3a1c', '#e8b03a', '#4a2a6a')


def shopper(p, x, y, h, n=0, face=1, step=0., cart=True, load=.5, arms=None, phones=False, tone=None, turn=0., shadow=True, note=False):
    """Geometry with a head: a cone of patterned cloth, two legs, big hair."""
    tone, tone2, skin, hair = tone or LOUD[n % 6], LOUD[(n * 2 + 3) % 6], SKIN[(n * 3 + 1) % 4], HAIR[(n * 5 + 2) % 4]
    if shadow:
        p.poly([(x + h * .30 * math.cos(u) + h * .16, y + h * .055 * math.sin(u) - h * .02) for u in np.linspace(0, 6.3, 20)], BLACK, .28)
    with p.at(x, y, turn, h, sx=h * face):
        if cart:
            r = np.random.default_rng(n + 3)
            for k in range(int(9 * load)):
                a, b, c = r.random(3)
                p.box(.32 + .36 * a, .40 + .16 * b, .43 + .36 * a, .53 + .18 * b, LOUD[(k + n) % 6])
            p.poly([(.27, .55), (.90, .55), (.80, .24), (.36, .24)], WHITE, .55)
            for k in range(5):
                p.line([(.37 + .10 * k, .25), (.33 + .125 * k, .55)], BLACK, .016)
            p.line([(.17, .62), (.27, .55), (.90, .55), (.80, .24), (.36, .24), (.27, .55)], BLACK, .035)
            for q in (.42, .74):
                p.disc(q, .10, .062, BLACK)
                p.disc(q, .10, .025, YELLOW)
                p.line([(q, .10), (q, .24)], BLACK, .028)
        for k in (-1, 1):
            foot = (.13 * step * k, .03 + .05 * max(0, step * k))
            p.line([(.02, .42), (.05 + .09 * step * k, .22), foot], BLACK if k < 0 else NAVY, .085)
            p.box(foot[0] - .04, foot[1] - .03, foot[0] + .10, foot[1] + .025, tone2, r=.02)
        body = [(-.07, .76), (.09, .76), (.19, .34), (-.17, .34)]
        p.poly(body, tone)
        with p.clip(body):
            if n % 3 == 0:
                for k in range(5):
                    p.line([(-.3, .36 + k * .09), (.3, .42 + k * .09)], tone2, .03, round_=False)
            elif n % 3 == 1:
                for a in range(5):
                    for b in range(6):
                        p.disc(-.16 + a * .085 + (b % 2) * .04, .36 + b * .075, .018, WHITE)
            else:
                squiggle(p, .02, .50, .4, 4, .025, BLACK, .025)
                squiggle(p, .02, .62, .4, 4, .025, WHITE, .025)
        p.line([(.01, .74), (.01, .82)], skin, .07)
        p.disc(.02, .89, .09, skin, squash=1.08)
        p.poly(curve([(.06, .96), (.10, 1.02), (.0, 1.08), (-.12, 1.03), (-.17, .92), (-.14, .80), (-.07, .80), (-.05, .90), (.0, .95)], 6), hair)
        if phones:
            p.line(curve([(-.05, .90), (-.07, 1.05), (.03, 1.11), (.08, 1.0)], 6, False), COBALT, .035)
            p.disc(-.02, .89, .055, COBALT)
            p.disc(-.02, .89, .026, YELLOW)
        for q in (arms or (((.20, .60), (.17, .64)) if cart else ((.18, .46), (-.16, .46)))):
            p.line([(.02, .70), (q[0] * .55 + .01, (q[1] + .62) / 2 - .03), q], skin, .05)
            p.disc(*q, .032, skin)
        if note:
            q = (arms or ((.20, .60),))[0]
            p.box(q[0] - .05, q[1] - .06, q[0] + .13, q[1] + .20, WHITE)
            for k in range(3):
                p.line([(q[0] - .02, q[1] + .14 - k * .06), (q[0] + .10, q[1] + .14 - k * .06)], BLACK, .014)


# --- the machine --------------------------------------------------------------------------------------------------------------------
def goods(k, m):
    r = (k * 7 + m * 13) % 11 / 11
    return LOUD[(k * 5 + m * 3) % 6], 2.4 + 2.6 * r


def shelf(p, r, a, da, k, h=6.6):
    """One piece of an aisle that follows the groove."""
    q0, q1 = (r * math.cos(a), r * math.sin(a)), (r * math.cos(a + da), r * math.sin(a + da))
    A, B = P(*q0), P(*q1)
    front = math.sin(a + da / 2) < 0                                            # we see the outer side near us and the inner side far away
    p.poly([(A[0] + 1.6, A[1] - 1.2), (B[0] + 1.6, B[1] - 1.2), (B[0], B[1]), (A[0], A[1])], BLACK, .3)
    p.poly([A, B, (B[0], B[1] + h), (A[0], A[1] + h)], WHITE if k % 2 else '#e9e2ff')
    for row in range(2):
        y = .5 + row * h * .5
        for m in range(3):
            tone, tall = goods(k, m + row * 3)
            u0, u1 = .06 + m * .31, .06 + m * .31 + .25
            x0, y0, x1, y1 = mix(A[0], B[0], u0), mix(A[1], B[1], u0), mix(A[0], B[0], u1), mix(A[1], B[1], u1)
            p.poly([(x0, y0 + y), (x1, y1 + y), (x1, y1 + y + min(2.7, tall)), (x0, y0 + y + min(2.7, tall))], tone)
    p.poly([(A[0], A[1] + h), (B[0], B[1] + h), (B[0] * .955, B[1] * .955 + h), (A[0] * .955, A[1] * .955 + h)], PINK if front else COBALT)


RINGS = ((45.5, 26, 4, .10), (30, 18, 4, .35), (15.5, 10, 3, .2))


def player(f, t, spin, needle=0., walk=1., people=9, open_=1., hand=1., tilt_speed='SLOW'):
    """spin: angle of the record in radians. needle 0 on the record, 1 lifted. walk scales the steps."""
    with f.world() as p:
        p.poly([(-66, -34), (66, -34), (84, -84), (-48, -84)], BLACK, .22)
        # the box: top and front
        top = [(-64, -34), (64, -34), (64, 33), (-64, 33)]
        p.poly(top, YELLOW)
        with p.clip(top):
            for a in range(-13, 14):
                for b in range(-8, 9):
                    p.disc(a * 5 + (b % 2) * 2.5, b * 4.6, .62, BLACK, .9)
        p.box(-64, -72, 64, -34, PINK)
        p.box(-64, -37, 64, -34, '#ff86b3')
        for x in (-54, 54):
            p.box(x - 5, -78, x + 5, -72, BLACK)
        # record
        p.disc(1.8, -2.4, 57, BLACK, .35, squash=TILT)
        for k in range(5):
            p.disc(0, -2.0 + k * .4, 56, '#0c0913', squash=TILT)
        p.disc(0, 0, 56, BLACK, squash=TILT)
        for r in np.arange(12, 55.5, 1.7):
            p.disc(0, 0, r, None, edge='#3a3348', ew=.26, squash=TILT)
        for s in (0, math.pi):                                                   # light on the grooves
            for w, a in ((.34, .10), (.18, .14)):
                p.poly([(0, 0)] + [P(55 * math.cos(s + .9 + v), 55 * math.sin(s + .9 + v)) for v in np.linspace(-w, w, 10)], WHITE, a)
        # everything that stands on it, far things first
        items = []
        for n, (r, count, gap, off) in enumerate(RINGS):
            da = 2 * math.pi / count
            for k in range(count):
                if k % (count // gap) == 0:
                    continue
                a = off + spin + k * da
                items.append((math.sin(a + da / 2) * r, 'shelf', (r, a, da * .94, k + n * 5)))
        for n in range(people):
            r = (52, 38, 22.8)[n % 3]
            a = spin * 1.0 - n * 2 * math.pi / people * 1.0 - n * .35
            items.append((math.sin(a) * r, 'man', (r, a, n)))
        items.append((0, 'label', None))
        for v, kind, d in sorted(items, key=lambda q_: -q_[0]):
            if kind == 'shelf':
                shelf(p, *d)
            elif kind == 'man':
                r, a, n = d
                x, y = P(r * math.cos(a), r * math.sin(a))
                face = 1 if (-math.sin(a)) * (1 if spin >= 0 else -1) > 0 else -1
                shopper(p, x, y, 15.5, n, face, math.sin(t * 9 * walk + n * 2) if walk else 0, load=.6)
            else:
                p.disc(0, 0, 11, PINK, squash=TILT)
                p.disc(0, 0, 7.6, YELLOW, squash=TILT)
                p.box(-1, 0, 1, 15, WHITE)
                p.disc(0, 15.6, 1.6, TOMATO)
        # the arm
        lift = 12 * needle
        base, tip = P(55, 42), P(33 + 8 * needle, -13 + 24 * needle, 1.5 + lift)
        p.line([(base[0] + 3, base[1] + 6), (54, 8), (tip[0] + 3, tip[1] - 8 * (1 - needle) + 2)], BLACK, 1.2, .22)
        p.disc(base[0], base[1], 8, BLACK, squash=TILT)
        p.box(base[0] - 5, base[1], base[0] + 5, base[1] + 9, COBALT)
        p.disc(base[0], base[1] + 9, 5, '#7f92ff', squash=TILT)
        knee = (base[0] - 2, base[1] + 13 + lift * .4)
        for w, tone in ((3.6, BLACK), (2.2, WHITE)):
            p.line([(base[0], base[1] + 10), knee, (mix(knee[0], tip[0], .6), mix(knee[1], tip[1], .55) + 3), (tip[0], tip[1] + 5)], tone, w)
        p.poly([(tip[0] - 4, tip[1] + 8), (tip[0] + 3.4, tip[1] + 7), (tip[0] + 1.6, tip[1] + 1.4), (tip[0] - 2.4, tip[1] + 1.8)], TOMATO)
        p.line([(tip[0] - .6, tip[1] + 1.8), (tip[0] - .9, tip[1] - .9)], WHITE, .9)
        if open_ > 0:
            workshop(p, t, spin, hand, tilt_speed)


def workshop(p, t, spin, hand, label):
    """Inside the box: a motor, a belt, and the person who chooses the speed."""
    hole = curve([(-57, -68), (-57.6, -52), (-55, -40), (-20, -38.6), (20, -40.4), (55, -39), (57.4, -54), (56, -68.4), (18, -69.4), (-22, -68)], 6)
    p.poly([(x + 1.3, y - 1.3) for x, y in hole], BLACK, .8)
    p.poly(hole, NAVY)
    with p.clip(hole):
        for k in range(-14, 15):
            p.line([(k * 4.6, -76), (k * 4.6 + 16, -34)], '#30256e', .9, round_=False)
        for x, r, tone in ((-41, 8.4, MINT), (-6, 11.4, YELLOW)):
            p.disc(x + 1, -55, r, BLACK, .5)
            p.disc(x, -54, r, tone)
            for k in range(6):
                a = spin * 40 / r + k * math.pi / 3
                p.disc(x + r * .62 * math.cos(a), -54 + r * .62 * math.sin(a), r * .16, NAVY)
            p.disc(x, -54, r * .22, TOMATO)
        for s in (-1, 1):
            p.line([(-41, -54 + 8.4 * s), (-6, -54 + 11.4 * s)], BLACK, 2.0)
            p.line([(-41 + ((spin * 40 + k * 7) % 35), -54 + (8.4 + 3.0 * ((spin * 40 + k * 7) % 35) / 35) * s) for k in range(1)] * 2, WHITE, 1.4)
        p.line([(-6, -43), (-6, -36)], WHITE, 3)
        p.disc(27, -53, 11.4, BLACK)                                                # the speed dial
        p.disc(27, -53, 10, WHITE)
        for k in range(9):
            a = math.radians(205 - 29 * k)
            p.line([(27 + 7.4 * math.cos(a), -53 + 7.4 * math.sin(a)), (27 + 9.2 * math.cos(a), -53 + 9.2 * math.sin(a))], TOMATO if k > 5 else COBALT if k < 3 else BLACK, .9)
        a = math.radians(mix(-10, 190, hand) + 3 * math.sin(t * 5))
        p.line([(27, -53), (27 + 7 * math.cos(a), -53 + 7 * math.sin(a))], BLACK, 1.7)
        p.disc(27, -53, 1.8, TOMATO)
        word(p, 'SLOW' if hand > .5 else 'FAST', 27, -59.6, 4.0, BLACK)
        shopper(p, 46.5, -69, 24, 2, -1, .15, cart=False, arms=((.40, .66 + .02 * math.sin(t * 5)), (.36, .56)), tone=TOMATO, shadow=False)
    p.poly(hole, None, edge=WHITE, ew=1.4)


def notes(f, t, n, x0, x1, y0, y1, speed, tone=BLACK, size=5., seed=1):
    r = np.random.default_rng(seed)
    with f.world() as p:
        for a, b, c in r.random((n, 3)):
            v = (a + t * speed) % 1
            x, y = mix(x0, x1, b) + 4 * math.sin(t * 2 + 9 * c), mix(y0, y1, v)
            s = size * (.7 + .6 * c)
            k = math.sin(math.pi * v)
            p.disc(x, y, s * .34, tone, k, squash=.75)
            p.line([(x + s * .30, y), (x + s * .30, y + s), (x + s * .78, y + s * .78)], tone, s * .15, k)


# --- other sets ------------------------------------------------------------------------------------------------------------------------------
def mini_record(p, x, y, r, a, tone=PINK):
    p.disc(x + r * .06, y - r * .08, r, BLACK, .3)
    p.disc(x, y, r, BLACK)
    for k in (.88, .74, .60):
        p.disc(x, y, r * k, None, edge='#463c58', ew=r * .022)
    p.poly([(x, y)] + [(x + r * .96 * math.cos(a + v), y + r * .96 * math.sin(a + v)) for v in np.linspace(-.16, .16, 6)], WHITE, .22)
    p.poly([(x, y)] + [(x + r * .96 * math.cos(a + math.pi + v), y + r * .96 * math.sin(a + math.pi + v)) for v in np.linspace(-.16, .16, 6)], WHITE, .22)
    p.disc(x, y, r * .40, tone)
    p.disc(x + r * .22 * math.cos(a), y + r * .22 * math.sin(a), r * .06, WHITE)
    p.disc(x, y, r * .06, WHITE)


def register_(p, x, y, s, pop, text):
    with p.at(x, y, 0, s):
        o = eo(pop)
        p.box(-31 + 2.4, -2.4, 31 + 2.4, 16, BLACK, .3)
        p.box(-31, 0, 31, 18, COBALT)
        p.box(-27 - o, 3 - 10 * o, 27 + o, 14 - 7 * o, WHITE)
        p.box(-27 - o, 3 - 10 * o, 27 + o, 6 - 10 * o, '#c9c2e6')
        if o > .1:
            for k in range(7):
                p.box(-24 + k * 7, 6 - 9 * o, -18.6 + k * 7, 12 - 5 * o + 3 * (k % 2), (MINT, YELLOW)[k % 2])
        p.poly([(-27, 18), (27, 18), (21, 41), (-21, 41)], PINK)
        for a in range(5):
            for b in range(3):
                p.disc(-14 + a * 7, 22.4 + b * 6.2, 2.3, (YELLOW, WHITE, MINT)[(a + b) % 3])
        p.box(-25, 41, 25, 62, BLACK)
        p.box(-23, 43, 23, 60, YELLOW)
        word(p, text, 0, 45, 13.4, BLACK, fit=42)


def product(p, x, y, s, k, turn=0.):
    tone = LOUD[k % 6]
    with p.at(x, y, turn, s):
        if k % 4 == 0:                                                             # a box of cereal
            p.box(-.34, -.5, .34, .5, tone)
            p.box(-.34, .18, .34, .36, WHITE)
            p.disc(0, -.14, .20, YELLOW if tone != YELLOW else PINK)
        elif k % 4 == 1:                                                             # a carton
            p.poly([(-.26, -.5), (.26, -.5), (.26, .22), (.10, .5), (-.10, .5), (-.26, .22)], WHITE)
            p.box(-.26, -.24, .26, .06, tone)
        elif k % 4 == 2:                                                              # a can
            p.box(-.28, -.42, .28, .42, tone, r=.08)
            p.box(-.28, -.12, .28, .14, WHITE)
            p.box(-.25, .36, .25, .46, '#c9c2e6')
        else:                                                                           # fruit
            p.disc(0, -.05, .40, TOMATO if k % 8 == 3 else YELLOW)
            p.line([(0, .3), (.08, .52)], BLACK, .06)
            p.poly(curve([(.08, .4), (.24, .54), (.42, .46), (.24, .36)], 4), MINT)


def bigcart(p, x, y, s, t, items, step):
    with p.at(x, y, 0, s):
        for k in range(items):
            row, c = divmod(k, 5)
            bob = .06 * math.sin(t * 8 + k)
            product(p, -1.5 + c * .92 + .3 * (row % 2), .55 + row * .78 + bob, .92, k * 5 + 1, 16 * math.sin(k * 2.7))
        for k in range(9):
            p.line([(-1.9 + k * .48, -.3), (-2.25 + k * .565, 1.75)], BLACK, .055)
        for v in (.35, 1.0):
            p.line([(-2.0 - v * .08, v), (2.1 + v * .1, v)], BLACK, .05)
        p.line([(-3.1, 2.25), (-2.3, 1.8), (2.32, 1.8), (1.98, -.35), (-1.9, -.35), (-2.3, 1.8)], BLACK, .14)
        p.line([(-1.7, -.35), (-1.5, -.95), (1.8, -.95)], BLACK, .10)
        for q in (-1.3, 1.6):
            p.disc(q, -1.3, .32, BLACK)
            p.disc(q, -1.3, .13, YELLOW)
            p.line([(q, -1.3), (q + .2 * math.cos(step), -1.3 + .2 * math.sin(step))], WHITE, .05)


def tinyshop(p, x, y, s, k, a):
    tone = LOUD[k % 6]
    p.box(x - s * .46 + s * .08, y - s * .08, x + s * .46 + s * .08, y + s * .52, BLACK, .25)
    p.box(x - s * .46, y, x + s * .46, y + s * .60, WHITE)
    for n in range(4):
        p.box(x - s * .5 + n * s * .25, y + s * .46, x - s * .25 + n * s * .25, y + s * .68, tone if n % 2 else BLACK)
    mini_record(p, x + s * .16, y + s * .23, s * .19, a, tone)
    p.box(x - s * .36, y, x - s * .10, y + s * .36, tone)


def draw(f):
    i, t, q = f.i, f.t, f.q
    late = cue(q, i) if '|' in LINES[i][0] else q[i][0]
    if i in (0, 1, 14):
        tt = t if i < 2 else t - f.total
        if i == 0:
            f.view(0, mix(-14, -12, ss(t / 3)), mix(7.55, 8.0, ss(t / 3)))
        elif i == 1:
            k = ss((t - late + .35) / .9)
            f.view(mix(-16, 0, k), mix(-13, -16, k), mix(24, 7.2, k))
        else:
            k = ss(f.since(14, .9) / 1.0)
            f.view(0, mix(-20, -14, k), mix(6.6, 7.55, k))
        room(f, MINT, '#3fbfa2', (PINK, COBALT, WHITE), 1)
        player(f, t, tt * .55, walk=.8)
        notes(f, t, 11, -56, 40, 14, 66, .32, BLACK, 6.5)
        if i == 14:
            with f.world() as p:                                                        # you, with your own music
                out = ss(f.since(14, 1.0) / .7)
                x = mix(0, -120, out)
                for grow, tone in ((3.2, BLACK), (0, WHITE)):                             # a burst of paper behind her
                    p.poly([(x + grow + (62 if n % 2 else 48) * math.cos(2 * math.pi * n / 32 + t * .5), -24 - grow + (62 if n % 2 else 48) * math.sin(2 * math.pi * n / 32 + t * .5)) for n in range(32)], tone)
                shopper(p, x - 6, -70 + 3 * abs(math.sin(t * 8)), 84, 4, 1, .8 * math.sin(t * 8), cart=False, arms=((.34, .66 + .03 * math.sin(t * 8)), (-.26, .82 + .05 * math.sin(t * 8))), phones=True, note=True, tone=TOMATO, turn=5 * math.sin(t * 8))
        f.bloom(.15, 245)
        if i == 0:
            jive(f, 0, "YOU'RE DANCING", 290, 200, (WHITE, YELLOW, WHITE, '#ff9cc0'), delay=-1)
        elif i == 1:
            jive(f, 1, 'BUILT ON VINYL', 290, 190, (YELLOW, WHITE), delay=late - q[1][0] + .15)
        else:
            jive(f, 14, 'YOUR SONG', 290, 210, (YELLOW, WHITE), delay=.1)
    elif i == 2:
        k = f.k(2, 0, 2.4)
        f.view(0, mix(34, 32, k), mix(8.2, 8.8, k))
        room(f, LILAC, '#7d5fe0', (YELLOW, WHITE, PINK), 2, floor=0)
        with f.world() as p:
            p.box(-52, -3, 58, 50, BLACK, .3)
            p.box(-55, 0, 55, 53, WHITE)
            p.box(-55, 0, 55, 5, PINK)
            for n in range(11):
                p.box(-55 + n * 10, 42, -45 + n * 10, 53, TOMATO if n % 2 else YELLOW)
                p.disc(-50 + n * 10, 42, 5, TOMATO if n % 2 else YELLOW)
            p.box(-34, 55, 34, 73, BLACK)
            p.box(-36, 57, 32, 75, COBALT)
            word(p, 'SUPERMARKET', -2, 60.4, 11.6, WHITE, fit=62)
            for x in (-46, 20):
                p.box(x, 8, x + 26, 34, NAVY)
                p.box(x + 1.4, 9.4, x + 24.6, 32.6, '#8fd8ff')
                for n in range(6):
                    product(p, x + 5 + (n % 3) * 8, 14 + (n // 3) * 10, 7.6, n * 3 + int(x))
            p.box(-15, 0, 15, 35, NAVY)
            o = 6 * ss((math.sin(t * 1.6) + 1) / 2)
            p.box(-13.6 - o, 1, -.4 - o, 33.6, '#8fd8ff')
            p.box(.4 + o, 1, 13.6 + o, 33.6, '#8fd8ff')
            shopper(p, mix(-60, -6, cl(f.since(2) / 2.4)), -5, 31, 0, 1, math.sin(t * 7), load=.2)
            for n in range(9):                                                              # nine weeks, one block each
                on = cl((t - late - .06 * n + .1) / .12)
                if on > 0:
                    x = -44 + n * 11
                    with p.at(x, 84 + 2 * math.sin(t * 5 + n), 5 * (-1) ** n, on):
                        p.box(-4.6, -6.0, 5.8, 4.4, BLACK)
                        p.box(-5.2, -5.2, 5.2, 5.2, LOUD[n % 6])
                        word(p, str(n + 1), 0, -3.3, 8.6, BLACK if n % 6 in (1, 3, 5) else WHITE)
        f.bloom(.15, 245)
        jive(f, 2, '1980', 265 if t < late else 200, 250 if t < late else 150, (YELLOW, WHITE), delay=.05, beat=2)
    elif i == 3:
        k = ss((t - late + .15) / .35)
        f.view(0, 30, mix(8.4, 8.9, f.k(3, 0, 2.4)))
        room(f, YELLOW, '#ff9d2e', (PINK, COBALT, WHITE), 3)
        with f.world() as p:
            half = [(6, 140), (90, 140), (90, -110), (-9, -110)]                                       # split in two halves
            p.poly(half, COBALT)
            with p.clip(half):
                for n in range(22):
                    p.line([(8 + n * 9, 140), (-36 + n * 9, -110)], '#4a63ff', 1.6, round_=False)
            for s, name, bpm, rate, tone, on in ((-1, 'FAST', '94+ BPM', 5.2, PINK, 1), (1, 'SLOW', '72 OR LESS', 1.7, MINT, 1)):
                x = s * 30
                with p.at(x, 48, 0, 1 if s < 0 else .84 + .16 * k):
                    mini_record(p, 0, 0, 25, -t * rate, tone)
                for n in range(3):
                    ph = (t * rate * .11 + n / 3) % 1
                    shopper(p, x + mix(-26, 26, ph), -8 - (n % 2) * 3, 26, n + (3 if s > 0 else 0), 1, math.sin(t * rate * 2.6 + n), load=.25 if s < 0 else .9)
                p.box(x - 20 + 1.6, 77 - 1.6, x + 20 + 1.6, 88 - 1.6, BLACK, on)
                p.box(x - 20, 77, x + 20, 88, WHITE, on)
                word(p, bpm, x, 79, 8.6, BLACK, on, fit=36)
        f.bloom(.15, 245)
        jive(f, 3, 'FAST', 280, 230, (PINK, WHITE), delay=.05, end=late - .05, beat=4.4)
        jive(f, 3, 'SLOW', 280, 230, (MINT, WHITE), delay=late - q[3][0], beat=1.3)
    elif i == 4:
        t1, t2 = q[4][0] + (q[4][1] - q[4][0]) * .52, q[4][1] - .12
        a, b = cl((t - q[4][0]) / (t1 - q[4][0])), cl((t - q[4][0]) / (t2 - q[4][0]))
        f.view(0, 32, mix(8.4, 8.8, b))
        room(f, '#ff86b3', PINK, (YELLOW, WHITE, COBALT), 4)
        with f.world() as p:
            for y, v, name, sec, tone, n, rate in ((41, a, 'FAST', 109 * a, YELLOW, 1, 17), (-10, b, 'SLOW', 128 * b, MINT, 3, 8)):
                p.box(-90, y - 4, 90, y + 4.4, BLACK)
                p.box(-90, y - 2.6, 90, y + 4.4, tone)
                for m in range(17):                                                                       # the shelf behind the lane
                    p.box(-68 + m * 8.4, y + 4.4, -60.6 + m * 8.4, y + 31, WHITE if m % 2 else '#e9e2ff')
                    for row in range(3):
                        product(p, -64.3 + m * 8.4, y + 9.4 + row * 8.6, 7, m * 3 + row * 5 + n)
                p.box(43, y - 2.6, 47, y + 38, BLACK)                                                       # the finish
                for m in range(9):
                    p.box(43 + 2 * (m % 2), y - 2 + m * 4.4, 45 + 2 * (m % 2), y + 2.4 + m * 4.4, WHITE)
                shopper(p, mix(-54, 34, v), y - .5, 27, n, 1, math.sin(t * rate) * (v < 1), load=.3 if n == 1 else .3 + .6 * v)
                p.box(-57 + 1.6, y + 32.4, -22 + 1.6, y + 44.4, BLACK)
                p.box(-57, y + 34, -22, y + 46, WHITE)
                word(p, f'{int(round(sec))} SEC', -39.5, y + 35.8, 9.6, BLACK, fit=31)
        f.bloom(.15, 245)
        jive(f, 4, 'SAME AISLE', 215, 170, (WHITE, YELLOW), delay=.1, end=t1 + .2)
        jive(f, 4, '+19 SECONDS', 215, 170, (MINT, WHITE), delay=t1 - q[4][0] + .25)
    elif i == 5:
        k = cl((t - late + .1) / .8)
        f.view(0, 36, mix(8.6, 9.2, f.k(5, 0, 2.4)))
        room(f, MINT, '#3fbfa2', (PINK, YELLOW, WHITE), 5, floor=-4)
        f.shake(6 * max(0, 1 - abs(t - late - .05) / .2))
        with f.world() as p:
            register_(p, 0, -6, .92, cl((t - late) / .2), f'+{int(round(38 * eo(k)))}%' if t > late - .1 else 'SALES?')
            for s, name, val, tone in ((-1, 'FAST SONGS', 12113, YELLOW), (1, 'SLOW SONGS', 16740, PINK)):
                x, n = s * 41.5, int(round(val / 1000 * eo(cl((t - late + .1) / .7)))) if t > late - .1 else 0
                for m in range(n):
                    p.disc(x + .9, -3 + m * 4.5, 8.4, BLACK, .9, squash=.36)
                    p.disc(x, -2 + m * 4.5, 8.4, tone, squash=.36)
                    p.disc(x, -1.2 + m * 4.5, 8.4, mix_hex(tone, WHITE, .45), squash=.36)
                if n:
                    word(p, f'${int(val * eo(cl((t - late + .1) / .7))):,}', x, 8 + n * 4.5, 7.6, BLACK, fit=22)
                    word(p, 'A DAY', x, 3.6 + n * 4.5, 4.0, BLACK)
        f.burst(0, 24, late + .05, 40, 80, YELLOW, 1.2, 1.1, seed=4, gravity=110)
        f.bloom(.15, 245)
        jive(f, 5, 'THE TILL', 235, 180, (WHITE,), delay=.05, end=late - .12)
        jive(f, 5, '38% MORE', 215, 200, (YELLOW, WHITE), delay=late - q[5][0])
    elif i == 6:
        n = 2 + int(13 * cl((t - q[6][0]) / max(1., q[6][1] - q[6][0] - .2)))
        f.view(0, 28, mix(8.6, 9.6, f.k(6, 0, 2.6)))
        room(f, '#7f92ff', COBALT, (YELLOW, PINK, WHITE), 6)
        with f.world() as p:
            for row in range(4):                                                                             # shelves glide past
                y = 28 + row * 17
                p.box(-90, y - 2, 90, y, BLACK)
                p.box(-90, y - .8, 90, y + .6, WHITE)
                off = (t * 13) % 13
                for m in range(13):
                    kk = m + int(t * 13 // 13)
                    product(p, 78 - m * 13 + off - 0, y + 6.6, 12, kk * 3 + row * 5)
            p.box(-90, -190, 90, -13, MINT)
            for m in range(-9, 10):
                x = (m * 16 + t * 13) % 160 - 80
                p.poly([(x, -13), (x + 8, -13), (x + 10, -40), (x, -40)], '#4fcfae')
            fall = (t * 5.4) % 1
            bigcart(p, -2, 0, 13.6, t, n, -t * 3)
            for m in range(2):
                v = (t * 2.2 + m * .5) % 1
                product(p, mix(-30 + 46 * m, -4 + 14 * m, v), mix(64, 22, v), 12, int(t * 2.2 + m * .5) * 7 + m, 260 * v)
        f.bloom(.15, 245)
        jive(f, 6, 'SLOW FEET', 260, 200, (WHITE, YELLOW), delay=.05, end=late - .05, beat=1.4)
        jive(f, 6, 'FULL CART', 260, 200, (YELLOW, WHITE), delay=late - q[6][0], beat=1.4)
    elif i == 7:
        f.view(0, 32, mix(8.4, 9.2, f.k(7, 0, 2)))
        room(f, YELLOW, '#ff9d2e', (PINK, COBALT, WHITE), 7, floor=-6)
        with f.world() as p:
            for n in range(20):
                u = 2 * math.pi * n / 20 + t * .4
                p.poly([(0, 42), (150 * math.cos(u), 42 + 150 * math.sin(u)), (150 * math.cos(u + .15), 42 + 150 * math.sin(u + .15))], WHITE, .4)
            for y, w in ((-6, 34), (4, 26), (12, 18)):                                                          # a monument to a number
                p.box(-w + 2, y - 2, w + 2, y + 8, BLACK)
                p.box(-w, y, w, y + 10, (COBALT, PINK, MINT)[(-6, 4, 12).index(y)])
            with p.at(0, 22, 3 * math.sin(t * 4)):
                p.poly(curve([(-17, 40), (-15, 18), (-5, 8), (-4, 2), (4, 2), (5, 8), (15, 18), (17, 40)], 6), '#ffb21f')
                p.box(-9, 0, 9, 3, '#e08a10')
                p.box(-18, 38, 18, 42, '#ffe27a')
                for s in (-1, 1):
                    p.line(curve([(s * 16, 36), (s * 27, 34), (s * 24, 20), (s * 13, 18)], 7, False), '#ffb21f', 3.2)
                word(p, '38%', 0, 19.4, 14.5, BLACK, fit=26)
            for n, (x, y) in enumerate(((-43, 56), (42, 64), (-45, 26), (45, 32))):                                   # everybody repeats it
                on = eo(cl(f.since(7, .12 + .18 * n) / .2))
                if on > 0:
                    with p.at(x, y, 6 * (-1) ** n + 3 * math.sin(t * 6 + n), on):
                        p.box(-13 + 1.4, -7 - 1.4, 13 + 1.4, 7 - 1.4, BLACK, r=3)
                        p.box(-13, -7, 13, 7, WHITE, r=3)
                        p.poly([(-3 if x > 0 else 3, -6), (4 if x > 0 else -4, -6), (-9 if x > 0 else 9, -14)], WHITE)
                        word(p, '38%!', 0, -4.2, 10.5, LOUD[(n * 2) % 6], fit=22)
            for n in range(4):
                shopper(p, -39 + n * 26, -13, 24, n + 1, 1 if n < 2 else -1, 0, cart=False, arms=((.24, 1.05 + .06 * math.sin(t * 9 + n)), (-.2, 1.0 + .06 * math.sin(t * 9 + n + 1))))
        f.bloom(.2, 242)
        jive(f, 7, 'A LEGEND', 235, 200, (PINK, WHITE), delay=late - q[7][0] - .3)
    elif i == 8:
        k = ss(f.since(8, .28) / .45)
        z = f.track([(8, (14, 0, 10.5)), ((8, .25), (20, 6, 12.5)), ((8, (late - q[8][0]) + .05), (0, -14, 7.6))], .7)
        f.view(*z)
        stop = q[8][0] + .30
        spin = (stop * .55 if t > stop else t * .55)
        grey = ss((t - stop) / .4)
        room(f, tuple(mix_hex(MINT, '#d9d5e4', grey)), tuple(mix_hex('#3fbfa2', '#8f88a6', grey)), (WHITE, '#b0a8c8', WHITE), 8, drift=1 - grey)
        player(f, min(t, stop), spin, needle=k, walk=0 if t > stop else .8)
        with f.world() as p:
            if t > late:
                on = eo((t - late) / .25)
                with p.at(-8, 40, -4, on):                                                                              # a flag in the only store
                    p.line([(0, -34), (0, 6)], BLACK, 2.4)
                    p.box(1.6, -1.6, 43.6, 20.4, BLACK)
                    p.box(0, 0, 42, 22, TOMATO)
                    word(p, '1 STORE', 21, 5.2, 14, WHITE, fit=37)
        f.bloom(.1, 245)
        jive(f, 8, 'WAIT', 270, 230, (WHITE,), delay=.32, end=late - .05, beat=0)
    elif i == 9:
        k = cl((t - q[9][0] - .1) / max(.8, late + .5 - q[9][0]))
        f.view(0, 27, mix(9.2, 8.4, ss(f.since(9) / 2.4)))
        room(f, LILAC, '#7d5fe0', (YELLOW, WHITE, MINT), 9)
        n = int(140 * k)
        with f.world() as p:
            for m in range(n):                                                                                              # 10 across, 14 down
                row, c = divmod(m, 10)
                pop = eo(cl((140 * k - m) / 5))
                tinyshop(p, (c - 4.5) * 11.6, 77 - row * 7.6, 9.4 * pop, m + row, -t * (3 if (m * 7) % 2 else 1.2))
        f.bloom(.15, 245)
        jive(f, 9, f'{n} SHOPS', 235, 200, (YELLOW, WHITE), delay=.08)
    elif i == 10:
        k = ss((t - late + .1) / .3)
        f.view(0, 32, mix(8.6, 9.4, f.k(10, 0, 2)))
        room(f, '#ffe98a', YELLOW, (PINK, COBALT, WHITE), 10)
        with f.world() as p:
            tip = 9 * math.sin(f.since(10) * 7) * math.exp(-2.2 * f.since(10))
            p.poly([(-13 + 2, -14), (13 + 2, -14), (2, 30)], BLACK, .35)
            p.poly([(-13, -12), (13, -12), (0, 32)], COBALT)
            p.box(-24, -16, 24, -12, BLACK)
            with p.at(0, 32, tip):
                p.box(-46, -1.6, 46, 1.6, BLACK)
                p.disc(0, 0, 3.4, TOMATO)
                for s, name, tone, rate in ((-1, 'FAST', PINK, 5), (1, 'SLOW', MINT, 1.7)):
                    x = s * 36
                    p.box(x - 17, 1.6, x + 17, 4.4, WHITE)
                    mini_record(p, x, 20.6, 16, -t * rate, tone)
                    p.box(x - 13 + 1, 39 - 1, x + 13 + 1, 49 - 1, BLACK)
                    p.box(x - 13, 39, x + 13, 49, WHITE)
                    word(p, name, x, 40.4, 8, BLACK)
            for n in range(3):                                                                                               # a flat line of sales
                y = -2 + n * 3
            p.box(-58, -22.4, 58, -20.6, BLACK, .0)
        f.bloom(.15, 245)
        jive(f, 10, 'THE SAME', 250, 210, (TOMATO, COBALT), shade=BLACK, delay=late - q[10][0])
    elif i == 11:
        k = ss((t - late + .15) / .4)
        f.view(0, mix(36, 33, k), mix(9.0, 9.6, k))
        room(f, '#ff86b3', PINK, (WHITE, YELLOW, MINT), 11, floor=-8)
        with f.world() as p:
            with p.at(0, 62, 5 * math.sin(t * 1.8)):                                                                             # the card
                p.box(-37 + 2, -21 - 2, 37 + 2, 21 - 2, BLACK, r=4)
                p.box(-37, -21, 37, 21, COBALT, r=4)
                p.box(-37, 6, 37, 13, YELLOW)
                word(p, 'REGULAR', -10, -10.4, 13, WHITE, fit=40)
                for n in range(6):
                    p.disc(-28 + n * 5.4, -15.6, 1.5, MINT if n < 5 else WHITE)
                s = 1 + .08 * math.sin(t * 7)
                pts = [(24 + s * (9 if m % 2 == 0 else 4) * math.cos(math.pi / 2 + m * math.pi / 5), -6 + s * (9 if m % 2 == 0 else 4) * math.sin(math.pi / 2 + m * math.pi / 5)) for m in range(10)]
                p.poly(pts, YELLOW)
            for n in range(5):
                vip = n == 2
                shopper(p, -46 + n * 22, -12 - (2 if vip else 0) + (3 * abs(math.sin(t * 6)) * k if vip else 0), 42 if vip else 27, n + 1, 1, .15 * math.sin(t * 5 + n), load=mix(.4, 1, k) if vip else .15, tone=TOMATO if vip else '#c9b8d8')
            if k > 0:
                for n in range(6):
                    v = (t * .9 + n / 6) % 1
                    p.disc(4 + 22 * math.sin(n * 2.4), 20 + 30 * v, 2.2, YELLOW, k * (1 - v))
        f.bloom(.15, 245)
        jive(f, 11, 'REGULARS', 240, 200, (YELLOW, WHITE), delay=.1, end=late - .05)
        jive(f, 11, 'A LITTLE', 240, 200, (MINT, WHITE), delay=late - q[11][0])
    elif i == 12:
        k = ss((t - late + .15) / .4)
        f.view(0, 32, mix(8.8, 9.4, f.k(12, 0, 3)))
        room(f, tuple(mix_hex('#7f92ff', MINT, k)), tuple(mix_hex(COBALT, '#3fbfa2', k)), (YELLOW, WHITE, PINK), 12, floor=-12)
        with f.world() as p:
            if k < 1:
                with p.at(mix(-22, -120, k), 34, -52 + 3 * math.sin(t * 3)):                                                          # a remote control
                    p.box(-13 + 2, -34 - 2, 13 + 2, 34 - 2, BLACK, r=5)
                    p.box(-13, -34, 13, 34, NAVY, r=5)
                    p.disc(0, 24, 5.4, TOMATO)
                    for a in range(3):
                        for b in range(5):
                            p.disc(-7 + a * 7, 12 - b * 8.4, 2.5, LOUD[(a + b) % 6])
                for n in range(3):
                    v = (t * 1.6 + n / 3) % 1
                    p.line([(8 + 24 * v + 7 * math.cos(u) - 4, 42 + 12 * v + (6 + 10 * v) * math.sin(u)) for u in np.linspace(-.9, .9, 9)], YELLOW, 1.8, (1 - v) * (1 - k))
                x = cl((t - q[12][0] - .9) / .25)
                if x > 0 and k < .3:
                    p.line([(-46, 62), (mix(-46, 6, x), mix(62, 6, x))], TOMATO, 6)
                    p.line([(6, 62), (mix(6, -46, x), mix(62, 6, x))], TOMATO, 6)
            sway = k * (6 * math.sin(t * 2.2))
            shopper(p, mix(34, 16, k) + sway * .5, -14, 52, 1, 1, .3 * math.sin(t * 2.2) * k, load=.4, turn=-sway * .5)
            if k > 0:                                                                                                                       # a feather in the back
                fx = mix(-90, -24, k) + 7 * math.sin(t * 2.2)
                with p.at(fx, 26, -14 + 5 * math.sin(t * 2.2)):
                    q_ = curve([(-34, -3), (-22, 6), (0, 8.4), (20, 5), (31, 0), (18, -5.4), (-4, -8), (-24, -7)], 7)
                    p.poly([(a + 1.6, b - 1.6) for a, b in q_], BLACK, .8)
                    p.poly(q_, WHITE)
                    for n in range(13):
                        x0 = -26 + n * 4.2
                        p.line([(x0, 0), (x0 - 4, 5.4 * math.cos((x0 + 2) / 30))], LILAC, .7)
                        p.line([(x0, 0), (x0 - 4, -5.4 * math.cos((x0 + 2) / 30))], LILAC, .7)
                    p.line([(-44, -5), (-30, -2), (31, 0)], PINK, 1.5)
        f.bloom(.15, 245)
        jive(f, 12, 'NOT A REMOTE', 245, 180, (WHITE, YELLOW), delay=.15, end=late - .05)
        jive(f, 12, 'A NUDGE', 245, 210, (PINK, WHITE), delay=late - q[12][0], beat=1.3)
    else:
        k = ss((t - late + .1) / .5)
        f.view(0, 34, mix(9.0, 9.6, k))
        room(f, YELLOW, '#ff9d2e', (PINK, COBALT, WHITE), 13)
        with f.world() as p:
            p.box(-46 + 2.4, 12 - 2.4, 46 + 2.4, 64 - 2.4, BLACK)
            p.box(-46, 12, 46, 64, WHITE)
            p.box(-46, 56, 46, 64, PINK)
            word(p, '38%', 0, 19.5, 36, BLACK)
            p.disc(33, 60, 1.7, YELLOW)
            p.disc(38, 60, 1.7, MINT)
            if k > 0:                                                                                                                              # the small print
                with p.at(4, mix(-40, 12, eo(k)), -5):
                    p.box(-34 + 2, -13 - 2, 34 + 2, 9 - 2, BLACK)
                    p.box(-34, -13, 34, 9, COBALT)
                    word(p, 'FROM', -20, -7, 11, YELLOW)
                    word(p, '1 STORE', 12, -8, 14.5, WHITE, fit=38)
            mx, my = mix(-52, 17, k) + 3 * math.sin(t * 2), mix(64, 9, k) + 2 * math.cos(t * 2.4)
            p.line([(mx + 16, my - 16), (mx + 30, my - 30)], BLACK, 7)
            p.line([(mx + 17, my - 16), (mx + 30, my - 29)], TOMATO, 4.6)
            p.disc(mx, my, 22, '#bfe9ff', .16)
            p.disc(mx, my, 22, None, edge=BLACK, ew=4.4)
            p.disc(mx, my, 22, None, edge=YELLOW, ew=2.0)
            p.line(curve([(mx - 16, my + 5), (mx - 12, my + 12), (mx - 5, my + 16)], 5, False), WHITE, 1.8)
        f.bloom(.15, 245)
        jive(f, 13, 'TOO PERFECT?', 250, 180, (WHITE, PINK), delay=.1, end=late - .05)
        jive(f, 13, 'HOW MANY?', 250, 200, (WHITE, MINT), delay=late - q[13][0])


def cover(f):
    f.t = 1.1
    f.view(0, -8, 7.9, 1190)
    room(f, MINT, '#3fbfa2', (PINK, COBALT, WHITE), 1)
    player(f, 1.1, .62, walk=.8)
    notes(f, 2.3, 9, -56, 30, 24, 52, .32, BLACK, 7)
    f.bloom(.15, 245)
    jive(f, 0, 'YOUR CART', 380, 200, (YELLOW, WHITE), still=True)
    jive(f, 0, 'KEEPS TIME', 600, 200, (WHITE, '#ff9cc0'), still=True)


def sound(m):
    q, at = m.q, m.at
    stop = at(8) + .30
    back = at(9) - .10
    m.score('lounge', energy=1., quiet=[(stop - .4, back)])
    clap = lambda t, g=.3, pan=0.: m.fx(m.rush(.07, 1200, 6000), t, g, pan)

    def scratch(t, d=.4, g=.8):
        n = int(d * 48000)
        s = np.arange(n) / 48000
        f = 900 + 1500 * np.sin(2 * np.pi * 5.5 * s) ** 2
        m.fx((np.sin(2 * np.pi * np.cumsum(f) / 48000) * .3 + m.noise(d)[:n] * .25) * np.hanning(n) ** .5, t, g)
    m.fx(m.boom(1.6, 48), 0, .6)
    for k in range(8):
        clap(.10 + .30 * k, .35, (-1) ** k * .4)
        m.fx(m.rush(.03, 3000, 9000), .02 + .23 * k, .18)
    m.fx(m.whoosh(1.0, 250, 3500), cue(q, 1) - .4, .7)
    m.fx(m.bell(1.2, 880), cue(q, 1) + .3, .3)
    late = cue(q, 2)
    m.fx(m.bell(1.4, 659), at(2) + .1, .4)
    for k in range(9):
        m.fx(m.ping(67 + (0, 2, 4, 7, 9)[k % 5] + 12 * (k // 5), .4), late - .1 + .06 * k, .4, k / 5 - .8)
    late = cue(q, 3)
    for k in range(int((late - at(3)) / .16)):
        m.fx(m.knock(300), at(3) + .16 * k, .35, -.5)
    for k in range(3):
        m.fx(m.knock(140), late + .42 * k, .7, .5)
    t1, t2 = q[4][0] + (q[4][1] - q[4][0]) * .52, q[4][1] - .12
    for k in range(int((t2 - at(4)) / .13)):
        m.fx(m.tick(1600 if k % 2 else 1300), at(4) + .13 * k, .28, (-1) ** k * .3)
    m.fx(m.bell(1.2, 988), t1, .5, -.3)
    m.fx(m.bell(1.6, 494), t2, .6, .3)
    late = cue(q, 5)
    m.fx(m.clank(800), late, .7)
    m.fx(m.bell(1.8, 1318), late + .02, .6)
    m.fx(m.knock(110), late, .9)
    for k in range(16):
        m.fx(m.ping(84 + k % 5, .25), late + .05 + .045 * k, .22, (-1) ** k * .5)
    for k in range(13):
        m.fx(m.knock(200 + 25 * (k % 5)), at(6) + .1 + k * (q[6][1] - at(6) - .3) / 13, .5, (k % 3 - 1) * .3)
    m.fx(m.crowd(1.7), at(7), .7)
    for k in range(4):
        m.fx(m.ping((72, 76, 79, 84)[k], .8), at(7) + .15 + .18 * k, .4, (-1) ** k * .4)
    scratch(stop - .12, .45, 1.)
    m.fx(m.boom(1.6, 40), cue(q, 8), .9)
    m.fx(m.knock(160), cue(q, 8) + .05, .8)
    scratch(back - .15, .22, .5)
    end = cue(q, 9) + .5
    for k in range(35):
        m.fx(m.tick(1200 + 30 * (k % 7)), at(9) + .1 + (end - at(9)) * k / 35, .3, k / 17 - 1)
    for k in range(4):
        m.fx(m.groan(.3, 130, 110), at(10) + .1 + .42 * k, .45 * .6 ** k, (-1) ** k * .3)
    m.fx(m.knock(120), cue(q, 10), .8)
    m.fx(m.whoosh(.5, 300, 3000), at(11) - .05, .5)
    late = cue(q, 11)
    for k in range(3):
        m.fx(m.ping(79 + 4 * k, .7), late + .12 * k, .4)
    for k in range(3):
        m.fx(m.ping(90, .2), at(12) + .15 + .22 * k, .4, -.4)
    m.fx(m.horn(.5, 98), at(12) + .95, .6)
    late = cue(q, 12)
    m.fx(m.rush(1.2, 400, 2200), late - .1, .5)
    m.fx(m.whoosh(.5, 300, 2600), at(13) - .05, .5)
    m.fx(m.knock(100), cue(q, 13) + .1, .9)
    for k in range(10):
        clap(at(14) + .1 + .25 * k, .35, (-1) ** k * .4)
    m.fx(m.whoosh(.8, 300, 4000), at(14) + 1.0, .5)
