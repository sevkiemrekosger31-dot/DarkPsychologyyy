"""A washing machine with a door on each side, built from cut paper. Each of two people feeds it, and each sees only the own door.

Everything is a sheet of coloured paper with a white core, lying a little above the one below; the light comes from the upper left.
The people are paper puppets with brass pins in their joints. Units: ten pixels at the usual distance, the floor is y = -36.
"""
import functools
import math

import cv2
import numpy as np

from studio.cut import C, H, W, Art, cl, col, eo, mix, ss
from studio.mind import curve, mix_hex

ID = 'two-door-washer'
TOPIC = 'Overclaiming: who does more at home'
KIND = 'why you do this'
OBJECT = 'a washing machine loaded from two sides'
TITLE = 'You Both Think You Do More Around the House'
ABOUT = ('Michael Ross and Fiore Sicoly asked 37 married couples in 1979 how much of 20 household matters each of them did. On 16 of the 20 the two shares added up to more than everything, '
         'even for causing arguments. The surplus was small, about 103 percent on average, and each partner could name more of their own examples than of the other one. '
         'So it can be memory and not a lie. And in a real home one person may well be doing more. The machine is a picture.')
TAGS = ['Relationship Psychology', 'Housework', 'Mental Load', 'Dark Psychology', 'Marriage']
SOURCES = [
    ('37 married couples, 20 activities, overestimation on 16 of 20 including negative ones such as causing arguments; 10.9 own examples against 8.1', 'https://web.mit.edu/curhan/www/docs/Articles/biases/37_J_Personality_Social_Psychology_322_(Ross).pdf'),
    ('Self-allocated responsibility of married couples summed to more than 100 percent; thinking about the contributions of others lowers the claims', 'https://anderson-review.ucla.edu/wp-content/uploads/2021/03/Caruso-et_al_Undoing_Egocentrism_JPSP2006.pdf'),
    ('Overclaiming among couples and in teams, and how to reduce it', 'https://anderson-review.ucla.edu/overclaiming-credit/'),
    ('How small the surplus was (about 103 percent), and a later group study', 'https://conyso.com/biases/bias/egocentric-bias/'),
]
LINES = [
    ('You do most of the *housework.*|So do *they.*', None, .32),
    ("You both *believe* it.|You can't both be *right.*", None, .30),
    ('This machine has *two* doors.|You only look through *yours.*', None, .30),
    ('You remember the dishes *you* did.|At *midnight.*', None, .30),
    ('The ones *they* did|just look like a clean *kitchen.*', None, .34),
    ('One study asked *thirty-seven* couples|for their share.', None, .28),
    ('On most chores, the two shares|made more than *everything.*', None, .28),
    ('Even for *starting fights.*', None, .44),
    ("So it isn't always *lying.*|It's what you got to *see.*", None, .30),
    ('And if one of you really does *more?*|Ask tonight:', None, .18),
    ("*'What do you do*|*that I never see?'*", 'What do you do that I never see?', .14),
]

WALL, WALL2, SHELL, SHELLD, NAVY, CREAM = '#a9dbe6', '#98cfdd', '#fbf8f0', '#dfe3e6', '#1c3359', '#fff6e0'
RED, BLUE, YEL, GREEN, PINK, FLOOR_ = '#e8503a', '#3f5fd6', '#ffcb3d', '#58b368', '#f7a8b8', '#f4b79a'
SKIN, SKIN2, HAIR, HAIR2, INK = '#f6c49c', '#a96c48', '#7a3b22', '#241a2c', '#18233f'
GROUND = -36.
MX, MY0, MY1 = 29., -36., 34.                                                     # half width, bottom and top of the machine
DX, DY, DR = 0., -5., 23.                                                          # the drum


# --- paper ---------------------------------------------------------------------------------------
@functools.lru_cache(None)
def pulp():
    r = np.random.default_rng(6)
    a = cv2.GaussianBlur(r.normal(size=(H, W)).astype(np.float32), (0, 0), .9) * .030
    b = cv2.resize(r.normal(size=(H // 9, W // 9)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC) * .010
    for x, y, d, v in zip(r.uniform(0, W, 2600), r.uniform(0, H, 2600), r.uniform(0, 3.1, 2600), r.normal(0, 1, 2600)):
        cv2.line(a, (int(x), int(y)), (int(x + 15 * math.cos(d)), int(y + 15 * math.sin(d))), float(v) * .05, 1, cv2.LINE_AA)
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    return (1 + a + b) * (1.07 - .17 * np.hypot((x - 330) / 1080, (y - 520) / 1700) ** 1.5)


def light(f, k=None):
    """Grain and lamp. k: extra brightness map or None."""
    f._bake()
    m = pulp() if k is None else pulp() * k
    f.img = np.clip(f.img.astype(np.float32) * m[..., None], 0, 255).astype(np.uint8)


def sheet(p, pts, c, lift=1., core=True, a=1., shade=.10):
    """One piece of paper: a shadow that grows with its height, a soft gradient, the white of the cut."""
    if lift > 0:
        for k, v in ((1.9, .055), (1.5, .07), (1.1, .09), (.7, .10), (.35, .10)):
            p.poly([(x + .62 * lift * k, y - .95 * lift * k) for x, y in pts], '#0f1d3c', v * a)
    xs, ys = [q[0] for q in pts], [q[1] for q in pts]
    r, g, b = col(c)[:3]
    up = tuple(cl(v * (1 + shade * .5)) for v in (r, g, b))
    lo = tuple(cl(v * (1 - shade)) for v in (r, g, b))
    p.poly(pts, p.shade(min(xs), max(ys), max(xs), min(ys), [(0, up, a), (1, lo, a)]))
    if core:
        p.poly(pts, None, a * .85, edge=mix_hex(c, '#ffffff', .62), ew=.30)


def rect(x0, y0, x1, y1, r=1.2, n=5):
    out = []
    for x, y, q in ((x1 - r, y0 + r, -.5), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, .5), (x0 + r, y0 + r, 1)):
        out += [(x + r * math.cos((q + k / n / 2) * math.pi), y + r * math.sin((q + k / n / 2) * math.pi)) for k in range(n + 1)]
    return out


def round_(x, y, r, n=44, sq=1.):
    return [(x + r * math.cos(a), y + r * sq * math.sin(a)) for a in np.linspace(0, 2 * math.pi, n, endpoint=False)]


def ring(p, x, y, r1, r0, c, lift=1.):
    """A paper ring: what lies inside stays visible."""
    g = p.c
    def path(dx=0., dy=0.):
        g.new_path()
        g.arc(x + dx, y + dy, r1, 0, 2 * math.pi)
        g.new_sub_path()
        g.arc_negative(x + dx, y + dy, r0, 2 * math.pi, 0)
    for k, v in ((1.9, .06), (1.4, .08), (.9, .10), (.45, .12)):
        path(.62 * lift * k, -.95 * lift * k)
        g.set_source_rgba(*col('#0f1d3c', v))
        g.fill()
    path()
    g.set_source(p.shade(x - r1, y + r1, x + r1, y - r1, [(0, tuple(cl(v * 1.05) for v in col(c)[:3])), (1, tuple(v * .88 for v in col(c)[:3]))]))
    g.fill_preserve()
    g.set_source_rgba(*col(mix_hex(c, '#ffffff', .6), .8))
    g.set_line_width(.3)
    g.stroke()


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


def width(p, text, size):
    p.c.select_font_face('Anton', C.FONT_SLANT_NORMAL, C.FONT_WEIGHT_NORMAL)
    p.c.set_font_size(size)
    return p.c.text_extents(text)[4]


def pin(p, x, y, r=.95):
    """A brass paper fastener."""
    p.disc(x + .2, y - .35, r, '#0f1d3c', .35)
    p.disc(x, y, r, '#e0a63a')
    p.disc(x - r * .28, y + r * .3, r * .38, '#fff0b8')


# --- things that need doing ---------------------------------------------------------------------------
def thing(p, n, x, y, s=1., turn=0., lift=.8):
    """A chore: 0 plate, 1 sock, 2 shirt, 3 pan, 4 bottle, 5 bin bag, 6 bill, 7 towel."""
    n %= 8
    with p.at(x, y, turn, s):
        if n == 0:
            sheet(p, round_(0, 0, 4.6, 30), '#ffffff', lift)
            p.disc(0, 0, 3.0, '#dfe9f5')
            p.disc(0, 0, 2.3, '#ffffff')
        elif n == 1:
            q = curve([(-1.6, 4.6), (1.6, 4.6), (1.5, 0), (4.4, -2.2), (3.6, -4.4), (-.6, -3.8), (-1.9, -1)], 6)
            sheet(p, q, RED, lift)
            p.poly([(-1.75, 4.6), (1.65, 4.6), (1.6, 3.2), (-1.75, 3.2)], '#ffffff')
        elif n == 2:
            q = [(-2.2, 4.2), (2.2, 4.2), (5.6, 2.2), (4.3, -.4), (2.8, .6), (2.9, -4.6), (-2.9, -4.6), (-2.8, .6), (-4.3, -.4), (-5.6, 2.2)]
            sheet(p, q, YEL, lift)
            p.poly([(-1.1, 4.2), (1.1, 4.2), (0, 2.6)], '#c98e12')
        elif n == 3:
            sheet(p, rect(3, -.7, 9.4, .7, .6), '#3c4660', lift)
            sheet(p, round_(0, 0, 4.2, 28), '#4b5675', lift)
            p.disc(0, 0, 3.0, '#333c56')
        elif n == 4:
            sheet(p, curve([(-1.8, -4.4), (1.8, -4.4), (2.1, 1.0), (1.0, 2.6), (-1.0, 2.6), (-2.1, 1.0)], 5), '#bfe8f7', lift)
            sheet(p, rect(-1.3, 2.4, 1.3, 4.6, .5), PINK, lift * .6)
            p.poly([(-1.95, -4.2), (1.95, -4.2), (2.0, -1.2), (-2.0, -1.2)], '#ffffff')
        elif n == 5:
            sheet(p, curve([(-4.6, -3.6), (0, -4.8), (4.6, -3.6), (4.2, 1.0), (1.0, 3.2), (-1.0, 3.2), (-4.2, 1.0)], 6), '#39435f', lift)
            sheet(p, [(-1.1, 3.0), (1.1, 3.0), (2.4, 5.6), (0, 4.6), (-2.4, 5.6)], '#39435f', lift * .4)
        elif n == 6:
            sheet(p, rect(-3.2, -4.4, 3.2, 4.4, .3), '#ffffff', lift)
            for k in range(4):
                p.line([(-2.2, 2.6 - k * 1.5), (2.0 - .8 * (k % 2), 2.6 - k * 1.5)], '#9fb0cc', .45)
            p.line([(-2.2, -3.2), (.4, -3.2)], RED, .7)
        else:
            sheet(p, rect(-4.4, -3.0, 4.4, 3.0, .6), GREEN, lift)
            for k in (-1, 1):
                p.line([(-4.0, k * 1.5), (4.0, k * 1.5)], '#ffffff', .7)


# --- two paper puppets ------------------------------------------------------------------------------------
def puppet(p, x, y, h, c=RED, skin=SKIN, hair=HAIR, face=1, arms=((10, 20), (-30, 10)), lean=0., long=True, step=0., look=0., a=1., apron=False):
    """A faceless puppet of height h standing at (x, y). Arms: (upper, lower) in degrees, 0 forward, 90 up."""
    s = h / 60.
    ray = lambda q, deg, n: (q[0] + n * math.cos(math.radians(deg)), q[1] + n * math.sin(math.radians(deg)))
    def bar(q, e, w0, w1, tone, lift):
        an = math.degrees(math.atan2(e[1] - q[1], e[0] - q[0]))
        cap = lambda o, w, from_: [(o[0] + w * math.cos(math.radians(an + from_ + k * 30)), o[1] + w * math.sin(math.radians(an + from_ + k * 30))) for k in range(7)]
        sheet(p, cap(e, w1, -90) + cap(q, w0, 90), tone, lift, a=a)
    with p.at(x, y, lean * face, s, sx=s * face):
        def arm(pair, tone, lift):
            q = (1.5, 37.)
            e = ray(q, pair[0], 11.5)
            w = ray(e, pair[1], 11.)
            bar(e, w, 2.5, 2.1, tone, lift)
            sheet(p, round_(*ray(w, pair[1], 2.2), 2.9, 20), skin, lift * .7, a=a)
            bar(q, e, 3.0, 2.6, tone, lift)
            pin(p, *e)
            pin(p, *q)
        arm(arms[1], mix_hex(c, INK, .22), .7)
        for d in (-1, 1):
            k = d * (3.2 + 8 * step)
            bar((d * 2.2, 19), (k, 3.5), 3.3, 2.7, '#33456f' if c != BLUE else '#5a4636', .8)
            sheet(p, curve([(k - 3.2, 0), (k + 6.4, 0), (k + 5.8, 3.4), (k + 1, 5), (k - 3.2, 4.4)], 5), INK, .6)
        sheet(p, curve([(-6.6, 41), (6.2, 41), (8.0, 33), (7.4, 17.5), (-7.6, 17.5), (-8.2, 33)], 7), c, 1.1, a=a)
        if apron:
            sheet(p, curve([(-3.6, 35), (5.4, 35), (7.4, 26), (7.2, 15.5), (-4.6, 15.5), (-4.6, 26)], 6), CREAM, .5, a=a)
        sheet(p, rect(-2.2, 39.5, 2.8, 45, 1), mix_hex(skin, INK, .14), .2, False, a)
        if long:
            sheet(p, curve([(-8.6, 55), (-2, 61), (3, 55), (-1, 42), (-7, 34.5), (-11, 38), (-10.4, 47)], 7), hair, .6, a=a)
        sheet(p, round_(.8 + look, 50.4, 7.6, 40, 1.04), skin, .8, a=a)
        sheet(p, curve([(-7.6, 49), (-7.4, 56.5), (0, 60.6), (7.4, 57.8), (8.8, 52.6), (3, 54.2), (-3, 50.6)], 7), hair, .6, a=a)
        arm(arms[0], c, 1.3)


YOU = dict(c=RED, skin=SKIN, hair=HAIR, long=True)
THEY = dict(c=BLUE, skin=SKIN2, hair=HAIR2, long=False)


def say(p, text, x, y, size, tone, k=1., side=-1, turn=0., ink='#ffffff', drop=9.):
    """A speech bubble of stacked paper."""
    if k <= 0:
        return
    with p.at(x, y, turn, .55 + .45 * eo(k) + .06 * math.sin(math.pi * cl(k))):
        w, h = width(p, text, size) / 2 + size * .36, size * .74
        tail = [(side * w * .35, -h + 1), (side * (w * .62), -h - drop), (side * w * .75, -h + 1)]
        sheet(p, tail, tone, 1.4)
        sheet(p, rect(-w, -h, w, h, size * .34), tone, 1.6)
        p.poly(tail, tone)
        word(p, text, 0, 0, size, ink)


# --- the laundry room -----------------------------------------------------------------------------------------
@functools.lru_cache(None)
def room_art():
    def paint(p):
        p.box(-80, -130, 80, 130, WALL)
        for row in range(20, -8, -1):                                                # scales of paper, one row over the other
            y = -36 + row * 7.4
            for k in range(-8, 9):
                x = k * 10.6 + (5.3 if row % 2 else 0)
                q = [(x + 5.3 * math.cos(a), y + 5.6 * math.sin(a)) for a in np.linspace(math.pi, 2 * math.pi, 12)] + [(x + 5.3, y + 7), (x - 5.3, y + 7)]
                sheet(p, q, (WALL, WALL2, '#b8e4ec')[(k + row * 2) % 3], .45, shade=.06)
        p.box(-80, -130, 80, GROUND, FLOOR_)
        for r in range(7):                                                           # floor tiles
            y1, y0 = GROUND - r * 9 - r * r * .9, GROUND - (r + 1) * 9 - (r + 1) ** 2 * .9
            g1, g0 = 10 + r * 1.7, 10 + (r + 1) * 1.7
            for k in range(-9, 9):
                if (k + r) % 2 == 0:
                    sheet(p, [(k * g1, y1), (k * g1 + g1, y1), (k * g0 + g0, y0), (k * g0, y0)], '#f9cdb5', .25, shade=.05)
        sheet(p, rect(-80, GROUND - .8, 80, GROUND + 3.4, .3), CREAM, .9)
    return Art(-78, -126, 78, 126, 10, paint)


def drum(p, t, load=10, speed=1.3, shade=0., left=True, right=True, r=DR, water=True):
    """The cut-open heart: a tunnel of rings, water folded like a fan, and every chore of this home."""
    for k, c in enumerate(('#5f86c8', '#47699f', '#33507f', '#243c66')):
        ring(p, DX, DY, r - k * 1.5 + 1.5, r - k * 1.5 - 1.6, c, 1.) if k else None
    p.disc(DX, DY, r - 4.4, NAVY)
    with p.clip(round_(DX, DY, r - 4.2)):
        for k in range(9):
            a = k * 2 * math.pi / 9 + t * speed * .35
            p.line([(DX + 5 * math.cos(a), DY + 5 * math.sin(a)), (DX + 30 * math.cos(a), DY + 30 * math.sin(a))], '#2b4674', 1.1)
        rr = np.random.default_rng(4)
        spots = rr.random((26, 3))
        for n in range(load):
            a, b, d = spots[n]
            an = a * 6.283 - t * speed * (.8 + .5 * d)
            n_r = (r - 9) * (.25 + .75 * b ** .6)
            x, y = DX + n_r * math.cos(an), DY + n_r * math.sin(an)
            if (x < 0 and left) or (x >= 0 and right):
                thing(p, n * 3 + 1, x, y, .92, math.degrees(an) * 1.4)
        if water:
            for row in range(3):                                                      # pleated water
                y = DY - 9 - row * 4.4
                off = (t * (5 + row * 2) * (1 if row % 2 else -1)) % 5
                q = []
                for k in range(-7, 9):
                    x = DX + k * 5 + off
                    q += [(x, y + 1.9), (x + 2.5, y - .6)]
                tone = ('#7fd0ef', '#5bb8e4', '#3f9fd6')[row]
                sheet(p, q + [(40, -60), (-40, -60)], tone, .9, a=.92)
                for (x0, y0), (x1, y1) in zip(q, q[1:]):
                    p.poly([(x0, y0), (x1, y1), (x1, y1 - 9), (x0, y0 - 9)], '#ffffff' if y1 < y0 else '#0f3a6e', .13)
    if shade > 0:
        q = [(DX, DY + r), (DX, DY - r)] + [(DX + r * math.cos(a), DY + r * math.sin(a)) for a in np.linspace(-math.pi / 2, math.pi / 2, 24)]
        p.poly(q, '#0b1630', .93 * shade)


def machine(p, t, load=10, speed=1.3, shade=0., jig=0., heat=0., screen='?', left=True, right=True, wall=0.):
    """White shell with a round window where its front was cut away, and a door in each side."""
    with p.at(jig * math.sin(t * 47), jig * .6 * math.sin(t * 39), jig * .5 * math.sin(t * 31)):
        for s in (-1, 1):                                                              # feet and the two side doors
            sheet(p, rect(s * 21 - 3, MY0 - 1.5, s * 21 + 3, MY0 + 3, .6), '#55627c', .6)
            sheet(p, rect(s * 33.2 - 4.4, -19, s * 33.2 + 4.4, 1, 2), SHELLD, 1.)
            sheet(p, [(s * 33, -16), (s * 37.4, -19.5), (s * 37.4, 2.4), (s * 33, -1)], RED if s < 0 else BLUE, 1.)
            p.poly([(s * 37.4, -17.5), (s * 37.4, .6), (s * 35.2, -1.4), (s * 35.2, -15.6)], '#26324e')
        body = rect(-MX, MY0 + 1.5, MX, MY1, 3)
        sheet(p, body, SHELL, 2.2)
        p.disc(DX, DY, DR + 2, NAVY)
        drum(p, t, load, speed, shade, left, right)
        if wall > 0:                                                                   # the partition nobody mentions
            y1 = mix(DY - DR, DY + DR, wall)
            sheet(p, rect(-1.6, DY - DR, 1.6, y1, .4), YEL, 1.2)
            for k in range(int(wall * 9)):
                p.line([(-1.5, DY - DR + 1 + k * 5), (1.5, DY - DR + 4 + k * 5)], INK, 1.1)
        ring(p, DX, DY, DR + 3.4, DR - .2, mix_hex('#c3ccd6', '#ff8a5a', heat), 1.5)
        ring(p, DX, DY, DR + 1.4, DR + .5, '#ffffff', .2)
        sheet(p, rect(-MX + 2, 22.5, MX - 2, MY1 - 1.6, 1.6), '#e9eef1', .7)             # panel
        sheet(p, rect(-MX + 4, 24, -9, MY1 - 3, 1), '#ffffff', .5)
        p.line([(-22, 26), (-12, 26)], '#b6c1cc', .6)
        sheet(p, round_(0, 28.2, 3.6, 26), '#c9d2da', .8)
        a = -t * speed * 2
        p.line([(0, 28.2), (2.8 * math.cos(a), 28.2 + 2.8 * math.sin(a))], INK, .9)
        sheet(p, rect(9, 24.4, MX - 4, MY1 - 3.4, .8), '#17284a', .3)
        word(p, screen, (MX + 5) / 2, 28.0, 5.2, mix_hex('#8cf0c8', '#ff8a5a', heat))


def feed(p, t, side, n0, rate=1.25, k=1.):
    """Chores that leave a hand and go in at one door."""
    for j in range(2):
        u = (t * rate + j * .5 + (.25 if side > 0 else 0)) % 1
        n = int(t * rate + j * .5 + (.25 if side > 0 else 0)) * 3 + j + n0
        x, y = mix(side * 42, side * 31, u), mix(-5, -8, u) + 8 * u * (1 - u)
        if u < .93 * k:
            thing(p, n, x, y, mix(.95, .7, u), side * 120 * u)


def home(f, t, lean=0.):
    f.sky([(-400, col(WALL)[:3]), (400, col(WALL)[:3])])
    f.art(room_art())


def pair(p, t, load=12, speed=1.5, you=None, they=None, feeds=True, **kw):
    """Both of them at work on the same machine."""
    w = math.sin(t * 7.8)
    puppet(p, **{**dict(x=-44, y=GROUND - 2, h=60, face=1, arms=((mix(-44, -14, .5 + .5 * w), mix(-6, 8, .5 + .5 * w)), (-46 - 8 * w, 4)), lean=3 * w), **YOU, **(you or {})})
    puppet(p, **{**dict(x=44, y=GROUND - 2, h=62, face=-1, arms=((mix(-44, -14, .5 - .5 * w), mix(-6, 8, .5 - .5 * w)), (-46 + 8 * w, 4)), lean=-3 * w), **THEY, **(they or {})})
    machine(p, t, load, speed, **kw)
    if feeds:
        feed(p, t, -1, 0)
        feed(p, t, 1, 4)


# --- time ---------------------------------------------------------------------------------------------------------
def cue(q, i, n=1):
    w = [len(x.replace('*', '')) + 3 for x in LINES[i][0].split('|')]
    return q[i][0] + (q[i][1] - q[i][0]) * sum(w[:n]) / sum(w)


CLAIM = 'I DO IT ALL'


def kitchen(p, t, night=True):
    """A sink, a window, a shelf."""
    sheet(p, rect(-24, 12, 24, 50, 1.5), CREAM, 1.4)                                    # window
    p.poly(rect(-21, 15, 21, 47, .8), '#16264f' if night else '#8fd6f2')
    if night:
        sheet(p, round_(9, 35, 6.4, 34), '#fff3c0', .6)
        p.disc(12.4, 37, 5.4, '#16264f')
        for k in range(11):
            x, y = -18 + (k * 41) % 37, 18 + (k * 23) % 27
            if abs(x - 9) > 7 or abs(y - 35) > 7:
                p.disc(x, y, .45 + .2 * math.sin(t * 4 + k), '#ffffff')
    else:
        sheet(p, round_(10, 36, 6, 34), YEL, .6)
        for k in range(3):
            sheet(p, curve([(-20 + k * 13, 17 + k * 2), (-14 + k * 13, 21 + k * 2), (-8 + k * 13, 17 + k * 2)], 6), '#ffffff', .4)
    sheet(p, rect(-1, 15, 1, 47, .3), CREAM, .6)
    sheet(p, rect(-21, 30, 21, 32, .3), CREAM, .6)
    sheet(p, rect(-70, -40, 70, -10, .5), '#d98a5b', 1.2)                                 # cupboards, worktop
    for k in range(-3, 4):
        sheet(p, rect(k * 19 - 8.4, -37, k * 19 + 8.4, -14.5, 1), '#e39c6c', .7)
        pin(p, k * 19 + 5.6, -18, 1.0)
    sheet(p, rect(-70, -11, 70, -7, .6), CREAM, 1.3)
    sheet(p, rect(-17, -10.4, 17, -5.4, 1.4), '#c7d2dc', 1.)                             # sink and tap
    for k, c in ((3.0, '#8b9ab0'), (2.0, '#dbe4ec')):
        p.line(curve([(11, -6), (11, 6), (6, 9.4), (2.5, 6)], 7, False), c, k)


def sparkle(p, x, y, r, a=1.):
    if r > .05:
        p.poly([(x + r * (1 if k % 2 == 0 else .24) * math.cos(k * math.pi / 4), y + r * (1 if k % 2 == 0 else .24) * math.sin(k * math.pi / 4)) for k in range(8)], '#ffffff', a)


def draw(f):
    i, t, q = f.i, f.t, f.q
    if i == 0:
        late = cue(q, 0)
        f.view(*f.track([(0, (0, 4, 10.1)), ((0, late - q[0][0]), (0, 5, 10.5))], .8))
        f.shake(3 * max(0, 1 - t / .3) + 5 * max(0, 1 - abs(t - late - .05) / .2))
        home(f, t)
        with f.world() as p:
            pair(p, t, jig=.18)
            say(p, CLAIM, -22 + .3 * math.sin(t * 5), 63.5, 12.4, RED, 1, -1, 3 + 1.2 * math.sin(t * 6))
            say(p, CLAIM, 21, 45.5, 12.4, BLUE, ss((t - late + .02) / .2), 1, -3 + 1.2 * math.sin(t * 6), drop=6)
        light(f)
    elif i == 1:
        late = cue(q, 1)
        k = eo(cl((t - q[1][0] + .05) / .6))
        over = ss((t - late + .1) / .35)
        f.view(0, 6, 10.2 + .3 * f.since(1))
        f.shake(4 * max(0, 1 - abs(t - late - .1) / .25))
        home(f, t)
        with f.world() as p:
            sheet(p, rect(-46, -28, 46, 40, 2.5), SHELL, 2.2)                            # the whole of the housework as one bar
            word(p, 'ALL THE HOUSEWORK', 0, 31, 8.6, INK)
            sheet(p, rect(-40, -2, 40, 22, 1.5), '#cdd6de', .4)
            a, b = -40 + 54 * k, 40 - 52 * k
            sheet(p, rect(-40, -2, a, 22, 1.5), RED, 1.2)
            word(p, 'YOU', -27, 10, 12, '#ffffff')
            if k > .5:
                sheet(p, rect(b, -2, 40, 22, 1.5), BLUE, 1.2 + over, a=1)
                word(p, 'THEM', 27, 10, 12, '#ffffff')
            if over > 0:                                                                  # where both of them stand
                q_ = rect(b, -2, a, 22, .4)
                sheet(p, q_, YEL, 1.6, a=over)
                with p.clip(q_):
                    for n in range(-6, 9):
                        x = n * 5 + (t * 8) % 5
                        p.line([(x - 8, -4), (x + 8, 24)], INK, 1.5, over)
                word(p, '?', (a + b) / 2, 10, 17, '#ffffff', over)
                word(p, '?', (a + b) / 2, 10, 14.5, RED, over)
            puppet(p, -24, -27, 26 + 1, **YOU, face=1, arms=((60 + 9 * math.sin(t * 9), 84), (-30, 10)))
            puppet(p, 24, -27, 28, **THEY, face=-1, arms=((60 - 9 * math.sin(t * 9), 84), (-30, 10)))
        light(f)
        f.big(1, 'BOTH?', 300, 235, '#ffcb3d', delay=late - q[1][0])
    elif i == 2:
        late = cue(q, 2)
        k = ss((t - late + .15) / .5)
        f.view(*f.track([(2, (0, 3, 10.2)), ((2, late - q[2][0] - .1), (-15, 1, 13.6))], .9))
        home(f, t)
        with f.world() as p:
            pair(p, t, shade=k, wall=eo(cl(k * 1.3)), feeds=k < .5, you=dict(arms=((mix(20, -40, k), mix(30, -14, k)), (-26, 10)), lean=mix(0, -7, k), x=-46), screen='2 DOORS' if k < .5 else 'YOURS')
            for s, c in ((-1, RED), (1, BLUE)):                                           # point at the two doors first
                u = ss((t - q[2][0] - .25 - .15 * s) / .2) * (1 - k)
                if u > 0:
                    y = 11 + 2 * math.sin(t * 9)
                    sheet(p, [(s * 35 - 4, y + 7), (s * 35 + 4, y + 7), (s * 35 + 4, y), (s * 35 + 7, y), (s * 35, y - 8), (s * 35 - 7, y), (s * 35 - 4, y)], c, 1.5, a=u)
            if k > 0:                                                                     # the narrow view
                p.poly([(-40, 13), (-29, 2), (-2, 14), (-2, -24), (-29, -8)], '#fff3b0', .28 * k)
        light(f)
        f.big(2, 'TWO DOORS', 300, 205, '#ffffff', delay=.15) if t < late else f.big(2, 'ONE VIEW', 300, 215, '#ffcb3d', delay=late - q[2][0])
    elif i in (3, 4):
        late = cue(q, i)
        if i == 3:
            f.view(*f.track([(3, (-2, 4, 10.4)), ((3, late - q[3][0]), (3, 9, 12.4))], .9))
        else:
            f.view(*f.track([(4, (3, 6, 11.4)), ((4, late - q[4][0]), (0, 3, 10.3))], .9))
        home(f, t)
        with f.world() as p:
            kitchen(p, t, i == 3)
            if i == 3:
                scrub = math.sin(t * 13)
                for n in range(11):                                                        # the pile
                    thing(p, 0, 35 + .7 * math.sin(n * 2.1), -4.5 + n * 2.1, 1.35, 4 * math.sin(n * 3.3), .7)
                for n in range(4):
                    u = (t * .8 + n * .25) % 1
                    sheet(p, round_(2 + 9 * math.sin(n * 2 + t), -1 + 17 * u, 1.0 + 1.0 * u, 16), '#ffffff', .2, a=.8 * (1 - u))
                puppet(p, -17, -38, 62, **YOU, face=1, arms=((-18 + 5 * scrub, 2 - 9 * scrub), (-28 - 5 * scrub, 6 + 9 * scrub)), lean=7, apron=True)
                thing(p, 0, 7 + 1.3 * scrub, 4, 1.4, 20 * scrub)
                u = ss((t - late + .05) / .2)
                if u > 0:                                                                  # the clock
                    with p.at(-33, 36, 0, .6 + .4 * eo(u)):
                        sheet(p, round_(0, 0, 11, 40), RED, 1.4)
                        sheet(p, round_(0, 0, 9, 40), '#ffffff', .4)
                        for h in range(12):
                            b = h * math.pi / 6
                            p.line([(7 * math.cos(b), 7 * math.sin(b)), (8.1 * math.cos(b), 8.1 * math.sin(b))], INK, .7)
                        p.line([(0, 0), (.25 * math.sin(t * 20), 6.4)], INK, 1.0)
                        p.line([(0, 0), (-.1, 4.2)], INK, 1.5)
                        pin(p, 0, 0, 1.0)
            else:
                k = ss((t - late + .1) / .3)
                ghost = curve([(20, -7), (20, 12), (18, 20), (22, 31), (30, 31), (34, 20), (32, 12), (32, -7)], 6, False)
                for n in range(5):                                                         # clean plates in a rack, one by one
                    thing(p, 0, -32 + n * 4.2, -2.4, 1.05, 0, .6)
                for n, (x, y) in enumerate(((-28, 7), (8, 2), (26, -4), (-8, 24), (17, 40), (-36, -18), (34, -22), (0, -24))):
                    s = max(0, math.sin(t * 5 + n * 1.9)) * (1.2 + 3.0 * k)
                    sparkle(p, x, y, s)
                p.line(ghost, '#ffffff', .9, .95 * k, dash=[2.2, 1.7])
                p.disc(26, 37.4, 6.2, None, .95 * k, edge='#ffffff', ew=.9)
                puppet(p, -45, -38, 60, **YOU, face=1, arms=((-62, -40), (-100, -84)), look=.6)
                word(p, '?', -33, 31, 11, RED, k)
        light(f)
        if i == 3:
            f.big(3, '12:00 A.M.', 285, 200, '#ffcb3d', delay=late - q[3][0])
        else:
            f.big(4, 'NOTHING TO SEE', 270, 165, '#ffffff', delay=late - q[4][0] + .05)
    elif i == 5:
        f.view(0, mix(2, 6, f.k(5, 0, 2.2)), mix(9.6, 10.3, f.k(5, 0, 2.4)))
        u = cl((t - q[5][0] + .2) / (cue(q, 5) - q[5][0]))
        home(f, t)
        with f.world() as p:
            p.box(-70, -130, 70, 130, '#7cc7e6')
            sheet(p, round_(33, 43, 9, 40), YEL, 1.)
            n = 0
            for row, (y, c, m) in enumerate(((34, '#9ed9a0', 6), (21, '#84cb8c', 6), (8, '#6cbd78', 7), (-5, '#58ad68', 6), (-18, '#469a59', 6), (-31, '#37864b', 6))):
                hill = [(x, y - 3 + 3.4 * math.sin(x * .06 + row * 1.9)) for x in np.linspace(-62, 62, 30)]
                sheet(p, hill + [(62, -130), (-62, -130)], c, 1.6)
                for k in range(m):
                    n += 1
                    v = cl(u * 40 - n)
                    if v <= 0:
                        continue
                    x = (k - (m - 1) / 2) * (16.6 if m < 7 else 14.8)
                    yy = y - 3 + 3.4 * math.sin(x * .06 + row * 1.9) - 1
                    with p.at(x, yy, 0, .86 * (.3 + .7 * eo(v))):
                        sheet(p, [(-5.6, 0), (5.6, 0), (5.6, 7.6), (-5.6, 7.6)], (CREAM, '#ffe1c9', '#e4f1ff')[n % 3], 1.)
                        sheet(p, [(-7, 7.2), (7, 7.2), (0, 13.2)], (RED, BLUE, YEL, PINK)[n % 4], .8)
                        for s, tone in ((-1, RED), (1, BLUE)):                            # two windows, two people
                            p.box(s * 2.6 - 1.5, 2.6, s * 2.6 + 1.5, 6.0, tone)
                            p.disc(s * 2.6, 4.6, .85, '#fff2c8')
        light(f)
        f.big(5, f'{int(37 * u)} COUPLES', 285, 205, '#ffffff', delay=-.1)
    elif i == 6:
        late = cue(q, 6)
        a, b = eo(cl((t - q[6][0] - .05) / .55)), eo(cl((t - late + .35) / .6))
        f.view(0, mix(3, 6, b), mix(10.6, 10.0, b))
        f.shake(3.5 * max(0, 1 - abs(t - late - .25) / .3))
        home(f, t)
        with f.world() as p:
            x0, x1, y0, top = -21, 21, GROUND + 2, 24
            p.poly(rect(x0, y0, x1, top + 9, 2), '#e9f6fb', .75)
            h1, h2 = (top - y0) * .58 * a, (top - y0) * .56 * b
            wave = lambda y, d: [(x, y + 1.0 * math.sin(x * .5 + t * d)) for x in np.linspace(x0 + 1, x1 - 1, 24)]
            if h1 > .5:
                sheet(p, wave(y0 + h1, 5) + [(x1 - 1, y0), (x0 + 1, y0)], RED, .8)
                word(p, 'YOUR SHARE', 0, y0 + h1 * .5, 7.2, '#ffffff', a)
            if h2 > .5:
                sheet(p, wave(y0 + h1 + h2, -6) + [(x1 - 1, y0 + h1 - 1)] + wave(y0 + h1, 5)[::-1] + [(x0 + 1, y0 + h1 - 1)], BLUE, .8)
                word(p, 'THEIR SHARE', 0, y0 + h1 + h2 * .45, 7.2, '#ffffff', b)
            sheet(p, rect(x0 - 4, y0 - 3, x1 + 4, y0 + .6, 1), SHELLD, 1.2)                  # the measuring jug
            for s in (-1, 1):
                sheet(p, rect(s * 22 - 1.2, y0, s * 22 + 1.2, top + 11, 1), '#ffffff', 1.)
            p.line([(x1 + 1, 14), (x1 + 13, 12), (x1 + 13, -12), (x1 + 1, -14)], '#0f1d3c', 4.4, .2)
            p.line([(x1 + 1, 15), (x1 + 12, 13), (x1 + 12, -11), (x1 + 1, -13)], '#ffffff', 3.6)
            for k in range(1, 6):
                y = y0 + (top - y0) * k / 5
                p.line([(x0 + 1, y), (x0 + (11 if k == 5 else 6), y)], INK, .8)
            p.line([(-20, top), (20, top)], INK, .7, .9, dash=[2, 1.4])
            if b > .8:                                                                     # it runs over
                u = ss((b - .8) / .2)
                r = np.random.default_rng(5)
                for k, (c1, c2, c3) in enumerate(r.random((20, 3))):
                    v = ((t - late) * (1.0 + .5 * c2) + c1) % 1
                    s = 1 if k % 2 else -1
                    x, y = s * (23 + 15 * v * (.5 + c3)), top + 11 + 15 * v - 62 * v * v
                    if y > y0 - 2:
                        thing(p, k, x, y, .8 * u, 300 * v * s)
            sheet(p, rect(-46, top - 4.6, -24, top + 4.6, 1.4), YEL, 1.5)
            sheet(p, [(-24.5, top - 2.6), (-20.5, top), (-24.5, top + 2.6)], YEL, .6)
            word(p, 'EVERYTHING', -35, top, 5.0, INK)
        light(f)
        f.big(6, 'OVER 100%', 290, 215, '#ffcb3d', delay=late - q[6][0] + .15)
    elif i == 7:
        f.view(0, mix(4, 6, f.k(7, 0, .8)), mix(10.3, 11.0, f.k(7, 0, 1.2)))
        f.shake(5 * max(0, 1 - f.since(7) / .5) + 1.5)
        home(f, t)
        with f.world() as p:
            p.box(-70, -130, 70, 130, RED, .22)
            w = math.sin(t * 15)
            pair(p, t, load=14, speed=5, jig=.7, heat=1, screen='!!!', feeds=False, you=dict(arms=((34 + 9 * w, 20), (110, 60)), lean=7), they=dict(arms=((34 - 9 * w, 20), (110, 60)), lean=7))
            for k in range(8):                                                             # paper lightning
                if (int(t * 9) + k) % 3 == 0:
                    x, y = -30 + k * 8.6, 34 + 4 * (k % 2)
                    p.poly([(x, y), (x + 3.4, y + 5), (x + 1.6, y + 5), (x + 4.4, y + 10), (x - .6, y + 4), (x + 1.2, y + 4)], YEL)
            say(p, 'MY FAULT', -21, 62, 12.6, RED, ss((t - q[7][0] - .15) / .18), -1, 4 + 2 * w)
            say(p, 'NO, MINE', 21, 44.5, 12.6, BLUE, ss((t - q[7][0] - .62) / .18), 1, -4 - 2 * w, drop=6)
        light(f)
    elif i == 8:
        late = cue(q, 8)
        k = ss((t - late + .15) / .7)
        f.view(*f.track([(8, (-12, 1, 12.6)), ((8, late - q[8][0] - .1), (0, 0, 13.4))], 1.0))
        home(f, t)
        with f.world() as p:
            pair(p, t, load=18, shade=1 - k, wall=1 - k, feeds=False, screen='BOTH' if k > .5 else 'YOURS', you=dict(arms=((-40, -14), (-26, 10)), lean=-7, x=-46), they=dict(arms=((-40, -14), (-26, 10)), lean=-7, x=46))
            p.poly([(-40, 13), (-29, 2), (-2, 14), (-2, -24), (-29, -8)], '#fff3b0', .28 * (1 - k))
            if k > 0:
                p.disc(DX, DY, DR - 1, '#fff3b0', .10 * k)
                for n in range(10):
                    a = n * .628 + t
                    sparkle(p, DX + 18 * math.cos(a), DY + 18 * math.sin(a), 2.6 * k * max(0, math.sin(t * 6 + n * 2)))
        light(f)
        f.big(8, 'NOT A LIE', 300, 205, '#ffffff', delay=.1) if t < late else f.big(8, 'HALF A VIEW', 300, 195, '#ffcb3d', delay=late - q[8][0] + .1)
    else:
        late = cue(q, i)
        k = 1. if i == 10 else ss((t - late + .1) / .4)
        open_ = ss((t - q[10][0] + .1) / .55) if i == 10 else 0
        f.view(*f.track([(9, (0, 5, 10.0)), ((9, late - q[9][0]), (0, 4, 10.8)), (10, (0, 4, 10.3))], .8))
        home(f, t)
        with f.world() as p:
            walk = .5 * math.sin(t * 10) * (0 < k < 1)
            machine(p, t, 10, mix(1.3, .5, k), screen='ASK' if k > .5 else '?')
            puppet(p, mix(-44, -33, k), GROUND - 4, 64, **YOU, face=1, arms=((mix(-50, 16, k), mix(-30, 44, k)), (-80, -60)), lean=3 * k, step=walk)
            puppet(p, mix(44, 34, k), GROUND - 4, 66, **THEY, face=-1, arms=((mix(-50, 24, open_), mix(-30, 58, open_)), (-80, -60)), lean=3 * k, step=walk)
            if i == 9 and k < 1:                                                           # two piles on top of the machine, one of them taller
                for s, n, c_ in ((-1, 8, RED), (1, 3, BLUE)):
                    for m in range(n):
                        v = eo(cl((t - q[9][0] + .2 - .07 * m) / .2)) * (1 - ss(k * 1.3))
                        thing(p, (7, 0, 2, 5, 3)[m % 5], s * 15 + 1.2 * math.sin(m * 2), 36.5 + m * 3.0 + 12 * (1 - v), 1.0, 7 * math.sin(m * 3 + t), .6) if v > .05 else None
            if i == 10:
                say(p, 'WHAT DO I MISS?', -7, 62.5, 10.4, RED, ss((t - q[10][0]) / .2), -1, 2)
                rng = np.random.default_rng(9)
                for n, (c1, c2, c3) in enumerate(rng.random((15, 3))):                       # all that was never seen
                    v = cl((t - late + .25 - .045 * n) / .4)
                    if v > 0:
                        x, y = mix(30, -14 + 62 * c1, eo(v)), mix(14, 30 + 20 * c2, eo(v)) + 2 * math.sin(t * 3 + n)
                        thing(p, n * 3 + 2, x, y, .95 * eo(v), 30 * math.sin(t * 2 + n * 2), 1.4)
        light(f)
        if i == 9:
            f.big(9, 'ASK TONIGHT', 285, 200, '#ffcb3d', delay=late - q[9][0])


def cover(f):
    f.t = .6
    f.view(0, 7, 10.2, 1150)
    home(f, .6)
    with f.world() as p:
        pair(p, .6, load=14)
    light(f)
    f.s.text('WHO DOES', 540, 392, 225, (1, 1, 1), outline=.09, fit=980)
    f.s.text('MORE?', 540, 632, 255, col('#ffcb3d')[:3], outline=.09, fit=980)


def sound(m):
    m.score('office', energy=.85)
    q, at = m.q, m.at
    flap = lambda t, g=.5, pan=0.: m.fx(m.rush(.14, 1500, 8000), t, g, pan)
    pop = lambda t, n=72, g=.4, pan=0.: (flap(t, g, pan), m.fx(m.ping(n, .5), t + .03, g, pan))
    churn = lambda a, b, g=.25: m.fx(m.rush(max(.3, b - a), 180, 900), a, g)
    thump = lambda a, b, r=3.: [m.fx(m.knock(88 if k % 2 else 104), a + k / r, .34, 0) for k in range(int((b - a) * r))]
    churn(0, q[0][1])
    thump(.1, q[0][1])
    pop(.02, 69, .55, -.5)
    pop(cue(q, 0), 64, .6, .5)
    m.fx(m.boom(1.2, 56), cue(q, 0) + .03, .6, .3)
    m.fx(m.whoosh(.5, 300, 2800), at(1) - .05, .5, -.4)
    m.fx(m.whoosh(.5, 300, 2800), at(1) + .12, .5, .4)
    m.fx(m.clank(200), cue(q, 1), .6)
    m.fx(m.ping(61, .9), cue(q, 1) + .05, .45)
    pop(at(2) + .1, 72, .4, -.5)
    pop(at(2) + .4, 76, .4, .5)
    m.fx(m.whoosh(.45, 2400, 240, False), cue(q, 2) - .15, .6)
    m.fx(m.knock(80), cue(q, 2) + .2, .8)
    for k in range(7):
        flap(at(3) + .1 + k * .22, .32, .2)
        m.fx(m.ping(88 + (k * 3) % 7, .25), at(3) + .15 + k * .22, .12, .3)
    m.fx(m.bell(1.6, 523), cue(q, 3), .4)
    m.fx(m.bell(1.6, 523), cue(q, 3) + .32, .3)
    for k in range(6):
        m.fx(m.ping((88, 91, 95, 93, 98, 100)[k], .8), at(4) + .15 + k * .24, .20, math.sin(k * 2) * .6)
    for k in range(37):
        flap(at(5) - .15 + k * (cue(q, 5) - at(5)) / 37, .18, math.sin(k * 1.7) * .6)
        m.fx(m.tick(1000 + 18 * k), at(5) - .12 + k * (cue(q, 5) - at(5)) / 37, .14, math.sin(k * 1.7) * .6)
    m.fx(m.rush(.6, 400, 2200), at(6) + .05, .5, -.3)
    m.fx(m.rush(.7, 500, 2600), cue(q, 6) - .35, .6, .3)
    m.fx(m.clank(260), cue(q, 6) + .2, .7)
    for k in range(6):
        m.fx(m.knock(150 + 20 * (k % 3)), cue(q, 6) + .35 + k * .13, .4, (-1) ** k * .5)
    m.fx(m.boom(1.6, 46), at(7), .9)
    thump(at(7), q[7][1] + .3, 9.)
    pop(at(7) + .15, 65, .6, -.5)
    pop(at(7) + .62, 60, .6, .5)
    m.fx(m.whoosh(.7, 300, 3600), cue(q, 8) - .15, .6)
    for k in range(4):
        m.fx(m.ping((72, 76, 79, 84)[k], 1.), cue(q, 8) + .1 + k * .08, .26, k * .3 - .4)
    m.fx(m.groan(.8, 150, 120), at(9) + .2, .35)
    m.fx(m.ping(79, 1.), cue(q, 9), .4)
    for k in range(5):
        m.fx(m.knock(190), cue(q, 9) - .05 + k * .1, .22, .5 - .25 * k)
    pop(at(10), 71, .5, -.3)
    for k in range(14):
        flap(cue(q, 10) - .25 + k * .045, .34, math.sin(k * 2.3) * .6)
