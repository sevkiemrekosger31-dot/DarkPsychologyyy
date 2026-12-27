"""The room that is a machine: concrete walls on screws, hung in a shaft. Units are feet, the floor of the room is y = 0, x = 0 its middle."""
import functools
import math

import numpy as np

from studio.cut import GOLD, RED, WHITE, Art, cl, eo, mix, ss
from studio.mind import curve, figure, mix_hex

YOU, OLD, NEW = '#5b9bd0', '#3b3350', '#8a5a34'                 # your sweater, the first detective, the second one
TOP = 9.                                                          # ceiling


@functools.lru_cache(None)
def concrete(w, h, seed=1, ppf=34):
    """A block of poured concrete with form marks and bolt holes."""
    def paint(p):
        r = np.random.default_rng(seed)
        p.box(0, 0, w, h, p.shade(0, h, w, 0, [(0, '#7c8a88'), (.5, '#66736f'), (1, '#48524f')]))
        for y in np.arange(2.25, h, 2.25):
            p.line([(0, y), (w, y)], '#39423f', .05)
        for x in np.arange(4.5, w, 4.5):
            p.line([(x, 0), (x, h)], '#39423f', .05)
        for x in np.arange(1.1, max(w, 1.2), 2.25):
            for y in np.arange(1.1, max(h, 1.2), 2.25):
                p.disc(min(x, w * .5 if w < 2 else x), y, .09, '#2c3331')
        for _ in range(int(3 * w * h / 10) + 3):                 # stains
            x, y = r.random() * w, r.random() * h
            p.line([(x, y), (x + r.normal() * .1, y - r.random() * 1.6)], '#3a4340', .05 + .1 * r.random(), .35)
    return Art(0, 0, w, h, ppf, paint, grain=.10, seed=seed)


def cog(p, x, y, r, turn, tone='#a8894a', teeth=14, dark='#4a3a1c'):
    with p.at(x, y, turn):
        for t in np.linspace(0, 360, teeth, endpoint=False):
            with p.at(0, 0, t):
                p.poly([(r * .9, -r * .13), (r * 1.13, -r * .08), (r * 1.13, r * .08), (r * .9, r * .13)], tone)
        p.disc(0, 0, r * .95, tone, edge=dark, ew=r * .05)
        p.disc(0, 0, r * .70, dark, .55)
        for t in (0, 60, 120):
            with p.at(0, 0, t):
                p.box(-r * .72, -r * .09, r * .72, r * .09, tone)
        p.disc(0, 0, r * .24, tone, edge=dark, ew=r * .06)


def screw(p, x0, x1, y, r, phase):
    """A horizontal threaded rod."""
    p.box(x0, y - r, x1, y + r, p.shade(0, y + r, 0, y - r, [(0, '#8f98a6'), (.4, '#d6dbe4'), (1, '#4a5260')]))
    step = .42
    n = int((x1 - x0) / step) + 2
    for k in range(n):
        x = x0 + ((k + phase) % n) * step
        if x0 < x < x1 - .2:
            p.line([(x, y - r), (x + .2, y + r)], '#2d333e', .09)


@functools.lru_cache(None)
def hall():
    """The machine hall around the room."""
    def paint(p):
        p.box(-60, -40, 60, 50, p.shade(0, 50, 0, -40, [(0, '#0a1416'), (.45, '#15282b'), (1, '#060c0e')]))
        r = np.random.default_rng(4)
        for x in range(-56, 60, 14):                             # columns and arches
            p.box(x, -40, x + 2.2, 50, '#0d1a1d')
            p.line([(x + .2, -40), (x + .2, 50)], '#254347', .12, .8)
            for y in (-26, -8, 22, 40):
                p.box(x - .5, y, x + 2.7, y + .8, '#12262a')
        for y in (-22, 27):                                       # catwalks
            p.box(-60, y, 60, y + .5, '#1c3437')
            for x in np.arange(-60, 60, 1.6):
                p.line([(x, y + .5), (x, y + 3.2)], '#1c3437', .08)
            p.line([(-60, y + 3.2), (60, y + 3.2)], '#2b4d50', .14)
        for k in range(7):                                        # pipes
            y = 33 + k * 1.7
            p.line([(-60, y), (60, y)], '#1b3033' if k % 2 else '#3b2a1c', .6 + .4 * r.random())
        for x, y, q in ((-41, 6, 7), (-34, -6, 4.4), (43, 2, 8), (35, 14, 4), (48, -12, 5), (-50, 18, 5)):
            cog(p, x, y, q, 9 * q, '#1f3a3d', 18, '#0c181a')
        for _ in range(40):
            x, y = -60 + 120 * r.random(), -40 + 90 * r.random()
            p.lamp(x, y, 1.2 + r.random(), (1, .7, .35), .10)
    return Art(-60, -40, 60, 50, 13, paint, grain=.06)


def chair(p, x, face=1, tone='#2c3038'):
    with p.at(x, 0, 0, 1, sx=face):
        p.line([(-.75, 1.55), (.75, 1.55)], tone, .22)
        p.line([(-.75, 1.55), (-.92, 3.5)], tone, .16)
        p.box(-1.02, 2.5, -.78, 3.6, tone, r=.08)
        for u in (-.7, .7):
            p.line([(u, 1.5), (u * 1.12, 0)], tone, .12)


def table(p, x=0., w=3.6):
    p.box(x - w / 2, 2.35, x + w / 2, 2.6, '#8a8f98', edge='#23262c', ew=.05)
    p.line([(x - w / 2 + .3, 2.35), (x - w / 2 + .3, 0)], '#4a4f58', .16)
    p.line([(x + w / 2 - .3, 2.35), (x + w / 2 - .3, 0)], '#4a4f58', .16)


def lampshade(p, x, on=1., swing=0., tone=(1, .86, .52)):
    """The hanging lamp and its cone of light."""
    a = math.radians(swing)
    lx, ly = x + 2.6 * math.sin(a), TOP - 2.6 * math.cos(a)
    if on > 0:
        half = 4.6
        g = p.shade(lx, ly, lx + 6 * math.sin(a), 0, [(0, tone, .46 * on), (1, tone, .05 * on)])
        p.poly([(lx - .5, ly - .2), (lx + .5, ly - .2), (lx + half + 9 * math.sin(a), 0), (lx - half + 9 * math.sin(a), 0)], g)
        p.lamp(lx, ly - .3, 3.0, tone, .75 * on)
    p.line([(x, TOP), (lx, ly + .4)], '#0c0f12', .07)
    with p.at(lx, ly, swing):
        p.poly([(-.28, .45), (.28, .45), (.85, -.12), (-.85, -.12)], '#1d3a34', edge='#0c1614', ew=.05)
        p.disc(0, -.16, .27, '#fff3cf' if on > .05 else '#5a5648')


def you(p, x, sit=True, face=1, low=0., h=5.6, lean=0., arms=None, **k):
    """low 0..1: how far the head has sunk."""
    arms = arms or ((-58 + 10 * low, -8), (-66 + 10 * low, -14))
    figure(p, x, -.1 if sit else 0, h, top=YOU, legs='#33384a', hair='#3a2418', face=face, sit=sit, lean=lean + 16 * low, arms=arms, **k)


def shell(f, hw=8., turn=0., tone=1., door=None, back=True, ceiling=True):
    """The cut-open room: half width hw, gears turned by `turn`. door 0..1 opens the door in the back wall; None: no door."""
    dim = (tone, tone, tone)
    if back:
        with f.world() as p:
            p.box(-hw, 0, hw, TOP, p.shade(0, TOP, 0, 0, [(0, mix_hex('#0a1210', '#33443f', tone)), (1, mix_hex('#0c1412', '#4a5a52', tone))]))
            for x in np.arange(-math.floor(hw / 3) * 3, hw, 3):   # tiles of the far wall
                p.line([(x, 0), (x, TOP)], '#1c2624', .05, .8)
            for y in (3, 6):
                p.line([(-hw, y), (hw, y)], '#1c2624', .05, .8)
            p.box(-hw, 0, hw, .35, '#1a2220')
            if door is not None:
                p.box(-1.7, 0, 1.7, 7.2, '#0b0f0f')
                if door > 0:
                    p.box(-1.5, 0, 1.5, 7.0, '#ffe6ac', door)
                    p.lamp(0, 3.5, 9, (1, .88, .55), .5 * door)
                w = mix(1.5, .25, door)
                p.box(1.5 - 2 * w, 0, 1.5, 7.0, '#5a6a62', edge='#141a18', ew=.08)
                p.disc(1.5 - 2 * w + .3, 3.4, .13, '#d8c27a')
    slab = concrete(40., 1.3, 3)
    f.art(slab, -20, -1.3, tone=dim)
    if ceiling:
        f.art(slab, -20, TOP, tone=dim)
    wall = concrete(1.6, TOP, 7)
    for s in (-1, 1):
        f.art(wall, (hw if s > 0 else -hw - 1.6), 0, tone=dim)
    with f.world() as p:
        for s in (-1, 1):
            a, b = (hw + 1.6, 21) if s > 0 else (-21, -hw - 1.6)
            for y, r in ((2.1, .36), (6.9, .36)):
                screw(p, a, b, y, r, (turn * .03 * s) % 1 * 3)
                p.box((a if s > 0 else b - .5), y - .9, (a + .5 if s > 0 else b), y + .9, '#3b424e', edge='#14181e', ew=.06)
            p.box(18.4 * s - .7, -1.3, 18.4 * s + .7, TOP + 1.3, '#2a3036', edge='#0e1216', ew=.08)
            cog(p, 18.4 * s, 2.1, 1.5, turn * s)
            cog(p, 18.4 * s, 6.9, 1.5, -turn * s)
            cog(p, 18.4 * s, 4.5, 1.05, turn * 1.43 * s + 13, '#c9a65a', 10)


def scene(f, hw=8., turn=0., light=1., who=1, low=0., swing=None, door=None, tone=(1, .86, .52), stand=False, table_=True, talk=0, paper=None, cup=False, folder=0., second=0.):
    """The whole room with people. who 0: only you, 1: the detective too."""
    f.art(hall(), 0, 4, scale=1., tone=(.95, 1, 1))
    shell(f, hw, turn, .32 + .68 * light, door)
    swing = 2.2 * math.sin(f.t * 1.1) if swing is None else swing
    seat = min(3.0, hw - 1.9)
    with f.world() as p:
        p.disc(0, .02, hw * .92, '#000000', .28, squash=.05)
        chair(p, -seat, 1)
        you(p, -seat, low=low + .02 * math.sin(f.t * 1.7))
        if who:
            if stand:
                figure(p, seat - .2, 0, 6.1, top=OLD, legs='#1c1a26', hair='#16121c', face=-1, coat=False, lean=6 + 1.2 * math.sin(f.t * 2.1),
                       arms=((-20 + 9 * talk * math.sin(f.t * 7), 8), (-70, -40)))
            else:
                chair(p, seat, -1)
                figure(p, seat, -.1, 5.9, top=OLD if not second else NEW, legs='#1c1a26', hair='#16121c' if not second else '#6a5a4a', face=-1, sit=True, lean=2 + 2 * math.sin(f.t * 1.3),
                       arms=((-46 + 12 * talk * math.sin(f.t * 6), -2 + 14 * talk * math.sin(f.t * 6 + 1)), (-58, -10)))
        if table_:
            table(p, 0, min(3.6, 2 * hw - 5.0))
        if folder > 0:
            p.poly([(-.9, 2.62), (.9, 2.62), (.9 + .3 * folder, 2.68 + .5 * folder), (-.6, 2.68 + .5 * folder)], '#c9a24a', edge='#5a451a', ew=.04)
        if paper is not None:
            p.poly([(-1.0, 2.63), (.35, 2.63), (.5, 2.72), (-.85, 2.72)], '#f4efe0')
        if cup:
            p.box(-1.25, 2.6, -.85, 3.05, '#e8e2d2', r=.05)
            for k in range(3):
                u = (f.t * .5 + k / 3) % 1
                p.disc(-1.05 + .12 * math.sin(u * 9 + k), 3.15 + .9 * u, .10 + .14 * u, '#ffffff', .22 * (1 - u))
        lampshade(p, 0, light, swing, tone)
        p.lamp(0, 4, hw * 1.2, tone, .16 * light)
