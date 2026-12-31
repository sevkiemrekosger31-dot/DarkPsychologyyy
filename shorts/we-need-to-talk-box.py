"""A toy on a bright stage. Your boss turns the crank, the lid jumps, and nothing comes out.

Real perspective: x to the right, y up, z away from the lens. The box is 54 wide, 50 high and 50 deep and stands on y = 0.
Flat, clean shapes under one hard lamp. The colour of the whole stage is the stress: white, then red, and mint when you know. The lens moves in clicks, like the crank.
"""
import functools
import math

import cv2
import numpy as np

from studio.cut import C, H, W, cl, col, eo, mix, ss
from studio.mind import curve, mix_hex

ID = 'we-need-to-talk-box'
TOPIC = 'Stress of not knowing'
KIND = 'why you do this'
OBJECT = 'a jack-in-the-box whose lid never opens'
TITLE = 'Why "We Need to Talk" Ruins Your Whole Day'
ABOUT = ('A message without a subject leaves you waiting for every possible answer at once. In a 2016 study at University College London, 45 volunteers played a computer game in which '
         'they could get a mildly painful electric shock. Their stress was highest at a fifty percent chance, and lowest when they were sure to get it or sure not to. '
         'The step from the laboratory to your boss is ours. The box is a picture.')
TAGS = ['Dark Psychology', 'Work Stress', 'Overthinking', 'Uncertainty', 'Psychology Facts']
SOURCES = [
    ('45 volunteers could get a mildly painful shock; stress was highest at a 50 percent chance and lowest at 0 and at 100 percent', 'https://www.ucl.ac.uk/news/2016/mar/uncertainty-can-cause-more-stress-inevitable-pain'),
    ('Not knowing whether a shock would come was more stressful than knowing for certain that it would', 'https://www.ucl.ac.uk/news/2016/mar/uncertainty-can-cause-more-stress-inevitable-pain'),
    ('The original paper: subjective stress followed uncertainty and peaked when the chance of a shock was one half', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4820542'),
]
LINES = [
    ('Four words from your boss,|and your evening is *gone.*', None, .30),
    ("It's a *jack-in-the-box.*|The crank turns.|The lid stays *shut.*", None, .34),
    ('Am I in *trouble?*|Am I getting *fired?*', None, .30),
    ('Your body braces|for *all* of it.', None, .36),
    ('In one study, *forty-five* people|risked a small electric shock.', None, .30),
    ('When the shock was *certain,*|stress stayed low.', None, .28),
    ('When it was a *coin flip,*|stress hit its *peak.*', None, .34),
    ('Not knowing felt worse|than knowing it would *hurt.*', None, .34),
    ('And your boss might only want|to *move a meeting.*', None, .36),
    ("So send four words back:|*'Sure. What's it about?'*", "So send four words back: Sure. What's it about?", .16),
]

NIGHT, WHITE_, PAPER, YEL, YELD, RED, REDD, MINT, MINTD, TAN, TAND = '#17131f', '#ffffff', '#f4f1ec', '#ffc61a', '#d99100', '#f0372b', '#a3150f', '#8fe3c4', '#2f9c7c', '#d9a86c', '#9c6b38'
STEEL, STEELD, SHIRT, SHIRTD, PANTS, SKIN, SKIND, HAIR = '#cfd5e2', '#5b6377', '#5fb0ee', '#2f7fc4', '#2a2f4a', '#f0c39c', '#c98f66', '#4a2a1c'
BW, BH, BD, SILL = 27., 50., 25., 28.                                            # half width, height, half depth, upper edge of the opening


# --- the lens ------------------------------------------------------------------------
class Lens:
    """Turns points of the stage into the flat units of f.view(0, 0, 10)."""

    def __init__(self, yaw=22., pitch=11., zoom=1., at=(0., 25., 0.), far=250.):
        self.a, self.b, self.zoom, self.at, self.far = math.radians(yaw), math.radians(pitch), zoom, at, far

    def full(self, x, y, z):
        x, y, z = x - self.at[0], y - self.at[1], z - self.at[2]
        u, w = x * math.cos(self.a) + z * math.sin(self.a), -x * math.sin(self.a) + z * math.cos(self.a)
        v, w = y * math.cos(self.b) + w * math.sin(self.b), w * math.cos(self.b) - y * math.sin(self.b)
        k = self.zoom * self.far / max(20., self.far + w)
        return u * k, v * k, k

    def __call__(self, x, y, z=0.):
        return self.full(x, y, z)[:2]


def quad(p, L, pts, colour, a=1., edge=None, ew=.3):
    p.poly([L(*q) for q in pts], colour, a, edge=edge, ew=ew)


def disc3(L, x, y, z, r, axis='x', n=36, a0=0.):
    """A circle in space, as points."""
    out = []
    for k in range(n):
        t = a0 + k * 2 * math.pi / n
        c, s = r * math.cos(t), r * math.sin(t)
        out.append(L(x, y + c, z + s) if axis == 'x' else L(x + c, y + s, z) if axis == 'z' else L(x + c, y, z + s))
    return out


# --- the stage -----------------------------------------------------------------------
def floor_tone(stress=0., calm=0., dusk=0.):
    c = mix_hex('#ddd7ea', '#d8241c', stress)
    c = mix_hex(c, '#8fdcc0', calm) if calm else c
    return mix_hex(c, '#4a4488', .85 * dusk) if dusk else c


@functools.lru_cache(None)
def spot():
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.hypot((x - 540) / 900, (y - 860) / 1180)
    return np.clip(255 * (1 - d ** 1.7), 0, 255).astype(np.uint8)


def stage(f, L, stress=0., calm=0., dusk=0., floor=True):
    """One wall and a floor without a corner, lit by one lamp. Its colour is the feeling."""
    mid, rim = mix_hex('#ffffff', RED, stress), mix_hex('#cfc9dc', '#8c0f12', stress)
    mid, rim = mix_hex(mid, '#c9f5e3', calm) if calm else mid, mix_hex(rim, '#69cfa9', calm) if calm else rim
    if dusk:
        mid, rim = mix_hex(mid, '#8d86c9', .75 * dusk), mix_hex(rim, '#1d1840', .92 * dusk)
    m = spot()
    ramp = np.linspace(0, 1, 256)
    f.img = cv2.merge([cv2.LUT(m, np.clip((col(rim)[k] * (1 - ramp) + col(mid)[k] * ramp) * 255, 0, 255).astype(np.uint8)) for k in (2, 1, 0)])
    if not floor:
        return
    y = f.px(*L(0, 0, 62))[1]
    c = f.s.c
    g = C.LinearGradient(0, y - 40, 0, y + 210)
    tone = col(mix_hex(rim, NIGHT, .10))
    g.add_color_stop_rgba(0, *tone[:3], 0)
    g.add_color_stop_rgba(.22, *tone[:3], .62)
    g.add_color_stop_rgba(1, *tone[:3], .16)
    c.set_source(g)
    c.rectangle(0, y - 40, W, H - y + 40)
    c.fill()


def podium(p, L, tone, r=60., y=0., ox=0., oz=0.):
    """The round turntable the toy stands on."""
    ring_ = lambda q, h: [L(ox + q * math.cos(a), h, oz + q * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 72, endpoint=False)]
    p.poly(ring_(r + 1.5, y - 7), NIGHT, .16)
    for h in np.linspace(-6, -.5, 9):
        p.poly(ring_(r, y + h), mix_hex(tone, NIGHT, .42))
    p.poly(ring_(r, y), mix_hex(tone, NIGHT, .06))
    p.poly(ring_(r - 3, y), mix_hex(tone, WHITE_, .30))
    for k in range(24):                                                           # studs, so that one sees it turn
        a = k * math.pi / 12
        p.disc(*L(ox + (r - 1.5) * math.cos(a), y, oz + (r - 1.5) * math.sin(a)), .55, YEL, squash=.6)


def shade(p, L, ox=0., s=1., tone='#3b2f63', a=.36, tall=1.):
    """The hard shadow of the box: over the floor, then up the wall."""
    q = [(-BW, 0, -BD), (BW, 0, -BD), (BW, 0, BD), (BW + 26, 0, 61), (-BW + 24, 0, 61), (-BW, 0, BD)]
    quad(p, L, [(ox + x * s, y, z * s if z < 60 else 61) for x, y, z in q], tone, a)
    quad(p, L, [(ox + (-BW + 24) * s, 0, 61), (ox + (BW + 26) * s, 0, 61), (ox + (BW + 28) * s, 58 * s * tall, 61), (ox + (-BW + 26) * s, 58 * s * tall, 61)], tone, a if a == 1 else a * .82)


# --- the toy --------------------------------------------------------------------------
def coil(p, L, x, y0, y1, r, turns, z=2., part='all', tone=STEEL, w=2.3, squeeze=0.):
    """A steel spring. The half behind the axis is drawn first."""
    n = int(turns * 22)
    pts = []
    for k in range(n + 1):
        u = k / n
        t = u * turns * 2 * math.pi
        rr = r * (1 + squeeze * math.sin(u * math.pi))
        pts.append((L.full(x + rr * math.cos(t), mix(y0, y1, u), z + rr * math.sin(t)), math.sin(t)))
    for back in ((True, False) if part == 'all' else (part == 'back',)):
        run = []
        for q, s in pts + [((0, 0, 1), None)]:
            if s is not None and (s > 0) == back:
                run.append(q)
                continue
            if len(run) > 1:
                line, k = [v[:2] for v in run], run[0][2]
                p.line(line, NIGHT, (w + 1.0) * k)
                p.line(line, mix_hex(tone, NIGHT, .45 if back else .08), w * k)
                if not back:
                    p.line([(a - .1 * k, b + .45 * k) for a, b in line], '#ffffff', w * .28 * k, .9)
            run = []


def gear(p, L, x, y, z, r, turn, n=12, tone=YEL):
    q = []
    for k in range(n):
        a = turn + k * 2 * math.pi / n
        for d, v in ((-.16, .86), (-.10, 1.08), (.10, 1.08), (.16, .86)):
            q.append(L(x + r * v * math.cos(a + d), y + r * v * math.sin(a + d), z))
    p.poly(q, tone, edge=NIGHT, ew=.5)
    p.poly(disc3(L, x, y, z, r * .55, 'z'), mix_hex(tone, NIGHT, .35), edge=NIGHT, ew=.35)
    for k in range(5):
        a = turn + k * 2 * math.pi / 5
        p.line([L(x, y, z), L(x + r * .55 * math.cos(a), y + r * .55 * math.sin(a), z)], tone, r * .14)
    p.poly(disc3(L, x, y, z, r * .2, 'z'), NIGHT)


def letter(p, text, x, y, size, colour, a=1., turn=0., family='Anton'):
    if a <= 0 or size <= .01:
        return
    c = p.c
    c.save()
    c.translate(x, y)
    c.rotate(math.radians(turn))
    c.scale(1, -1)
    c.select_font_face(family, C.FONT_SLANT_NORMAL, C.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)
    w = c.text_extents(text)[4]
    c.move_to(-w / 2, size * .42)
    c.text_path(text)
    c.set_source_rgba(*col(colour, a))
    c.fill()
    c.restore()


def toy(p, L, crank=0., lid=0., panel=0., heat=.6, ox=0., s=1., t=0., load=None, jig=0., works=True):
    """The box. lid is its angle in degrees, panel opens the upper half of the front, load(p, L) draws what sits on the spring."""
    X = lambda x, y, z: (ox + x * s, y * s, z * s)
    q3 = lambda pts, c, a=1., edge=None, ew=.3: quad(p, L, [X(*v) for v in pts], c, a, edge, ew)
    top = mix(SILL, 47.6, panel)
    # inside
    q3([(-BW, 0, -BD), (BW, 0, -BD), (BW, BH, -BD), (-BW, BH, -BD)], '#2a1f3f')
    q3([(-24, 3, 21), (24, 3, 21), (24, 48, 21), (-24, 48, 21)], '#46305e')
    q3([(-24, 3, -BD), (-24, 3, 21), (-24, 48, 21), (-24, 48, -BD)], '#5d4078')
    q3([(-24, 3, -BD), (24, 3, -BD), (24, 3, 21), (-24, 3, 21)], '#7a5698')
    if works:
        gear(p, L, ox + 13.5 * s, 14.5 * s, 14 * s, 9.6 * s, crank, 14)
        gear(p, L, ox - 1.5 * s, 9.6 * s, 15 * s, 5.4 * s, -crank * 1.75, 8, '#ff8a3c')
        p.line([L(*X(13.5, 14.5, 10)), L(*X(BW, 18, 0))], NIGHT, 2.2 * s)
    y1 = mix(41.5, 29.5, panel) + jig
    lit = panel > .02
    if works:
        q3([(-19, 6, -12), (9, 6, -12), (9, 6, 15), (-19, 6, 15)], TAN)
        q3([(-19, 3.4, -12), (9, 3.4, -12), (9, 6, -12), (-19, 6, -12)], TAND)
        coil(p, L, ox - 5 * s, 6 * s, y1 * s, 11.5 * s, 8.5, 2 * s, 'back', w=2.1 * s)
        if load and lit:
            load(p, L, ox - 5 * s, y1 * s, 2 * s, s, panel)
        coil(p, L, ox - 5 * s, 6 * s, y1 * s, 11.5 * s, 8.5, 2 * s, 'front', mix_hex(STEEL, '#ff6a4a', heat * .28), w=2.1 * s)
    # front: a frame of plywood round the opening, black lacquer, the upper half still closed
    for a, b in (((-24, 3), (24, 3)), ((-24, 3), (-24, top)), ((24, top), (-24, top))):
        q3([(*a, -BD), (*b, -BD), (*b, -BD + 4), (*a, -BD + 4)], TAN if a[1] == b[1] == 3 else TAND)
        for d in (1.3, 2.6):
            p.line([L(*X(*a, -BD + d)), L(*X(*b, -BD + d))], TAND if a[1] == 3 else TAN, .22)
    c = p.c
    outer, hole = [L(*X(*v, -BD)) for v in ((-BW, 0), (BW, 0), (BW, BH), (-BW, BH))], [L(*X(*v, -BD)) for v in ((-24, 3), (-24, top), (24, top), (24, 3))]
    c.new_path()
    for ring in (outer, hole):
        c.new_sub_path()
        for v in ring:
            c.line_to(*v)
        c.close_path()
    c.set_fill_rule(C.FILL_RULE_EVEN_ODD)
    c.set_source(p.shade(*outer[3], *outer[1], [(0, '#3a3350'), (.45, '#1d1828'), (1, '#120e1a')]))
    c.fill()
    c.set_fill_rule(C.FILL_RULE_WINDING)
    p.poly(hole, None, edge=YEL, ew=.75 * s)
    p.poly(outer, None, edge='#5a4f78', ew=.3 * s)
    k = 1 - panel
    if k > .03:                                                                  # the question on the closed half
        m = [L(*X(*v, -BD)) for v in ((-24, top), (24, top), (24, 47.6), (-24, 47.6))]
        with p.clip(m):
            y = 38.0 + 12 * panel
            for x in (-19, 19):
                q3([(x - 5, y, -BD), (x, y - 7.5, -BD), (x + 5, y, -BD), (x, y + 7.5, -BD)], WHITE_)
            glow = heat * (.75 + .25 * math.sin(t * 11))
            cx, cy, ck = L.full(*X(0, y, -BD))
            p.poly(disc3(L, *X(0, y, -BD), 9.0 * s, 'z'), mix_hex(YEL, RED, glow), edge=WHITE_, ew=.8 * s)
            letter(p, '?', cx, cy, 14.5 * ck * s, NIGHT if glow < .5 else WHITE_)
    # right side: harlequin
    side = [(BW, 0, -BD), (BW, 0, BD), (BW, BH, BD), (BW, BH, -BD)]
    q3(side, '#ded7ea')
    with p.clip([L(*X(*v)) for v in side]):
        for i in range(6):
            for j in range(5):
                z, y = -BD + 10 * i, 12.5 * j
                q3([(BW, y - 6.25, z), (BW, y, z + 5), (BW, y + 6.25, z), (BW, y, z - 5)], NIGHT)
    q3(side, None, edge=NIGHT, ew=.5 * s)
    # lid, hinged at the back
    a = math.radians(lid or 0)
    at = lambda x, d, h: X(x, BH + d * math.sin(a) + h * math.cos(a), BD - d * math.cos(a) + h * math.sin(a))
    D = 2 * BD + 3
    if lid is None or lid >= 60:                                                  # no lid in the way: look down into it
        q3([(-BW, BH, -BD), (BW, BH, -BD), (BW, BH, BD), (-BW, BH, BD)], YELD)
        q3([(-BW + 3, BH, -BD + 3), (BW - 3, BH, -BD + 3), (BW - 3, BH, BD - 3), (-BW + 3, BH, BD - 3)], '#241935')
        if lid is None:
            return
    elif lid > .15:
        gap = [L(*X(-BW, BH, -BD)), L(*X(BW, BH, -BD)), L(*at(BW, D - 3, 0)), L(*at(-BW, D - 3, 0))]
        p.poly(gap, mix_hex('#ff7a2a', RED, heat))
        p.poly([L(*X(BW, BH, -BD)), L(*X(BW, BH, BD)), L(*at(BW, D - 3, 0))], REDD)
    w = BW + 2
    p.poly([L(*at(-w, 0, 4.5)), L(*at(w, 0, 4.5)), L(*at(w, D, 4.5)), L(*at(-w, D, 4.5))], '#ffd95c' if lid < 60 else YELD)
    if lid < 60:
        p.poly([L(*at(-w + 5, 5, 4.5)), L(*at(w - 5, 5, 4.5)), L(*at(w - 5, D - 5, 4.5)), L(*at(-w + 5, D - 5, 4.5))], None, edge=YELD, ew=.5 * s)
    p.poly([L(*at(-w, D, 0)), L(*at(w, D, 0)), L(*at(w, D, 4.5)), L(*at(-w, D, 4.5))], YEL if lid < 60 else '#ffd95c')
    p.poly([L(*at(w, D, 0)), L(*at(w, 0, 0)), L(*at(w, 0, 4.5)), L(*at(w, D, 4.5))], YELD)
    if lid >= 60:                                                                 # open: its inner side faces us
        p.poly([L(*at(-w, 0, 0)), L(*at(w, 0, 0)), L(*at(w, D, 0)), L(*at(-w, D, 0))], YELD)
        p.poly([L(*at(-w + 4, 4, 0)), L(*at(w - 4, 4, 0)), L(*at(w - 4, D - 4, 0)), L(*at(-w + 4, D - 4, 0))], '#3a2a55')
    else:                                                                         # the hook that holds
        hx, hy, hk = L.full(*at(0, D + .2, 2))
        p.box(hx - 3.0 * hk * s, hy - 1.5 * hk * s, hx + 3.0 * hk * s, hy + 1.6 * hk * s, STEEL, edge=NIGHT, ew=.4 * s, r=.6)
        lx, ly, lk = L.full(*X(0, BH - 3.6, -BD - .5))
        p.disc(lx, ly, 1.5 * lk * s, NIGHT)
        p.line([(hx, hy), (hx + .5 * s, (hy + ly) / 2), (lx, ly)], NIGHT, 2.2 * lk * s)
        p.line([(hx, hy), (hx + .5 * s, (hy + ly) / 2), (lx, ly)], STEEL, 1.2 * lk * s)


def handle(p, L, turn, hand=1., reach=0.):
    """Crank on the right side, and the hand of the boss."""
    y, z = 20., -2.
    p.poly(disc3(L, BW + .4, y, z, 6.4), NIGHT)
    p.poly(disc3(L, BW + 1.6, y, z, 5.6), YEL, edge=NIGHT, ew=.5)
    p.poly(disc3(L, BW + 1.8, y, z, 2.4), YELD, edge=NIGHT, ew=.35)
    e = (y + 13.5 * math.cos(turn), z + 13.5 * math.sin(turn))
    for w, c in ((4.0, NIGHT), (2.7, STEEL)):
        p.line([L(BW, y, z), L(BW + 5, y, z), L(BW + 5, *e)], c, w)
    p.line([L(BW + 5.4, y + 1, z), L(BW + 5.4, e[0] + .6, e[1])], '#ffffff', .6, .9)
    a, b = L(BW + 5, *e), L(BW + 17, *e)
    p.line([a, b], NIGHT, 5.4)
    p.line([a, b], RED, 4.2)
    if hand <= 0:
        return
    x, v, k = L.full(BW + 11.5, *e)
    x, v = x + reach, v + reach * .16
    end = (x + 62, v + 12)
    d = math.atan2(end[1] - v, end[0] - x)
    with p.at(x, v, math.degrees(d), k):                                          # sleeve, cuff, fist
        p.poly([(8, -8.4), (70, -13), (70, 13), (8, 8.4)], '#2b2838')
        p.poly([(8, -8.4), (70, -13), (70, -6), (8, -4)], NIGHT)
        p.box(5.2, -7.2, 10, 7.4, WHITE_, r=1.2)
        p.box(5.2, -7.2, 10, -3.6, '#c9c2dc', r=1.2)
        p.disc(7.6, 3.2, 1.15, RED)
        p.poly(curve([(-6.5, -5.5), (0, -7.4), (7, -5.8), (7, 5.8), (0, 7.8), (-6.5, 6)], 8), SKIND)
        p.poly(curve([(-6.5, -3.8), (0, -5.6), (7, -4.4), (7, 5.8), (0, 7.8), (-6.5, 6)], 8), SKIN)
        for n in range(4):                                                        # fingers over the grip
            q = -5.4 + n * 3.3
            p.line([(q, 6.4), (q - .8, -2.4)], SKIND, 3.5)
            p.line([(q, 6.4), (q - .7, -1.8)], SKIN, 2.8)
        p.line([(5, 7), (-1, 8.6), (-5, 8.8)], SKIN, 3.0)


# --- the one who waits -----------------------------------------------------------------
def clerk(p, x, y, h, face=1, lean=0., arms=((-70, -10), (-100, -60)), knees=0., phone=False, shake=0., t=0., chest=None, k=1.):
    """An office worker in flat shapes, no face. Arms in degrees: 0 forward, 90 up. chest(p) draws into the open ribs."""
    x += shake * .012 * h * math.sin(t * 47)
    with p.at(x, y, lean * face, h, sx=h * face):
        drop = .05 * knees
        for s, tone in ((-1, mix_hex(PANTS, NIGHT, .5)), (1, PANTS)):
            hx = s * .035
            p.line([(hx, .47 - drop), (hx + .05 * knees + .01, .25), (hx + s * .03 - .02 * knees, .03)], tone, .088)
            p.poly(curve([(hx + s * .03 - .055, 0), (hx + s * .03 + .10, 0), (hx + s * .03 + .085, .035), (hx + s * .03 + .02, .055), (hx + s * .03 - .05, .05)], 5), NIGHT)
        def arm(pair, tone, w):
            r = lambda a, b, deg, n: (a + n * math.cos(math.radians(deg)), b + n * math.sin(math.radians(deg)))
            s0 = (.0, .745 - drop)
            e = r(*s0, pair[0], .155)
            v = r(*e, pair[1], .135)
            p.line([s0, e, v], tone, w)
            p.line([r(*e, pair[1], .115), v], WHITE_, w * 1.06, round_=False)
            p.disc(*r(*v, pair[1], .028), .034, SKIN)
            return r(*v, pair[1], .04)
        arm(arms[1], SHIRTD, .070)
        body = curve([(-.085, .80 - drop), (.075, .80 - drop), (.105, .70 - drop), (.088, .46 - drop), (-.085, .46 - drop), (-.11, .70 - drop)], 7)
        p.poly(body, SHIRT)
        with p.clip(body):
            p.poly([(-.2, .4), (-.045, .4), (-.055, .9), (-.2, .9)], SHIRTD, .75)
            p.box(-.2, .40 - drop, .2, .49 - drop, NIGHT)
        if not chest:
            p.poly([(.030, .79 - drop), (.062, .79 - drop), (.056, .755 - drop), (.080, .56 - drop), (.058, .53 - drop), (.036, .56 - drop), (.036, .755 - drop)], YEL)
        p.line([(.005, .79 - drop), (.012, .85 - drop)], SKIND, .062)
        p.disc(.016, .91 - drop, .078, SKIN, squash=1.12)
        p.poly(curve([(-.072, .87 - drop), (-.078, .95 - drop), (-.02, 1.01 - drop), (.07, .995 - drop), (.098, .955 - drop), (.02, .955 - drop), (-.02, .92 - drop), (-.03, .86 - drop)], 7), HAIR)
        e = arm(arms[0], SHIRT, .074)
        if chest:
            chest(p)
        if phone:
            with p.at(e[0] + .01, e[1] + .035, 18):
                p.box(-.034, -.062, .034, .062, NIGHT, r=.012)
                p.box(-.027, -.052, .027, .052, '#dff1ff', r=.006)


def wait(p, L, u, z, h, **more):
    """The same person standing on the stage, u units left or right of the middle of the picture."""
    x = 0.
    for _ in range(12):
        x += (u - L(x, 0, z)[0]) * .7
    a, b, k = L.full(x, 0, z)
    p.disc(a + 1.5, b - .2, h * .24 * k, '#3b2f63', .38, squash=.18)
    clerk(p, a, b, h * k, **more)


# --- words -----------------------------------------------------------------------------
def bubble(f, text, y, size, k=1., mine=False, bob=0.):
    """A chat message as big as the feeling it gives. Pixels."""
    if f.clean or k <= 0:
        return
    s = f.s
    c = s.c
    fam = 'Fira Sans SemiBold'
    size *= min(1, 830 / s.width(text, size, fam))
    w, h = s.width(text, size, fam) + size * .9, size * 1.62
    k = mix(.6, 1, eo(k)) * (1 + .10 * math.sin(math.pi * cl(k)))
    x = 1010 - w / 2 if mine else 70 + w / 2
    c.save()
    c.translate(x, y + bob)
    c.scale(k, k)
    for dx, dy, tone, a in ((12, 16, '#3b2f63', .30), (0, 0, YEL if mine else NIGHT, 1)):
        c.set_source_rgba(*col(tone, a))
        q = h * .42
        c.new_path()
        for px, py, a0 in ((w / 2 - q, -h / 2 + q, -.5), (w / 2 - q, h / 2 - q, 0), (-w / 2 + q, h / 2 - q, .5), (-w / 2 + q, -h / 2 + q, 1)):
            c.arc(px + dx, py + dy, q, a0 * math.pi, (a0 + .5) * math.pi)
        c.close_path()
        c.fill()
        e = 1 if mine else -1                                                     # the little tail
        c.move_to(e * (w / 2 - q * 1.5) + dx, h / 2 - 2 + dy)
        c.curve_to(e * (w / 2 - q * .6) + dx, h / 2 + h * .10 + dy, e * (w / 2 - q * .2) + dx, h / 2 + h * .20 + dy, e * (w / 2 + 6) + dx, h / 2 + h * .24 + dy)
        c.curve_to(e * (w / 2 - 6) + dx, h / 2 + dy, e * (w / 2) + dx, h * .2 + dy, e * (w / 2 - 1) + dx, dy)
        c.close_path()
        c.fill()
    s.text(text, 0, size * .34, size, col(NIGHT if mine else WHITE_)[:3], 1, family=fam, outline=0, shadow=False)
    c.restore()


def say(f, i, text, y, size, colour=NIGHT, delay=.05, until=None, turn=0., under=None):
    """Poster type: no outline, one flat second print a little beside the first."""
    if f.clean:
        return
    t0, j = f.q[i][0] + delay, i if until is None else until
    t1 = f.q[j + 1][0] - .06 if j + 1 < len(f.q) else f.total + 1
    a = cl((f.t - t0) / .09) * (1 - cl((f.t - t1 + .08) / .08))
    if a <= 0:
        return
    s = f.s
    size = min(size, size * 960 / s.width(text, size))
    c = s.c
    c.save()
    c.translate(540, y)
    c.rotate(math.radians(turn))
    n = 1 + .35 * (1 - eo((f.t - t0) / .2))
    c.scale(n, n)
    if under:
        s.text(text, size * .035, size * .04, size, col(under)[:3], a, outline=0, shadow=False)
    s.text(text, 0, 0, size, col(colour)[:3], a, outline=0, shadow=False)
    c.restore()


# --- what the shadow does ---------------------------------------------------------------
def spook(p, L, k, kind, x0=30., tone='#2a2050', a=1., sway=0.):
    """The shadow on the wall is braver than the box: there the lid is open and the worst thing is out."""
    if k <= 0:
        return
    z = 60.
    P = lambda x, y: L(x0 + x, y, z)
    n = 26
    top = 58 + (50 if kind == 'boss' else 37) * k
    p.poly([P(-30, 56), P(26, 56), P(30, 60), P(-30, 60)], tone, a)
    p.poly([P(26, 56), P(30, 58), P(48, 84), P(43, 86)], tone, a)                  # the lid, flung open
    pts = []
    for j in range(n + 1):
        u = j / n
        pts.append(P(-2 + sway * u * u * 10 + 11 * (1 if j % 2 else -1), mix(58, top - 12, u)))
    p.line(pts, tone, 3.4, a)
    cx, cy = -2 + sway * 10, top
    if kind == 'boss':                                                            # a head in a tie, one arm, one finger
        p.poly([P(cx + 15 * math.cos(u), cy + 17 * math.sin(u)) for u in np.linspace(0, 6.283, 40)], tone, a)
        p.poly([P(cx - 26, cy - 34), P(cx + 24, cy - 34), P(cx + 18, cy - 16), P(cx - 18, cy - 16)], tone, a)
        p.line([P(cx - 20, cy - 24), P(cx - 40, cy - 10), P(cx - 56, cy - 26)], tone, 8.5, a)
        p.disc(*P(cx - 58, cy - 29), 6.4, tone, a)
        p.line([P(cx - 58, cy - 29), P(cx - 68, cy - 43)], tone, 3.6, a)
    else:                                                                         # the cardboard box you carry out on the last day
        p.poly([P(cx - 28, cy - 16), P(cx + 26, cy - 16), P(cx + 28, cy + 10), P(cx - 30, cy + 10)], tone, a)
        p.poly([P(cx - 30, cy + 10), P(cx - 42, cy + 18), P(cx - 38, cy + 21), P(cx - 24, cy + 10)], tone, a)
        p.poly([P(cx + 28, cy + 10), P(cx + 40, cy + 18), P(cx + 36, cy + 21), P(cx + 22, cy + 10)], tone, a)
        for d, h in ((-10, 24), (-4, 30), (3, 27)):
            p.line([P(cx - 4, cy + 8), P(cx + d, cy + h)], tone, 2.2, a)
            p.disc(*P(cx + d, cy + h), 5.2, tone, a)
        p.poly([P(cx + 8, cy + 8), P(cx + 22, cy + 8), P(cx + 24, cy + 27), P(cx + 11, cy + 29)], tone, a)


def bolt(p, x, y, r, colour=YEL, edge=NIGHT, a=1., turn=0.):
    with p.at(x, y, turn, r):
        q = [(-.10, 1.0), (.42, 1.0), (.14, .28), (.50, .28), (-.28, -1.0), (-.04, -.12), (-.42, -.12)]
        p.poly(q, colour, a, edge=edge, ew=.10 if edge else 0)


def shock_on_spring(p, L, x, y, z, s, k):
    a, b, m = L.full(x, y + 9 * s, z)
    bolt(p, a, b, 9 * s * m)


def note(p, L, x, y, z, s, k):
    """All that was in there: a small slip of paper."""
    a, b, m = L.full(x + 1.5, y, z - 6)
    p.disc(a, b + 4.5 * m, 15 * m, '#fff6d0', .22 * k)
    with p.at(a, b + 5.4 * m, 4 + 2 * math.sin(y * 9), 1.62 * m * s):
        p.box(-7.5, -2.8, 7.5, 4.0, '#fff27a', edge=NIGHT, ew=.35)
        p.box(-7.5, 2.4, 7.5, 4.0, RED, edge=NIGHT, ew=.3)
        letter(p, 'MEETING', -1.4, -.55, 2.7, NIGHT)
        p.line([(3.6, -.5), (6.0, -.5)], NIGHT, .55)
        p.poly([(5.6, .6), (7.0, -.5), (5.6, -1.6)], NIGHT)


# --- time ------------------------------------------------------------------------------
def cue(q, i, n):
    w = [len(x.replace('*', '')) + 3 for x in LINES[i][0].split('|')]
    return q[i][0] + (q[i][1] - q[i][0]) * sum(w[:n]) / sum(w)


def beat_of(total):
    return total / round(total / .44)


def click(f):
    """(angle of the crank, how far the last click has faded 1..0, number of the click)."""
    b = beat_of(f.total)
    n, u = divmod(f.t, b)
    return -(n + eo(u / .13)) * math.pi / 4, max(0., 1 - u / .30), int(n)


def wobble(f, k, n):
    """The lens gives a small jerk with every click."""
    return 1.3 * k * (1 if n % 2 else -1)


CLERK = dict(x=-39, z=-58, h=33)
HOME = dict(yaw=22, pitch=11, zoom=1.02, at=(1, 33, 0))


def opening(f, dusk=0., back=0., k_msg=1.):
    """The first picture."""
    turn, k, n = click(f)
    L = Lens(**{**HOME, 'yaw': HOME['yaw'] + wobble(f, k, n), 'zoom': HOME['zoom'] + .012 * cl(f.t / 3)})
    f.view(0, 0, 10, 838)
    stage(f, L, dusk=dusk)
    with f.world() as p:
        podium(p, L, floor_tone(0, 0, dusk))
        shade(p, L)
        toy(p, L, turn, .4 + 5.5 * k, 0, 1, t=f.t, jig=1.2 * k)
        handle(p, L, turn)
        wait(p, L, CLERK['x'], CLERK['z'], CLERK['h'], lean=-7 - 3 * k, arms=((24, 62), (-92, -60)), phone=True, shake=.25 * k, t=f.t, knees=.3)
    return L


def draw(f):
    i, t, q = f.i, f.t, f.q
    turn, k, n = click(f)
    jerk = wobble(f, k, n)
    f.view(0, 0, 10, 960 if i == 1 else 838)
    if i == 0:
        gone = ss((t - cue(q, 0, 1) - .55) / .25)
        opening(f, gone)
        if gone > 0:                                                              # the light goes out, one cone stays on him
            f.veil('#120d2a', .30 * gone)
        bubble(f, 'We need to talk.', 285, 150, 1, bob=5 * k * math.sin(t * 60))
    elif i == 1:
        a, b = cue(q, 1, 1), cue(q, 1, 2)
        if t < a - .05:                                                           # the works
            u = cl((t - q[1][0] + .1) / (a - q[1][0]))
            L = Lens(yaw=mix(6, 14, eo(u)) + jerk, pitch=9, zoom=1.32 + .06 * u, at=(-1, 26, -10))
        elif t < b - .05:                                                         # the crank
            u = cl((t - a) / (b - a))
            L = Lens(yaw=44 + jerk, pitch=12, zoom=1.62 + .06 * u, at=(24, 23, -4))
        else:                                                                     # the lid
            u = cl((t - b) / (q[1][1] - b))
            L = Lens(yaw=17 + jerk, pitch=6, zoom=1.75 + .10 * u, at=(0, 49, -16))
        stage(f, L, stress=.10)
        with f.world() as p:
            podium(p, L, floor_tone(.1))
            shade(p, L)
            toy(p, L, turn, .4 + 6.5 * k, 0, 1, t=t, jig=1.6 * k)
            handle(p, L, turn)
        if t >= b - .05:
            say(f, 1, 'STAYS SHUT', 330, 210, NIGHT, delay=b - q[1][0], under=YEL)
    elif i == 2:
        a = cue(q, 2, 1)
        two = t > a - .05
        u = t - (a if two else q[2][0])
        L = Lens(yaw=(10 if two else 26) + jerk, pitch=4, zoom=.79 + .02 * cl(u), at=(13 if two else 16, 67, 10))
        stage(f, L, stress=.55 if two else .30)
        with f.world() as p:
            podium(p, L, floor_tone(.55 if two else .30))
            dark = mix_hex(mix_hex('#f0d7de', RED, .55 if two else .30), '#2a2050', .84)
            shade(p, L, tone=dark, a=1)
            g = eo(u / .22)
            spook(p, L, g * (1 + .10 * math.exp(-u * 5) * math.sin(u * 30)), 'box' if two else 'boss', x0=26, tone=dark, sway=(.5 if two else -.4) * math.sin(t * 5))
            toy(p, L, turn, .4 + 5 * k, 0, 1, t=t, jig=k)
            handle(p, L, turn)
            wait(p, L, -38, -58, 31, lean=-13, arms=((52, 100), (30, 80)), shake=.6, t=t, knees=.8)
        say(f, 2, 'IN TROUBLE?', 262, 190, NIGHT, delay=0) if not two else say(f, 2, 'FIRED?', 270, 230, WHITE_, delay=a - q[2][0] - .04, under=NIGHT)
    elif i == 3:
        braced(f, i, t, turn, k)
    elif i == 4:
        hand_scene(f, i, t)
    elif i in (5, 6):
        proof(f, i, t, turn, k, jerk)
    elif i == 7:
        both(f, i, t, k)
    elif i == 8:
        half = cue(q, 8, 1)
        u = ss((t - q[8][0] - .15) / 1.0)
        open_ = eo((t - q[8][0] - .45) / .55)
        v = ss((t - half + .25) / .7)
        L = Lens(yaw=mix(24, 7, u), pitch=mix(11, 7, u), zoom=mix(mix(1.0, 1.28, u), 1.95, v), at=(mix(mix(4, -4, u), -4.5, v), mix(mix(30, 32, u), 40, v), mix(0, -10, u)))
        stage(f, L, calm=.25 * v)
        with f.world() as p:
            podium(p, L, floor_tone(0, .25 * v))
            shade(p, L)
            toy(p, L, -t * .4, .4, open_, .2 * (1 - open_), t=t, load=note, jig=.5 * math.sin(t * 6))
            handle(p, L, -math.pi * .22, 1 - v, reach=30 * v)
            wait(p, L, mix(-39, -43, v), -58, 32, lean=-10, arms=((52, 100), (30, 80)), shake=.35, t=t, knees=.7)
        say(f, 8, "THAT'S ALL", 300, 220, NIGHT, delay=half - q[8][0] + .25, under=YEL)
    else:
        half = cue(q, 9, 1)
        end = ss((t - f.total + .42) / .22)
        L = Lens(**{**HOME, 'yaw': mix(8, HOME['yaw'], ss((t - half) / .9)) + jerk * end})
        stage(f, L, calm=.55 * ss((t - half + .1) / .4) * (1 - end))
        with f.world() as p:
            podium(p, L, floor_tone(0, .55 * ss((t - half + .1) / .4) * (1 - end)))
            shade(p, L)
            still = -math.pi * .2
            toy(p, L, still, .4 + 5 * end * k, 0, mix(.25, 1, end), t=t, jig=0)
            handle(p, L, turn if end > .5 else still, 1, reach=22 * (1 - end) * ss((t - half - .2) / .4))
            r = ss((t - half) / .3)
            wait(p, L, CLERK['x'], CLERK['z'], CLERK['h'], lean=mix(-6, 2, r) - 9 * end, arms=((mix(24, 8, r), mix(62, 74, r)), (-92, -60)), phone=True, t=t)
        bubble(f, 'We need to talk.', 285, 150, 1)
        bubble(f, "Sure. What's it about?", 512, 122, cl((t - half + .02) / .22) * (1 - end), mine=True)


def braced(f, i, t, turn, k):
    """The spring is in him now, and somebody turns it."""
    u = ss((t - f.q[i][0] + .1) / 1.3)
    f.view(mix(.5, 2.5, u), mix(-8, -5, u), mix(9.8, 11.4, u), 1000)
    L = Lens(yaw=0, pitch=0)
    stage(f, L, stress=.35 + .35 * u, floor=False)
    with f.world() as p:
        for s in (-1, 1):                                                         # everything that might come, as shadows from all sides
            for j, y in enumerate((44, 18, -8)):
                d = 60 - 27 * eo((t - f.q[i][0] - .1 * j) / .5) + 2 * math.sin(t * 6 + j + s)
                q = [(s * d, y), (s * (d + 14), y + 7), (s * 80, y + 9), (s * 80, y - 9), (s * (d + 14), y - 7)]
                p.poly(curve(q, 8), '#2a2050', .85)
                for g in range(4):
                    p.line([(s * (d + 6), y + 5 - g * 3.4), (s * (d - 7), y + 7 - g * 4.6)], '#2a2050', 3.4, .85)

        def ribs(p):
            q = curve([(-.058, .765), (.052, .765), (.074, .70), (.060, .52), (-.056, .52), (-.080, .70)], 7)
            p.poly(q, NIGHT, edge=WHITE_, ew=.012)
            with p.clip(q):
                n, r, y0, y1 = 9, .052, .525, .72 + .02 * math.sin(t * 9)
                for back in (True, False):
                    for j in range(n):
                        a, b = mix(y0, y1, j / n), mix(y0, y1, (j + .5) / n)
                        c = mix(y0, y1, (j + 1) / n)
                        if back:
                            p.line([(r, b), (-r, c)], '#7a2a34', .011)
                        else:
                            p.line([(-r, a), (r, b)], NIGHT, .020)
                            p.line([(-r, a), (r, b)], mix_hex(STEEL, RED, .3 + .6 * k), .013)
                p.disc(0, .742 + .02 * math.sin(t * 9), .030, RED)
                p.disc(-.008, .75 + .02 * math.sin(t * 9), .009, '#ffb7ae')
            with p.at(.105, .62, math.degrees(turn)):                             # its own little crank
                p.line([(0, 0), (0, .055)], NIGHT, .026)
                p.line([(0, 0), (0, .055)], YEL, .015)
                p.disc(0, .06, .016, RED, edge=NIGHT, ew=.006)
                p.disc(0, 0, .016, YEL, edge=NIGHT, ew=.006)
        clerk(p, 0, -106, 146, lean=-3 + 1.5 * k, arms=((70, 138), (112, 74)), knees=.2 + .2 * k, shake=.10 + .12 * k, t=t, chest=ribs)
    say(f, i, 'BRACE', 270, 250, WHITE_, delay=.05, under=NIGHT)


def hand_scene(f, i, t):
    """The laboratory: the back of a hand, two pads, a lamp that may or may not light."""
    u = ss((t - f.q[i][0] + .1) / 2.4)
    half = cue(f.q, i, 1)
    f.view(0, 0, 10 + .5 * u, 1000)
    L = Lens(yaw=mix(3, 13, u), pitch=24, zoom=1.0, at=(0, 12, 0))
    stage(f, L, stress=.12)
    zap = 1 if t > half and int((t - half) * 13) % 3 == 0 and t < half + 1.2 else 0
    with f.world() as p:
        quad(p, L, [(-90, 0, -60), (90, 0, -60), (90, 0, 40), (-90, 0, 40)], '#c9bfe6')
        quad(p, L, [(-90, 0, -60), (90, 0, -60), (90, -7, -60), (-90, -7, -60)], '#8d7fb8')
        # the box of the machine
        for q, c in (([(6, 0, 6), (42, 0, 6), (42, 26, 6), (6, 26, 6)], NIGHT), ([(42, 0, 6), (42, 0, 32), (42, 26, 32), (42, 26, 6)], '#0c0912'), ([(6, 26, 6), (42, 26, 6), (42, 26, 32), (6, 26, 32)], '#3a3350')):
            quad(p, L, q, c)
        a, b, m = L.full(24, 13.5, 6)
        p.disc(a, b, 9.4 * m, YEL if zap else '#4a4160', edge=WHITE_, ew=.8)
        bolt(p, a, b, 7 * m, NIGHT if zap else '#8d7fb8', None)
        # sleeve and hand, seen from above
        w = lambda x, z, y=0.: L(x, y, z)
        quad(p, L, [(-92, 0, -34), (-36, 0, -30), (-36, 0, -4), (-92, 0, 0)], '#3b2f63', .35)
        p.poly([w(-92, -30, 3), w(-37, -27, 3), w(-37, -3, 3), w(-92, 2, 3)], SHIRT)
        p.poly([w(-92, -30, 3), w(-37, -27, 3), w(-37, -22, 3), w(-92, -24, 3)], SHIRTD)
        p.poly([w(-40, -28, 3.4), w(-34, -27.4, 3.4), w(-34, -2.6, 3.4), w(-40, -2, 3.4)], WHITE_)
        palm = [w(x, z, 3) for x, z in curve([(-35, -24), (-18, -28), (-4, -26), (0, -16), (-4, -5), (-20, -4), (-35, -6)], 8)]
        for dx, dy, c in ((1.2, -1.6, '#3b2f63'), (0, 0, None)):
            for x0, z0, x1, z1, x2, z2 in ((-5, -24, 8, -28, 18, -29), (-3, -18, 14, -20, 26, -20), (-3, -12, 13, -11, 25, -10), (-5, -7, 8, -4, 17, -2.4), (-26, -25, -14, -36, -3, -39)):
                j = .5 * math.sin(t * 50) * zap
                line = [w(x0, z0, 3), w(x1, z1 + j, 3), w(x2, z2 + j, 3)]
                line = [(a_ + dx, b_ + dy) for a_, b_ in line]
                p.line(line, c or SKIND, 7.4, .35 if c else 1)
                if not c:
                    p.line([(a_, b_ + .5) for a_, b_ in line], SKIN, 6.0)
            p.poly([(a_ + dx, b_ + dy) for a_, b_ in palm], c or SKIN, .35 if c else 1)
        for x, z in ((-24, -10), (-13, -19)):                                     # pads and wires
            x_, y_, m_ = L.full(x, 4, z)
            wire = curve([(x_, y_), (x_ + 3, y_ + 9), L(-2, 20 if x < -20 else 14, 4), L(8, 10 if x < -20 else 5, 6)], 10, False)
            p.line(wire, NIGHT, 1.7)
            p.line(wire, RED if x < -20 else '#4a78e0', 1.0)
            p.disc(x_, y_, 4.4 * m_, WHITE_, edge=NIGHT, ew=.5, squash=.62)
            p.disc(x_, y_, 2.0 * m_, STEELD, squash=.62)
        if zap:
            for k in range(7):
                a_ = k * .9 + t * 9
                x_, y_, _ = L.full(-18, 4, -14)
                p.line([(x_ + 7 * math.cos(a_), y_ + 4 * math.sin(a_)), (x_ + 10 * math.cos(a_ + .2), y_ + 6 * math.sin(a_ + .2)), (x_ + 15 * math.cos(a_), y_ + 9 * math.sin(a_))], YEL, 1.1)
    say(f, i, f'{int(45 * eo(cl((t - f.q[i][0] + .1) / .8)))} PEOPLE', 330, 250, NIGHT, delay=-.05, under=YEL)


def proof(f, i, t, turn, k, jerk):
    """The same box twice: open with a bolt in plain sight, then shut under a spinning coin."""
    u = cl((t - f.q[i][0] + .1) / (f.q[i][1] - f.q[i][0]))
    if i == 5:
        L = Lens(yaw=mix(20, 27, eo(u)), pitch=10, zoom=mix(.80, .84, u), at=(1, 44, 0))
        stage(f, L, calm=1)
        with f.world() as p:
            podium(p, L, floor_tone(0, 1))
            shade(p, L, tone='#1f6b58', a=.30)
            toy(p, L, 0, 104 + 3 * math.sin(t * 3), 0, 0, t=t, works=True)
            y = 62 + 1.6 * math.sin(t * 4)
            coil(p, L, -4, 46, y, 11.5, 3.2, 2, 'all')
            a, b, m = L.full(-4, y + 12, 2)
            bolt(p, a, b, 15 * m, turn=4 * math.sin(t * 4))
            quadf = [(-BW, BH - 1, -BD), (BW, BH - 1, -BD), (BW, SILL + .4, -BD), (-BW, SILL + .4, -BD)]
            quad(p, L, quadf, '#1d1828')
            for x in (-16, 0, 16):
                quad(p, L, [(x - 5, 39, -BD), (x, 31.5, -BD), (x + 5, 39, -BD), (x, 46.5, -BD)], WHITE_)
            quad(p, L, quadf, None, edge=YEL, ew=.75)
            wait(p, L, -40, -58, 34, lean=1.5, arms=((-76, -20), (-100, -96)), t=t)
        say(f, i, 'YOU KNOW', 300, 230, '#0e3b30', delay=.1, under=WHITE_)
    else:
        L = Lens(yaw=mix(27, 14, eo(u)) + jerk * 1.5, pitch=9, zoom=mix(.86, .98, u ** 2), at=(1, 40, 0))
        red = ss((t - f.q[i][0]) / .35)
        stage(f, L, stress=red, calm=1 - red)
        f.shake(3 * u)
        with f.world() as p:
            podium(p, L, floor_tone(red, 1 - red))
            shade(p, L, tone='#5a0a10', a=.42)
            toy(p, L, turn * 2, .4 + 8 * abs(math.sin(t * 15)) * u, 0, .1, t=t, jig=1.5 * math.sin(t * 40))
            # the coin: bolt on one side, nothing on the other
            a, b, m = L.full(2, 73 + 2.5 * math.sin(t * 3.1), 0)
            c = math.cos(t * 13)
            with p.at(a, b, 8 * math.sin(t * 2), m * 14.5, sx=m * 14.5 * (abs(c) * .97 + .03)):
                p.disc(.10 * (1 if c > 0 else -1), 0, 1.0, YELD, edge=NIGHT, ew=.05)
                p.disc(0, 0, 1.0, YEL, edge=NIGHT, ew=.05)
                p.disc(0, 0, .80, None, edge=YELD, ew=.06)
                if c > 0:
                    bolt(p, 0, 0, .56, NIGHT, None)
            wait(p, L, -39, -58, 34, lean=-12, arms=((58, 112), (40, 88)), knees=.9, shake=1.1, t=t)
        say(f, i, '50 / 50', 300, 270, WHITE_, delay=.15, under=NIGHT)


def both(f, i, t, k):
    """Knowing beside not knowing. The columns on the wall are the stress."""
    q = f.q[i]
    half = cue(f.q, i, 1)
    u = ss((t - q[0] + .1) / 2.0)
    L = Lens(yaw=mix(9, 4, u), pitch=9, zoom=.98, at=(0, 37, 0))
    stage(f, L, stress=.16)
    with f.world() as p:
        lo, hi = 36 * eo((t - half + .05) / .5), 98 * eo((t - q[0] - .15) / .9)
        for x, h, c, d in ((-27, lo, '#4cc79e', MINTD), (27, hi, RED, REDD)):
            quad(p, L, [(x - 16, 27, 50), (x + 16, 27, 50), (x + 16, 27 + h, 50), (x - 16, 27 + h, 50)], c)
            quad(p, L, [(x + 11, 27, 50), (x + 16, 27, 50), (x + 16, 27 + h, 50), (x + 11, 27 + h, 50)], d)
            for m in range(1, 10):
                if m * 10 < h:
                    quad(p, L, [(x - 16, 27 + m * 10, 50), (x - 9, 27 + m * 10, 50), (x - 9, 28 + m * 10, 50), (x - 16, 28 + m * 10, 50)], WHITE_)
        for x in (-27, 27):
            shade(p, L, x, .56, a=.26)
        for x in (-27, 27):
            podium(p, L, floor_tone(.16), 25, 0, x)
        toy(p, L, 0, None, 0, 0, ox=-27, s=.56, t=t)
        s, y = .56, 60 + math.sin(t * 4)
        coil(p, L, -27 - 3, 44 * s, y * s, 11 * s, 2.4, 2, 'all', w=1.5)
        a, b, m = L.full(-30, y * s + 9, 2)
        bolt(p, a, b, 12 * m, turn=4 * math.sin(t * 4))
        quad(p, L, [(-27 - BW * s, (BH - 1) * s, -BD * s), (-27 + BW * s, (BH - 1) * s, -BD * s), (-27 + BW * s, SILL * s, -BD * s), (-27 - BW * s, SILL * s, -BD * s)], '#1d1828', edge=YEL, ew=.5)
        toy(p, L, -t * 3, .4 + 9 * abs(math.sin(t * 14)), 0, .9, ox=27, s=.56, t=t)
        wait(p, L, -44, -44, 30, lean=1, arms=((-76, -30), (-100, -96)), t=t)
        wait(p, L, 7, -44, 30, lean=-13, arms=((58, 112), (40, 88)), knees=.9, shake=1.0, t=t)


def cover(f):
    f.view(0, 0, 10, 1130)
    L = Lens(yaw=22, pitch=11, zoom=1.08, at=(1, 25, 0))
    stage(f, L, stress=0)
    with f.world() as p:
        podium(p, L, floor_tone())
        shade(p, L)
        toy(p, L, -.6, 7, 0, 1, t=.1)
        handle(p, L, -.9)
        wait(p, L, CLERK['x'], CLERK['z'], 36, lean=-10, arms=((24, 62), (-92, -60)), phone=True, knees=.4)
    f.t = 99.
    s = f.s
    for text, y, size, a, b in (('NOW', 385, 230, NIGHT, None), ('YOU WAIT', 645, 262, RED, NIGHT)):
        n = min(size, size * 960 / s.width(text, size))
        if b:
            s.text(text, 548, y + 10, n, col(b)[:3], 1, outline=0, shadow=False)
        s.text(text, 540, y, n, col(a)[:3], 1, outline=0, shadow=False)


# --- sound -------------------------------------------------------------------------------
TUNE = (76, 79, 76, 72, 0, 74, 77, 81, 77, 74, 0, 76, 79, 84, 79, 81, 0, 77, 74, 0, 71, 71, 0, 0)         # it climbs, and never gets home


def sound(m):
    m.score('fire', energy=0., quiet=((m.at(5) - .1, m.at(6) - .1), (m.at(9), m.seconds)))
    b = beat_of(m.seconds)
    n = int(m.seconds / b + .5)
    for k in range(n):                                                            # one click of the crank, one or two notes of the toy
        t0 = k * b
        lab = m.at(4) - .1 < t0 < m.at(6) - .1
        quiet = m.at(8) + .4 < t0 < m.seconds - b * 1.5
        if not lab and not quiet:
            m.fx(m.clank(520 + 60 * (k % 2)), t0, .24, .4)
            m.fx(m.tick(1300), t0 + .05, .4, .4)
            m.fx(m.knock(150), t0 + .06, .40, 0)
        for j in range(2):
            note_ = TUNE[(2 * k + j) % len(TUNE)]
            if note_ and not lab and not (quiet and t0 > m.at(9) + .9):
                m.put(m.music, m.note('box', note_ - (5 if m.at(2) < t0 < m.at(4) else 0), 1.1), t0 + j * b / 2, .20, .2 - .4 * j)
    for k in range(2):                                                            # the phone buzzes on the table
        m.fx(m.alarm(.16, 92), .02 + k * .24, 1.5, -.3)
    m.fx(m.boom(1.8, 40), m.at(0) + (m.q[0][1] - m.q[0][0]) * .72, .8)
    m.fx(m.whoosh(.5, 200, 1800, False), m.at(1) - .15, .4)
    a = [cue(m.q, i, 1) for i in range(len(m.q))]
    m.fx(m.boom(1.4, 60), m.at(2), .7, .3)
    m.fx(m.groan(.8, 150, 90), m.at(2), .5, .3)
    m.fx(m.boom(1.6, 48), a[2] - .05, .9, .3)
    m.fx(m.groan(.8, 120, 70), a[2], .6, .3)
    for k in range(3):
        m.fx(m.heart(), m.at(3) + .05 + k * .62, .9)
    m.fx(m.groan(1.6, 60, 130), m.at(3), .4)
    for k in range(15):
        m.fx(m.tick(700 + 40 * k), m.at(4) + k * .05, .2)
    for k in range(4):
        m.fx(m.alarm(.07, 160 + 40 * k), a[4] + .08 + k * .24, .9, -.2)
        m.fx(m.crack(), a[4] + .08 + k * .24, .07, -.2)
    for k, v in enumerate((72, 79, 84)):
        m.fx(m.bell(1.6, 440 * 2 ** ((v - 69) / 12)), m.at(5) + .1 + k * .09, .26)
    m.fx(m.whoosh(.5, 300, 5000), m.at(6) - .1, .5)
    m.fx(m.boom(2., 38), m.at(6) + .15, .9)
    d = m.q[6][1] - m.q[6][0]
    for k in range(int(d * 4.14)):                                                # the coin
        m.fx(m.ping(93 + (k % 2) * 2, .3), m.at(6) + .1 + k / 4.14, .22 + .02 * k, .1)
    for k in range(int(d * 4.7)):
        m.fx(m.knock(180), m.at(6) + .2 + k / 4.7, .16 + .04 * k)
    m.fx(m.whoosh(.9, 200, 3000), m.at(7) + .1, .4, .4)
    m.fx(m.alarm(.9, 300), m.at(7) + .4, .5, .4)
    m.fx(m.bell(1.2, 523), a[7], .3, -.4)
    m.fx(m.whoosh(.5, 300, 1500), m.at(8) + .4, .35)
    m.fx(m.ping(88, .8), a[8] + .15, .35)
    m.fx(m.ping(83, .9), a[8] + .30, .30)
    m.fx(m.whoosh(.3, 600, 4000), a[9] - .05, .35, .3)
    m.fx(m.ping(79, .5), a[9] + .02, .45, .3)
    m.fx(m.ping(86, .7), a[9] + .12, .40, .3)
