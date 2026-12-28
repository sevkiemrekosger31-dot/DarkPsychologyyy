"""The theater that looks like a stock exchange: scenery, props, curtain and cast. Units are feet, the stage floor is y = 0."""
import functools
import math

import numpy as np

from studio.cut import C, Art, cl, col, eo, mix, ss
from studio.mind import curve, mix_hex, rgb

WINE, VELVET, BRASS, EMERALD, WOOD, CREAM, PAPER = '#1c0d16', '#8a1a2c', '#e2ab4b', '#1f6350', '#5a2f1a', '#f3e3c3', '#f1e6cc'
SKIN, NIGHT = '#e6c3a4', '#0d1326'
CON, MARK, LAW = '#5a2038', '#efe2c0', '#2f6d58'                  # who is who: actors wear wine, victims cream, the law green


# --- people --------------------------------------------------------------------------
def gent(p, x, y, h=5.9, suit=CON, tie=BRASS, hat='fedora', hatc=None, skin=SKIN, hair='#2b1a14', face=1, step=0., lean=0.,
         arms=((-80, -72), (-100, -96)), sit=False, a=1., pants=None, dress=False, glow=None, long_hair=False, vest=None, apron=None):
    """A faceless paper-doll person with lapels, tie and hat. arms: (upper, lower) angles, 0 is forward, -90 down; first arm is the near one."""
    if h <= 0 or a <= 0:
        return
    dark, light = tint(suit, .62), tint(suit, 1.28)
    pants = pants or tint(suit, .74)
    with p.at(x, y, lean * face, h, sx=h * face):
        up = -.19 if sit else 0.
        ray = lambda u, v, deg, n: (u + n * math.cos(math.radians(deg)), v + n * math.sin(math.radians(deg)))

        def arm(pair, tone, edge):
            s = (-.012, .762 + up)
            e = ray(*s, pair[0], .158)
            w = ray(*e, pair[1], .138)
            p.line([s, e, w], edge, .084, a)
            p.line([s, e, w], tone, .070, a)
            c = ray(*w, pair[1], .012)
            p.line([w, c], '#f6efe2', .052, a)
            p.disc(*ray(*c, pair[1], .022), .029, skin, a)
        arm(arms[1], dark, tint(suit, .45))
        for s_ in (-1, 1):                                               # legs
            tone = tint(pants, .78) if s_ < 0 else pants
            if sit:
                p.line([(0, .30), (.235, .305)], tone, .098, a)
                p.line([(.235, .30), (.245, .045)], tone, .076, a)
                p.line([(.245, .022), (.315, .022)], '#17100f', .048, a)
            else:
                k = s_ * (.036 + .17 * step)
                knee = (k * .55 + .025 * abs(step), .255)
                w = .092 if not dress else .05
                p.line([(s_ * .022, .47), knee], tone if not dress else skin, w, a)
                p.line([knee, (k, .05)], tone if not dress else skin, w * .82, a)
                p.line([(k - .012, .022), (k + .062, .022)], '#17100f', .046, a)
        hem = .245 + up * .4 if dress else .425 + up
        wide = .152 if dress else .108
        body = [(-.080, .822 + up), (.052, .826 + up), (.098, .775 + up), (.106, .66 + up), (.090, .56 + up), (wide, hem), (-wide, hem), (-.088, .56 + up), (-.112, .68 + up), (-.106, .775 + up)]
        shape = curve(body, 6)
        p.poly(shape, p.shade(.12, 0, -.12, 0, [(0, light), (.45, suit), (1, dark)]), a)
        if apron:
            p.poly([(.0, .74 + up), (.09, .74 + up), (.105, .43 + up), (-.02, .43 + up)], apron, a)
        elif not dress:
            p.poly([(.006, .825 + up), (.074, .822 + up), (.066, .62 + up)], vest or '#f6efe2', a)      # shirt
            p.poly([(.040, .815 + up), (.060, .815 + up), (.070, .70 + up), (.056, .665 + up), (.044, .70 + up)], tie, a)
            p.line([(.0, .825 + up), (.058, .60 + up), (.052, .45 + up)], dark, .012, a)
            p.disc(.036, .54 + up, .008, tint(tie, 1.1), a)
        p.line([(.012, .80 + up), (.016, .86 + up)], tint(skin, .86), .056, a)
        if long_hair:
            p.poly(curve([(-.075, .92 + up), (-.03, .985 + up), (.055, .965 + up), (.03, .90 + up), (-.03, .80 + up), (-.085, .82 + up)], 8), hair, a)
        p.disc(.016, .902 + up, .064, p.shade(.08, .9 + up, -.05, .9 + up, [(0, tint(skin, 1.06)), (1, tint(skin, .80))]), a, squash=1.14)
        p.poly(curve([(-.052, .885 + up), (-.058, .94 + up), (-.01, .985 + up), (.06, .968 + up), (.072, .935 + up), (.02, .942 + up), (-.018, .915 + up), (-.026, .87 + up)], 7), hair, a)
        p.disc(-.012, .895 + up, .013, tint(skin, .80), a)                # ear
        tone = hatc or tint(suit, .82)
        if hat in ('fedora', 'boater', 'stetson', 'cap', 'ranger'):
            headwear(p, hat, tone, 0, .952 + up, 1., a)
        arm(arms[0], suit, dark)
        if glow:
            p.lamp(0, .55 + up, .55, glow, .35 * a)


def headwear(p, kind, tone, x, y, s=1., a=1.):
    with p.at(x, y, 0, s):
        if kind == 'boater':
            p.poly([(-.066, .008), (.09, .008), (.086, .070), (-.062, .070)], '#ecd9a2', a)
            p.poly([(-.066, .010), (.09, .010), (.089, .032), (-.065, .032)], '#8a1a2c', a)
            p.line([(-.112, .006), (.136, .006)], '#f4e6b8', .018, a)
        elif kind == 'cap':
            p.poly(curve([(-.075, .0), (-.06, .055), (.02, .066), (.085, .03), (.082, .0)], 6), tone, a)
            p.line([(.05, .004), (.128, -.006)], tint(tone, .7), .020, a)
        else:
            wide, tall = {'fedora': (.122, .10), 'stetson': (.17, .125), 'ranger': (.15, .115)}[kind]
            p.poly(curve([(-.070, .0), (-.064, tall * .80), (-.03, tall), (.018, tall * .86), (.066, tall), (.092, tall * .72), (.094, .0)], 7), tone, a)
            p.poly([(-.071, .004), (.095, .004), (.094, .030), (-.070, .030)], tint(tone, .45), a)
            lift = .012 if kind == 'fedora' else .030
            p.line(curve([(-wide + .01, lift), (-.05, .0), (.06, -.002), (wide + .022, lift * .8)], 6, False), tone, .020, a)


def tint(c, k):
    return tuple(cl(v * k) for v in rgb(c))


# --- props ---------------------------------------------------------------------------
def phone(p, x, y, s=1., wire=None):
    """A candlestick telephone. wire: points its cord follows, already in world units."""
    if wire:
        p.line(curve(wire, 8, False), '#120b0c', .07 * s)
        p.line(curve(wire, 8, False), '#4a3a30', .035 * s)
    with p.at(x, y, 0, s):
        p.box(-.34, 0, .34, .13, '#15100f', r=.05)
        p.box(-.24, .13, .24, .2, '#2a201c', r=.03)
        p.line([(0, .2), (0, 1.0)], '#c79a45', .11)
        p.line([(-.02, .25), (-.02, .95)], '#ffe2a0', .025, .8)
        p.line([(0, .98), (.16, 1.12)], '#15100f', .12)
        p.poly([(.12, 1.03), (.22, 1.22), (.42, 1.28), (.34, .98)], '#1d1614', edge='#c79a45', ew=.03)
        p.line([(0, .78), (-.2, .82)], '#c79a45', .06)                    # hook and receiver
        p.line([(-.22, .42), (-.22, .98)], '#15100f', .11)
        p.poly([(-.32, .30), (-.12, .30), (-.17, .48), (-.27, .48)], '#1d1614')


def desk(p, x, w=4.2, h=2.5, drawer=0., tone=WOOD):
    """drawer 0..1: how far the drawer slides out, towards the viewer's right."""
    p.box(x - w / 2, h - .22, x + w / 2, h, tint(tone, 1.25), edge=tint(tone, .5), ew=.04)
    p.box(x - w / 2 + .15, 0, x - w / 2 + 1.35, h - .22, p.shade(0, h, 0, 0, [(0, tone), (1, tint(tone, .55))]), edge=tint(tone, .45), ew=.04)
    p.box(x + w / 2 - 1.35, 0, x + w / 2 - .15, h - .22, p.shade(0, h, 0, 0, [(0, tone), (1, tint(tone, .55))]), edge=tint(tone, .45), ew=.04)
    p.box(x - w / 2 + 1.35, .5, x + w / 2 - 1.35, h - .22, tint(tone, .42))
    for k in range(3):
        y = h - .42 - .66 * k
        for u in (x - w / 2 + .75, x + w / 2 - .75):
            p.box(u - .5, y - .5, u + .5, y, tint(tone, .86), edge=tint(tone, .45), ew=.03, r=.04)
            p.disc(u, y - .25, .06, BRASS)


def bundle(p, x, y, s=1., label=None, tone='#8fb58a', turn=0.):
    """A strapped packet of banknotes seen a little from above."""
    with p.at(x, y, turn, s):
        p.poly([(-1.0, 0), (1.0, 0), (1.18, .26), (-.82, .26)], tint(tone, 1.2), edge='#2d4a33', ew=.03)
        p.box(-1.0, -.42, 1.0, 0, '#d9e3c6', edge='#2d4a33', ew=.03)
        for k in range(1, 6):
            p.line([(-1.0, -.07 * k), (1.0, -.07 * k)], '#7e9a78', .016)
        p.poly([(-.26, 0), (.26, 0), (.44, .26), (-.08, .26)], CREAM)
        p.box(-.26, -.42, .26, 0, '#e9d7a8', edge='#a98a4a', ew=.02)


def bill(p, x, y, w=2.6, turn=0., text=True, tone='#9cc295', a=1., s=1.):
    with p.at(x, y, turn, s):
        h = w * .43
        p.box(-w / 2, -h / 2, w / 2, h / 2, tone, a, edge='#2f5a38', ew=.05, r=.06)
        p.box(-w / 2 + .14, -h / 2 + .14, w / 2 - .14, h / 2 - .14, None, a, edge='#5d8a5e', ew=.035)
        p.disc(0, 0, h * .30, '#c9dfbd', a, edge='#4d7a50', ew=.04)
        for u in (-1, 1):
            p.disc(u * w * .36, 0, h * .13, '#5d8a5e', a)


def lamp(p, x, top, drop=2.2, on=1., tone=(1, .84, .50), size=1., swing=0.):
    """A deco globe on a brass rod."""
    a = math.radians(swing)
    lx, ly = x + drop * math.sin(a), top - drop * math.cos(a)
    if on > 0:
        p.lamp(lx, ly, 5.2 * size, tone, .42 * on)
        p.lamp(lx, ly, 1.8 * size, tone, .60 * on)
    p.line([(x, top), (lx, ly + .4 * size)], '#7a5520', .09 * size)
    with p.at(lx, ly, swing, size):
        p.poly([(-.30, .42), (.30, .42), (.44, .28), (-.44, .28)], BRASS)
        p.disc(0, 0, .42, mix_hex('#6a5a44', '#fff0c4', cl(on)))
        for k in (-1, 0, 1):
            p.line([(k * .22, .28), (k * .30, 0), (k * .2, -.34)], BRASS, .035)


def sandbag(p, x, y, s=1.):
    with p.at(x, y, 0, s):
        p.line([(0, .5), (0, .75)], '#c9b48a', .1)
        p.poly(curve([(-.16, .55), (.16, .55), (.42, .1), (.36, -.5), (-.36, -.5), (-.42, .1)], 7), '#a58a5c', edge='#4a3a22', ew=.05)
        p.line([(-.22, .42), (.22, .42)], '#6a5432', .07)


def curtain(p, side, x, top, w, k=0., bottom=0., seed=0, sway=0., tones=('#4a0d18', '#b02a3c', '#8a1a2c', '#3a0a14')):
    """One velvet half hanging from its outer edge x towards the middle. side -1 is the left half; k 0 hangs straight, 1 is tied back."""
    folds = max(5, int(w / .75))

    def edge(u, v):                                                        # v from 0 top to 1 bottom
        pinch = 1 - k * .50 * math.exp(-((v - .62) / .26) ** 2)
        return x - side * w * u * pinch + math.sin(v * 5 + u * 7 + seed) * .12 * sway * u
    outline = [(edge(0, v), mix(top, bottom, v)) for v in np.linspace(0, 1, 12)] + [(edge(1, v), mix(top, bottom, v)) for v in np.linspace(1, 0, 12)]
    p.poly(outline, tones[2])
    for n in range(folds):
        u0, u1 = n / folds, (n + 1) / folds
        pts = [(edge(u0, v), mix(top, bottom, v)) for v in np.linspace(0, 1, 12)] + [(edge(u1, v), mix(top, bottom, v)) for v in np.linspace(1, 0, 12)]
        a, b = edge(u0, .3), edge(u1, .3)
        p.poly(pts, p.shade(a, 0, b, 0, [(0, tones[0]), (.45, tones[1]), (.7, tones[2]), (1, tones[3])]), .92)
    p.line([(edge(0, 1), bottom + .12), (edge(1, 1), bottom + .12)], BRASS, .16, .9)
    if k > .3:
        y = mix(top, bottom, .62)
        p.line([(x, y + .3), (edge(1, .62), y - .15)], BRASS, .30)


def words(f, text, x, y, size, colour=CREAM, a=1., align='c', turn=0., fit=None, family='Anton'):
    """Lettering that belongs to the scenery: size and fit in feet."""
    if f.clean or a <= 0 or size * f.z < 5:
        return
    sx, sy = f.px(x, y)
    c = f.s.c
    c.save()
    c.translate(sx, sy)
    c.rotate(-math.radians(turn))
    f.s.text(text, 0, 0, size * f.z, rgb(colour), a, family=family, align=align, outline=0, shadow=False, fit=fit * f.z if fit else None)
    c.restore()


def valance(p, x0, x1, top, h=1.7):
    n = max(3, int((x1 - x0) / 2.6))
    for k in range(n):
        a, b = x0 + (x1 - x0) * k / n, x0 + (x1 - x0) * (k + 1) / n
        pts = [(a, top), (b, top)] + [(b + (a - b) * u, top - h * (.62 + .38 * math.sin(math.pi * u))) for u in np.linspace(0, 1, 12)]
        p.poly(pts, p.shade(0, top, 0, top - h, [(0, '#5a0f1c'), (.7, '#a02438'), (1, '#6a1322')]))
        p.line(pts[2:], BRASS, .13)


# --- scenery -------------------------------------------------------------------------
RW, RH = 15., 12.                                                          # half width and height of the exchange


@functools.lru_cache(None)
def brick(w=80, h=52, tone='#3a1f22', seed=2, ppf=14):
    """The bare back wall of the theater."""
    def paint(p):
        p.box(0, 0, w, h, p.shade(0, h, 0, 0, [(0, tint(tone, .45)), (.55, tone), (1, tint(tone, .6))]))
        r = np.random.default_rng(seed)
        for j, y in enumerate(np.arange(0, h, .8)):
            p.line([(0, y), (w, y)], tint(tone, .5), .10, .8)
            for x in np.arange((j % 2) * 1.0, w, 2.0):
                p.line([(x, y), (x, y + .8)], tint(tone, .5), .09, .7)
                if r.random() < .22:
                    p.box(x + .08, y + .08, x + 1.92, y + .72, tint(tone, 1.0 + .5 * r.random()), .6)
    return Art(0, 0, w, h, ppf, paint, grain=.08, seed=seed)


@functools.lru_cache(None)
def flat(x0, x1, part, ppf=52):
    """One painted piece of the back wall: emerald panels over dark wood."""
    def paint(p):
        p.box(x0, 0, x1, RH, p.shade(0, RH, 0, 0, [(0, '#17493c'), (.5, '#26735c'), (1, '#1b5344')]))
        for x in np.arange(-RW, RW + .1, 1.25):                             # striped paper
            if x0 <= x <= x1:
                p.line([(x, 3.6), (x, RH)], '#174a3d', .09, .8)
                p.line([(x + .6, 3.6), (x + .6, RH)], '#3b8a70', .04, .5)
        p.box(x0, 0, x1, 3.6, p.shade(0, 3.6, 0, 0, [(0, '#6a3820'), (1, '#3a1c10')]))
        p.box(x0, 3.45, x1, 3.75, '#8a4d2a', edge='#2a130a', ew=.04)
        for x in np.arange(-RW, RW, 2.5):
            if x0 - .1 <= x < x1 - .1:
                p.box(x + .3, .7, x + 2.2, 3.1, '#54290f', edge='#8a4d2a', ew=.07)
        p.box(x0, 0, x1, .45, '#26110a')
        p.box(x0, RH - .75, x1, RH, '#8a4d2a', edge='#2a130a', ew=.05)
        for x in np.arange(x0 + .2, x1 - .1, .55):
            p.box(x, RH - .62, x + .32, RH - .3, BRASS, .9)
        if part == 'left':                                                 # a door with frosted glass
            p.box(-13.9, 0, -9.9, 8.6, '#3a1c10', edge='#8a4d2a', ew=.16)
            p.box(-13.5, .2, -10.3, 8.2, '#6a3820', edge='#2a130a', ew=.06)
            p.box(-13.0, 3.6, -10.8, 7.6, '#cfe0c4', edge='#2a130a', ew=.08)
            p.disc(-10.65, 3.2, .16, BRASS)
        if part == 'right':                                                # a painted window with a painted town
            p.box(9.6, 4.4, 14.0, 10.6, '#8a4d2a', edge='#2a130a', ew=.08)
            p.box(9.9, 4.7, 13.7, 10.3, p.shade(0, 10.3, 0, 4.7, [(0, '#8fb9c8'), (.6, '#f0c990'), (1, '#e8a868')]))
            r = np.random.default_rng(5)
            for k in range(7):
                a = 9.9 + k * .56
                b = 5.4 + 1.9 * r.random()
                p.box(a, 4.7, min(13.7, a + .52), b, '#6a4a56')
            p.line([(11.8, 4.7), (11.8, 10.3)], '#8a4d2a', .14)
            p.line([(9.9, 7.6), (13.7, 7.6)], '#8a4d2a', .14)
    return Art(x0, 0, x1, RH, ppf, paint, grain=.05, seed=int(x1 + 40))


@functools.lru_cache(None)
def flat_back():
    """What the audience never sees: canvas and slats."""
    def paint(p):
        p.box(0, 0, 10, RH, '#b79a6c')
        p.box(0, 0, 10, RH, p.shade(0, RH, 0, 0, [(0, '#7c6440', .5), (1, '#5a4426', .5)]))
        for x in (0, 4.7, 9.4):
            p.box(x, 0, x + .6, RH, '#8a6234', edge='#4a3218', ew=.05)
        for y in (.0, 5.6, 11.4):
            p.box(0, y, 10, y + .6, '#8a6234', edge='#4a3218', ew=.05)
        p.line([(.6, .6), (4.7, 5.6)], '#8a6234', .4)
        p.line([(9.4, .6), (5.3, 5.6)], '#8a6234', .4)
    return Art(0, 0, 10, RH, 26, paint, grain=.10, seed=9)


STOCKS = [('BALDWIN', 114.5), ('MEX. OIL', 174.0), ('MIDWEST', 18.0), ('UNION', 121.2), ('COPPER', 43.6), ('STEEL', 84.0), ('RADIO', 36.1)]


def board(f, k=1., x0=-6.6, x1=6.6, y0=4.5, y1=10.6, jump=1., fall=0., back=False):
    """The price board. k 1 hangs open, 0 is rolled up under the ceiling."""
    y = mix(y1 - .3, y0, k)
    with f.world() as p:
        p.box(x0 - .35, y1 - .1, x1 + .35, y1 + .35, '#8a4d2a', edge='#2a130a', ew=.05)
        if k > .02:
            p.box(x0, y, x1, y1, p.shade(0, y1, 0, y, [(0, '#101a18'), (1, '#1c2c28')]) if not back else '#a98d60')
            for n in range(8):
                yy = y1 - .82 - n * .78
                if yy > y:
                    p.line([(x0 + .2, yy), (x1 - .2, yy)], '#39514a', .035, .8)
        if k < .995:                                                       # the roll
            r = .28 + .30 * (1 - k)
            p.box(x0 - .1, y - r, x1 + .1, y + r, p.shade(0, y + r, 0, y - r, [(0, '#31443f'), (.4, '#6d8a80'), (1, '#0c1513')]), r=r)
            for u in (x0 - .1, x1 + .1):
                p.disc(u, y, r, '#c9b48a', edge='#4a3a22', ew=.06)
        else:
            p.box(x0 - .15, y0 - .22, x1 + .15, y0, '#8a4d2a', edge='#2a130a', ew=.04)
    if back or f.clean and False:
        return
    s, z = f.s, f.z
    for n, (name, v) in enumerate(STOCKS):
        yy = y1 - .82 - n * .78 + .17
        if yy < y + .3:
            break
        step = int(f.t * 1.7 + n * 2.7) if jump else 0
        v += (((step * 7919 + n * 31) % 17) - 8) * .25 * jump
        up = ((step * 7919 + n * 31) % 17) >= 8
        if fall and n == 1:
            v, up = mix(176.1, 121.0, fall), False
        tone = (.98, .93, .80) if not (fall and n == 1) else (1, .36, .28)
        sx, sy = f.px(x0 + .5, yy)
        s.text(name, sx, sy, .56 * z, tone, 1, align='l', outline=0, shadow=False)
        s.text(f'{v:.1f}', *f.px(x1 - 2.0, yy), .56 * z, tone, 1, align='r', outline=0, shadow=False)
        ax, ay = f.px(x1 - 1.0, yy + .17)
        q, c = .20 * z, s.c
        c.new_path()
        d = -1 if up else 1
        c.line_to(ax - q, ay - d * q * .6)
        c.line_to(ax + q, ay - d * q * .6)
        c.line_to(ax, ay + d * q * .8)
        c.close_path()
        c.set_source_rgba(*((.45, .95, .62) if up else (1, .40, .32)), 1)
        c.fill()


def cage(p, x=10.6, w=5.4, face=-1, money=3, back=True):
    """The cashier behind brass bars."""
    x0, x1 = x - w / 2, x + w / 2
    if back:
        p.box(x0, 0, x1, 8.6, '#1d0d0a', .82)
        p.lamp(x, 7.2, 3.6, (1, .82, .48), .6)
        gent(p, x + .1, .9, 5.7, suit='#6b3a2a', vest='#f6efe2', tie='#1d3a34', hat='cap', hatc='#2f6d58', face=face, arms=((-48, 6), (-58, -4)))
        for k in range(money):
            bundle(p, x + .9 + .55 * (k % 2), 4.02 + .30 * (k // 2) + .2, .55)
    p.box(x0 - .3, 0, x1 + .3, 3.6, p.shade(0, 3.6, 0, 0, [(0, '#7a4224'), (1, '#3a1c10')]), edge='#2a130a', ew=.06)
    p.box(x0 - .5, 3.45, x1 + .5, 3.8, '#a8643a', edge='#2a130a', ew=.05)
    for k in range(3):
        a = x0 + k * w / 3
        p.box(a + .2, .6, a + w / 3 - .2, 3.0, '#54290f', edge='#8a4d2a', ew=.06)
    for k in range(int(w / .55) + 1):
        a = x0 + k * .55
        if abs(a - (x - .6)) < .8:
            p.line([(a, 5.4), (a, 8.3)], BRASS, .09)
        else:
            p.line([(a, 3.8), (a, 8.3)], BRASS, .09)
    p.box(x0 - .25, 8.2, x1 + .25, 8.9, '#7a4224', edge='#2a130a', ew=.05)


def wings(f, k=1.):
    """Everything beside and above the scenery."""
    f.art(brick(), -40, -14)
    with f.world() as p:
        for x in np.arange(-27, 28, 6):                                    # battens and ropes
            p.line([(x, 17.5), (x, 34)], '#c9b48a', .07, .75)
            p.disc(x, 17.6, .32, '#7a5520', edge='#2a130a', ew=.07)
        p.box(-36, 17.0, 36, 17.35, '#6a4a2a')
        p.box(-36, 24.0, 36, 24.35, '#5a3c22')
        for x in (-25, -21.5, 21.5, 25):
            p.line([(x, 34), (x, 9.6)], '#d8c49a', .10)
            sandbag(p, x, 9 + .25 * math.sin(f.t * .9 + x), 1.35)
        for s in (-1, 1):                                                  # braces of the flats
            p.line([(s * 15.4, 10.6), (s * 20, 0.1)], '#8a6234', .34)
            p.line([(s * 15.4, 5.4), (s * 18.2, 0.1)], '#8a6234', .28)
            p.box(s * 19 - .9, 0, s * 19 + 1.9, .5, '#6a5432', r=.2)
            p.lamp(s * 23, 8, 9, (1, .70, .38), .28)


def floor_(p, deep=9.):
    """Stage boards and the dark room under them."""
    p.box(-40, -.55, 40, 0, p.shade(0, 0, 0, -.55, [(0, '#a8703c'), (1, '#5a3218')]), edge='#2a130a', ew=.05)
    for x in np.arange(-40, 40, 1.4):
        p.line([(x, 0), (x, -.55)], '#4a2814', .05)
    p.box(-40, -deep, 40, -.55, p.shade(0, -.55, 0, -deep, [(0, '#1a0c0e'), (1, '#0a0508')]))
    for x in np.arange(-36, 40, 7.2):
        p.box(x, -deep, x + .7, -.55, '#3a2014')
        p.line([(x + .3, -2.6), (x + 3.4, -.7)], '#3a2014', .4)
        p.line([(x + .4, -2.6), (x - 2.7, -.7)], '#3a2014', .4)


def room(f, roll=1., apart=0., light=1., fall=0., jump=1., show_cage=True, back=True):
    """The scenery: three flats, the board, the cage. apart 0..1 pulls the flats away on their ropes."""
    dim = (mix(.22, 1, light),) * 3
    if back:
        wings(f)
    with f.world() as p:
        floor_(p)
    lift = ss(apart) * 1.
    for part, x0, x1, dx, dy, turn in (('left', -RW, -5, -13, 0, 5), ('mid', -5, 5, 0, 15, 0), ('right', 5, RW, 13, 0, -5)):
        f.art(flat(x0, x1, part), dx * lift, dy * lift, turn * lift, tone=dim, pivot=(0, 0))
    if lift > 0:
        with f.world() as p:
            for x in (-3.5, 3.5):
                p.line([(x, RH + 15 * lift), (x, 40)], '#d8c49a', .10)
    if lift < .9:
        board(f, roll, fall=fall, jump=jump)
    for s in (-1, 1):                                                      # the side walls, seen on their edge
        with f.world() as p:
            x = s * (RW + .25) + s * 13 * lift
            p.box(x - .25, 0, x + .25, RH, '#c9a874', edge='#4a3218', ew=.06)
    if light < .98:
        f.veil((.05, .01, .04), .55 * (1 - light))


def stage_front(f, k=1., top=15.5):
    """Curtains, valance and footlights in front of the scenery. k 0 closed, 1 open."""
    with f.world() as p:
        for s in (-1, 1):
            w = mix(19.4, 5.2, eo(k))
            curtain(p, s, s * 19.2, top, w, k, 0, seed=s, sway=1.)
        valance(p, -19, 19, top + .6)
        p.box(-20, top + .4, 20, top + 2.4, '#6a1322', edge=BRASS, ew=.12)
        for x in np.arange(-19, 19.1, 2):
            p.disc(x, top + 1.4, .30, '#ffe7a8')
            p.lamp(x, top + 1.4, 1.3, (1, .8, .42), .5 + .25 * math.sin(f.t * 5 + x * 1.7))
        for x in np.arange(-15, 15.1, 3):
            p.poly([(x - .5, -.5), (x + .5, -.5), (x + .36, .28), (x - .36, .28)], BRASS)
            p.lamp(x, .4, 2.2, (1, .86, .5), .30)


CREW = [  # x, height, suit, hat, face, arms: the extras of the exchange
    (-7.6, 5.7, '#4a2238', 'fedora', 1, ((62, 74), (-70, -20))),
    (-5.6, 5.9, '#6b2a30', 'boater', 1, ((-40, 30), (-80, -70))),
    (3.6, 5.8, '#40203e', 'fedora', -1, ((58, 80), (52, 68))),
    (5.6, 5.6, '#70352c', 'cap', -1, ((-46, 10), (-88, -80))),
]


def crew(f, p, who=(0, 1, 2, 3), cheer=1., a=1.):
    for n in who:
        x, h, suit, hat, face, arms = CREW[n]
        b = math.sin(f.t * (3.1 + .4 * n) + n * 1.9)
        up = tuple((u + 7 * b * cheer, v + 11 * b * cheer) for u, v in arms)
        gent(p, x + .06 * b, 0, h, suit=suit, hat=hat, face=face, arms=up, lean=2 * b * cheer, a=a, hair=('#2b1a14', '#5a3a22', '#171012', '#6a5040')[n])


def victim(p, x, y=0., h=5.9, face=1, hat='boater', **k):
    gent(p, x, y, h, suit=MARK, tie='#3f7fa8', hat=hat, pants='#cdbb90', face=face, hair='#7a4a24', **k)


def bubble(f, x, y, text, k=1., tone='#f6efe2', ink=(.10, .06, .08), size=58, tail=1.):
    """Words in a speech card; tail points down towards the speaker, shifted by `tail`."""
    if k <= 0 or f.clean:
        return
    sx, sy = f.px(x, y)
    s, u = f.s, .7 + .3 * eo(k)
    w, h = s.width(text, size) * 1.0 + 60, size * 1.6
    c = s.c
    c.save()
    c.translate(sx, sy)
    c.scale(u, u)
    c.new_path()
    c.move_to(tail * 26 - 24, h * .3)
    c.line_to(tail * 26 + 24, h * .3)
    c.line_to(tail * 70, h * .5 + 46)
    c.close_path()
    c.set_source_rgba(*rgb(tone), min(1, k * 2))
    c.fill()
    s.pill(-w / 2, -h / 2, w, h, rgb(tone), min(1, k * 2), 22)
    s.text(text, 0, size * .36, size, ink, min(1, k * 2), outline=0, shadow=False)
    c.restore()


def spot(p, x, y, top=17., w=3.2, a=.42, tone=(1, .92, .70), lean=0.):
    """A spotlight from above onto (x, y)."""
    tx = x + lean
    p.poly([(tx - .35, top), (tx + .35, top), (x + w, y), (x - w, y)], p.shade(tx, top, x, y, [(0, tone, a), (1, tone, a * .28)]))
    p.disc(x, y, w, tone, a * .55, squash=.14)
