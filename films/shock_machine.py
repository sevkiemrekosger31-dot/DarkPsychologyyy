"""The shock machine of 1961: its panel, the thirty steps behind it, the laboratory and the people in it. Units are feet."""
import functools
import math

import numpy as np

from studio.cut import C, Art, cl, col, eo, mix, ss
from studio.mind import curve, mix_hex, rgb

# Powder-blue enamel outside, dark plum inside, lamps from ice blue to red.
ENAMEL, GRAPE, INK, CREAM, PAPER = '#86aebf', '#2c1a45', '#140c24', '#f4e9d0', '#fbf4e2'
WALNUT, TERRA, CORAL, AMBER, ICE, MINT, PINK = '#6d402c', '#c9694a', '#ff5a45', '#ffb03a', '#8fe6ff', '#9fe0b8', '#ff5fa8'
YOU, COAT, HIM = '#eab03a', '#b4bac6', '#4f9a86'                  # your mustard sweater, the gray coat, the man behind the wall
SKIN, HAIR = '#e8c3a2', '#3a2230'
TREAD, RISE = 3.0, 1.15                                           # one step of the staircase


def tint(c, k):
    """Lighter towards white (k > 1) or darker."""
    return mix_hex(c, '#ffffff', min(1, k - 1)) if k > 1 else tuple(v * k for v in rgb(c))


def heat(n):
    """The colour of lamp n, from 15 volts to 450."""
    u = cl((n - 1) / 29) * 3
    stops = ['#7fe0ff', '#ffd25a', '#ff7a3a', '#ff2f4a']
    k = min(2, int(u))
    return mix_hex(stops[k], stops[k + 1], u - k)


def words(p, text, x, y, h, colour='#1b1226', a=1., font='Anton', align='c', turn=0., fit=None, squeeze=1.):
    """Lettering that belongs to the world: y is the base line, h the font size in feet."""
    c = p.c
    c.save()
    c.translate(x, y)
    c.rotate(math.radians(turn))
    c.scale(squeeze, -1)
    c.select_font_face(font)
    c.set_font_size(h)
    w = c.text_extents(text)[4]
    if fit and w * squeeze > fit:
        c.scale(fit / (w * squeeze), fit / (w * squeeze))
    c.new_path()
    c.move_to({'c': -w / 2, 'l': 0, 'r': -w}[align], 0)
    c.set_source_rgba(*col(colour, a))
    c.show_text(text)
    c.restore()


# --- people ---------------------------------------------------------------------------
def bone(ax, ay, tx, ty, l1, l2, bend):
    """Elbow and hand of an arm that reaches for (tx, ty)."""
    dx, dy = tx - ax, ty - ay
    d = math.hypot(dx, dy) or 1e-6
    r = min(d, (l1 + l2) * .995)
    ux, uy = dx / d, dy / d
    k = (l1 * l1 - l2 * l2 + r * r) / (2 * r)
    s = math.sqrt(max(0, l1 * l1 - k * k)) * bend
    return (ax + ux * k - uy * s, ay + uy * k + ux * s), (ax + ux * r, ay + uy * r)


def man(p, x, y, h=5.8, top=YOU, legs='#3b3552', skin=SKIN, hair=HAIR, face=1, step=0., lean=0., sit=False, near=None, far=None, wear='sweater', tie=None,
        a=1., glasses=False, bald=False, long=False, hat=None, bend=(-1, -1), nod=0., grow=1., shadow=True):
    """A faceless person in hard light and shadow. near and far are the points in the world that the hands reach for (None: they hang).

    wear: sweater, shirt, coat (long, buttoned), suit, dress, scrubs.
    """
    if h <= 0 or a <= 0:
        return
    turn = math.radians(-lean * face)                             # a positive lean goes forward
    up = -.20 if sit else 0.

    def local(q):
        dx, dy = q[0] - x, q[1] - y
        return ((dx * math.cos(turn) + dy * math.sin(turn)) / (h * face), (-dx * math.sin(turn) + dy * math.cos(turn)) / h)
    lit, dim, deep = tint(top, 1.10), tint(top, .74), tint(top, .50)
    if shadow and not sit:
        p.disc(x, y + .02, h * .19, '#000000', .28 * a, squash=.16)
    with p.at(x, y, -lean * face, h, sx=h * face):
        neck, sx, sy = .835 + up, .0, .775 + up

        def arm(target, tone, edge, b, off):
            e, w = bone(sx + off, sy, *(target or (sx + off + .05, sy - .31)), .165, .155, b)
            p.line([(sx + off, sy), e, w], edge, .088, a)
            p.line([(sx + off, sy), e, w], tone, .072, a)
            an = math.atan2(w[1] - e[1], w[0] - e[0])
            p.disc(w[0] + .018 * math.cos(an), w[1] + .018 * math.sin(an), .031, skin, a)
            if wear in ('coat', 'suit', 'shirt'):
                p.line([(w[0] - .014 * math.cos(an), w[1] - .014 * math.sin(an)), w], PAPER, .06, a)
        arm(local(far) if far else None, dim, deep, bend[1], -.05)
        for s_ in (-1, 1):                                         # legs, the far one first
            tone = tint(legs, .70) if s_ < 0 else legs
            if wear == 'dress':
                tone = tint(skin, .8) if s_ < 0 else skin
            if sit:
                p.line([(0, .295), (.225, .30)], tone, .105, a)
                p.poly([(.18, .30), (.275, .33), (.27, .03), (.205, .03)], tone, a)
                p.line([(.225, .022), (.31, .022)], '#120b1c', .046, a)
            else:
                k = s_ * (.040 + .17 * step)
                knee = (k * .55 + .03 * abs(step), .255)
                foot = (k, .045 + .06 * max(0, -s_ * step))
                w0 = .10 if wear != 'dress' else .055
                p.line([(s_ * .024, .47), knee], tone, w0, a)
                p.line([knee, foot], tone, w0 * .78, a)
                p.line([(foot[0] - .01, foot[1] - .02), (foot[0] + .068, foot[1] - .02)], '#120b1c', .046, a)
        hem, flare = .43 + up, .098
        if wear == 'coat':
            hem, flare = .255 + up * .55, .135
        if wear == 'dress':
            hem, flare = .29 + up * .55, .155
        wide = .112 * grow
        body = curve([(-.07, .825 + up), (.06, .825 + up), (wide * .98, .775 + up), (wide, .66 + up), (.088 * grow, .55 + up), (flare, hem), (-flare, hem), (-.09 * grow, .55 + up), (-wide * 1.02, .67 + up), (-wide * .98, .775 + up)], 6)
        p.poly(body, p.shade(-.14, 0, .14, 0, [(0, dim), (.44, dim), (.50, lit), (1, top)]), a)
        if wear in ('coat', 'suit', 'shirt'):
            p.poly([(.0, .828 + up), (.066, .824 + up), (.058, .64 + up)], PAPER, a)
            if tie:
                p.poly([(.034, .818 + up), (.056, .818 + up), (.066, .70 + up), (.052, .665 + up), (.040, .70 + up)], tie, a)
        if wear in ('coat', 'suit'):
            p.line([(-.004, .828 + up), (.056, .62 + up), (.052, hem + .012)], deep, .012, a)
            p.poly([(-.02, .826 + up), (.0, .828 + up), (.05, .68 + up), (.02, .72 + up)], deep, .55 * a)
            for k in range(3 if wear == 'coat' else 1):
                p.disc(.030, .60 + up - .075 * k, .0085, deep, a)
        if wear == 'coat':
            p.box(-.055, .665 + up, .008, .735 + up, None, a, edge=deep, ew=.008)
            p.line([(-.03, .72 + up), (-.03, .765 + up)], '#27507a', .012, a)
        if wear == 'sweater':
            p.line([(-.02, .826 + up), (.034, .775 + up), (.066, .822 + up)], PAPER, .024, a)
            p.line([(-flare * .98, hem + .02), (flare * .98, hem + .02)], deep, .022, .7 * a)
        if wear == 'shirt':
            for d in (-.045, .075):
                p.line([(d * .8, .82 + up), (d, .47 + up)], '#5a3a2c', .018, a)
        if wear == 'scrubs':
            p.line([(-.02, .828 + up), (.03, .765 + up), (.062, .824 + up)], tint(skin, .9), .022, a)
        nx, ny = .012, neck
        p.line([(nx, ny - .02), (nx + .004, ny + .03)], tint(skin, .78), .058, a)
        with p.at(nx, ny + .02, -nod):
            p.disc(.012, .062, .063, p.shade(-.05, 0, .06, 0, [(0, tint(skin, .70)), (.44, tint(skin, .74)), (.52, skin), (1, tint(skin, 1.12))]), a, squash=1.16)
            if long:
                p.poly(curve([(-.058, .075), (-.05, .125), (.02, .147), (.075, .11), (.055, .098), (.0, .105), (-.024, .05), (-.03, -.05), (-.095, -.045), (-.085, .03)], 7), hair, a)
            elif bald:
                p.poly(curve([(-.055, .085), (-.034, .078), (-.03, .04), (-.05, .032), (-.062, .055)], 6), hair, a)
            else:
                p.poly(curve([(-.058, .045), (-.062, .10), (-.02, .145), (.05, .140), (.079, .108), (.06, .098), (.005, .104), (-.022, .072), (-.026, .034)], 7), hair, a)
            p.disc(-.014, .056, .014, tint(skin, .80), a)
            if glasses:
                p.line([(-.012, .070), (.078, .070)], '#17101f', .009, a)
                p.disc(.056, .068, .022, '#cfeeff', .92 * a, edge='#17101f', ew=.009)
            if hat == 'fedora':
                p.poly(curve([(-.066, .10), (-.058, .175), (-.01, .195), (.035, .183), (.072, .19), (.086, .10)], 6), tint(top, .55), a)
                p.line([(-.108, .098), (.128, .094)], tint(top, .55), .022, a)
            if hat == 'nurse':
                p.poly([(-.055, .118), (.05, .143), (.045, .185), (-.06, .165)], '#ffffff', a)
                p.line([(-.054, .132), (.049, .157)], '#d0485a', .010, a)
            if hat == 'pilot':
                p.poly([(-.066, .10), (-.075, .165), (.075, .18), (.08, .10)], '#1c2a4a', a)
                p.line([(.04, .098), (.112, .085)], '#0c1426', .018, a)
                p.disc(.05, .14, .013, '#ffd25a', a)
        arm(local(near) if near else None, top, deep, bend[0], .02)


def palm(p, x, y, turn=0., s=1., pose='press', sleeve=YOU, skin=SKIN, flip=1, arm=14.):
    """A large hand; the finger tip (pose press) or the middle of the palm lies on (x, y). The arm leaves along the turned negative x axis."""
    dark, edge = tint(skin, .80), tint(skin, .62)
    with p.at(x, y, turn, s, sx=s):
        p.c.scale(1, flip)
        if pose == 'press':
            p.c.translate(-2.55, -.32)
        p.line([(-1.9, 0), (-arm, -.3)], tint(sleeve, .62), 2.0)
        p.line([(-1.9, .12), (-arm, -.18)], sleeve, 1.72)
        p.box(-2.3, -.98, -1.62, 1.02, tint(sleeve, .82), edge=tint(sleeve, .55), ew=.06, r=.2)
        if pose == 'press':
            p.poly(curve([(-1.7, .72), (-.5, .98), (.55, .80), (.72, .1), (.5, -.75), (-.6, -.92), (-1.7, -.66)], 8), skin, edge=edge, ew=.05)
            for k in range(3):                                     # fingers that are curled in
                yy = .02 - .36 * k
                p.line([(.35, yy), (1.12 - .13 * k, yy - .03), (.95 - .13 * k, yy - .26)], edge, .45)
                p.line([(.35, yy), (1.12 - .13 * k, yy - .03), (.95 - .13 * k, yy - .26)], skin if k else tint(skin, .95), .37)
            p.line([(.25, .50), (1.35, .56), (2.36, .34)], edge, .50)
            p.line([(.25, .50), (1.35, .56), (2.36, .34)], skin, .42)
            p.line([(2.22, .47), (2.42, .42)], '#fbe6d8', .14)
            p.line([(-.9, -.62), (.1, -.95), (.86, -.82)], edge, .46)
            p.line([(-.9, -.62), (.1, -.95), (.86, -.82)], dark, .38)
        elif pose == 'open':
            p.poly(curve([(-1.7, .66), (-.4, 1.02), (.62, .95), (.78, 0), (.6, -.95), (-.5, -.98), (-1.7, -.6)], 8), skin, edge=edge, ew=.05)
            for k, (yy, n, t) in enumerate(((.76, 1.62, 9), (.26, 1.86, 3), (-.26, 1.74, -3), (-.74, 1.36, -10))):
                q = (.5 + n * math.cos(math.radians(t)), yy + n * math.sin(math.radians(t)))
                p.line([(.45, yy), q], edge, .50)
                p.line([(.45, yy), q], skin, .42)
            p.line([(-.7, .75), (.1, 1.55), (.62, 1.92)], edge, .52)
            p.line([(-.7, .75), (.1, 1.55), (.62, 1.92)], skin, .44)
            p.line(curve([(-.9, .1), (-.2, .35), (.45, .3)], 6, False), edge, .05, .7)
            p.line(curve([(-.9, -.35), (-.1, -.15), (.5, -.35)], 6, False), edge, .05, .7)
        elif pose == 'hold':                                       # a card or a pen between thumb and fingers
            p.poly(curve([(-1.7, .66), (-.5, .92), (.35, .75), (.4, -.6), (-.5, -.9), (-1.7, -.6)], 8), skin, edge=edge, ew=.05)
            for k in range(4):
                yy = .62 - .40 * k
                p.line([(.1, yy), (.92 - .08 * k, yy - .02), (.72, yy - .16)], edge, .46)
                p.line([(.1, yy), (.92 - .08 * k, yy - .02), (.72, yy - .16)], skin, .38)
            p.line([(-.8, .55), (.05, 1.1), (.85, .95)], edge, .50)
            p.line([(-.8, .55), (.05, 1.1), (.85, .95)], tint(skin, 1.08), .42)


# --- the switches ------------------------------------------------------------------------
def lamp(p, x, y, r, colour, on=1.):
    """A pilot light with a chrome ring."""
    if on > 0:
        p.lamp(x, y, r * 5.2, colour, .50 * on)
    p.disc(x, y, r * 1.32, '#d5dde4', edge='#4c5a66', ew=r * .14)
    p.disc(x, y, r, mix_hex(tint(colour, .26), colour, cl(on)), edge='#2a2030', ew=r * .10)
    p.disc(x - r * .30, y + r * .34, r * .26, '#ffffff', .35 + .5 * cl(on))


def toggle(p, x, y, s=1., on=0., plate=True):
    """A bat-handle lever switch on a round nut. on 0..1: down or up."""
    if plate:
        p.box(x - .72 * s, y - 1.25 * s, x + .72 * s, y + 1.25 * s, '#e9e2cf', edge='#6a7f8a', ew=.05 * s, r=.10 * s)
        for q in (-1, 1):
            p.disc(x, y + q * 1.02 * s, .085 * s, '#97a4ad', edge='#4c5a66', ew=.02 * s)
    p.disc(x, y, .44 * s, p.shade(x - .4 * s, y + .4 * s, x + .4 * s, y - .4 * s, [(0, '#f7fbff'), (1, '#74828e')]), edge='#3e4a54', ew=.05 * s)
    p.disc(x, y, .25 * s, '#2a2f38')
    u = mix(-1, 1, on)
    tip = (x + .05 * s, y + u * .86 * s)
    for w, tone in ((.30, '#39434d'), (.23, '#c3ced8')):
        p.line([(x, y), tip], tone, w * s)
    p.disc(*tip, .20 * s, p.shade(tip[0] - .2 * s, tip[1] + .2 * s, tip[0] + .2 * s, tip[1] - .2 * s, [(0, '#ffffff'), (1, '#8c9aa6')]), edge='#39434d', ew=.03 * s)


LABELS = [(1, 4, 'SLIGHT SHOCK'), (5, 8, 'MODERATE SHOCK'), (9, 12, 'STRONG SHOCK'), (13, 16, 'VERY STRONG SHOCK'), (17, 20, 'INTENSE SHOCK'),
          (21, 24, 'EXTREME INTENSITY SHOCK'), (25, 28, 'DANGER: SEVERE SHOCK'), (29, 30, 'X X X')]


def bank(p, lit, first=1, last=30, y=0., press=None, flick=0.):
    """The row of switches from the front: switch n stands at x = 3n. lit: how many are on; press: the one moving now, 0..1."""
    for n in range(first, last + 1):
        x = 3. * n
        on = cl(lit - n + 1) if press is None or n != press[0] else press[1]
        lamp(p, x, y + 2.3, .42, heat(n), on * (1 - .25 * flick * (math.sin(n * 7 + flick * 40) > .3)))
        toggle(p, x, y, 1., on if press is None or n != press[0] else press[1])
        p.box(x - .95, y - 2.35, x + .95, y - 1.55, '#201633', r=.08)
        words(p, str(15 * n), x, y - 2.18, .66, '#fff3d4')
    for a, b, text in LABELS:
        if b < first or a > last:
            continue
        x0, x1 = 3 * a - 1.2, 3 * b + 1.2
        hot = a >= 25
        p.line([(x0, y - 2.7), (x0, y - 3.0), (x1, y - 3.0), (x1, y - 2.7)], '#201633' if not hot else '#a81f34', .09, round_=False)
        words(p, text, (x0 + x1) / 2, y - 4.05, .80 if a < 29 else 1.15, '#201633' if not hot else '#b81f36', fit=(x1 - x0) * .98)


def meter(p, x, y, r, value, colour='#b81f36', label='VOLTS'):
    """A round needle instrument, value 0..1."""
    p.disc(x, y, r * 1.12, '#c4d0d8', edge='#3e4a54', ew=r * .05)
    p.disc(x, y, r, PAPER, edge='#201633', ew=r * .03)
    for k in range(31):
        t = math.radians(215 - 250 * k / 30)
        u, v = math.cos(t), math.sin(t)
        major = k % 5 == 0
        p.line([(x + u * r * (.72 if major else .80), y + v * r * (.72 if major else .80)), (x + u * r * .90, y + v * r * .90)], '#201633' if k < 25 else '#b81f36', r * (.035 if major else .018))
        if major:
            words(p, str(15 * k), x + u * r * .56, y + v * r * .56 - r * .05, r * .15, '#201633')
    words(p, label, x, y - r * .52, r * .19, '#201633')
    t = math.radians(215 - 250 * cl(value, -.02, 1.03))
    p.line([(x - math.cos(t) * r * .16, y - math.sin(t) * r * .16), (x + math.cos(t) * r * .80, y + math.sin(t) * r * .80)], colour, r * .045)
    p.disc(x, y, r * .09, '#201633')


@functools.lru_cache(None)
def enamel():
    """The front plate: hammered powder-blue metal with rivets."""
    def paint(p):
        p.box(0, 0, 112, 64, p.shade(0, 64, 0, 0, [(0, '#a9c8d3'), (.5, '#86aebf'), (1, '#557c8e')]))
        r = np.random.default_rng(6)
        for _ in range(260):
            x, y = r.random() * 112, r.random() * 64
            p.line([(x, y), (x + 1 + 3 * r.random(), y + .02)], '#ffffff' if r.random() < .5 else '#4c7285', .04, .16)
        p.box(.6, .6, 111.4, 63.4, None, edge='#4c7285', ew=.30, r=1.)
        p.box(1.0, 1.0, 111.0, 63.0, None, edge='#cfe3ea', ew=.10, r=1.)
        for x in np.arange(2, 111, 6):
            for y in (2, 62):
                p.disc(x, y, .34, '#cfdde4', edge='#4c7285', ew=.08)
    return Art(0, 0, 112, 64, 18, paint, grain=.07, seed=3)


def front(f, lit=0., dx=0., dy=0., a=1., press=None, flick=0., needle=None, shadow=True, name=True):
    """The whole panel in place: it covers the inside, and switch n lies in front of step n."""
    if shadow and (dx or dy):
        with f.world() as p:
            p.box(-12 + dx, -16 + dy, 101 + dx, 49 + dy, '#000000', .35, r=1)
    f.art(enamel(), -10 + dx, -14 + dy, a=a)
    with f.world() as p:
        p.c.save()
        p.c.translate(dx - 1.5, dy)
        z0, z1 = (f.cx - 1000 / f.z - dx) / 3, (f.cx + 1000 / f.z - dx) / 3
        bank(p, lit, max(1, int(z0)), min(30, int(z1) + 2), 6., press, flick)
        if not name:
            p.c.restore()
            return
        meter(p, 84, 31, 9, (lit if needle is None else needle) / 30)
        p.box(2, 23, 46, 39, '#201633', edge='#cfdde4', ew=.25, r=.6)
        words(p, 'SHOCK', 24, 31.8, 6.6, '#fff3d4', fit=40)
        words(p, 'GENERATOR', 24, 25.2, 5.6, '#ff8a6a', fit=40)
        for k in range(8):                                         # cooling slots
            p.box(51 + k * 2.6, 23, 52.4 + k * 2.6, 39, '#33505e', r=.6)
        p.c.restore()


# --- inside: thirty steps -------------------------------------------------------------------
def tread(n):
    """Left end and height of step n (0 is the floor)."""
    return (n - 1) * TREAD, n * RISE


def on_step(n):
    """Where a person stands on step n; fractions glide in small hops."""
    k = math.floor(n)
    u = n - k
    return (n - .5) * TREAD, (k + ss(cl(u * 1.6 - .1))) * RISE


def cog(p, x, y, r, turn, tone='#8a5a9a', teeth=16, dark='#1d1030'):
    with p.at(x, y, turn):
        pts = []
        for k in range(teeth):
            for d, q in ((-.30, .90), (-.17, 1.08), (.17, 1.08), (.30, .90)):
                t = 2 * math.pi * (k + d) / teeth
                pts.append((r * q * math.cos(t), r * q * math.sin(t)))
        p.poly(pts, tone, edge=dark, ew=r * .04)
        p.disc(0, 0, r * .66, dark, .75)
        for k in range(5):
            with p.at(0, 0, 72 * k):
                p.poly([(r * .14, -r * .10), (r * .72, -r * .06), (r * .72, r * .06), (r * .14, r * .10)], tone)
        p.disc(0, 0, r * .22, tone, edge=dark, ew=r * .05)


def tube(p, x, y, s, glow=1., tone=AMBER):
    """A radio tube."""
    p.lamp(x, y + 1.1 * s, 2.2 * s, tone, .42 * glow)
    p.box(x - .36 * s, y, x + .36 * s, y + .42 * s, '#120a1c', edge='#6a4a80', ew=.04 * s)
    p.poly(curve([(x - .40 * s, y + .42 * s), (x - .44 * s, y + 1.4 * s), (x - .2 * s, y + 1.95 * s), (x + .2 * s, y + 1.95 * s), (x + .44 * s, y + 1.4 * s), (x + .40 * s, y + .42 * s)], 6), '#cfe6ff', .16, edge='#cfe6ff', ew=.03 * s)
    p.box(x - .20 * s, y + .55 * s, x + .20 * s, y + 1.35 * s, mix_hex('#3a2a3a', tone, .3 + .7 * glow))
    p.line([(x - .08 * s, y + .6 * s), (x + .08 * s, y + 1.3 * s)], '#fff3cf', .05 * s, glow)


@functools.lru_cache(None)
def shaft():
    """The dark inside of the machine, behind the stairs."""
    def paint(p):
        p.box(-10, -14, 102, 52, p.shade(0, 52, 0, -14, [(0, '#3d1f4f'), (.45, '#2a1844'), (1, '#120a20')]))
        r = np.random.default_rng(9)
        for x in range(-8, 102, 11):                               # frames
            p.box(x, -14, x + 1.0, 52, '#1c1030')
            p.line([(x + .1, -14), (x + .1, 52)], '#6a4488', .10, .8)
            for y in range(-12, 52, 4):
                p.disc(x + .5, y, .16, '#0d0716')
        for k in range(26):                                        # looms of cable
            y = 12 + 38 * r.random()
            x = -10 + 90 * r.random()
            n = 8 + 26 * r.random()
            tone = ('#c0563f', '#d89a3a', '#4a8fa8', '#7a5a9a')[k % 4]
            p.line(curve([(x, y), (x + n * .3, y - 1.4 - r.random()), (x + n * .7, y + .8), (x + n, y - .5)], 8, False), tint(tone, .55), .26)
            p.line(curve([(x, y + .05), (x + n * .3, y - 1.35), (x + n * .7, y + .85), (x + n, y - .45)], 8, False), tone, .09, .7)
        for n in range(1, 31):                                     # a painted number over every step
            x, y = tread(n)
            words(p, str(15 * n), x + 1.5, y + 12.3, 1.55, mix_hex('#4a2f66', heat(n), .42), .9, fit=2.7)
        for x, y, q in ((4, 38, 7), (18, 44, 5), (33, 40, 8.5), (52, 46, 5), (96, 4, 9), (84, -6, 6), (66, -8, 5)):
            cog(p, x, y, q, 13 * q, '#35204e', 18, '#160c26')
        for _ in range(50):
            p.lamp(-10 + 112 * r.random(), -14 + 66 * r.random(), .5 + 1.2 * r.random(), (1, .7, .4), .12)
    return Art(-10, -14, 102, 52, 20, paint, grain=.06, seed=5)


def works(p, t, x0, x1):
    """What turns under the stairs."""
    for k in range(int(x0 // 9) - 1, int(x1 // 9) + 2):
        x = k * 9 + 4.5
        if not -9 < x < 100:
            continue
        top = cl(x / TREAD, 0, 30) * RISE
        q = min(3.4, 1.4 + top * .085)
        cog(p, x, top - 3.4 - q, q, t * 26 * (-1) ** k + 11 * k, '#7d4f92', 15)
        if top > 9:
            cog(p, x + 4.4, top - 9.5 - q * .4, q * .8, -t * 32 * (-1) ** k, '#a8623f', 12)
            tube(p, x - 3.0, top - 11.5, 1.5, .6 + .4 * math.sin(t * 3 + k * 2))


def stairs(f, lit=0., door=None, people=True, gears=True, dim=1., levers=True):
    """The staircase itself. lit: how far the lamps are on. door 0..1: light in the exit at step ten (None: no door)."""
    x0, x1 = f.cx - 1010 / f.z, f.cx + 1010 / f.z
    a, b = max(1, int(x0 / TREAD) - 1), min(30, int(x1 / TREAD) + 2)
    with f.world() as p:
        if gears:
            works(p, f.t, x0, x1)
        if door is not None:
            exit_door(p, 10, door)
        for n in range(a, b + 1):
            x, y = tread(n)
            on, tone = cl(lit - n + 1), heat(n)
            p.poly([(x, y), (x + TREAD, y), (x + TREAD, y - 1.9), (x, y - 1.9 - RISE)], p.shade(0, y, 0, y - 3, [(0, '#5a3a74'), (1, '#241338')]))
            p.box(x, y - .26, x + TREAD + .14, y, mix_hex('#8e78a8', tone, .55 * on), edge='#170c26', ew=.05)
            p.line([(x + .04, y - .28), (x + .04, y - RISE)], '#170c26', .08)
            if levers:                                              # the back of the switch on the wall
                lx, ly = x + TREAD / 2, y + 9.6
                p.box(lx - .62, ly - .8, lx + .62, ly + 1.7, '#1a0f2c', edge=mix_hex('#5a3f78', tone, on), ew=.09, r=.12)
                lamp(p, lx, ly + .95, .30, tone, on * dim)
                p.line([(lx, ly), (lx + .1, ly + (.5 if on > .5 else -.62))], '#c3ced8', .18)
            if on > 0:
                p.poly([(x + TREAD / 2 - .3, y + 8.8), (x + TREAD / 2 + .3, y + 8.8), (x + TREAD, y), (x, y)], tone, .10 * on * dim)
        p.line([(-9, 0), (0, 0)], '#8e78a8', .26, round_=False)
        p.box(-9, -2.2, 0, -.13, '#3a2350')


def exit_door(p, n, k, tone='#7dffb0'):
    """A door in the back wall, standing on step n. k: how much light comes out."""
    x, y = tread(n)
    x += .25
    if k > 0:
        p.lamp(x + 1.25, y + 3.4, 8.5, tone, .55 * k)
    p.box(x - .22, y, x + 2.72, y + 6.9, '#0f1a1c', edge=mix_hex('#3c5a52', tone, k), ew=.16)
    p.box(x, y, x + 2.5, y + 6.65, p.shade(0, y + 6.6, 0, y, [(0, mix_hex('#13201f', '#e6fff0', k)), (1, mix_hex('#0c1514', '#6fe8a4', k))]))
    p.poly([(x, y), (x, y + 6.65), (x + mix(2.5, .75, k), y + 6.65 - .5 * k), (x + mix(2.5, .75, k), y + .5 * k * .6)], mix_hex('#29443d', '#2f7a58', k), edge='#0c1514', ew=.06)
    p.disc(x + mix(2.15, .60, k), y + 3.2, .12, '#ffd25a')
    p.box(x + .15, y + 7.2, x + 2.35, y + 8.2, mix_hex('#13201f', '#1f8a56', k), edge=tone, ew=.05, r=.08)
    words(p, 'EXIT', x + 1.25, y + 7.42, .74, mix_hex('#3c5a52', '#f0fff6', k))


def casing(f, thick=2.4):
    """The cut edges of the metal box around the staircase."""
    with f.world() as p:
        for x0, y0, x1, y1 in ((-12, 50, 104, 50 + thick), (-12, -14 - thick, 104, -14), (-12, -14 - thick, -10, 50 + thick), (102, -14 - thick, 104, 50 + thick)):
            p.box(x0, y0, x1, y1, ENAMEL, edge='#d9edf4', ew=.35)
        for x in range(-10, 104, 4):
            for y in (50, -14 - thick):
                p.line([(x, y), (x + thick, y + thick)], '#4c7285', .22, .8)


def inside(f, cam, lit=0., door=None, tone=1., **k):
    """The cut-open machine from the side. cam: middle x, middle y, pixels per foot."""
    f.view(*cam)
    f.sky([(-60, '#07040d'), (0, '#0d0718'), (60, '#120a20')])
    f.art(shaft(), tone=(tone, tone, tone))
    stairs(f, lit, door, **k)
    casing(f)


# --- the laboratory ------------------------------------------------------------------------------
@functools.lru_cache(None)
def lab():
    """Two rooms with their front wall cut away: a bright one for the teacher, a small one for the learner."""
    def paint(p):
        p.box(-26, -9, 34, 20, p.shade(0, 20, 0, -9, [(0, '#3a2a4e'), (1, '#1a1028')]))
        for x in np.arange(-26, 34, 2.2):                          # bricks of the cut building
            for k, y in enumerate(np.arange(-9, 20, .9)):
                p.box(x + (k % 2) * 1.1, y, x + (k % 2) * 1.1 + 2.0, y + .72, '#4a3560', .35)
        # teacher's room
        p.box(-17, 0, 8, 11.5, p.shade(0, 11.5, 0, 0, [(0, '#cdbb98'), (1, '#e6d6b4')]))
        for x in np.arange(-16, 8, 2):
            p.line([(x, 3.6), (x, 11.5)], '#d8c5a0', .05)
        p.box(-17, 0, 8, 3.5, p.shade(0, 3.5, 0, 0, [(0, '#8a5638'), (1, '#6d402c')]))
        for x in np.arange(-16.4, 8, 1.6):
            p.box(x, .55, x + 1.25, 3.05, None, edge='#54301f', ew=.07)
        p.box(-17, 3.45, 8, 3.75, '#a56c48')
        p.box(-14.6, 4.7, -8.6, 10.2, '#5a3626', edge='#fff6e0', ew=.22)   # window with blinds
        p.box(-14.3, 5.0, -8.9, 9.9, p.shade(0, 10, 0, 5, [(0, '#7fbcd6'), (1, '#c4dccf')]))
        for y in np.arange(5.1, 9.9, .42):
            p.box(-14.3, y, -8.9, y + .16, '#e9dfc6', .92)
        p.box(4.0, 5.2, 6.6, 9.2, '#fbf4e2', edge='#6d402c', ew=.14)       # a chart
        for k in range(6):
            p.line([(4.4, 8.6 - .55 * k), (6.2 - .4 * (k % 3), 8.6 - .55 * k)], '#8a7a9a', .08)
        # learner's room
        p.box(9.4, 0, 21, 11.5, p.shade(0, 11.5, 0, 0, [(0, '#7f9c94'), (1, '#a9c4b6')]))
        for x in np.arange(9.4, 21, 1.9):
            p.line([(x, 0), (x, 11.5)], '#6f8c84', .06)
        for y in np.arange(1.9, 11.5, 1.9):
            p.line([(9.4, y), (21, y)], '#6f8c84', .06)
        for a, b in ((-17, 8), (9.4, 21)):                          # floors
            p.box(a, -1.0, b, 0, '#b95c40')
            for k, x in enumerate(np.arange(a, b, 1.5)):
                if k % 2:
                    p.box(x, -1.0, min(b, x + 1.5), 0, '#e08a62')
        for x0, y0, x1, y1 in ((-19, 11.5, 23, 13.0), (-19, -2.4, 23, -1.0), (-19, -2.4, -17, 13.0), (8, -1.0, 9.4, 11.5), (21, -2.4, 23, 13.0)):
            p.box(x0, y0, x1, y1, '#cdbfa6', edge='#fff6e0', ew=.12)
        for x in np.arange(-18.5, 22.5, .9):
            p.line([(x, 11.7), (x + .7, 12.8)], '#a08c72', .07)
            p.line([(x, -2.2), (x + .7, -1.2)], '#a08c72', .07)
        for y in np.arange(-.5, 11, .9):
            p.line([(8.2, y), (9.2, y + .7)], '#a08c72', .07)
    return Art(-26, -9, 34, 20, 40, paint, grain=.045, seed=8)


def saucer(p, x, y=11.5, drop=2.2, on=1., tone=(1, .92, .70), swing=0.):
    """A lamp of the early sixties."""
    a = math.radians(swing)
    lx, ly = x + drop * math.sin(a), y - drop * math.cos(a)
    p.line([(x, y), (lx, ly)], '#2a1c34', .06)
    if on:
        p.lamp(lx, ly - .2, 5.0, tone, .42 * on)
        p.poly([(lx - 1.1, ly - .1), (lx + 1.1, ly - .1), (lx + 3.6, 0), (lx - 3.6, 0)], p.shade(0, ly, 0, 0, [(0, tone, .26 * on), (1, tone, .02)]))
    with p.at(lx, ly, swing):
        p.poly(curve([(-1.25, 0), (-.5, .42), (0, .5), (.5, .42), (1.25, 0), (0, -.12)], 6), CORAL, edge='#8a2f22', ew=.04)
        p.disc(0, -.10, .34, '#fff6d8', squash=.6)


def desk(p, x, y=0., w=6., h=2.45, tone=WALNUT):
    p.box(x - w / 2, y + h - .24, x + w / 2, y + h, tint(tone, 1.18), edge=tint(tone, .5), ew=.04)
    for s in (-1, 1):
        p.poly([(x + s * (w / 2 - .5), y + h - .24), (x + s * (w / 2 - .25), y + h - .24), (x + s * (w / 2 - .12), y), (x + s * (w / 2 - .26), y)], tint(tone, .72))


def seat(p, x, y=0., face=1, tone='#4a3a6a'):
    with p.at(x, y, 0, 1, sx=face):
        p.line([(-.72, 1.55), (.80, 1.62)], tone, .24)
        p.line([(-.76, 1.6), (-1.0, 3.5)], tone, .20)
        for u in (-.58, .62):
            p.line([(u, 1.5), (u * 1.35, 0)], '#c4a070', .11)


def strapped(p, x, y=0., face=-1, shout=0., t=0., loose=False, h=5.6, top=HIM, a=1.):
    """The man in the next room: a wooden chair with straps on the arms."""
    s = face
    p.box(x - .95, y, x + .95, y + 1.55, '#5a3626', edge='#2e1a12', ew=.06)
    p.box(min(x - s * .95, x - s * 1.3), y, max(x - s * .95, x - s * 1.3), y + 4.9, '#6d402c', edge='#2e1a12', ew=.06)
    jerk = .10 * shout * math.sin(t * 31)
    man(p, x + jerk, y + .15, h, top=top, legs='#3a4450', hair='#6a5a50', face=face, sit=True, lean=-6 * shout, near=(x + s * 1.35, y + 2.75), far=(x + s * 1.35, y + 2.6), nod=-10 * shout, wear='suit', tie='#8a3a3a', a=a)
    p.box(min(x + s * .1, x + s * 1.75), y + 2.35, max(x + s * .1, x + s * 1.75), y + 2.62, '#6d402c', edge='#2e1a12', ew=.05)
    if not loose:
        p.line([(x + s * 1.12, y + 2.45), (x + s * 1.12, y + 3.0)], '#c98a4a', .18)
        p.line([(x - .5, y + 3.2), (x + .5, y + 3.05)], '#c98a4a', .16)
    p.line(curve([(x + s * 1.3, y + 2.5), (x + s * 2.0, y + 1.4), (x + s * 2.6, y + 2.2), (x + s * 3.4, y + 1.0)], 8, False), '#201633', .09)


def small_machine(p, x, y, s=1., lit=0., face=1):
    """The real machine on its desk, seen a little from the side: 3 feet long."""
    with p.at(x, y, 0, s, sx=s * face):
        p.box(-1.6, 0, 1.6, 1.3, p.shade(0, 1.3, 0, 0, [(0, '#a9c8d3'), (1, '#6f97a8')]), edge='#33505e', ew=.05, r=.06)
        p.poly([(-1.6, 1.3), (-1.45, 1.55), (1.75, 1.55), (1.6, 1.3)], '#c4dbe3', edge='#33505e', ew=.03)
        p.box(-1.45, .78, -.1, 1.18, '#201633')
        p.disc(1.12, .92, .27, PAPER, edge='#33505e', ew=.04)
        p.line([(1.12, .92), (1.12 - .2 * math.cos(2.8 * lit), .92 + .2 * abs(math.sin(2.8 * lit + .3)))], '#b81f36', .04)
        for n in range(30):
            q = -1.46 + 2.92 * n / 29
            on = lit * 30 > n
            p.disc(q, .52, .042, heat(n + 1) if on else '#3a2a4a')
            p.line([(q, .30), (q, .38 if on else .20)], '#f4f8fb', .035)
        if lit > 0:
            p.lamp(-1.46 + 2.92 * lit, .5, .9, heat(lit * 30), .5)


def scene(f, cam, lit=0., you=True, coat=True, him=1, shout=0., light=1., coat_x=-9.5, you_x=1.0, reach=None, red=0., nod=0., coat_near=None, lampsway=1.5, learner_light=1., table=True):
    """The laboratory with everybody in place. him: 0 nobody, 1 in the chair."""
    f.view(*cam)
    f.sky([(-20, '#120a1c'), (30, '#1c1230')])
    f.art(lab(), tone=(mix(.42, 1, light), mix(.36, 1, light), mix(.52, 1, light)))
    with f.world() as p:
        if him:
            strapped(p, 15.4, 0, -1, shout, f.t)
            p.lamp(15.4, 6, 7, (1, .25, .2) if red > 0 else (.8, 1, .9), (.12 if red == 0 else .55 * red) * learner_light)
        if table:
            desk(p, 4.2, 0, 6.2)
            small_machine(p, 4.6, 2.45, 1.0, lit)
        if you:
            seat(p, you_x, 0, 1)
            man(p, you_x, .1, 5.7, top=YOU, sit=True, near=reach or (3.0, 3.0), far=(2.8, 2.7), nod=nod, lean=2 + 1.2 * math.sin(f.t * 1.3))
        if coat:
            man(p, coat_x, 0, 6.1, top=COAT, legs='#4a4a5a', hair='#5a3a30', wear='coat', tie='#2a2a44', glasses=True, face=1, near=coat_near or (coat_x + 1.35, 3.55), far=(coat_x + 1.2, 3.3), lean=.6 * math.sin(f.t * .9))
            if coat_near is None:
                p.poly([(coat_x + .75, 3.2), (coat_x + 1.75, 3.55), (coat_x + 1.55, 4.65), (coat_x + .6, 4.3)], '#a87444', edge='#54301f', ew=.04)
                p.poly([(coat_x + .85, 3.35), (coat_x + 1.62, 3.62), (coat_x + 1.46, 4.5), (coat_x + .74, 4.22)], PAPER)
        for x in (-5.5, 3.6):
            saucer(p, x, 11.5, 2.0, light, swing=lampsway * math.sin(f.t * 1.1 + x))
