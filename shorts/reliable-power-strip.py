"""An office floor seen from above at a slant, like a board game. One power strip carries everybody's plugs, and only a heat camera shows what that costs.

Units: the strip is 50 long (x), 14 deep (y), 13 high (z). P() folds space into the picture: x runs to the upper right, y to the upper left.
Two kinds of light: a cool, tidy morning office, and the same office through an infrared camera. Every shape has a colour and a temperature.
"""
import functools
import math

import cv2
import numpy as np

from studio.cut import C, H, W, Art, cl, col, eo, mix, ss
from studio.mind import curve, mix_hex

ID = 'reliable-power-strip'
TOPIC = 'Why reliable people get more work'
KIND = 'is it you'
OBJECT = 'a power strip that carries the whole office'
TITLE = 'The Reliable One Gets All the Work'
ABOUT = ('People who seem disciplined are handed more, and others think it costs them less. In a 2015 paper by Christy Zhou Koval and colleagues at Duke University, 125 students gave more '
         'tasks to students described as having more self-control, and observers guessed that such people needed less effort. The people themselves did not feel that. '
         'A survey of 403 employees pointed the same way. The power strip is a picture, and other jobs may differ.')
TAGS = ['Dark Psychology', 'Work Stress', 'Burnout', 'People Pleasing', 'Psychology Facts']
SOURCES = [
    ('125 undergraduates delegated tasks; students described as having more self-control ended up with more tasks', 'https://www.fuqua.duke.edu/duke-fuqua-insights/fitzsimons-go-getter'),
    ('Observers believed that people with high self-control needed less effort; those people felt the task took equal effort', 'https://www.fuqua.duke.edu/duke-fuqua-insights/fitzsimons-go-getter'),
    ('The paper: six studies; people with high self-control report more burden from the reliance of coworkers and partners', 'https://pubmed.ncbi.nlm.nih.gov/25915137/'),
    ('People tend to underestimate how much effort go-getters put in', 'https://weforum.org/stories/2015/05/the-disadvantage-of-being-good-at-your-job'),
]
ONE_LIGHT = dict(tint=(14, 24, 44))
LINES = [
    ("You're *good* at this.|That's your *punishment.*", None, .28),
    ("'Can you take this one, too?'|*Click.*", 'Can you take this one, too? Click.', .22),
    ('From the outside,|you look *fine.*', None, .30),
    ('Inside, the copper|is *glowing.*', None, .34),
    ('In one study, students|handed out *tasks.*', None, .24),
    ('Whoever sounded more *disciplined*|ended up with *more.*', None, .28),
    ('And everybody thought|it took them less *effort.*', None, .30),
    ("It *didn't.*|To them, it felt just as *hard.*", None, .36),
    ('So nobody has to be *mean.*|They just never see the *heat.*', None, .30),
    ("Show it to them:|*'Sure. What should I drop?'*", 'Show it to them: Sure. What should I drop?', .30),
    ("Or you'll hear it *again...*", None, .10),
]

FLOOR, GROUT, WHITE_, INK = '#8ea4c6', '#7c93b7', '#eef0ee', '#1c2340'
COPPER, TEAL, CORAL, SUN, PLUM, MOSS = '#c9743a', '#1f8f94', '#f0604d', '#f6b93b', '#6a4c93', '#5d9c59'
SKINS, HAIRS = ('#f1c7a5', '#a8714c', '#e0a67e', '#7d4f36'), ('#2c2030', '#6b3e26', '#c98a3c', '#1a1620')
LX, LY, LZ = 50., 14., 13.
HOT = [(0, '#05021a'), (.18, '#2a0b57'), (.38, '#8a1a78'), (.58, '#e2412f'), (.76, '#ff9a1f'), (.90, '#ffe05a'), (1, '#ffffff')]
_mode = [False]                                                                    # True while the infrared camera looks


def P(x, y, z=0.):
    return (x - y) * .866, (x + y) * .5 + z


def heat(h):
    h = cl(h)
    for (a, c), (b, d) in zip(HOT, HOT[1:]):
        if h <= b:
            return mix_hex(c, d, (h - a) / (b - a))
    return (1, 1, 1)


def T(colour, h, shade=1.):
    """The colour of a surface, or its temperature when the infrared camera is on."""
    if _mode[0]:
        return heat(h * (.90 + .10 * shade))
    r, g, b = col(colour)[:3]
    return tuple(cl(v * shade) for v in (r, g, b))


def quad(p, pts, c, h=.2, shade=1., a=1., edge=None, ew=.12):
    p.poly([P(*q) for q in pts], T(c, h, shade), a, edge=edge, ew=ew)


def block(p, x0, y0, z0, x1, y1, z1, c, h=.2, a=1., tops=1.06):
    """A box with its three visible sides."""
    quad(p, [(x0, y0, z0), (x0, y1, z0), (x0, y1, z1), (x0, y0, z1)], c, h, .86, a)
    quad(p, [(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)], c, h, .70, a)
    quad(p, [(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], c, h, tops, a)


def shadow(p, x0, y0, x1, y1, d=5., a=.20):
    if not _mode[0]:
        p.poly([P(x0, y0), P(x1, y0), P(x1 + d, y0 + d * .2), P(x1 + d, y1 + d * .2), P(x0 + d, y1 + d * .2), P(x0, y1)], '#33456b', a)


def peg(p, x, y, z, h, shirt, n=0, lean=0., arms=None, hot=.5, hop=0., tag=None, a=1.):
    """A plain wooden peg person without a face. arms: two (angle, length) from the shoulders, 0 right, 90 up."""
    u, v = P(x, y, z)
    if not _mode[0]:
        p.disc(u + .12 * h, v + .01 * h, .20 * h, '#47587a', .22 * a, squash=.5)
    with p.at(u, v + hop, lean, h):
        skin, hair = T(SKINS[n % 4], hot + .08), T(HAIRS[n % 4], hot - .14)
        body = [(-.17, .05), (-.15, .0), (0, -.045), (.15, .0), (.17, .05), (.125, .60), (.06, .66), (-.06, .66), (-.125, .60)]
        arms = arms or ((-78, .26), (-102, .26))
        def arm(s, d, k):
            r, sx = math.radians(d), s * .11
            e = (sx + k * .55 * math.cos(r) + s * .03, .55 + k * .55 * math.sin(r))
            t = (sx + k * math.cos(r), .55 + k * math.sin(r))
            p.line([(sx, .55), e, t], T(shirt, hot - .05, .78), .082, a)
            p.disc(*t, .047, skin, a)
        arm(-1, *arms[1])
        p.poly(curve(body, 5), T(shirt, hot), a)
        p.poly(curve([(.03, .0), (.17, .04), (.125, .60), (.05, .655), (.075, .3)], 5), T(shirt, hot - .07, .80), a)
        p.disc(0, .79, .150, T(SKINS[n % 4], hot + .08), a)
        p.poly(curve([(.05, .66), (.15, .76), (.12, .88), (.10, .78)], 5), T(SKINS[n % 4], hot, .84), a)
        p.poly(curve([(-.155, .77), (-.15, .90), (-.03, .965), (.11, .935), (.155, .82), (.09, .865), (-.05, .875), (-.11, .83)], 6), hair, a)
        arm(1, *arms[0])
        if tag:
            p.box(-.10, .30, .10, .42, T('#ffffff', hot - .1), a, r=.02)
            word(p, tag, 0, .36, .085, INK if not _mode[0] else '#2a0b57', a)


def word(p, text, x, y, size, colour, a=1., turn=0., slant=0.):
    """Painted letters in world units, y is their middle."""
    if a <= 0 or size <= 0:
        return
    c = p.c
    c.save()
    c.translate(x, y)
    c.rotate(math.radians(turn))
    c.transform(C.Matrix(1, 0, slant, -1, 0, 0))
    c.select_font_face('Anton', C.FONT_SLANT_NORMAL, C.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)
    w = c.text_extents(text)[4]
    c.move_to(-w / 2, size * .42)
    c.text_path(text)
    c.set_source_rgba(*col(colour, a))
    c.fill()
    c.restore()


# --- the office ------------------------------------------------------------------------
@functools.lru_cache(None)
def office(hot):
    """Carpet tiles, desks, screens, plants, a copier: everything that never moves. Drawn once per camera."""
    def paint(p):
        _mode[0] = hot
        p.box(-80, -80, 80, 100, T(FLOOR, .13))
        for i in range(-11, 16):
            for j in range(-11, 16):
                if (i + j) % 2 == 0:
                    quad(p, [(i * 9, j * 9), (i * 9 + 9, j * 9), (i * 9 + 9, j * 9 + 9), (i * 9, j * 9 + 9)], '#9ab0cf', .145)
                quad(p, [(i * 9, j * 9), (i * 9 + 9, j * 9), (i * 9 + 9, j * 9 + .3), (i * 9, j * 9 + .3)], GROUT, .11)
                quad(p, [(i * 9, j * 9), (i * 9 + .3, j * 9), (i * 9 + .3, j * 9 + 9), (i * 9, j * 9 + 9)], GROUT, .11)
        spots = [(64, 30, 0), (34, 56, 1), (2, 74, 2), (86, 2, 3), (-30, 96, 0), (70, 62, 2), (40, 88, 1), (100, 36, 3), (-50, -14, 1), (-16, -44, 2), (30, -46, 0), (62, -40, 3)]
        for x, y, n in sorted(spots, key=lambda q: -q[0] - q[1]):
            desk(p, x, y, n)
        for x, y in ((52, 44), (18, 66), (82, -16), (-34, -30)):
            plant(p, x, y)
    art = Art(-66, -74, 72, 98, 12, paint, grain=.015 if not hot else 0)
    _mode[0] = False
    return art


def desk(p, x, y, n):
    shadow(p, x, y, x + 20, y + 11, 6)
    for a, b in ((.6, 9.6), (18.6, 9.6), (.6, .6), (18.6, .6)):
        block(p, x + a, y + b, 0, x + a + 1, y + b + 1, 8, '#8a98ad', .14)
    block(p, x, y, 8, x + 20, y + 11, 9.2, ('#e9d3b0', '#ead9bd', '#dfc59c', '#e9d3b0')[n], .18)
    block(p, x + 7, y + 7.5, 9.2, x + 12, y + 9, 10, '#55627c', .3)
    block(p, x + 3.5, y + 8, 10.6, x + 15.5, y + 9, 18.6, '#39445e', .44)
    quad(p, [(x + 4.3, y + 8, 11.4), (x + 14.7, y + 8, 11.4), (x + 14.7, y + 8, 17.8), (x + 4.3, y + 8, 17.8)], (TEAL, CORAL, PLUM, SUN)[n], .52, 1.1)
    for k in range(3):
        quad(p, [(x + 5.3, y + 7.95, 16.4 - k * 1.6), (x + 9.5 + (k * 7 + n * 3) % 4, y + 7.95, 16.4 - k * 1.6), (x + 9.5 + (k * 7 + n * 3) % 4, y + 7.95, 15.8 - k * 1.6), (x + 5.3, y + 7.95, 15.8 - k * 1.6)], '#ffffff', .5)
    block(p, x + 5, y + 2.4, 9.2, x + 13, y + 5, 9.8, '#f6f7fa', .24)
    block(p, x + 16, y + 3, 9.2, x + 17.8, y + 4.8, 11.4, (CORAL, SUN, TEAL, MOSS)[n], .74)


def plant(p, x, y):
    shadow(p, x - 2, y - 2, x + 2, y + 2, 5)
    block(p, x - 2, y - 2, 0, x + 2, y + 2, 4.5, '#e58b5c', .15)
    u, v = P(x, y, 4.5)
    for k in range(9):
        a = math.radians(20 + k * 17.5)
        n = 7.5 + 2 * math.sin(k * 2.4)
        q = curve([(u, v), (u + n * .5 * math.cos(a) - 1.1 * math.sin(a), v + n * .5 * math.sin(a) + 1.1 * math.cos(a)), (u + n * math.cos(a), v + n * math.sin(a)), (u + n * .5 * math.cos(a) + 1.1 * math.sin(a), v + n * .5 * math.sin(a) - 1.1 * math.cos(a))], 5)
        p.poly(q, T((MOSS, '#3f7d4a', '#7ab56b')[k % 3], .10 + .01 * k))


def ground(f):
    f.sky([(f.cy - 200, col(heat(.13) if _mode[0] else FLOOR)[:3]), (f.cy + 200, col(heat(.13) if _mode[0] else FLOOR)[:3])])
    f.art(office(_mode[0]))


# --- the strip ---------------------------------------------------------------------------
SOCKETS = [(8 + 8.6 * k, y) for k in range(5) for y in (10.2, 4.2)]
TONES = (TEAL, CORAL, SUN, PLUM, MOSS, '#3b6fd4', '#e07aa0', '#2c3a5e', '#d98324', TEAL)


def strip(p, glow, t, open_=1., k=0., led=1.):
    """The strip. open_ slides the long front wall away; glow is the heat of the three copper bars."""
    shadow(p, 0, 0, LX, LY, 7, .26)
    hot = mix(.34, 1., glow)
    shell, edge = WHITE_, '#2f3b57'
    quad(p, [(0, 0, 0), (LX, 0, 0), (LX, LY, 0), (0, LY, 0)], '#8d97a8', .3)
    if open_ > 0:                                                                 # the inside: floor, back wall, far end
        quad(p, [(1.2, .4, 1.1), (LX - 1.2, .4, 1.1), (LX - 1.2, LY - 1, 1.1), (1.2, LY - 1, 1.1)], '#4b3a46', hot * .5, .9)
        quad(p, [(1.2, LY - 1, 1.1), (LX - 1.2, LY - 1, 1.1), (LX - 1.2, LY - 1, LZ - 1), (1.2, LY - 1, LZ - 1)], '#2c2136', hot * .62)
        for n, z in enumerate((1.9, 5.3, 8.7)):                                    # three copper bars, one above the other
            pulse = .5 + .5 * math.sin(t * 7 - n * 1.3)
            c = mix_hex(mix_hex(COPPER, '#ff3c0a', cl(glow * 1.6)), '#ffb52e', cl(glow * 1.1 - .55 + .30 * pulse))
            block(p, 2.2, 1.6 + .2 * n, z, LX - 2.2, 7.5, z + 2.4, c, hot * (.94 + .06 * pulse), tops=1.25)
            quad(p, [(2.2, 1.6 + .2 * n, z), (LX - 2.2, 1.6 + .2 * n, z), (LX - 2.2, 1.6 + .2 * n, z + 2.4), (2.2, 1.6 + .2 * n, z + 2.4)], c, hot * (.94 + .06 * pulse), mix(.85, 1.02, cl(glow * 2)))
            quad(p, [(2.2, 1.55 + .2 * n, z), (LX - 2.2, 1.55 + .2 * n, z), (LX - 2.2, 1.55 + .2 * n, z + .6), (2.2, 1.55 + .2 * n, z + .6)], mix_hex(c, '#7a1404', .55), hot * .9)
            p.line([P(3, 1.5 + .2 * n, z + 1.9), P(LX - 3, 1.5 + .2 * n, z + 1.9)], T('#fff3c4' if glow > .4 else '#e9a877', hot), .22, .8)
        for k in range(5):                                                       # springs that hold the plugs
            x = 8 + 8.6 * k
            for d in (-1.1, 1.1):
                quad(p, [(x + d - .35, 1.4, 1.9), (x + d + .35, 1.4, 1.9), (x + d + .35, 1.4, LZ - 1), (x + d - .35, 1.4, LZ - 1)], mix_hex('#7a4a2a', '#ffb03a', glow * .8), hot * .9)
    # shell: end wall, sill, top plate, and the front wall while it is there
    quad(p, [(0, 0, 0), (0, LY, 0), (0, LY, LZ), (0, 0, LZ)], shell, hot * .55, .88)
    if open_ > 0:
        for q in ([(0, 0, 0), (LX, 0, 0), (LX, 0, 1.1), (0, 0, 1.1)], [(0, 0, 0), (1.2, 0, 0), (1.2, 0, LZ), (0, 0, LZ)], [(LX - 1.2, 0, 0), (LX, 0, 0), (LX, 0, LZ), (LX - 1.2, 0, LZ)], [(0, 0, LZ - 1.1), (LX, 0, LZ - 1.1), (LX, 0, LZ), (0, 0, LZ)]):
            quad(p, q, edge, hot * .7)
    if open_ < 1:
        x0 = LX * open_ if open_ > 0 else 0
        quad(p, [(x0, 0, 0), (LX, 0, 0), (LX, 0, LZ), (x0, 0, LZ)], '#dfe3ea', hot * .5, 1.)
        if x0 < 30:
            p.line([P(x0 + 3, 0, 1.6), P(LX - 3, 0, 1.6)], T('#aab5c7', .2), .3)
            p.line([P(x0 + 3, 0, LZ - 1.6), P(LX - 3, 0, LZ - 1.6)], T('#aab5c7', .2), .3)
    quad(p, [(0, 0, LZ), (LX, 0, LZ), (LX, LY, LZ), (0, LY, LZ)], shell, hot * .6, 1.)
    p.line([P(0, 0, LZ), P(LX, 0, LZ)], T('#ffffff', hot * .7), .28)
    p.line([P(0, 0, LZ), P(0, LY, LZ)], T('#ffffff', hot * .7), .28)
    for x, y in SOCKETS:                                                          # sockets
        u, v = P(x, y, LZ)
        p.poly([P(x + 2.9 * math.cos(a), y + 2.5 * math.sin(a), LZ) for a in np.linspace(0, 6.283, 24)], T('#dbe1ea', hot * .58))
        for d in (-1.1, 1.1):
            quad(p, [(x + d - .22, y - .8, LZ), (x + d + .22, y - .8, LZ), (x + d + .22, y + .8, LZ), (x + d - .22, y + .8, LZ)], INK, hot * .7)
    c = mix_hex('#37d67a', '#ffb000', cl(glow * 2 - 1)) if led else '#7c8798'      # the little light that says: fine
    q = P(2.4, 7.1, LZ)
    if led and not _mode[0]:
        p.lamp(*q, 3.2, c, .6)
    p.disc(*q, .75, T(c, .5), squash=.62)


def cord(p, a, b, c, w=.75, t=0., h=.3, sag=8.):
    """A cable from a plug over the edge and away across the floor."""
    (x0, y0), (x1, y1) = a, b
    pts = curve([a, (x0 - 1.6, y0 + 2.2), (x0 - 4.5, y0 + 1.2), (mix(x0, x1, .45), mix(y0, y1, .45) - sag * .25 + .3 * math.sin(t * 2 + x0)), (mix(x0, x1, .75), mix(y0, y1, .75) + sag * .15), b], 8, False)
    if not _mode[0]:
        p.line([(u + .5, v - .8) for u, v in pts[14:]], '#47587a', w, .18)
    p.line(pts, T(c, h, .62), w + .35)
    p.line(pts, T(c, h), w)


def plug(p, x, y, c, lift=0., h=.4, t=0., tail=True, n=0):
    """A plug above or in its socket. lift 0 is pushed home."""
    z = LZ + lift
    if lift > .05:
        for d in (-1.1, 1.1):
            block(p, x + d - .2, y - .5, z - 2.2, x + d + .2, y + .5, z, '#d8b25a', h)
    block(p, x - 2.2, y - 1.9, z, x + 2.2, y + 1.9, z + 3.6, c, h)
    block(p, x - 1.3, y - 1.1, z + 3.6, x + 1.3, y + 1.1, z + 5.2, c, h - .04)
    if tail:
        end = P(x - 22 - (n * 13) % 21, 62 + (n * 29) % 26)
        cord(p, P(x, y, z + 5.2), end, c, t=t, h=h - .08)


def plugs(p, t, downs, h=.4):
    """All plugs, farthest first. downs[k]: None for an empty socket, or its height above the socket."""
    for k in sorted(range(len(SOCKETS)), key=lambda k: -sum(SOCKETS[k])):
        if k < len(downs) and downs[k] is not None:
            plug(p, *SOCKETS[k], TONES[k], downs[k], h, t, n=k)


def sparks(p, x, y, z, u, n=9):
    if 0 < u < .45 and not _mode[0]:
        a0 = P(x, y, z)
        for k in range(n):
            a = k * 6.283 / n + .3
            r0, r1 = 2 + 9 * eo(u / .45), 3.2 + 12 * eo(u / .45)
            p.line([(a0[0] + r0 * math.cos(a), a0[1] + .7 * r0 * math.sin(a)), (a0[0] + r1 * math.cos(a), a0[1] + .7 * r1 * math.sin(a))], '#ffb52e', .55, 1 - u / .45)


def world(f, t, glow, downs, open_=1., you=None, crew=(), led=1., after=None):
    ground(f)
    h = .30 + .28 * glow
    with f.world() as p:
        for m in crew:
            if m.get('back'):
                peg(p, **{k: v for k, v in m.items() if k != 'back'})
        strip(p, glow, t, open_, led=led)
        plugs(p, t, downs, h)
    if glow > .05 and open_ > 0 and not _mode[0]:                                 # the light the bars throw
        for x in range(2, 50, 6):
            f.s.glow(*f.px(*P(x, 0, 6)), 11 * f.z, (1, .30, .06), .24 * glow * (.85 + .15 * math.sin(t * 7 + x)))
    with f.world() as p:
        if you:
            peg(p, **{**dict(x=-3.5, y=-4.5, z=0, h=21, shirt='#ff7f50', n=1, tag='YOU', hot=.42 + .56 * glow), **you})
        for m in crew:
            if not m.get('back'):
                peg(p, **{k: v for k, v in m.items() if k != 'back'})
        if after:
            after(p)


def infrared(f):
    """Soft edges, a little sensor noise, a colour bar, a frame: this is a camera, not the eye."""
    f._bake()
    f.img = cv2.GaussianBlur(f.img, (0, 0), 4.2)
    r = np.random.default_rng(int(f.t * 24) % 7)
    n = cv2.resize(r.normal(size=(H // 5, W // 5)).astype(np.float32), (W, H), interpolation=cv2.INTER_LINEAR)
    f.img = np.clip(f.img.astype(np.float32) + n[..., None] * 6, 0, 255).astype(np.uint8)


def frame_marks(f, a=1., temp=None):
    if f.clean or a <= 0:
        return
    c = f.s.c
    c.set_source_rgba(1, 1, 1, .85 * a)
    c.set_line_width(7)
    for x, y, u, v in ((60, 400, 1, 1), (1020, 400, -1, 1), (60, 1300, 1, -1), (1020, 1300, -1, -1)):
        c.move_to(x + u * 80, y)
        c.line_to(x, y)
        c.line_to(x, y + v * 80)
        c.stroke()
    for k in range(60):
        f.s.poly([(980, 1180 - k * 9), (1006, 1180 - k * 9), (1006, 1170 - k * 9), (980, 1170 - k * 9)], heat(k / 59), a)


def both(f, paint, x):
    """The infrared picture wipes in from the left: x is the border on the screen."""
    if x <= 0 or x >= W:
        _mode[0] = x >= W
        paint()
        if x >= W:
            infrared(f)
        _mode[0] = False
        return
    paint()
    f._bake()
    plain_ = f.img
    _mode[0] = True
    paint()
    infrared(f)
    _mode[0] = False
    x = int(x)
    f.img[:, x:] = plain_[:, x:]
    f.s.poly([(x - 5, 0), (x + 5, 0), (x + 5, H), (x - 5, H)], (1, 1, 1), .95)
    f.s.glow(x, 760, 240, (1, .7, .3), .7)


# --- the study ------------------------------------------------------------------------------
def paper(p, x, y, z, n, c='#ffffff', h=.3, turn=0.):
    """A stack of n sheets."""
    for k in range(int(n)):
        d = .35 * math.sin(k * 2.3)
        zz = z + k * .62
        quad(p, [(x - 4 + d, y - 3, zz), (x + 4 + d, y - 3, zz), (x + 4 + d, y - 3, zz + .5), (x - 4 + d, y - 3, zz + .5)], '#9fb0c8' if k % 2 else '#c3cfdf', h, .9)
        quad(p, [(x - 4 + d, y - 3, zz), (x - 4 + d, y + 3, zz), (x - 4 + d, y + 3, zz + .5), (x - 4 + d, y - 3, zz + .5)], '#b8c6d9', h, .95)
    zz = z + int(n) * .62
    d = .35 * math.sin((int(n) - 1) * 2.3)
    quad(p, [(x - 4 + d, y - 3, zz), (x + 4 + d, y - 3, zz), (x + 4 + d, y + 3, zz), (x - 4 + d, y + 3, zz)], c, h, 1.)
    for k in range(3):
        quad(p, [(x - 2.8 + d, y + 1.6 - k * 1.5, zz + .02), (x + 2.2 + d, y + 1.6 - k * 1.5, zz + .02), (x + 2.2 + d, y + 2.1 - k * 1.5, zz + .02), (x - 2.8 + d, y + 2.1 - k * 1.5, zz + .02)], '#8fa1bd', h)


def table(p, x, y, lx=22, ly=14):
    shadow(p, x, y, x + lx, y + ly, 7)
    for a, b in ((.6, ly - 1.8), (lx - 1.8, ly - 1.8), (.6, .6), (lx - 1.8, .6)):
        block(p, x + a, y + b, 0, x + a + 1.2, y + b + 1.2, 8, '#7d8ba3', .14)
    block(p, x, y, 8, x + lx, y + ly, 9.4, '#ecd5b0', .18)


SEATS = ((6, 18), (26, -18))                                                       # the two tables: up left, down right


def sign(p, x, y, z, text, tone, k=1., size=3.2):
    """A name board on the front edge of a table."""
    if k <= 0:
        return
    w = len(text) * size * .46 + 2.4
    u, v = P(x, y, z)
    with p.at(u, v, 0, .5 + .5 * eo(k)):
        p.box(-w / 2, -size * .72, w / 2, size * .72, T(tone, .3), cl(k * 2), r=.8)
        word(p, text, 0, 0, size, '#ffffff' if not _mode[0] else '#05021a', cl(k * 2))


def dial(p, u, v, r, k, a=1.):
    """An effort gauge: k 0 to 1."""
    if a <= 0:
        return
    with p.at(u, v, 0, .6 + .4 * eo(a)):
        p.disc(0, 0, r + .9, INK, a)
        p.disc(0, 0, r, '#ffffff', a)
        for n in range(24):
            b = math.radians(210 - 240 * n / 23)
            tone = mix_hex('#37c978', '#f6b93b', n / 11) if n < 12 else mix_hex('#f6b93b', '#ef3b2c', (n - 12) / 11)
            p.line([(r * .70 * math.cos(b), r * .70 * math.sin(b)), (r * .90 * math.cos(b), r * .90 * math.sin(b))], tone, r * .13, a, round_=False)
        b = math.radians(210 - 240 * cl(k))
        p.line([(0, 0), (r * .66 * math.cos(b), r * .66 * math.sin(b))], INK, r * .10, a)
        p.disc(0, 0, r * .13, INK, a)
        word(p, 'EFFORT', 0, -r * .56, r * .30, INK, a)


def study(f, i, t, stacks, lead=1., guess=0., hot=0., tags=0.):
    """Two students wait for work; a third hands it out."""
    ground(f)
    a, b = SEATS
    with f.world() as p:
        for n, (x, y) in enumerate(SEATS):
            peg(p, x + 12, y + 17, 0, 23, (CORAL, TEAL)[n], 1 + n, hot=.45 + .45 * hot, lean=(-4 if stacks[n] > 14 else 0) * math.sin(t * 3) * .5)
            table(p, x, y)
            paper(p, x + 11, y + 6.5, 9.4, stacks[n], h=.24)
            if tags and n == 0:
                sign(p, x + 11, y - .4, 5.6, 'DISCIPLINED', CORAL, tags, 4.0)
        # the one who decides stands between them, and sheets fly
        wave = math.sin(t * 9)
        peg(p, 6, -14, 0, 22, PLUM, 3, arms=((60 + 18 * wave, .30), (120 - 18 * wave, .30)), hot=.45)
        if lead:
            for k in range(5):
                u = (t * 1.5 + k * .2) % 1
                to = 0 if i == 5 and k % 5 else k % 2
                x, y = SEATS[to]
                e = P(x + 11, y + 6.5, 10 + stacks[to] * .62)
                s = P(6, -14, 15)
                m = (mix(s[0], e[0], u), mix(s[1], e[1], u) + 26 * u * (1 - u))
                with p.at(*m, 200 * u + 60 * k, 1 - .2 * u):
                    p.poly([(-3.4, -2.2), (3.4, -2.2), (3.4, 2.2), (-3.4, 2.2)], '#ffffff', edge='#9fb0c8', ew=.25)
                    for q in range(3):
                        p.line([(-2.2, 1.1 - q * 1.1), (1.8, 1.1 - q * 1.1)], '#8fa1bd', .34)


# --- time -------------------------------------------------------------------------------------
def cue(q, i, n=1):
    w = [len(x.replace('*', '')) + 3 for x in LINES[i][0].split('|')]
    return q[i][0] + (q[i][1] - q[i][0]) * sum(w[:n]) / sum(w)


FULL = [0.] * 9
HOME = (22.5, 20.0, 15.2)


def draw(f):
    i, t, q = f.i, f.t, f.q
    if i in (0, 10):
        u = t - .30 if i == 0 else -1
        fall = 12 * (1 - ss(t / .30)) if i == 0 else 12
        hit = max(0, 1 - u / .35) if u > 0 else 0
        z = HOME[2] + (.45 * f.since(0) if i == 0 else mix(2.2, 0, ss(f.since(10) / (f.total - q[10][0] - .2))))
        f.view(HOME[0], HOME[1], z, 930)
        f.shake(9 * hit)
        boss = dict(x=50.5, y=-5.5, z=0, h=23, shirt='#2c3a5e', n=0, arms=((58, .28), (126 if u > 0 else 112, .38)), lean=3 * (u < 0))
        world(f, t, .92 + .08 * hit, FULL + [fall], you=dict(lean=4 * math.sin(t * 9) * hit - 3, arms=((38 + 20 * hit, .28), (142 - 20 * hit, .28))), crew=[boss],
              after=lambda p: sparks(p, *SOCKETS[9], LZ, u))
        f.bloom(.5, 236)
        f.big(0, 'JUST ONE', 300, 205, '#ffffff', delay=-.5)
        f.big(0, 'MORE', 500, 205, '#ff5a36', delay=-.5)
        if i == 10:
            k = ss((f.since(10) - .15) / .3)
            f.s.text('JUST ONE', W / 2, 300, 205, (1, 1, 1), k, outline=.08, fit=980)
            f.s.text('MORE', W / 2, 500, 205, col('#ff5a36')[:3], k, outline=.08, fit=980)
    elif i == 1:
        late = cue(q, 1)
        k = f.since(1)
        n = 3 + 6 * cl(k / (late - q[1][0] + .05))
        downs = [0. if j < int(n) else (11 * (1 - ss((n - j) * 1.)) if j < n else None) for j in range(9)] + [None]
        last = ss((t - late + .10) / .14)
        downs[9] = mix(13, 0, last) if t > late - .5 else None
        hit = max(0, 1 - (t - late - .04) / .35) if t > late + .04 else 0
        cx, cy, z = f.track([(1, (-6, 15, 30)), ((1, .25), (8, 21, 25)), ((1, late - q[1][0] - .25), (32.5, 29.5, 33))], .7)
        f.view(cx, cy, z)
        f.shake(11 * hit)
        folks = [dict(x=12 + 15 * m, y=23, z=0, h=20, shirt=(TEAL, SUN, PLUM)[m], n=m + 2, arms=((70 + 15 * math.sin(t * 8 + m), .3), (110, .3)), back=True) for m in range(3)]
        world(f, t, mix(.35, .85, cl(k / 1.6)) + .1 * hit, downs, crew=folks, after=lambda p: sparks(p, *SOCKETS[9], LZ, t - late - .04))
        f.bloom(.5, 236)
        f.big(1, 'CLICK', 400, 260, '#ffffff', delay=late - q[1][0] + .02)
    elif i == 2:
        k = ss((f.since(2) + .1) / .55)
        cx, cy, z = mix(HOME[0], 17, k), mix(HOME[1], 15, k), mix(19, 15.2, k)
        f.view(cx, cy, z + .5 * f.since(2), 860)
        wave = math.sin(t * 7)
        folks = [dict(x=64 - 9 * f.since(2), y=-8, z=0, h=20, shirt=SUN, n=2, lean=3 * wave, hop=.5 * abs(wave)), dict(x=-26 + 9 * f.since(2), y=20, z=0, h=20, shirt=TEAL, n=3, lean=-3 * wave, hop=.5 * abs(wave), back=True)]
        world(f, t, 0., FULL + [0.], open_=1 - k, you=dict(arms=((70, .27), (-104, .26)), hot=.5), crew=folks)
        f.bloom(.5, 236)
        f.big(2, 'ALL GOOD', 330, 205, '#37e08a', delay=.35)
    elif i == 3:
        x = W * ss((f.since(3) + .05) / .75) + 1
        cx, cy, z = f.track([(3, (17, 15, 15.6)), ((3, .5), (22.5, 15.5, 23.5))], 1.3)
        f.view(cx, cy, z, 860)
        both(f, lambda: world(f, t, .9 + .1 * math.sin(t * 7) if _mode[0] else 0., FULL + [0.], open_=0. if not _mode[0] else 1., you=dict(hot=.96 if _mode[0] else .5)), x)
        frame_marks(f, ss((f.since(3) - .2) / .3))
        f.bloom(.5, 236)
        f.big(3, 'OVERHEATING', 330, 205, '#ffe05a', delay=.45)
    elif i in (4, 5, 6):
        late = cue(q, i)
        base = 2 + 4 * cl(f.since(4) / 1.6)
        grow = cl((t - cue(q, 5, 1) + .5) / 1.5) if i == 5 else float(i > 5)
        stacks = (base + 30 * eo(grow), base + 2 * grow)
        cx, cy, z = f.track([(4, (8, 12, 14.6)), (5, (3, 16, 16.2)), ((5, 1.1), (-3, 26, 17.5)), (6, (4, 31, 15.0))], .9)
        f.view(cx, cy, z, 860)
        study(f, i, t, stacks, lead=i < 6, tags=f.k(5, .25, .3) if i == 5 else float(i == 6))
        if i == 6:
            with f.world() as p:
                a = ss((t - late + .2) / .3)
                for n, (x, y) in enumerate(SEATS):
                    u, v = P(x + 12, y + 17, 23)
                    if n == 0:
                        dial(p, u + 1, v + 12, 8.0, .10 + .03 * math.sin(t * 5), a)
                        word(p, '?', u + 14, v + 12, 11, '#ffffff', a * (.6 + .4 * math.sin(t * 6)))
        f.bloom(.5, 236)
        if i == 4:
            f.big(4, 'WHO GETS IT?', 350, 190, '#ffffff', delay=.25)
        elif i == 5:
            f.big(5, 'MORE WORK', 300, 200, '#ff5a36', delay=late - q[5][0] + .05)
        else:
            f.big(6, '"EASY FOR THEM"', 262, 165, '#ffffff', delay=late - q[6][0] - .1)
    elif i == 7:
        x = W * ss((f.since(7) + .02) / .5) + 1
        cx, cy, z = f.track([(7, (4, 31, 15.0)), ((7, .4), (10, 31, 15.0))], 1.0)
        f.view(cx, cy, z, 860)
        both(f, lambda: study(f, 7, t, (36, 8), lead=0, hot=1. if _mode[0] else 0., tags=1.), x)
        late = cue(q, 7)
        frame_marks(f, ss((f.since(7) - .2) / .3))
        with f.world() as p:
            for n, (x_, y_) in enumerate(SEATS):
                u, v = P(x_ + 12, y_ + 17, 23)
                a = ss((t - late + .15 - .12 * n) / .25)
                dial(p, u + (5, -4)[n], v + 11.5, 7.6, .86 * eo((t - late - .1) / .6) + .02 * math.sin(t * 11 + n), a)
        f.bloom(.5, 236)
        f.big(7, 'JUST AS HARD', 268, 190, '#ffe05a', delay=late - q[7][0] + .1)
    elif i == 8:
        late = cue(q, 8)
        x = W * (1 - ss((t - q[8][0] + .05) / .45)) if t < late + .35 else W * ss((t - late - .35) / .4)
        cx, cy, z = f.track([(8, (20, 24, 12.0)), ((8, .1), (19, 18, 14.4))], 2.4)
        f.view(cx, cy, z, 860)
        s = f.since(8)
        folks = []
        for m in range(6):
            go = ((s * .20 + m * .17) % 1)
            back = m % 2 == 0
            xx, yy = (-18 + 92 * go, 27 + 3 * m) if back else (66 - 92 * go, -11 - 2.4 * m)
            folks.append(dict(x=xx, y=yy, z=0, h=19, shirt=TONES[m + 1], n=m, lean=3 * math.sin(t * 9 + m), hop=.6 * abs(math.sin(t * 9 + m)), back=back, hot=.42))
        folks.sort(key=lambda m: -(m['x'] + m['y']))
        both(f, lambda: world(f, t, .95 if _mode[0] else 0., FULL + [0.], open_=0. if not _mode[0] else 1., you=dict(x=17, y=-5, hot=1. if _mode[0] else .5), crew=folks), x)
        if x > W * .9:
            frame_marks(f, 1)
        f.bloom(.5, 236)
        f.big(8, 'NOBODY SEES IT', 330, 185, '#ffffff', delay=late - q[8][0] - .1)
    else:
        late = cue(q, 9)
        s = t - late
        out, home_ = ss((s - .55) / .45), ss((s - 1.05) / .35)
        k = ss((f.since(9) + .1) / .6)
        f.view(mix(26, 27.5, k), mix(16, 22.5, k), mix(15, 19.5, k) + .5 * f.since(9), 860)
        downs = FULL[:]
        downs[7] = 15 * out if out < 1 else None
        downs.append(mix(13, 0, home_) + .5 * math.sin(t * 5) * (1 - home_))
        x, y = SOCKETS[7]
        boss = dict(x=52, y=-9, z=0, h=22, shirt='#2c3a5e', n=0, arms=((58, .28), (118, .38)))
        glow = mix(.9, .25, ss((s - .9) / .8))
        world(f, t, glow, downs, you=dict(x=26.5, y=-8, arms=((mix(20, 74, out), .32), (mix(160, 112, out), .32)), lean=-3 * out), crew=[boss],
              after=lambda p: (sparks(p, *SOCKETS[9], LZ, s - 1.38), plug(p, x + 5 * out, y - 6 * out, TONES[7], 15 + 2 * math.sin(t * 4), .3, t, tail=False) if out >= 1 else None))
        f.bloom(.5, 236)
        f.big(9, 'ONE IN, ONE OUT', 340, 180, '#37e08a', delay=late - q[9][0] + .55)


def cover(f):
    f.t = .9
    f.view(22.5, 14.5, 15.4, 1130)
    boss = dict(x=50.5, y=-5.5, z=0, h=24, shirt='#2c3a5e', n=0, arms=((58, .28), (112, .40)), lean=2)
    world(f, .9, 1., FULL + [9.], you=dict(h=23, lean=-6, arms=((52, .28), (132, .28))), crew=[boss])
    f.bloom(.5, 236)
    f.s.text('YOU NEVER', 540, 395, 225, (1, 1, 1), outline=.08, fit=980)
    f.s.text('SAY NO', 540, 620, 250, col('#ff5a36')[:3], outline=.08, fit=980)


def sound(m):
    m.score('tension', energy=.8)
    q, at = m.q, m.at
    hum = lambda a, d, g: m.fx((np.sin(2 * np.pi * 60 * np.arange(int(d * 48000)) / 48000) + .5 * np.sin(2 * np.pi * 180 * np.arange(int(d * 48000)) / 48000)) * np.sin(np.pi * np.linspace(0, 1, int(d * 48000))) ** .4, a, g)
    click = lambda t, g=.8, f=230: (m.fx(m.knock(f), t, g), m.fx(m.tick(2600), t + .015, g * .7))
    hum(0, 2.4, .16)
    m.fx(m.whoosh(.25, 400, 4000, False), .05, .5, .4)
    click(.30, 1.)
    m.fx(m.boom(1.6, 48), .31, .8)
    late = cue(q, 1)
    for k in range(6):
        click(at(1) + (late - at(1)) * (k + .9) / 6, .5, 210 + 20 * k)
    click(late + .04, 1.1, 150)
    m.fx(m.boom(1.8, 42), late + .05, .9)
    m.fx(m.whoosh(.5, 300, 2600, False), at(2) - .1, .5)
    m.fx(m.clank(180), at(2) + .42, .5)
    m.fx(m.ping(84, 1.0), at(2) + .6, .35)
    for t0, d in ((at(3) - .02, .8), (at(7), .5), (cue(q, 8) + .35, .45)):          # the infrared camera switches on
        m.fx(m.whoosh(d, 200, 6000), t0, .7)
        m.fx(m.ping(60, .6), t0 + d, .3)
    hum(at(3) + .3, q[3][1] - at(3) + .2, .34)
    m.fx(m.flames(q[3][1] - at(3)), at(3) + .3, .5)
    for k in range(int((q[5][1] - at(4)) * 5)):
        m.fx(m.rush(.07, 1500, 8000), at(4) + .1 + k / 5, .45, (k % 2) * .8 - .4)
    for k in range(10):
        m.fx(m.knock(130 + 9 * k), cue(q, 5) - .4 + k * .11, .4, -.4)
    m.fx(m.boom(1.6, 50), cue(q, 5) + .1, .7, -.2)
    m.fx(m.ping(67, .8), cue(q, 6) - .1, .4, -.3)
    m.fx(m.groan(1.2, 110, 190), cue(q, 7) + .05, .6)
    m.fx(m.boom(1.8, 44), cue(q, 7) + .1, .8)
    for k in range(9):
        m.fx(m.knock(320), at(8) + .1 + k * .28, .16, (k % 3 - 1) * .6)
    hum(cue(q, 8) + .4, 1.2, .34)
    s = cue(q, 9)
    m.fx(m.whoosh(.4, 500, 3500), s + .5, .5)
    click(s + .6, .7, 260)
    click(s + 1.38, 1., 170)
    m.fx(m.whoosh(1.0, 300, 2200, False), s + 1.0, .5)
    m.fx(m.ping(79, 1.2), s + 1.45, .4)
    hum(at(10), 1.2, .2)
