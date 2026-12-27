"""A tall London house cut open on a foggy night: one brass pipe feeds every lamp. Units are feet, the street is y = 0, the cut faces us.

The camera is one long take: it rides up, down and out through the front wall, and never cuts except to the notebook.
"""
import functools
import math

import cv2
import numpy as np

from studio.cut import C, GOLD, H, RED, W, WHITE, Art, cl, col, eo, mix, over, ss
from studio.mind import curve, mix_hex

ID = 'gaslight-origin'
TOPIC = 'Where the word gaslighting comes from'
KIND = 'inside the trick'
OBJECT = 'a Victorian house with one gas pipe'
TITLE = 'The Lamp That Gave Us the Word Gaslighting'
ABOUT = ('This is the plot of a play, Gas Light by Patrick Hamilton, first staged in 1938. A husband denies what his wife can plainly see. '
         'That the lamp gives him away is our reading of the story, and the house is a simplified drawing. Not every lie or disagreement is gaslighting. '
         'If somebody close to you controls or frightens you, help exists. In the US: National Domestic Violence Hotline, 1-800-799-7233.')
TAGS = ['Gaslighting', 'Dark Psychology', 'Word Origins', 'Manipulation', 'Psychology Facts', 'Theatre History']
SOURCES = [
    ('Gas Light by Patrick Hamilton was first performed on 5 December 1938 in Richmond, London', 'https://en.wikipedia.org/wiki/Gas_Light'),
    ('He searches the flat above for a murdered woman\'s jewels; lighting the gas there dims the lamps in the rest of the building, and she hears his footsteps', 'https://en.wikipedia.org/wiki/Gas_Light'),
    ('What he does in the attic makes the lights dim, he insists that they are not dimming, and that she cannot trust her own perceptions', 'https://www.merriam-webster.com/wordplay/word-of-the-year-2022'),
]
LINES = [
    ("Gaslighting began with a *lamp*|that wouldn't stay *bright.*", None, .30),
    ("It's from a play.|London, *nineteen thirty-eight.*", None, .28),
    ('Each night, her husband *slips out.*|Each night, her light *sinks.*', None, .30),
    ('Upstairs is empty.|Still, she hears *footsteps.*', None, .32),
    ('He swears the light never changed.|It must be *her mind.*', None, .32),
    ('Night after night, she trusts *him* more.|And her own eyes *less.*', None, .36),
    ('Now follow the *pipe.*', None, .46),
    ('One line of gas feeds|*every lamp* in the house.', None, .28),
    ('And up in the attic,|somebody needs *light.*', None, .34),
    ("It's *him.* Hunting|for a dead woman's *jewels.*", None, .30),
    ('His lamp flares.|*Hers drops.*', None, .34),
    ("So the lamp wasn't fooling her.|It was *telling on him.*", None, .34),
    ('She was *right* the whole time.', None, .66),
    ('So write down what you *saw.*|And *when.*', None, .26),
    ('Then tell *one person*|outside the house.', None, .30),
    ('And if anyone swears|that nothing changed, *remember...*', None, .08),
]

XO, XI, PART = 12., 10.6, 6.                                              # outer wall, inner wall, wall of the staircase
KIT, PAR, BED, ATT = (-8.6, .8), (2., 13.), (14.2, 22.2), (23.4, 31.2)     # floor and ceiling of each storey
ROOF = [(-XI, 23.4), (-XI, 25.2), (-9., 31.2), (9., 31.2), (XI, 25.2), (XI, 23.4)]
RISER = -9.2
LAMP = dict(kit=(-4.4, -2.2), par=(-1.6, 9.0), bed=(-2.2, 18.9), att=(-1.2, 27.9))
BRASS, AMBER = '#c8963c', (1, .70, .30)
ROOMS = ('kit', 'par', 'bed', 'att')
SPAN = dict(kit=KIT, par=PAR, bed=BED, att=ATT)
MIRROR = (3.5, 8.75, 1.35, 1.75)


# --- people, plain and faceless ----------------------------------------------------
def limb(p, x, y, a1, a2, tone, skin, w=.052, n=(.155, .145)):
    u, v = math.radians(a1), math.radians(a2)
    ex, ey = x + n[0] * math.cos(u), y + n[0] * math.sin(u)
    hx, hy = ex + n[1] * math.cos(v), ey + n[1] * math.sin(v)
    p.line([(x, y), (ex, ey), (hx, hy)], tone, w)
    p.disc(hx + .014 * math.cos(v), hy + .014 * math.sin(v), .022, skin)
    return hx, hy


def lady(p, x, y, h=5.4, face=1, arms=((-62, -20), (-98, -72)), sit=False, look=0., dress='#d8bf8c', flat=None, bonnet=None, apron=None, lean=0.):
    """A Victorian woman facing right (face=-1: left). look tilts the head up."""
    k = lambda c: flat or c
    dark, deep, skin, hair = k(mix_hex(dress, '#1a120c', .34)), k(mix_hex(dress, '#1a120c', .60)), k('#e6c3a2'), k('#3a2015')
    with p.at(x, y, lean * face, h, sx=h * face):
        d = -.27 if sit else 0.
        limb(p, -.02, .765 + d, *arms[1], deep, skin)
        if sit:
            p.poly(curve([(-.11, .37), (.04, .38), (.22, .35), (.30, .25), (.33, .0), (.10, .0), (-.08, .02), (-.14, .18)], 8), k(dress))
            for q in (.14, .20, .26):
                p.line(curve([(q - .10, .35), (q, .27), (q + .02, .02)], 6, False), dark, .008)
        else:
            p.poly(curve([(-.045, .62), (.05, .62), (.085, .50), (.13, .24), (.17, 0), (-.03, -.004), (-.25, 0), (-.225, .22), (-.19, .40), (-.12, .55)], 8), k(dress))
            for q in (-.16, -.09, -.01, .07, .12):
                p.line(curve([(q * .3, .58), (q * .8, .30), (q * 1.1, .012)], 6, False), dark, .008)
            p.poly(curve([(-.045, .62), (.05, .62), (.095, .44), (.03, .385), (-.07, .40), (-.20, .33), (-.215, .44), (-.13, .56)], 8), dark)
            p.line([(-.245, .02), (.165, .02)], deep, .016)
            if apron:
                p.poly(curve([(0, .62), (.05, .62), (.085, .50), (.12, .20), (.02, .19)], 8), k(apron))
        p.poly(curve([(-.045, .60 + d), (-.068, .70 + d), (-.055, .79 + d), (-.01, .822 + d), (.035, .81 + d), (.074, .735 + d), (.054, .655 + d), (.05, .60 + d)], 8), k(dress))
        p.line([(-.05, .612 + d), (.052, .612 + d)], deep, .018)
        for q in range(4):
            p.disc(.035 + .008 * math.sin(q), .65 + .038 * q + d, .006, deep)
        p.line([(.0, .81 + d), (.008, .85 + d)], skin, .038)
        p.line([(-.018, .822 + d), (.03, .822 + d)], k('#f4ead2'), .022)
        with p.at(.005, .845 + d, look):
            p.disc(.012, .058, .055, skin, squash=1.18)
            p.poly([(.058, .070), (.082, .046), (.060, .040)], skin)
            p.poly(curve([(.056, .095), (.03, .128), (-.02, .128), (-.056, .09), (-.056, .035), (-.028, .012), (-.018, .05), (.012, .088)], 8), hair)
            p.disc(-.062, .098, .034, hair)
            if bonnet:
                p.poly(curve([(.062, .10), (.05, .145), (-.03, .150), (-.085, .09), (-.07, .02), (-.03, .01), (-.01, .07)], 8), k(bonnet))
        return limb(p, .0, .765 + d, *arms[0], dark, skin)


def gentleman(p, x, y, h=6., face=1, arms=((-80, -70), (-100, -96)), step=0., hat='top', flat=None, lean=0., look=0., coat='#1b2322', edge='#8a6a34'):
    k = lambda c: flat or c
    skin, hair, light = k('#d9b08c'), k('#17120f'), None if flat else edge
    with p.at(x, y, lean * face, h, sx=h * face):
        limb(p, -.02, .765, *arms[1], k(mix_hex(coat, '#000000', .3)), skin, .062)
        for s in (-1, 1):
            q = s * (.028 + .15 * step)
            p.line([(s * .02, .50), (q * .6 + .015 * abs(step), .26), (q, .035)], k('#3a3d3a' if s > 0 else '#272a28'), .066)
            p.poly([(q - .03, 0), (q + .075, 0), (q + .07, .022), (q + .028, .05), (q - .03, .05)], k('#0c0a09'))
        body = curve([(-.06, .822), (.045, .822), (.088, .75), (.082, .62), (.088, .48), (.08, .31), (-.03, .29), (-.125, .27), (-.105, .48), (-.078, .62), (-.095, .75)], 8)
        p.poly(body, k(coat), edge=light, ew=.007)
        if not flat:
            p.poly([(.030, .82), (.066, .78), (.072, .69), (.040, .74)], '#e8dcc0')
            p.line([(.052, .79), (.058, .73)], '#7a2a1c', .014)
            p.line(curve([(.075, .64), (.05, .615), (.018, .63)], 6, False), BRASS, .008)
            p.line([(-.01, .60), (.0, .31)], '#0c1110', .008)
        p.line([(.0, .81), (.006, .85)], k('#e8dcc0'), .046)
        with p.at(.005, .845, look):
            p.disc(.012, .054, .054, skin, squash=1.18)
            p.poly([(.058, .068), (.086, .044), (.060, .036)], skin)
            p.poly(curve([(.04, .10), (-.04, .11), (-.052, .05), (-.034, .015), (-.02, .05), (-.008, .02), (.004, .055), (.0, .085)], 8), hair)
            p.line([(.044, .030), (.072, .026)], hair, .017)
            if hat == 'top':
                p.poly([(-.054, .092), (-.062, .235), (.078, .235), (.068, .092)], k('#121716'), edge=light, ew=.007)
                p.line([(-.054, .112), (.069, .112)], k('#6a5428'), .022)
                p.line(curve([(-.105, .098), (-.05, .086), (.07, .086), (.118, .098)], 6, False), k('#121716'), .024)
            elif hat == 'bowler':
                p.poly(curve([(-.060, .092), (-.055, .15), (.008, .182), (.066, .15), (.072, .092)], 8), k('#241d14'), edge=light, ew=.007)
                p.line([(-.09, .092), (.10, .092)], k('#241d14'), .02)
        return limb(p, .0, .765, *arms[0], k(mix_hex(coat, '#3a4442', .35)), skin, .064)


def shadow(p, a, paint):
    p.c.push_group()
    paint()
    p.c.pop_group_to_source()
    p.c.paint_with_alpha(a)


# --- the rooms ---------------------------------------------------------------------
def boards(p, y, x0=-XI, x1=XI):
    p.box(x0, y, x1, y + .22, '#6e4a2a')
    for x in np.arange(x0, x1, 1.7):
        p.line([(x, y), (x, y + .22)], '#2c1a0e', .05)


def paper(p, y0, y1, ground, motif, dot, step=1.5):
    """Printed wallpaper."""
    p.box(-XI, y0, PART, y1, ground)
    for n, y in enumerate(np.arange(y0 + .6, y1 + 1, step * .9)):
        for x in np.arange(-XI + (n % 2) * step / 2, PART + 1, step):
            with p.at(x, y, 0, step * .5):
                p.poly(curve([(0, .85), (.22, .45), (.10, .1), (.42, .12), (.30, -.28), (0, -.62), (-.30, -.28), (-.42, .12), (-.10, .1), (-.22, .45)], 5), motif)
                p.disc(0, -.02, .13, dot)
                p.line([(0, -.6), (0, -.95)], motif, .07)
                p.disc(0, -1.0, .07, dot)


def panels(p, y0, h, tone, dark, x0=-XI, x1=PART, wide=2.2):
    p.box(x0, y0, x1, y0 + h, tone)
    for x in np.arange(x0 + .2, x1 - .4, wide):
        q = min(x + wide - .35, x1 - .15)
        p.box(x, y0 + .5, q, y0 + h - .4, dark, r=.05)
        p.box(x + .14, y0 + .64, q - .14, y0 + h - .54, tone)
        p.line([(x, y0 + .5), (q, y0 + .5)], mix_hex(tone, '#ffffff', .22), .05)
    p.box(x0, y0 + h - .16, x1, y0 + h + .1, mix_hex(tone, '#ffffff', .16))
    p.box(x0, y0, x1, y0 + .34, dark)


def sash(p, x0, y0, x1, y1, frame='#cdbf9c', drape=None):
    p.box(x0 - .22, y0 - .22, x1 + .22, y1 + .3, frame, edge='#3a2f20', ew=.05)
    p.box(x0, y0, x1, y1, p.shade(0, y1, 0, y0, [(0, '#1d4a42'), (.6, '#4f8472'), (1, '#8fb295')]))
    for u in (.5,):
        p.line([(mix(x0, x1, u), y0), (mix(x0, x1, u), y1)], frame, .11)
    for u in (.25, .5, .75):
        p.line([(x0, mix(y0, y1, u)), (x1, mix(y0, y1, u))], frame, .16 if u == .5 else .09)
    if drape:
        for s, x in ((1, x0 - .5), (-1, x1 + .5)):
            pts = curve([(x - s * .2, y1 + .7), (x + s * 1.5, y1 + .7), (x + s * 1.1, mix(y0, y1, .6)), (x + s * .35, mix(y0, y1, .34)), (x + s * .75, y0 - 1.6), (x - s * .35, y0 - 1.6), (x - s * .25, mix(y0, y1, .4))], 8)
            p.poly(pts, drape, edge='#1a0c08', ew=.05)
            with p.clip(pts):
                for q in np.arange(-.3, 1.6, .24):
                    p.line(curve([(x + s * q, y1 + .8), (x + s * (.2 + q * .4), mix(y0, y1, .36)), (x + s * (q * .8 - .2), y0 - 1.7)], 6, False), mix_hex(drape, '#000000', .45), .07)
            p.line([(x - s * .25, mix(y0, y1, .36)), (x + s * .6, mix(y0, y1, .32))], BRASS, .14)
        p.box(x0 - .9, y1 + .6, x1 + .9, y1 + .85, BRASS, r=.1)


def picture(p, x, y, w, h, seed):
    p.box(x - w, y - h, x + w, y + h, BRASS, edge='#3d2a0e', ew=.06, r=.05)
    p.box(x - w + .17, y - h + .17, x + w - .17, y + h - .17, p.shade(0, y + h, 0, y - h, [(0, '#7a9a86'), (.55, '#c9b98a'), (.56, '#3f5a3c'), (1, '#1f3324')]))
    r = np.random.default_rng(seed)
    for a, b in r.random((4, 2)):
        p.disc(x - w * .7 + 1.4 * w * a, y - h * .1 - .1 * b, .14 + .16 * b, '#2c4630')


def mirror(p, x=MIRROR[0], y=MIRROR[1], a=MIRROR[2], b=MIRROR[3]):
    oval = lambda k: [(x + (a + k) * math.cos(u), y + (b + k) * math.sin(u)) for u in np.linspace(0, 2 * math.pi, 60)]
    p.poly(oval(.30), p.shade(x - a, y + b, x + a, y - b, [(0, '#f1cf7c'), (.5, '#a87526'), (1, '#e0b252')]), edge='#3d2a0e', ew=.05)
    for u in np.linspace(0, 2 * math.pi, 34, endpoint=False):
        p.disc(x + (a + .16) * math.cos(u), y + (b + .16) * math.sin(u), .075, '#ffe6a6', edge='#7a5418', ew=.03)
    p.poly(oval(.02), '#3d2a0e')
    p.poly(oval(-.04), p.shade(x - a, y + b, x + a, y - b, [(0, '#5d8a78'), (.45, '#25483e'), (1, '#142a25')]))


def stairs(p, y0, y1):
    """The staircase strip at the right, up to the next floor."""
    p.box(PART, y0, XI, y1 + 1.4, p.shade(PART, 0, XI, 0, [(0, '#54604c'), (1, '#3b4638')]))
    ym = (y0 + y1 + 1.2) / 2
    for (xa, ya, xb, yb), tone, n in (((XI - .5, ym, PART + .5, y1 + 1.2), '#4a3524', 8), ((PART + .5, y0, XI - .5, ym), '#80592f', 8)):
        pts = [(xa, ya)]
        for k in range(n):
            u, v = mix(xa, xb, k / n), mix(xa, xb, (k + 1) / n)
            z = mix(ya, yb, (k + 1) / n)
            pts += [(u, z), (v, z)]
        p.poly(pts + [(xb, yb - .55), (xa, ya - .3 if ya > y0 else ya)], tone, edge='#20140a', ew=.05)
        for k in range(n):
            u, z = mix(xa, xb, (k + .5) / n), mix(ya, yb, (k + 1) / n)
            p.line([(u, z), (u, z + 2.5)], '#2c1c0e', .07)
        p.line([(xa, ya + 3.0), (xb, yb + 2.7)], '#a5722f', .18)
    p.box(XI - 1.1, ym - .25, XI, ym, '#80592f')


def kitchen(p):
    y0, y1 = KIT
    p.box(-XI, y0, PART, y1, '#a59a78')
    r = np.random.default_rng(4)
    for n, y in enumerate(np.arange(y0, y1, .62)):                         # whitewashed brick
        p.line([(-XI, y), (PART, y)], '#857a5a', .04)
        for x in np.arange(-XI + (n % 2) * .7, PART, 1.4):
            p.line([(x, y), (x, y + .62)], '#857a5a', .04)
            if r.random() < .16:
                p.box(x, y, x + 1.4, y + .62, '#7d5a40', .5)
    stairs(p, y0, y1)
    p.box(-XI, y0, XI, y0 + .25, '#6d6a5a')
    for x in np.arange(-XI, XI, 2.1):
        p.line([(x, y0), (x, y0 + .25)], '#2d2c26', .06)
    p.box(.2, y0, 5.2, y0 + 7.8, '#6a4a34', edge='#2c1a10', ew=.06)         # chimney breast with the range
    p.box(.5, y0, 4.9, y0 + 4.0, '#1a1c1c', edge='#050606', ew=.08, r=.1)
    p.box(.3, y0 + 3.9, 5.1, y0 + 4.2, '#2f3332')
    for x in (.8, 3.4):
        p.box(x, y0 + .7, x + 1.2, y0 + 2.9, '#272b2a', edge='#6a6f6a', ew=.05, r=.08)
        p.line([(x + .2, y0 + 1.9), (x + 1.0, y0 + 1.9)], BRASS, .09)
    p.box(2.15, y0 + 1.5, 3.25, y0 + 2.9, '#ff8a2a', r=.1)
    for x in np.arange(2.3, 3.2, .2):
        p.line([(x, y0 + 1.5), (x, y0 + 2.9)], '#160c08', .07)
    p.poly(curve([(1.0, y0 + 4.2), (2.0, y0 + 4.2), (2.1, y0 + 4.9), (1.5, y0 + 5.2), (.9, y0 + 4.9)], 6), '#b8692c', edge='#4a260e', ew=.05)
    p.line([(2.0, y0 + 4.7), (2.4, y0 + 5.0)], '#b8692c', .14)
    p.box(3.2, y0 + 4.2, 4.4, y0 + 5.2, '#8a8f88', edge='#2f3332', ew=.05, r=.1)
    p.line([(-3.6, y0 + 7.5), (-.3, y0 + 7.5)], '#2c2c28', .09)              # copper pans
    for k, x in enumerate((-3.3, -2.5, -1.6, -.7)):
        s = .52 - .05 * k
        p.line([(x, y0 + 7.5), (x, y0 + 6.9)], '#5a3a1a', .08)
        p.disc(x, y0 + 6.9 - s, s, '#c06c30', edge='#4a260e', ew=.05)
        p.disc(x - s * .3, y0 + 6.9 - s * .8, s * .35, '#eea566', .7)
    p.box(-8.3, y0, -4.7, y0 + 3.2, '#5d4124', edge='#20140a', ew=.06)      # dresser
    p.box(-8.1, y0 + 3.2, -4.9, y0 + 7.6, '#43301c', edge='#20140a', ew=.06)
    for q in range(3):
        y = y0 + 3.5 + q * 1.35
        p.box(-8.1, y - .1, -4.9, y, '#7a5630')
        for k in range(4):
            p.disc(-7.65 + k * .78, y + .42, .36, '#dfe3d2', edge='#48705f', ew=.09)
            p.disc(-7.65 + k * .78, y + .42, .15, '#48705f', .5)
    for x in (-7.4, -5.6):
        p.box(x - .7, y0 + .5, x + .7, y0 + 2.6, '#4b341c', edge='#20140a', ew=.05)
        p.disc(x + .5, y0 + 1.6, .09, BRASS)
    p.box(-3.9, y0 + 2.5, -.4, y0 + 2.8, '#a87c4a', edge='#20140a', ew=.05)   # table
    for x in (-3.6, -.8):
        p.line([(x, y0), (x, y0 + 2.5)], '#7a5630', .24)
    p.poly(curve([(-3.4, y0 + 2.8), (-2.5, y0 + 2.8), (-2.6, y0 + 3.3), (-3.0, y0 + 3.45), (-3.35, y0 + 3.25)], 6), '#d8a868')


def parlour(p):
    y0, y1 = PAR
    paper(p, y0 + 3, y1, '#2f6350', '#3f7d64', '#c79a48')
    panels(p, y0, 3.1, '#6b452a', '#3d2414')
    p.box(-XI, y1 - .95, PART, y1 - .8, '#a57c3c')
    p.box(-XI, y1 - .5, PART, y1, '#d8cba6')
    for x in np.arange(-XI + .2, PART, .55):
        p.box(x, y1 - .42, x + .28, y1 - .14, '#a59870')
    sash(p, -7.5, y0 + 3.0, -4.9, y1 - 1.8, drape='#7a2f22')
    picture(p, -2.9, y0 + 8.9, .72, .62, 2)
    picture(p, .25, y0 + 5.9, .72, .95, 5)
    stairs(p, y0, y1)
    x = MIRROR[0]                                                           # fireplace
    p.box(x - 2.2, y0, x + 2.2, y0 + 4.2, '#cfc6ab', edge='#4a4434', ew=.06)
    for s in (-1, 1):
        p.box(x + s * 1.85 - .3, y0 + .4, x + s * 1.85 + .3, y0 + 3.6, '#e5dcc2', edge='#8a8166', ew=.05)
        for q in (-.14, 0, .14):
            p.line([(x + s * 1.85 + q, y0 + .6), (x + s * 1.85 + q, y0 + 3.4)], '#a89e80', .05)
    p.box(x - 1.45, y0, x + 1.45, y0 + 3.1, '#1a120e', edge='#7d5a24', ew=.12)
    p.poly([(x - 1.0, y0 + .5), (x + 1.0, y0 + .5), (x + .8, y0 + 1.1), (x - .8, y0 + 1.1)], '#3a1a0c')
    p.box(x - 2.6, y0 + 4.2, x + 2.6, y0 + 4.55, '#efe7cf', edge='#6a6048', ew=.05)
    p.box(x - 2.4, y0 + 3.95, x + 2.4, y0 + 4.2, '#bdb394')
    mirror(p)
    for s in (-1, 1):
        q = x + s * 2.05
        p.line([(q, y0 + 4.55), (q, y0 + 5.2)], BRASS, .16)
        p.line([(q, y0 + 5.2), (q, y0 + 6.0)], '#f3ead0', .17)
        p.disc(q, y0 + 4.65, .26, BRASS, squash=.5)
    p.box(-8.2, y0 + .02, 1.2, y0 + .20, '#7a2f22')


def chair(p, x, y0):
    """The armchair, facing right."""
    p.poly(curve([(x - 1.35, y0 + .7), (x - 1.75, y0 + 3.2), (x - 1.55, y0 + 4.5), (x - .85, y0 + 4.6), (x - .55, y0 + 3.2), (x - .5, y0 + 1.7), (x + 1.35, y0 + 1.7), (x + 1.4, y0 + .7)], 8), '#8a4a2a', edge='#2c140a', ew=.07)
    p.poly(curve([(x - .8, y0 + 1.1), (x - .7, y0 + 2.45), (x + 1.1, y0 + 2.5), (x + 1.5, y0 + 2.2), (x + 1.25, y0 + 1.0)], 8), '#a35c34', edge='#2c140a', ew=.06)
    for q in range(3):
        for r in range(2):
            p.disc(x - 1.25 + .3 * r + .04 * q, y0 + 2.6 + q * .6, .06, '#e3b565')
    for q in (x - 1.1, x + 1.05):
        p.line([(q, y0 + .75), (q + .05, y0 + .1)], '#2c140a', .18)


def table(p, x, y0):
    p.line([(x, y0 + .3), (x, y0 + 2.5)], '#4a2f18', .30)
    p.line(curve([(x - .8, y0 + .1), (x, y0 + .7), (x + .8, y0 + .1)], 6, False), '#4a2f18', .18)
    p.poly([(x - 1.25, y0 + 2.75), (x + 1.25, y0 + 2.75), (x + 1.4, y0 + 1.75), (x + 1.0, y0 + 1.9), (x + .5, y0 + 1.7), (x, y0 + 1.95), (x - .5, y0 + 1.7), (x - 1.0, y0 + 1.9), (x - 1.4, y0 + 1.75)], '#e4d8b6', edge='#7d7152', ew=.05)
    p.box(x + .2, y0 + 2.75, x + .95, y0 + 2.88, '#5a2f1c')
    p.poly([(x - .75, y0 + 2.75), (x - .35, y0 + 2.75), (x - .28, y0 + 3.1), (x - .82, y0 + 3.1)], '#f3ecd6', edge='#7d7152', ew=.03)


def bedroom(p):
    y0, y1 = BED
    p.box(-XI, y0, PART, y1, '#4f7466')
    for x in np.arange(-XI, PART, .9):
        p.box(x, y0, x + .38, y1, '#5e8576')
        for y in np.arange(y0 + 3 + (int(x * 10) % 2) * .5, y1, 1.0):
            p.disc(x + .19, y, .10, '#cfae72')
    panels(p, y0, 2.2, '#8b8263', '#6a6248', wide=2.7)
    p.box(-XI, y1 - .4, PART, y1, '#cfc29c')
    sash(p, 3.2, y0 + 2.8, 5.0, y1 - 1.0, drape='#8a7a4a')
    picture(p, -6.2, y0 + 5.7, .95, .72, 9)
    p.box(-.6, y0, 2.2, y0 + 6.4, '#5a3820', edge='#20120a', ew=.07)        # wardrobe
    p.poly([(-.8, y0 + 6.4), (2.4, y0 + 6.4), (2.0, y0 + 6.9), (-.4, y0 + 6.9)], '#6e4728', edge='#20120a', ew=.06)
    for x in (-.4, .9):
        p.box(x, y0 + .6, x + 1.1, y0 + 6.0, '#6e4728', edge='#3a2212', ew=.08, r=.1)
        p.disc(x + (1.0 if x < 0 else .1), y0 + 3.3, .09, BRASS)
    stairs(p, y0, y1)
    for x in (-8.2, -2.6):                                                  # brass bed
        h = 4.1 if x < -5 else 3.0
        p.line([(x, y0), (x, y0 + h)], '#e0b050', .17)
        p.disc(x, y0 + h + .12, .2, '#f4d080')
    p.line([(-8.2, y0 + 3.6), (-8.2, y0 + 1.0)], '#a87526', .1)
    p.poly(curve([(-8.1, y0 + .9), (-8.1, y0 + 2.1), (-7.0, y0 + 2.35), (-4.4, y0 + 2.25), (-2.7, y0 + 2.0), (-2.7, y0 + .5), (-5.4, y0 + .45)], 8), '#c9b98e', edge='#5a5038', ew=.05)
    p.poly(curve([(-6.4, y0 + 2.4), (-2.7, y0 + 2.15), (-2.7, y0 + .7), (-4.2, y0 + .9), (-6.2, y0 + .75)], 8), '#9a4a30', edge='#3a160c', ew=.05)
    for q in range(5):
        p.line([(-6.0 + q * .75, y0 + 2.3), (-6.1 + q * .75, y0 + .85)], '#c9793f', .07)
    p.poly(curve([(-8.0, y0 + 2.0), (-7.7, y0 + 2.75), (-6.7, y0 + 2.7), (-6.5, y0 + 2.2)], 6), '#f1ead4', edge='#8a8166', ew=.04)


def attic(p):
    y0, y1 = ATT
    p.poly(ROOF, '#6a563c')
    with p.clip(ROOF):
        for y in np.arange(y0, y1, .85):                                    # roof boards from inside
            p.line([(-XI, y), (XI, y)], '#3d2f1e', .06)
        for x in np.arange(-10, 11, 2.5):
            p.box(x, y0, x + .42, y1, '#7d6340', edge='#2c2014', ew=.05)
        p.box(-XI, y1 - .7, XI, y1 - .3, '#8a6c44', edge='#2c2014', ew=.05)
        for s in (-1, 1):
            p.line([(s * 10.6, 26.0), (s * 6.4, 31.0)], '#8a6c44', .4)
        p.box(5.2, y0, 8.2, y1, '#7a4a36', edge='#2c140c', ew=.06)            # chimney breast
        for n, y in enumerate(np.arange(y0, y1, .5)):
            p.line([(5.2, y), (8.2, y)], '#a8856a', .035)
            for x in np.arange(5.2 + (n % 2) * .5, 8.2, 1.0):
                p.line([(x, y), (x, y + .5)], '#a8856a', .035)
    boards(p, y0)
    p.box(-6.6, y0 + 3.7, -4.6, y0 + 6.1, '#2a4a42', edge='#a58a5a', ew=.16)  # small window
    p.line([(-5.6, y0 + 3.7), (-5.6, y0 + 6.1)], '#a58a5a', .1)
    p.line([(-6.6, y0 + 4.9), (-4.6, y0 + 4.9)], '#a58a5a', .1)
    trunk = lambda x, w, h, c: (p.box(x, y0 + .2, x + w, y0 + h, c, edge='#1f120a', ew=.07, r=.08), p.box(x, y0 + h * .62, x + w, y0 + h * .72, '#1f120a'),
                                [p.box(x + w * q - .1, y0 + .2, x + w * q + .1, y0 + h, '#b0843c') for q in (.2, .8)], p.box(x + w * .5 - .16, y0 + h * .55, x + w * .5 + .16, y0 + h * .8, '#e0b050'))
    trunk(-9.9, 2.6, 2.1, '#6b4528')
    p.box(-9.7, y0 + 2.1, -7.9, y0 + 3.2, '#8a6a44', edge='#1f120a', ew=.06)
    p.line([(-9.7, y0 + 2.65), (-7.9, y0 + 2.65)], '#d8c9a0', .07)
    p.poly(curve([(8.0, y0 + .2), (8.1, y0 + 3.6), (8.8, y0 + 4.6), (9.4, y0 + 3.4), (10.4, y0 + 2.8), (10.4, y0 + .2)], 8), '#c9c0a2', edge='#6d6650', ew=.05)      # a chair under a sheet
    for q in (8.4, 9.0, 9.7):
        p.line(curve([(q, y0 + 3.4), (q + .1, y0 + 1.8), (q - .1, y0 + .3)], 5, False), '#8f8769', .07)
    p.line([(4.2, y0 + .2), (4.2, y0 + 2.4)], '#3a2614', .16)                  # dressmaker's dummy
    p.poly(curve([(3.75, y0 + 2.3), (4.65, y0 + 2.3), (4.5, y0 + 3.1), (4.8, y0 + 4.0), (4.45, y0 + 4.6), (3.95, y0 + 4.6), (3.6, y0 + 4.0), (3.9, y0 + 3.1)], 8), '#b59a6a', edge='#4a3a20', ew=.05)
    p.disc(4.2, y0 + 4.75, .16, '#4a3a20')
    for k, (x, a) in enumerate(((5.6, 12), (6.2, 7))):                        # pictures leaning on the chimney
        with p.at(x, y0 + .2, -a):
            p.box(0, 0, 1.7, 2.3 - k * .4, BRASS, edge='#3d2a0e', ew=.06)
            p.box(.18, .18, 1.52, 2.1 - k * .4, '#2f4636')


PAINT = dict(kit=kitchen, par=parlour, bed=bedroom, att=attic)


def relight(art, lamps, ambient, stairwell=True):
    """Bake light into a drawing: lamps are (x, y, reach, colour, power)."""
    a, p = art.levels[0].astype(np.float32), art.ppf
    h, w = a.shape[:2]
    x0, _, _, y1 = art.box
    yy, xx = np.mgrid[0:h + 8:8, 0:w + 8:8].astype(np.float32)
    wx, wy = x0 + xx / p, y1 - yy / p
    light = np.zeros((*wx.shape, 3), np.float32) + np.float32(ambient[::-1])
    for x, y, reach, c, k in lamps:
        d = ((wx - x) ** 2 + (wy - y) ** 2) / reach ** 2
        g = k / (1 + d) ** 1.6
        if stairwell:
            g = np.where(wx > PART + .2, g * .35, g)
        light += g[..., None] * np.float32(c[::-1])
    a[:, :, :3] *= cv2.resize(light, (light.shape[1] * 8, light.shape[0] * 8), interpolation=cv2.INTER_LINEAR)[:h, :w]
    out = object.__new__(Art)
    out.box, out.ppf = art.box, p
    out.levels = Art._pyramid(np.minimum(np.clip(a, 0, 255), a[:, :, 3:]).astype(np.uint8))
    return out


@functools.lru_cache(None)
def raw_room(n):
    y0, y1 = SPAN[n]
    return Art(-XI, y0, XI, y1, 100 if n == 'par' else 80, PAINT[n], grain=.05, seed=len(n) + ord(n[0]))


@functools.lru_cache(None)
def room(n, lit):
    x, y = LAMP[n]
    fire = dict(kit=(2.7, -6.4, 3.0, (1, .42, .12), .9), par=(MIRROR[0], 3.0, 1.9, (1, .42, .12), .55)).get(n)
    lamps = [fire] if fire else []
    if n in ('par', 'bed'):
        w = (-6.2, 9.0) if n == 'par' else (4.1, 19.4)
        lamps.append((*w, 2.2, (.45, .95, .80), .20))
    if lit:
        lamps += [(x, y + .5, 4.6, (1, .76, .40), 1.45), (x, y + .5, 11., (1, .68, .33), .42)]
    return relight(raw_room(n), lamps, (.150, .215, .205) if not lit else (.22, .225, .17))


@functools.lru_cache(None)
def shell():
    """Everything that was cut through: walls, floors, roof, chimneys, foundation."""
    def bricks(p, x0, y0, x1, y1, tone='#8a4e34', seed=1):
        r = np.random.default_rng(seed)
        p.box(x0, y0, x1, y1, '#c3a883')
        for n, y in enumerate(np.arange(y0, y1, .30)):
            for x in np.arange(x0 - (n % 2) * .35, x1, .70):
                u, v = max(x, x0) + .03, min(x + .67, x1)
                if v > u:
                    p.box(u, y + .03, v, min(y + .28, y1), mix_hex(tone, '#3a2018' if r.random() < .5 else '#b87850', .45 * r.random()))

    def paint(p):
        for s in (-1, 1):                                                   # chimneys
            x = s * 9.6
            bricks(p, x - 1.7, 29, x + 1.7, 34.6, '#6e4130', 5)
            p.box(x - 1.95, 34.3, x + 1.95, 34.8, '#a58c66', edge='#2c2014', ew=.06)
            for q in (-1.1, 0, 1.1):
                p.poly([(x + q - .36, 34.8), (x + q + .36, 34.8), (x + q + .27, 36.4), (x + q - .27, 36.4)], '#a85c38', edge='#3a1a0c', ew=.05)
                p.box(x + q - .36, 36.2, x + q + .36, 36.45, '#c0703f')
        out = [(-12.3, 22.9), (-12.3, 24.2), (-9.9, 32.5), (9.9, 32.5), (12.3, 24.2), (12.3, 22.9)]
        p.c.set_fill_rule(C.FILL_RULE_EVEN_ODD)
        p.poly(out, '#33403f')
        for n, y in enumerate(np.arange(24.2, 32.4, .5)):                     # slates seen from the side
            u = (y - 24.2) / 8.3
            for s in (-1, 1):
                p.line([(s * mix(12.3, 9.9, u), y), (s * (mix(12.3, 9.9, u) - .5), y + .1)], '#5d706c', .10)
        p.poly([(-11.6, 23.4), (-11.6, 24.9), (-9.5, 31.9), (9.5, 31.9), (11.6, 24.9), (11.6, 23.4)], '#8a6a40')
        for x in np.arange(-9, 9.4, 1.5):
            p.box(x, 31.25, x + .45, 31.85, '#c79a5c', edge='#2c2014', ew=.05)
        for s in (-1, 1):
            bricks(p, *((-XO, -10.2, -XI, 23.4) if s < 0 else (XI, -10.2, XO, 23.4)), seed=s + 3)
            p.box(s * 12.45 - .5, 22.7, s * 12.45 + .5, 23.3, '#b8aa84', edge='#3a3222', ew=.05)
        for (a, _), (_, b) in zip((PAR, BED, ATT), (KIT, PAR, BED)):         # floors: boards, joists, plaster
            p.box(-XI, b, XI, a, '#1d140c')
            for x in np.arange(-XI + .5, XI - .3, 1.45):
                p.box(x, b + .14, x + .5, a - .2, '#b98a52', edge='#3a2412', ew=.05)
                for q in (.12, .24, .36):
                    p.line([(x + q, b + .25), (x + q + .03, a - .3)], '#8a6236', .035)
            p.box(-XI, a - .2, XI, a, '#a87340', edge='#3a2412', ew=.04)
            p.box(-XI, b, XI, b + .15, '#e8dfc4')
        p.box(-XO - .6, -10.2, XO + .6, -8.6, '#8f8a74', edge='#2c2a22', ew=.08)
        r = np.random.default_rng(6)
        for a, b, c in r.random((160, 3)):
            p.disc(-12.4 + 24.8 * a, -10.1 + 1.4 * b, .06 + .16 * c, '#6d6854')
        for y0, y1 in (KIT, PAR, BED):
            top = y0 + 7.0 if y0 != 2 else y0 + 7.6
            p.box(PART - .02, top, PART + .3, y1, '#8a7d5c', edge='#3a3222', ew=.05)
            p.box(PART - .22, top - .28, PART + .5, top + .06, '#a87340', edge='#3a2412', ew=.05)   # partition above each doorway
            p.box(PART - .1, y0, PART + .06, top, '#5d3f22')
        rim = '#f0c068'                                                     # the edge of the cut catches the light
        for (y0, y1) in (KIT, PAR, BED):
            p.box(-XI, y0, XI, y1, None, edge=rim, ew=.10)
        p.poly(ROOF, None, edge=rim, ew=.10)
        p.line([(-XO, -10.2), (-XO, 22.9), (-12.3, 22.9), (-12.3, 24.2), (-9.9, 32.5), (9.9, 32.5), (12.3, 24.2), (12.3, 22.9), (XO, 22.9), (XO, -10.2)], rim, .09)
        for y0, y1 in (KIT, PAR, BED):
            punch(p, [(-XI, y0), (XI, y0), (XI, y1), (-XI, y1)])
        punch(p, ROOF)
        for y0, y1 in (KIT, PAR, BED):
            top = y0 + 7.0 if y0 != 2 else y0 + 7.6
            p.box(PART - .02, top, PART + .3, y1, '#8a7d5c', edge='#3a3222', ew=.05)
            p.box(PART - .22, top - .28, PART + .5, top + .06, '#a87340', edge='#3a2412', ew=.05)

    def punch(p, pts):
        p.c.save()
        p.c.set_operator(C.OPERATOR_CLEAR)
        p.path(pts)
        p.c.fill()
        p.c.restore()
    return relight(Art(-13.2, -10.4, 13.2, 36.8, 70, paint, grain=.06, seed=2), [], (.60, .62, .56), False)


# --- the front of the house, and the street ----------------------------------------------
PANES = [(-9.6, 5.0, -6.6, 11.4, 'par'), (-4.0, 5.0, -1.0, 11.4, 'par'), (1.6, 5.0, 4.4, 11.4, 'par'),
         (-9.4, 15.8, -6.8, 20.8, 'bed'), (-3.8, 15.8, -1.2, 20.8, 'bed'), (1.8, 15.8, 4.4, 20.8, 'bed'), (6.9, 15.8, 9.5, 20.8, 'bed'),
         (-6.3, 25.4, -3.1, 29.6, 'att'), (3.1, 25.4, 6.3, 29.6, 'att')]


@functools.lru_cache(None)
def front(dark=False):
    def paint(p):
        r = np.random.default_rng(3)
        for s in (-1, 1):
            x = s * 9.6
            p.box(x - 1.7, 29, x + 1.7, 34.6, '#5f4636', edge='#1c1410', ew=.06)
            p.box(x - 1.95, 34.3, x + 1.95, 34.8, '#8a7a5c')
            for q in (-1.1, 0, 1.1):
                p.poly([(x + q - .36, 34.8), (x + q + .36, 34.8), (x + q + .27, 36.4), (x + q - .27, 36.4)], '#a05a38', edge='#2c140a', ew=.05)
        roof = [(-12.2, 23.8), (-9.9, 32.5), (9.9, 32.5), (12.2, 23.8)]
        p.poly(roof, '#46544f')
        with p.clip(roof):
            for n, y in enumerate(np.arange(23.8, 32.6, .55)):
                p.line([(-13, y), (13, y)], '#222c2a', .07)
                for x in np.arange(-13 + (n % 2) * .45, 13, .9):
                    p.line([(x, y), (x, y + .55)], '#2b3734', .05)
                    if r.random() < .25:
                        p.box(x + .04, y + .04, x + .86, y + .5, '#586a63' if r.random() < .5 else '#39453f', .7)
        p.box(-XO, 0, XO, 23.0, '#8f7a56')
        for n, y in enumerate(np.arange(13.2, 23, .34)):                      # London brick
            for x in np.arange(-XO - (n % 2) * .4, XO, .8):
                u, v = max(-XO, x) + .03, min(XO, x + .76)
                p.box(u, y + .03, v, y + .31, mix_hex('#8a6d48', '#4a3826' if r.random() < .6 else '#b8986a', .6 * r.random()))
        p.box(-XO, 0, XO, 13, p.shade(0, 13, 0, 0, [(0, '#c9bd9a'), (1, '#8f8468')]))      # stucco below
        for y in np.arange(1.2, 12.6, 1.5):
            p.line([(-XO, y), (XO, y)], '#6d644c', .09)
        for y0, y1, w in ((12.6, 13.4, .35), (22.4, 23.0, .3), (23.0, 23.9, .7)):
            p.box(-XO - w, y0, XO + w, y1, '#cfc29e', edge='#5a5038', ew=.06)
        for x in np.arange(-12, 12.2, .8):
            p.box(x, 22.1, x + .36, 22.6, '#a5997a')
        for x0, y0, x1, y1, n in PANES:
            if n == 'att':                                                  # dormers
                p.poly([(x0 - .5, y0 - .6), (x0 - .5, y1 + .2), ((x0 + x1) / 2, y1 + 1.6), (x1 + .5, y1 + .2), (x1 + .5, y0 - .6)], '#bcae8a', edge='#4a4230', ew=.08)
            else:
                p.box(x0 - .45, y0 - .3, x1 + .45, y1 + .4, '#d8ccaa', edge='#5a5038', ew=.06)
                p.box(x0 - .8, y1 + .4, x1 + .8, y1 + .8, '#cfc29e', edge='#5a5038', ew=.06)
                p.box(x0 - .7, y0 - .65, x1 + .7, y0 - .3, '#cfc29e', edge='#5a5038', ew=.06)
            p.box(x0, y0, x1, y1, '#14211f')
            muntins(p, x0, y0, x1, y1)
        p.box(5.9, 1.6, 10.3, 11.9, '#dcd0ae', edge='#5a5038', ew=.07)          # the door
        for x in (6.2, 9.7):
            p.box(x, 1.6, x + .5, 11, '#ece2c4', edge='#7d7358', ew=.05)
        p.box(5.7, 11.0, 10.5, 11.6, '#ece2c4', edge='#5a5038', ew=.06)
        p.box(7.0, 1.6, 9.4, 8.8, '#1f4a3a', edge='#0a1a14', ew=.08)
        for a, b in ((7.25, 5.4), (8.35, 5.4), (7.25, 2.2), (8.35, 2.2)):
            p.box(a, b, a + .8, b + 2.7, '#2b6350', edge='#0f2a20', ew=.07)
        p.disc(8.2, 5.1, .16, '#f0c468')
        fan = [(8.2 + 1.2 * math.cos(u), 9.0 + 1.5 * math.sin(u)) for u in np.linspace(0, math.pi, 20)]
        p.poly(fan, '#14211f', edge='#ece2c4', ew=.14)
        for k in range(4):                                                  # steps
            p.box(6.0 - .35 * k, 1.6 - .4 * (k + 1), 10.4 + .35 * k, 1.6 - .4 * k, '#cfc5a6', edge='#5a5038', ew=.05)
        for x in np.arange(-11.8, 5.0, .62):                                  # railings
            p.line([(x, .1), (x, 3.3)], '#0d1312', .11)
            p.poly([(x - .13, 3.3), (x + .13, 3.3), (x, 3.75)], '#0d1312')
        for y in (.5, 3.0):
            p.line([(-12, y), (4.8, y)], '#0d1312', .13)
    a = Art(-12.9, 0, 12.9, 36.8, 26 if dark else 64, paint, grain=.10, seed=8)
    if dark:
        return relight(a, [], (.15, .215, .20), False)
    return relight(a, [(13.2, 10.5, 8, (1, .74, .36), .85), (-9, 34, 14, (.4, .8, .7), .16)], (.23, .31, .29), False)


def muntins(p, x0, y0, x1, y1, tone='#cabd98'):
    p.line([((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], tone, .12)
    for u in (.25, .5, .75):
        p.line([(x0, mix(y0, y1, u)), (x1, mix(y0, y1, u))], tone, .20 if u == .5 else .10)


@functools.lru_cache(None)
def haze(seed=3):
    r, out = np.random.default_rng(seed), np.zeros((480, 900), np.float32)
    for k in range(5):
        n = 4 * 2 ** k
        out += cv2.resize(r.random((n, n * 2)).astype(np.float32), (900, 480), interpolation=cv2.INTER_CUBIC) / 1.8 ** k
    out = (out - out.min()) / (out.max() - out.min())
    return np.clip((out - .30) / .55, 0, 1)


def fog(f, a, colour='#7fa08c', speed=16., seed=3, low=None, high=None):
    """Drifting fog. low and high: it is thickest at world height `low` and gone at `high`."""
    f._bake()
    m = np.float32([[1.15, 0, -((f.t * speed / 4 + f.cx * f.z * .06) % 150)], [0, 1, 0]])
    k = cv2.warpAffine(haze(seed), m, (W // 4, H // 4), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT) * a
    if low is not None:
        wy = f.cy - (np.arange(H // 4) * 4 - f.mid) / f.z
        k = k * np.clip((high - wy) / (high - low), 0, 1)[:, None].astype(np.float32)
    c = col(colour)
    layer = np.dstack([k * c[2], k * c[1], k * c[0], k]) * 255
    f.img = over(f.img, cv2.resize(layer.astype(np.uint8), (W, H), interpolation=cv2.INTER_LINEAR))


@functools.lru_cache(None)
def dusk():
    y, x = np.mgrid[0:H:8, 0:W:8].astype(np.float32)
    d = np.hypot((x - W / 2) / (W * .78), (y - 860) / (H * .60))
    k = cv2.resize(np.clip(1.14 - .62 * d ** 2.2, .22, 1), (W, H))
    return cv2.merge([(k * 255).astype(np.uint8)] * 3)


def finish(f, k=.8, floor=168):
    f.bloom(k, floor)
    f.img = cv2.multiply(f.img, dusk(), scale=1 / 255)


def outside(f, thick=.55):
    f.sky([(-14, '#0b1a16'), (4, '#3c5a4c'), (22, '#2b4a40'), (46, '#0d201c'), (70, '#050d0b')])
    with f.world() as p:
        p.lamp(-15, 40, 15, (.86, .95, .78), .34)
        p.disc(-15, 40, 2.1, '#dfe8c8', .75)
        r = np.random.default_rng(12)                                        # roofs behind
        for k in range(13):
            x, h = -46 + k * 7.6, 26 + 9 * r.random()
            p.poly([(x, 0), (x, h), (x + 3.8, h + 3), (x + 7.6, h), (x + 7.6, 0)], '#1f3a32')
            p.box(x + 1, h, x + 2.2, h + 4.6, '#1f3a32')
    fog(f, thick, '#6f9482', 12, 3)
    for s in (-1, 1):
        f.art(front(True), s * 24.6, 0)
    fog(f, thick * .7, '#6f9482', 26, 5, -4, 26)


def ground(f):
    """The cut through the street: paving, clay, the iron gas main."""
    with f.world() as p:
        for x0, x1 in ((-60, -XO), (XO, 60)):
            p.box(x0, -40, x1, 0, p.shade(0, 0, 0, -22, [(0, '#3a3a2a'), (.4, '#252a20'), (1, '#0c110e')]))
            p.box(x0, -.5, x1, 0, '#6d7866')
            p.box(x0, -.9, x1, -.5, '#3f4638')
        p.box(-60, -40, 60, -10.2, p.shade(0, -10, 0, -26, [(0, '#252a20'), (1, '#090e0c')]))
        r = np.random.default_rng(7)
        for a, b, c in r.random((190, 3)):
            x, y = -34 + 68 * a, -1.4 - 26 * b
            if abs(x) > XO + .6 or y < -10.6:
                p.disc(x, y, .12 + .42 * c, '#4a4e3c' if c < .6 else '#1a1f18', .8, squash=.7)
        y = -13.2                                                           # the main under the road
        p.box(-60, y - 1.15, 60, y + 1.15, p.shade(0, y + 1.15, 0, y - 1.15, [(0, '#23302e'), (.3, '#6d827c'), (1, '#141c1b')]))
        p.box(-60, y - .8, 60, y + .8, '#0b1513')
        for x in np.arange(-56, 60, 9):
            p.box(x, y - 1.45, x + 1.2, y + 1.45, '#4a5a56', edge='#0b1211', ew=.08, r=.15)
        gas(p, [(-60, y), (60, y)], f.t, 1.0, 9, .34, .9)


def gas(p, path, t, a=1., speed=7., size=.09, gap=.62):
    """Bubbles of gas moving along a line of points."""
    lens = [math.hypot(b[0] - q[0], b[1] - q[1]) for q, b in zip(path, path[1:])]
    total, s, n = sum(lens), (t * speed) % gap, 0
    while s < total:
        u, k = s, 0
        while u > lens[k]:
            u, k = u - lens[k], k + 1
        (xa, ya), (xb, yb) = path[k], path[k + 1]
        w = .4 * size * math.sin(n * 2.4 + t * 5)
        v = u / lens[k]
        p.disc(mix(xa, xb, v) + (w if xa == xb else 0), mix(ya, yb, v) + (w if ya == yb else 0), size, '#a8f0d0', a)
        s, n = s + gap, n + 1


def pipes(f, lv, glow=0., rush=0.):
    """The one brass pipe. Drawn live, cut open, so that the gas can be seen inside."""
    with f.world() as p:
        runs = [[(RISER, -13.2), (RISER, LAMP['att'][1] - 1.), (LAMP['att'][0], LAMP['att'][1] - 1.), (LAMP['att'][0], LAMP['att'][1] - .1)]]
        for n in ('kit', 'par', 'bed'):
            x, y = LAMP[n]
            runs.append([(RISER, y - 1.), (x, y - 1.), (x, y - .1)])
        if glow > 0:
            for q in runs:
                for w in np.linspace(3.6, .7, 16):
                    p.line(q, '#ffb84a', w, .052 * glow)
        for q in runs:
            p.line([(x + .10, y - .14) for x, y in q], '#000000', .56, .35)
        for w, c in ((.56, '#4a2f0c'), (.48, '#c8903a'), (.26, '#2a1a0a')):
            for q in runs:
                p.line(q, c, w)
        for q in runs:
            p.line([(x - .19, y + .19) for x, y in q[:2]], '#ffe3a0', .045, .9)
        gas(p, runs[0], f.t, .95, 6 + 16 * rush, .085, .55)
        for n, q in zip(('kit', 'par', 'bed'), runs[1:]):
            if lv[n] > .05:
                gas(p, q, f.t, cl(lv[n] * 1.3), 5 * max(.25, lv[n]), .085 * (.55 + .45 * cl(lv[n])), .62)
        for n in ROOMS:                                                      # joints, brackets and taps
            x, y = LAMP[n]
            for qx, qy in ((RISER, y - 1.), (x, y - 1.)):
                p.box(qx - .42, qy - .42, qx + .42, qy + .42, '#dca648', edge='#4a2f0c', ew=.07, r=.12)
                p.disc(qx, qy, .17, '#7a5418')
            for qx in np.arange(RISER + 2.3, x - .8, 2.6):
                p.box(qx - .12, y - 1.36, qx + .12, y - .64, '#e8bc62', edge='#4a2f0c', ew=.05)
        for y in (1.4, 13.6, 22.8):
            p.box(RISER - .45, y - .75, RISER + .45, y + .75, '#dca648', edge='#4a2f0c', ew=.07, r=.1)
        x, y = RISER, -6.2                                                    # the meter
        p.box(x - 1.05, y - 1.1, x + 1.05, y + 1.1, '#3d5a50', edge='#0f1a17', ew=.09, r=.14)
        p.box(x - .85, y - .9, x + .85, y + .9, '#4f7468', r=.1)
        for q in (-.42, .42):
            p.disc(x + q, y + .28, .33, '#f3ead0', edge='#2a1a0a', ew=.05)
            u = f.t * (2.2 + 5 * rush) * (1 if q < 0 else .3)
            p.line([(x + q, y + .28), (x + q + .24 * math.sin(u), y + .28 + .24 * math.cos(u))], '#a02c1c', .06)


def flame(p, x, y, h, t, w=1.):
    if h < .04:
        return
    s = .07 * h * math.sin(t * 13) + .05 * h * math.sin(t * 23 + 1)
    q = w * (.10 + .20 * h)
    pts = curve([(x - q * .5, y), (x - q, y + .30 * h), (x - q * .55, y + .64 * h), (x + s, y + h * 1.05), (x + q * .55, y + .64 * h), (x + q, y + .30 * h), (x + q * .5, y)], 6)
    p.poly(pts, p.shade(0, y, 0, y + h, [(0, '#e88a3a'), (.12, '#ffb347'), (.5, '#fff0b8'), (1, '#ffb040')]))


def lamp(p, n, lv, t, big=1.):
    """A gas lamp on its bracket: burner, flame, glass globe."""
    x, y = LAMP[n]
    r = .74 if n != 'att' else .0
    p.poly([(x - .16, y - .15), (x + .16, y - .15), (x + .26, y + .1), (x - .26, y + .1)], '#e8bc62', edge='#4a2f0c', ew=.05)
    if lv > .02:
        p.lamp(x, y + .55, 5.4 * (.35 + .65 * lv), AMBER, .42 * min(1.2, lv))
        p.lamp(x, y + .55, 1.9 * (.4 + .6 * lv), (1, .88, .56), .75 * min(1., lv))
    flame(p, x, y + .1, (.98 if r else 1.75) * lv ** .8 * big, t + x, 1. if r else 1.5)
    if r:
        p.disc(x, y + .72, r, '#fff2cc', .10 + .16 * cl(lv), edge='#f6dfa6', ew=.06)
        p.line([(x + (r - .16) * math.cos(u), y + .72 + (r - .16) * math.sin(u)) for u in np.linspace(2.2, 3.3, 9)], '#ffffff', .07, .75)
        p.box(x - .30, y + .02, x + .30, y + .14, '#e8bc62', r=.04)
        p.box(x - .24, y + 1.38, x + .24, y + 1.50, '#e8bc62', r=.04)


def rooms(f, lv, dim=1., soft=1.):
    for n in ROOMS:
        y0, y1 = SPAN[n]
        if f.px(0, y1)[1] < H + 20 and f.px(0, y0)[1] > -20:
            tone = (dim,) * 3 if dim < 1 else None
            f.art(room(n, False), tone=tone)
            f.art(room(n, True), a=cl(lv[n]) * soft, flash=.35 * max(0, lv[n] - 1), tone=tone)


def coals(p, t, x, y, s=1.):
    for k in range(9):
        a = .5 + .5 * math.sin(t * (2 + k * .37) + k * 2)
        p.disc(x + s * (-.8 + .2 * k), y + s * (.12 + .16 * (k % 2)), s * .19, mix_hex('#a02a0c', '#ffb24a', a))
    p.lamp(x, y + .3, 2.0 * s, (1, .45, .12), .34 + .08 * math.sin(t * 7))


def furniture(p, t, lv, sit=False):
    y0 = PAR[0]
    coals(p, t, MIRROR[0], y0 + .75)
    for s in (-1, 1):
        flame(p, MIRROR[0] + 2.05 * s, y0 + 6.05, .34, t + s, .8)
    coals(p, t, 2.7, KIT[0] + 1.6, .5)


def table_for_two(p):
    table(p, -.2, PAR[0] + .2)


def smoke(f, a=.30):
    for x in (-10.7, 9.6):
        f.puffs(x, 36.4, 14, 17, 1.0, 1.7, '#8ea79a', a, .16, 9, seed=int(x + 20))


def lights(f):
    """How high each flame burns: kitchen, parlour, bedroom, attic."""
    q = f.q
    half = lambda i, k: k * (q[i][1] - q[i][0])
    keys = [(0, (.55, 1.05, .45, .45)), ((0, .12), (.55, .26, .45, 1.2)), ((0, half(0, .62)), (.55, .9, .45, .35)), (1, (.5, 1., .5, .15)), (2, (.35, 1.05, .30, 0.)),
            ((2, half(2, .60)), (.30, .22, .12, 0.)), (3, (.1, .18, .26, .0)), (4, (.1, .52, .05, 0.)), (5, (.1, .95, .05, 0.)), ((5, half(5, .18)), (.1, .72, .05, 0.)),
            ((5, half(5, .40)), (.1, .50, .05, 0.)), ((5, half(5, .66)), (.1, .24, .05, 0.)), (6, (.2, .55, .2, 0.)), (7, (.0, .0, .0, 0.)), ((7, .25), (.95, .0, .0, 0.)),
            ((7, .55), (.95, 1., .0, 0.)), ((7, .85), (.95, 1., .95, 0.)), ((7, 1.15), (.95, 1., .95, .95)), (8, (.4, .9, .25, 0.)), ((9, .02), (.3, .28, .15, 1.25)), (10, (.35, 1.0, .3, .30)),
            ((10, .14), (.35, .8, .3, 1.38)), ((10, half(10, .52)), (.2, .13, .16, 1.38)), (11, (.1, .16, .06, 1.35)), (12, (.3, .3, .2, .7)), ((12, .25), (.5, 1.2, .3, 0.)),
            (14, (.4, .85, .4, .0)), (15, (.5, .95, .45, .3)), ((15, .7), (.55, 1.05, .45, .45))]
    v = f.track(keys, .30)
    w = 1 + .035 * math.sin(f.t * 17) + .03 * math.sin(f.t * 29 + 1)
    return {n: max(0., k * w) for n, k in zip(ROOMS, v)}


# --- the theatre of line 2 --------------------------------------------------------------
@functools.lru_cache(None)
def velvet(side):
    """One half of the curtain; side -1 hangs at the left."""
    def paint(p):
        edge = [(24 * side, 62), (0, 62)] + [(side * (.8 * math.sin(y * .35) + 3.6 * math.exp(-((y - 8) / 9) ** 2)), y) for y in np.arange(60, -11, -2)] + [(24 * side, -11)]
        p.poly(edge, '#1d4a38')
        with p.clip(edge):
            for k, x in enumerate(np.arange(0, 25, 1.5)):
                p.box(side * x, -12, side * (x + .9), 62, p.shade(side * x, 0, side * (x + .9), 0, [(0, '#0c241b', .0), (.5, '#3f8465', .75), (1, '#0c241b', .0)]))
                p.box(side * (x + .9), -12, side * (x + 1.5), 62, p.shade(side * (x + .9), 0, side * (x + 1.5), 0, [(0, '#04100b', .0), (.5, '#04100b', .8), (1, '#04100b', .0)]))
            for x in np.arange(0, 25, .42):                                    # fringe
                p.line([(side * x, -8.6), (side * x, -10.6)], '#d8a848', .20)
            p.box(-30, -8.8, 30, -8.3, '#f0c468')
        p.line(edge[1:-1], '#f0c468', .30)
    box = (-24.5, -11, 4.8, 62) if side < 0 else (-4.8, -11, 24.5, 62)
    return Art(*box, 24, paint, grain=.05)


def theatre(f, k):
    """k: 0 away, 1 the whole stage is seen."""
    if k <= 0:
        return
    out = 26 * (1 - eo(k))
    with f.world() as p:
        p.box(-60, -40, 60, -10.4, '#0a1310')
        p.box(-60, -13.4, 60, -10.2, p.shade(0, -10, 0, -13.4, [(0, '#a5743c'), (1, '#4a2c12')]))       # the edge of the stage
        for x in np.arange(-28, 29, 2.0):
            p.line([(x, -10.2), (x * 1.04, -13.4)], '#2c180a', .10)
        p.box(-60, -14.2, 60, -13.4, '#d8a848')
    f.art(velvet(-1), -14.6 - out, 0)
    f.art(velvet(1), 14.6 + out, 0)
    with f.world() as p:
        top = 41.5 + out * 1.1                                               # the pelmet
        pts = [(-40, 80)] + [(x, top - 3.4 * abs(math.sin(x * math.pi / 13)) ** .7 + .15 * math.sin(f.t * 2 + x)) for x in np.arange(-39, 39.1, .5)] + [(40, 80)]
        p.poly(pts, p.shade(0, top + 16, 0, top - 4, [(0, '#0a1f17'), (1, '#2b6a50')]))
        p.line(pts[1:-1], '#f0c468', .55)
        for x in np.arange(-39, 39, 1.3):
            y = top - 3.4 * abs(math.sin(x * math.pi / 13)) ** .7
            p.line([(x, y), (x, y - 1.0)], '#d8a848', .22)
        for x in np.arange(-24, 25, 4.0):                                      # footlights
            p.lamp(x, -9.6, 6.5, (1, .78, .4), .30 * k)
            p.poly([(x - .8, -10.4), (x + .8, -10.4), (x + .5, -9.2), (x - .5, -9.2)], '#3a2814', edge='#f0c468', ew=.10)
        r = np.random.default_rng(21)                                          # the audience
        for row, (y, s) in enumerate(((-17.4, 1.0), (-22.6, 1.3), (-28.8, 1.6))):
            for n in range(13):
                x = -31 + n * 5.2 * (.9 + .1 * s) + row * 2.2 + r.normal() * .4
                y_ = y - out * .5 + .12 * math.sin(f.t * 1.4 + n * 2 + row) + r.normal() * .3
                c = ('#16241f', '#0e1915', '#070d0b')[row]
                p.line([(x, y_ - 2.6 * s), (x, y_ - 8 * s)], c, 3.7 * s)
                p.disc(x, y_, 1.35 * s, c, squash=1.15)
                if n % 3 == 0:
                    p.disc(x, y_ + 1.4 * s, .75 * s, c)
                p.line([(x - 1.0 * s, y_ + .9 * s), (x + .1, y_ + 1.5 * s), (x + 1.0 * s, y_ + .9 * s)], '#8a6a34', .13, .5)


# --- the notebook, units are inches -------------------------------------------------------
STROKES = {   # one-stroke capitals on a grid of 0..1
    'A': [[(0, 0), (.4, 1), (.8, 0)], [(.15, .38), (.65, .38)]], 'B': [[(0, 0), (0, 1), (.5, .95), (.5, .58), (0, .52), (.6, .45), (.6, .05), (0, 0)]], 'C': [[(.7, .85), (.4, 1), (.05, .7), (.05, .3), (.4, 0), (.7, .15)]],
    'D': [[(0, 0), (0, 1), (.45, .92), (.7, .5), (.45, .06), (0, 0)]], 'E': [[(.6, 1), (0, 1), (0, 0), (.6, 0)], [(0, .52), (.5, .52)]], 'G': [[(.7, .85), (.4, 1), (.05, .7), (.05, .3), (.4, 0), (.7, .15), (.7, .45), (.45, .45)]],
    'H': [[(0, 0), (0, 1)], [(.6, 0), (.6, 1)], [(0, .5), (.6, .5)]], 'I': [[(.1, 0), (.1, 1)]], 'K': [[(0, 0), (0, 1)], [(.6, 1), (0, .45), (.65, 0)]], 'L': [[(0, 1), (0, 0), (.55, 0)]],
    'M': [[(0, 0), (.08, 1), (.42, .35), (.78, 1), (.86, 0)]], 'N': [[(0, 0), (0, 1), (.6, 0), (.6, 1)]], 'O': [[(.35, 1), (.02, .6), (.1, .1), (.42, 0), (.7, .4), (.62, .9), (.35, 1)]],
    'P': [[(0, 0), (0, 1), (.5, .95), (.55, .6), (0, .48)]], 'R': [[(0, 0), (0, 1), (.5, .95), (.52, .6), (0, .5), (.6, 0)]], 'S': [[(.6, .88), (.3, 1), (.04, .78), (.3, .52), (.6, .3), (.3, 0), (0, .12)]],
    'T': [[(0, 1), (.7, 1)], [(.35, 1), (.35, 0)]], 'U': [[(0, 1), (.03, .2), (.32, 0), (.6, .2), (.62, 1)]], 'V': [[(0, 1), (.35, 0), (.7, 1)]], 'W': [[(0, 1), (.2, 0), (.45, .7), (.68, 0), (.9, 1)]], 'Y': [[(0, 1), (.33, .5)], [(.7, 1), (.25, 0)]],
    '0': [[(.3, 1), (.02, .6), (.1, .1), (.35, 0), (.58, .4), (.5, .9), (.3, 1)]], '1': [[(.05, .78), (.3, 1), (.3, 0)]], '2': [[(.03, .78), (.3, 1), (.55, .75), (0, 0), (.6, 0)]], '4': [[(.42, 0), (.42, 1), (0, .35), (.62, .35)]],
    '5': [[(.55, 1), (.08, 1), (.05, .58), (.4, .62), (.56, .3), (.3, 0), (0, .1)]], '9': [[(.55, .7), (.25, .5), (.03, .75), (.3, 1), (.55, .7), (.45, 0)]], ':': [[(.12, .66), (.13, .64)], [(.12, .2), (.13, .18)]], '.': [[(.08, .02), (.1, 0)]], ' ': [],
}


def write(p, text, x, y, size, k, tone='#1d2f4a', w=.085):
    """Handwriting that grows from k = 0 to 1. Returns where the pen is."""
    r, strokes = np.random.default_rng(len(text)), []
    for ch in text:
        g = STROKES[ch]
        d = r.normal(size=2) * .03
        for s in g:
            strokes.append([(x + size * (.62 * a + .16 * b + d[0]), y + size * (b + d[1])) for a, b in s])
        x += size * ((max([a for s in g for a, _ in s] or [.2]) * .62) + .24)
    lens = [sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(s, s[1:])) + .02 for s in strokes]
    left, pen = sum(lens) * cl(k), strokes[0][0]
    for s, n in zip(strokes, lens):
        if left <= 0:
            break
        part, room_ = [s[0]], left
        for a, b in zip(s, s[1:]):
            d = math.hypot(b[0] - a[0], b[1] - a[1])
            if room_ <= 0:
                break
            u = min(1, room_ / max(d, 1e-6))
            part.append((mix(a[0], b[0], u), mix(a[1], b[1], u)))
            room_ -= d
        p.line(curve(part, 4, False) if len(part) > 2 else part, tone, w)
        pen, left = part[-1], left - n
    return pen


@functools.lru_cache(None)
def desk():
    def paint(p):
        p.box(-9, -14, 9, 16, '#3f2412')
        r = np.random.default_rng(2)
        for y in np.arange(-14, 16, .23):
            p.line(curve([(x, y + .12 * math.sin(x * .6 + y * 2) + .05 * r.normal()) for x in range(-9, 11, 3)], 5, False), '#5d3820' if r.random() < .5 else '#2a160a', .05 + .06 * r.random(), .7)
        p.poly([(-6.5, -9.4), (6.6, -9.0), (6.4, 6.9), (-6.7, 6.6)], '#000000', .35)
        p.poly([(-6.4, -8.8), (6.4, -8.8), (6.4, 7.1), (-6.4, 7.1)], '#1c4636', edge='#0a1c15', ew=.12)        # cover
        for k in range(5):
            p.box(-6.0 + .05 * k, -8.5 + .06 * k, 6.0 - .05 * k, 6.85 - .02 * k, '#e9dcb8', edge='#a5946a', ew=.03)
        p.box(-5.8, -8.2, 5.8, 6.7, p.shade(-5.8, 0, 5.8, 0, [(0, '#f6ecce'), (1, '#efe2bd')]))
        for y in np.arange(-7.2, 5.2, 1.55):
            p.line([(-5.4, y), (5.4, y)], '#7fa8a0', .035, .8)
        p.line([(-2.05, -8.2), (-2.05, 6.7)], '#c0563a', .04, .7)
        for y in np.arange(-7.6, 6.4, .62):
            p.disc(-5.55, y, .09, '#3f2412')
        p.poly(curve([(3.0, -5.2), (4.6, -4.6), (5.0, -6.2), (3.6, -6.9), (2.6, -6.2)], 8), '#8a5a2a', .13)       # a tea stain
    return relight(Art(-9, -14, 9, 16, 62, paint, grain=.05), [(-3.5, 6.5, 9.5, (1, .76, .40), 1.1)], (.17, .20, .17), False)


def watch(p, x, y, r, t):
    p.line(curve([(x, y + r * 1.25), (x + 1.4, y + r * 1.9), (x + 3.2, y + r * 1.35), (x + 5.5, y + r * 2.1)], 10, False), '#7a5418', .34)
    p.line(curve([(x, y + r * 1.25), (x + 1.4, y + r * 1.9), (x + 3.2, y + r * 1.35), (x + 5.5, y + r * 2.1)], 10, False), '#f0c468', .16, dash=[.22, .30])
    p.disc(x + .22, y - .28, r * 1.04, '#000000', .4)
    p.disc(x, y + r * 1.16, r * .17, '#dca648', edge='#4a2f0c', ew=.08)
    p.disc(x, y, r, p.shade(x - r, y + r, x + r, y - r, [(0, '#ffe3a0'), (.5, '#a87526'), (1, '#e8bc62')]), edge='#4a2f0c', ew=.08)
    p.disc(x, y, r * .82, '#fbf3da', edge='#7a5418', ew=.06)
    for k in range(60):
        u = k * math.pi / 30
        n = .70 if k % 5 == 0 else .76
        p.line([(x + r * n * math.sin(u), y + r * n * math.cos(u)), (x + r * .79 * math.sin(u), y + r * .79 * math.cos(u))], '#1d1a14', r * (.045 if k % 5 == 0 else .015))
    for u, n, w in ((9.68 * math.pi / 6, .40, .085), (41 * math.pi / 30, .62, .06)):
        p.line([(x, y), (x + r * n * math.sin(u), y + r * n * math.cos(u))], '#1d1a14', r * w)
    u = math.floor(t * 4) / 4 * math.pi / 30 * 4
    p.line([(x - r * .15 * math.sin(u), y - r * .15 * math.cos(u)), (x + r * .70 * math.sin(u), y + r * .70 * math.cos(u))], '#b0301c', r * .022)
    p.disc(x, y, r * .06, '#7a5418')
    p.line([(x + r * .62 * math.cos(u_), y + r * .62 * math.sin(u_)) for u_ in np.linspace(1.9, 2.9, 10)], '#ffffff', r * .07, .55)


def notebook(f):
    k = f.since(13)
    n = f.q[13][1] - f.q[13][0]
    f.view(mix(.1, .3, ss(k / 2.6)), mix(-2.3, -2.0, ss(k / 2.6)), mix(78, 85, ss(k / 2.6)))
    f.art(desk())
    lines = (('9:10', 'LAMP WENT DOWN.', -.8, .45), ('9:25', 'STEPS OVERHEAD.', .10, .55), ('9:40', 'LAMP CAME BACK.', .58, 1.0))
    pen = None
    with f.world() as p:
        for row, (at, what, a, b) in enumerate(lines):
            y = 2.35 - row * 1.55 - 1.55
            u = cl((k / n - a) / (b - a))
            if u > 0:
                write(p, at, -5.2, y, .92, u * 2.8, '#a03a20', .13)
                q = write(p, what, -1.75, y, .80, (u - .3) / .7, w=.115)
                pen = q if u > .3 else (-5.2 + 2.6 * u / .3, y + .4)
        watch(p, 3.4, -11.6, 2.7, f.t)
        if pen:
            x, y = pen[0], pen[1] + .05 * math.sin(f.t * 40)
            with p.at(x, y, -38 + 2 * math.sin(f.t * 21)):
                p.line([(.5, .25), (6.5, -.2)], '#000000', .5, .25)
                p.poly([(0, 0), (.9, .20), (1.3, .20), (1.3, -.20), (.9, -.20)], '#f0c468', edge='#4a2f0c', ew=.04)
                p.line([(.05, 0), (.9, 0)], '#4a2f0c', .04)
                p.poly([(1.3, .24), (5.4, .20), (8.4, .05), (8.4, -.05), (5.4, -.20), (1.3, -.24)], '#6b2f1a', edge='#2a0f08', ew=.05)
                p.line([(1.6, .10), (5.4, .08)], '#c0704a', .06)
                p.box(1.2, -.27, 1.6, .27, '#e8bc62')
        p.lamp(-4, 7.5, 13, (1, .80, .42), .20 + .02 * math.sin(f.t * 17))
    finish(f, .45, 205)
    f.big(13, 'WRITE IT DOWN', 330, 170, WHITE, delay=.05)


# --- the film --------------------------------------------------------------------------------
HOME = (0., 15.8, 28.2)


def camera(f):
    n = lambda i, k: (i, k * (f.q[i][1] - f.q[i][0]))
    keys = [(0, HOME), ((0, .25), (0., 15.4, 29.4)), (1, (0., 13.6, 21.2)), ((1, .95), (0., 13.4, 22.6)), (2, (-1.9, 6.4, 56)), (3, (-3.2, 19.0, 64)), (4, (-2.6, 6.9, 67)), (5, (3.35, 7.75, 148)),
            (6, (-1.7, 8.5, 128)), ((6, .30), (-7.6, 8.4, 118)), ((6, .85), (-8.4, 17.5, 74)), ((7, .12), (0., 14.6, 28.4)), (8, (-1.6, 26.2, 60)), (9, (-.6, 26.0, 78)), ((10, -.05), (-1.0, 13.0, 39.5)), ((10, .75), (-1.2, 12.7, 41)),
            (11, (0.6, 14.6, 30)), ((11, 1.5), (0., 18.2, 36)), (12, (-3.0, 6.9, 76)), (13, (6.6, 6.0, 56)), ((14, .0), (8.6, 4.9, 80)), ((15, .0), (0., 15.3, 26.8)), ((15, 1.0), HOME)]
    return f.track(keys, .85 if f.i != 6 else .55)


def people(f, lv):
    t, i, y0 = f.t, f.i, PAR[0] + .2
    u = lambda i_: cl((f.t - f.q[i_][0]) / (f.q[i_][1] - f.q[i_][0]))
    breath = .8 * math.sin(t * 2.1)
    with f.world() as p:
        lady(p, -2.2 + .06 * math.sin(t * 3), KIT[0] + .25, 5.2, 1, ((-50 + 12 * math.sin(t * 6), -20 + 10 * math.sin(t * 6)), (-70, -10)), dress='#4b5a54', apron='#ddd3b6')
        if i in (0, 1, 7, 8, 10, 15) or i == 9:
            chair(p, -5.4, y0)
            table_for_two(p)
            lady(p, -5.1, y0 + .95, 5.4, 1, ((-48, 12 + 3 * math.sin(t * 4)), (-40, 2)), sit=True, look=10 * (1 - cl(lv['par'])) + breath)
            p.box(-3.55, y0 + 2.55, -2.95, y0 + 2.75, '#8a3a24')
        elif i == 2:
            chair(p, -5.4, y0)
            table_for_two(p)
            k = u(2)
            gone = ss((k - .02) / .46)
            x = mix(.9, 8.6, gone)
            shadow(p, .30 * cl(lv['par']) * (1 - gone), lambda: gentleman(p, x + 1.0, y0, 7.4, 1, flat='#04100c'))
            lady(p, -5.1, y0 + .95, 5.4, 1, ((-48, 12 + 3 * math.sin(t * 4)), (-40, 2)), sit=True, look=mix(0, 16, ss((k - .55) / .2)) + breath)
            if gone < .995:
                shadow(p, 1 - ss((gone - .8) / .2), lambda: gentleman(p, x, y0, 6.0, 1, ((-70 + 20 * math.sin(t * 9), -50), (-110 - 20 * math.sin(t * 9), -90)), step=.9 * math.sin(t * 9) * (gone < .98)))
            door = ss((k - .42) / .10)                                        # the door swings shut behind him
            q = mix(2.6, 0, door)
            p.poly([(PART + .1, y0), (PART + .1 + q, y0 - .1), (PART + .1 + q, y0 + 7.7), (PART + .1, y0 + 7.4)], '#7d5530', edge='#2c1a0c', ew=.08)
            p.box(PART - .12, y0 - .2, PART + .2, y0 + 7.5, '#7d5530', door)
        elif i == 4:
            chair(p, -5.4, y0)
            table_for_two(p)
            k = f.k(4, .1, .5)
            wag = 5 * math.sin(t * 7)
            shadow(p, .80, lambda: gentleman(p, -4.6, PAR[0] + .3, mix(7.6, 9.8, k), -1, ((28 + wag, 40 + wag), (-100, -90)), flat='#020907', lean=6))
            lady(p, -5.1, y0 + .95, 5.4, 1, ((-20, 118), (-30, 112)), sit=True, look=-16 + breath, lean=4)
            gentleman(p, .9, y0, 6.1, -1, ((28 + wag, 44 + wag), (-100, -90)), look=-4)
        elif i == 5:
            chair(p, -5.4, y0)
            looking(p, f, lv['par'])
        elif i in (11, 12, 13):
            chair(p, -5.4, y0)
            table_for_two(p)
            k = f.k(12, .12, .5) if i == 12 else 0
            hand = lady(p, -3.7, y0, 5.6, 1, ((mix(-60, 24, k), mix(-20, 40, k)), (-80, -30)), look=mix(-6, 12, k) + breath)
        if i == 3:
            walker(p, f)
        elif i in (0, 15, 7, 10, 11, 1):
            searcher(p, t, 1.6, lv['att'])
        elif i in (8, 9):
            k = f.k(9, -.02, .15)
            if k < .5:                                                        # only a shape, and a match
                m = f.k(8, .55 * (f.q[8][1] - f.q[8][0]), .14)
                v = ss((f.since(8) - .8 * (f.q[8][1] - f.q[8][0])) / .4)
                gentleman(p, 1.0, ATT[0] + .22, 6.0, -1, ((mix(-30, 18, v), mix(20, 44, v)), (-95, -80)), flat='#050a08' if m <= 0 else None, coat='#0c1211')
                if m > 0:
                    a, b = math.radians(mix(-30, 18, v)), math.radians(mix(20, 44, v))
                    hx, hy = 1.0 - 6 * (.155 * math.cos(a) + .17 * math.cos(b)), ATT[0] + .22 + 6 * (.765 + .155 * math.sin(a) + .17 * math.sin(b))
                    p.line([(hx, hy), (hx - .3, hy + .25)], '#e8d8b0', .06)
                    flame(p, hx - .3, hy + .2, .42 * m, t, .9)
                    p.lamp(hx - .3, hy + .4, 4.4 * m, AMBER, .55)
            else:
                searcher(p, t, 1.6, lv['att'])


def searcher(p, t, x, lv):
    """He digs through an old trunk by the light of the attic lamp."""
    y0 = ATT[0] + .2
    p.poly([(x + .9, y0 + 2.0), (x + 3.6, y0 + 2.0), (x + 3.9, y0 + 3.9), (x + 1.2, y0 + 3.9)], '#5a3a22', edge='#1f120a', ew=.07)      # the lid
    d = math.sin(t * 6)
    dark = lv < .1
    gentleman(p, x - .35, y0, 6.0, 1, ((-34 + 10 * d, -58 - 14 * d), (-44 - 10 * d, -66 + 14 * d)), lean=-17, look=-14, coat='#0d1413' if dark else '#1b2322')
    p.box(x + .9, y0, x + 3.6, y0 + 2.05, '#7a5230', edge='#1f120a', ew=.07, r=.06)
    for q in (.25, .75):
        p.box(x + .9 + 2.7 * q - .1, y0, x + .9 + 2.7 * q + .1, y0 + 2.05, '#c8963c')
    for k in range(4):                                                        # what he throws behind him
        u = (t * .9 + k * .25) % 1
        q, h = x + 1.0 - 3.4 * u, y0 + 2.2 + 9.5 * u * (1 - u) - 1.9 * u
        with p.at(q, h, 300 * u + 60 * k):
            p.box(-.32, -.22, .32, .22, ('#efe4c4', '#b0843c', '#8a3a24', '#efe4c4')[k], edge='#4a3a20', ew=.04)


def walker(p, f):
    """Boots on the attic floor; the rest of him stays in the dark."""
    t = f.t
    x = -5.6 + 2.0 * f.since(3)
    p.lamp(x + .3, ATT[0] + .9, 4.2, (.62, .95, .80), .42)                     # moonlight on the boards
    gentleman(p, x, ATT[0] + .2, 6.6, 1, step=.95 * math.sin(t * 5.2), coat='#2a3a35', edge='#a9d8c4')
    for s_ in (-1, 1):
        q = x + 6.6 * s_ * (.028 + .15 * .95 * math.sin(t * 5.2))
        p.line([(q - .2, ATT[0] + .52), (q + .30, ATT[0] + .34)], '#cfeadd', .07)
    p.box(-XI, ATT[0] + 1.9, XI, ATT[1], p.shade(0, ATT[0] + 1.9, 0, ATT[0] + 4.3, [(0, '#030806', 0.), (1, '#030806', .97)]))
    y0 = BED[0] + .2
    p.lamp(-3.4 + .02 * t, y0 + 4.4, 5.2, (1, .74, .36), .55 + .05 * math.sin(t * 15))
    hx, hy = lady(p, -4.9, y0, 5.5, 1, ((-18, 22), (-95, -60)), look=24 + 2 * math.sin(t * 2), dress='#e6dcc0')
    hx, hy = -4.9 + 5.5 * hx, y0 + 5.5 * hy
    p.disc(hx + .1, hy + .05, .30, '#dca648', squash=.45)
    p.box(hx, hy + .05, hx + .22, hy + .8, '#f6efda')
    flame(p, hx + .11, hy + .82, .50, t, .8)


def steps(f):
    """When each boot lands: two for every full swing of the walk."""
    a = f.q[3][0]
    b = f.q[4][0]
    w = 5.2
    n = math.ceil((a * w - math.pi / 2) / math.pi)
    out = []
    while (t := (math.pi / 2 + n * math.pi) / w) < b - .1:
        if t > a:
            out.append(t)
        n += 1
    return out


def looking(p, f, lv):
    """She stands before the mirror, and night by night there is less of her in it."""
    x, y, a, b = MIRROR
    n = f.q[5][1] - f.q[5][0]
    k = f.since(5) / n
    left = 1 - .30 * ss((k - .18) / .08) - .30 * ss((k - .42) / .08) - .34 * ss((k - .68) / .10)
    mirror(p)
    oval = [(x + (a - .04) * math.cos(u), y + (b - .04) * math.sin(u)) for u in np.linspace(0, 2 * math.pi, 60)]
    with p.clip(oval):
        p.lamp(x - .9, y + 1.0, 1.7, AMBER, .75 * cl(lv))
        flame(p, x - .9, y + .85, .42 * lv, f.t, .8)
        shadow(p, .97 * left, lambda: portrait(p, x + .12, y - 1.62, f.t))
        for q in (-.7, -.4):
            p.line([(x + q - .6, y - 2), (x + q + 1.5, y + 2)], '#ffffff', .10, .10)
    back(p, x - .10, 2.2, f.t)


def portrait(p, x, y, t):
    """The reflection: head and shoulders from the front, no face."""
    s = 1.0
    p.poly(curve([(x - 1.15, y - .4), (x - .95, y + .62), (x - .32, y + .95), (x + .32, y + .95), (x + .95, y + .62), (x + 1.15, y - .4)], 8), '#e0c896')
    p.line([(x, y + .8), (x, y + 1.25)], '#e2bd9a', .34)
    p.poly(curve([(x - .34, y + 1.06), (x, y + .92), (x + .34, y + 1.06), (x + .28, y + .80), (x, y + .68), (x - .28, y + .80)], 6), '#f7efd8', edge='#a08a5a', ew=.02)
    p.disc(x, y + 1.72, .47, '#3a2015', squash=1.18)
    p.disc(x, y + 2.34, .22, '#3a2015')
    p.disc(x, y + 1.62, .37, '#ecc8a6', squash=1.24)
    p.poly(curve([(x - .40, y + 1.70), (x - .30, y + 2.10), (x, y + 2.20), (x + .30, y + 2.10), (x + .40, y + 1.70), (x + .20, y + 1.94), (x, y + 1.99), (x - .20, y + 1.94)], 6), '#4a2a1a')
    p.poly(curve([(x + .06, y + 1.98), (x + .37, y + 1.8), (x + .33, y + 1.2), (x + .12, y + 1.25)], 8), '#b98a68', .35)


def back(p, x, y0, t):
    """Her back, close to us."""
    y = y0 + 3.35
    dx, up = .03 * math.sin(t * 1.8), .02 * math.sin(t * 2.4)
    cloth = p.shade(x - 1.1, 0, x + 1.1, 0, [(0, '#f0d49a'), (.30, '#b8975f'), (1, '#54432d')])
    skirt = curve([(x - .52, y - 1.42), (x - 1.05, y - 2.0), (x - 1.65, y - 3.4), (x + 1.65, y - 3.4), (x + 1.05, y - 2.0), (x + .52, y - 1.42)], 8)
    p.poly(skirt, p.shade(x - 1.6, 0, x + 1.6, 0, [(0, '#e6c88e'), (.35, '#a5854f'), (1, '#4a3a26')]), edge='#2c2014', ew=.04)
    for q in (-.8, -.42, 0, .42, .8):
        p.line(curve([(x + q * .45, y - 1.45), (x + q * 1.05, y - 2.3), (x + q * 1.6, y - 3.4)], 6, False), '#6b5230', .04)
    for s in (-1, 1):                                                       # sleeves, hands folded in front
        p.line(curve([(x + s * .74, y + .34 + up), (x + s * 1.06, y - .55), (x + s * .72, y - 1.32)], 8, False), '#2c2014', .46)
        p.line(curve([(x + s * .74, y + .34 + up), (x + s * 1.06, y - .55), (x + s * .72, y - 1.32)], 8, False), '#d9ba7e' if s < 0 else '#6a5436', .40)
    p.poly(curve([(x - .50, y - 1.45), (x - .62, y - .7), (x - .84, y + .1), (x - .74, y + .55 + up), (x - .24, y + .80), (x + .24, y + .80), (x + .74, y + .55 + up), (x + .84, y + .1), (x + .62, y - .7), (x + .50, y - 1.45)], 8), cloth, edge='#2c2014', ew=.035)
    p.line([(x - .50, y - 1.44), (x + .50, y - 1.44)], '#4a2a1a', .13)
    p.poly(curve([(x - .05, y - 1.45), (x - .55, y - 1.25), (x - .60, y - 1.75), (x - .1, y - 1.6), (x + .1, y - 1.6), (x + .60, y - 1.75), (x + .55, y - 1.25), (x + .05, y - 1.45)], 6), '#6a3a24', edge='#2c140a', ew=.03)
    for q in (-.34, .34):
        p.line(curve([(x + q * 1.5, y + .62), (x + q * 1.15, y - .4), (x + q * .8, y - 1.4)], 6, False), '#6b5230', .025)
    for q in range(9):
        p.disc(x, y + .52 - q * .22, .045, '#f6e6c0', edge='#4a3216', ew=.015)
    p.line([(x + dx, y + .7), (x + dx, y + 1.1)], '#c9a07c', .28)
    p.line(curve([(x - .24, y + .82), (x, y + .74), (x + .24, y + .82)], 6, False), '#f4ead2', .11)
    p.disc(x + dx, y + 1.42, .41, '#3a2015', squash=1.14)
    p.disc(x + dx, y + 1.66, .27, '#4a2a1a', edge='#24120a', ew=.03)
    for q in (-.14, 0, .14):
        p.line(curve([(x + dx + q - .08, y + 1.44), (x + dx + q * .4, y + 1.66), (x + dx + q + .08, y + 1.88)], 5, False), '#7a4a2e', .035)
    p.line(curve([(x + dx - .41, y + 1.3), (x + dx - .40, y + 1.55), (x + dx - .22, y + 1.92)], 6, False), '#f0ba68', .035, .9)


def street(f, lv, skin):
    """The front of the house slides over the cut, as far as `skin` says (0 to 1)."""
    if skin <= 0:
        return
    edge = mix(-13.2, 13.2, skin)
    f.art(front(), keep=(None, edge) if skin < 1 else None, rough=.5)
    with f.world() as p:
        for x0, y0, x1, y1, n in PANES:
            if x1 > edge:
                continue
            a = lv[n]
            if a > .03:
                b = min(1, a * .95) * (.45 if n == 'att' and x0 > 0 else 1)
                p.box(x0, y0, x1, y1, p.shade(0, y1, 0, y0, [(0, '#f2b850', b), (.55, '#ffdf98', b), (1, '#d88a34', b)]))
            if n == 'att' and x0 < 0 and a > .3:                               # caught in his own light
                s = .4 * math.sin(f.t * 1.6)
                with p.clip([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]):
                    gentleman(p, (x0 + x1) / 2 + s, y0 - 2.5, 5.6, 1, ((-30, 20), (-60, -10)), flat='#1a0e06')
            muntins(p, x0, y0, x1, y1, '#4a3a22' if a > .2 else '#7d765c')
            p.lamp((x0 + x1) / 2, (y0 + y1) / 2, 6.5, (1, .74, .34), .46 * min(1.2, a) * (.4 if n == 'att' and x0 > 0 else 1))


def post(p, x, t, y=-1.6, h=12.6):
    """A street lamp in front of the house."""
    p.line([(x, y), (x, y + h)], '#0a100e', .42)
    p.line([(x - .08, y), (x - .08, y + h)], '#3f5a50', .08)
    p.box(x - .7, y, x + .7, y + 1.5, '#0a100e', r=.15)
    p.line([(x - 1.1, y + h - 1.3), (x + 1.1, y + h - 1.3)], '#0a100e', .18)
    q = y + h
    p.lamp(x, q + 1.1, 11, (1, .78, .42), .55 + .03 * math.sin(t * 13))
    p.poly([(x - .62, q), (x + .62, q), (x + .98, q + 2.0), (x - .98, q + 2.0)], '#ffe2a0', .92, edge='#0a100e', ew=.16)
    flame(p, x, q + .3, 1.0, t, 1.3)
    p.poly([(x - 1.2, q + 2.0), (x + 1.2, q + 2.0), (x + .35, q + 2.9), (x - .35, q + 2.9)], '#0a100e')
    p.disc(x, q + 3.1, .22, '#0a100e')


def pavement(f, k=1.):
    with f.world() as p:
        p.box(-60, -3.2, 60, 0, p.shade(0, 0, 0, -3.2, [(0, '#6d7a66'), (1, '#4a5648')]), k)
        for x in np.arange(-40, 41, 3.4):
            p.line([(x, 0), (x * 1.12, -3.2)], '#2a332a', .08, k)
        p.box(-60, -3.9, 60, -3.2, '#8a927a', k)
        p.box(-60, -40, 60, -3.9, p.shade(0, -3.9, 0, -22, [(0, '#2f3a32'), (1, '#0a100e')]), k)
        for n in range(16):
            y, s = -4.6 - n * .62 - n * n * .05, 1 + n * .09
            for x in np.arange(-20 * s + (n % 2) * .7 * s, 22 * s, 1.4 * s):
                p.disc(x, y, .60 * s, '#4a584c' if (n * 7 + int(x * 3)) % 3 else '#3a463c', k, squash=.42)
                p.line([(x - .3 * s, y + .14 * s), (x + .25 * s, y + .17 * s)], '#b89a62', .05 * s, .35 * k)


def draw(f):
    i = f.i
    if i == 13:
        return notebook(f)
    lv = lights(f)
    f.view(*camera(f))
    if i == 10:
        f.shake(3 * max(0, 1 - f.since(10, .1) / .35))
    skin = f.k(11, -.12, .55) * (1 - f.k(12, .0, .45)) if i in (11, 12) else 1 - f.k(15, .02, .85) if i in (14, 15) else 0.
    stage = f.k(1, -.05, .65) * (1 - f.k(2, -.10, .55)) if i in (1, 2) else 0.
    outside(f)
    smoke(f)
    ground(f)
    xray = f.k(7, 0, .3) * (1 - f.k(8, .1, .5)) if i in (7, 8) else 0.
    if skin < 1:
        rooms(f, lv, 1 - .45 * xray, 1 - .50 * xray)
        with f.world() as p:
            furniture(p, f.t, lv)
        pipes(f, lv, .35 + .65 * xray if i in (6, 7) else .15, rush=cl(lv['att'] - .3) if i in (0, 9, 10, 11) else .1)
        with f.world() as p:
            for n in ROOMS:
                lamp(p, n, lv[n], f.t)
        people(f, lv)
        if i == 3:
            for n, t0 in enumerate(steps(f)):
                x = -5.6 + 2.0 * (t0 - f.q[3][0]) + (.8 if n % 2 else .2)
                f.burst(x, BED[1], t0, 44, 4.2, '#fff0cc', .085, 1.1, seed=n, gravity=11, up=False)
        f.art(shell())
    if skin > 0:
        if i in (14, 15) or skin > .5:
            pavement(f, ss(skin * 2 - .2))
        street(f, lv, skin)
        with f.world() as p:
            if i == 11:
                a = ss(f.since(11, .3) / .5)                                  # the attic window gives him away
                p.poly([(-6.3, 25.4), (-3.1, 25.4), (6, -4), (-17, -4)], p.shade(-4.7, 28, -5.5, 2, [(0, '#ffcf70', .42 * a), (1, '#ffcf70', 0.)]))
                p.poly([(-6.3, 29.6), (-3.1, 29.6), (4, 52), (-22, 52)], p.shade(-4.7, 28, -8, 50, [(0, '#ffcf70', .34 * a), (1, '#ffcf70', 0.)]))
            if i in (11, 14, 15):
                if i == 11:
                    gentleman(p, -10.9, -4.2, 11.4, 1, ((38, 52), (-96, -88)), hat='bowler', coat='#221d16', look=24, edge='#d8a848')
                else:
                    k = f.k(14, .05, .5)
                    p.c.push_group()
                    p.box(7.0, 1.6, 9.4, 8.8, p.shade(0, 8.8, 0, 1.6, [(0, '#ffcf70'), (1, '#ffe9b8')]))
                    p.poly([(7.0, 1.6), (6.0, 1.3), (6.0, 9.0), (7.0, 8.8)], '#2b6350', edge='#0f2a20', ew=.07)
                    p.poly([(7.0, 1.6), (9.4, 1.6), (11.6, -3.2), (4.2, -3.2)], p.shade(0, 1.6, 0, -3.2, [(0, '#ffd98a', .7), (1, '#ffd98a', 0.)]))
                    p.lamp(8.2, 5.4, 7, (1, .78, .4), .5)
                    lady(p, 7.6, 1.2, 5.5, 1, ((mix(-60, -14, k), mix(-20, 6, k)), (-70, -10)), look=-4 + 2 * math.sin(f.t * 2.4))
                    q = 7.6 + 5.5 * .30 * mix(.7, 1, k)
                    p.box(q, 4.95 + .4 * k, q + .72, 5.55 + .4 * k, '#1c4636', edge='#f0c468', ew=.05)
                    lady(p, 11.6, -.6, 5.7, -1, ((mix(-80, 14, k), mix(-60, 30, k)), (-95, -80)), look=6 + 3 * math.sin(f.t * 5) * k, dress='#5d7f8a', bonnet='#29434c')
                    p.c.pop_group_to_source()
                    p.c.paint_with_alpha(ss(skin * 3 - 1.6))
            post(p, 14.2 if i != 11 else 10.6, f.t) if skin > .4 else None
        fog(f, .42 * skin, '#8fae98', 34, 5, -6, 16 if i == 11 else 9)
    if i in (0, 7, 10, 15) and skin < .5:
        fog(f, .30 * (1 - 2 * skin), '#8fae98', 34, 5, -12, 5)
    theatre(f, stage)
    finish(f)
    if i in (0, 15):
        f.big(0, 'NOTHING CHANGED', 330, 170, WHITE, delay=-.3)
    elif i == 1:
        f.big(1, '1938', 340, 220, GOLD, delay=.45 * (f.q[1][1] - f.q[1][0]))
    elif i == 2 and f.since(2) > .60 * (f.q[2][1] - f.q[2][0]):
        f.big(2, 'EVERY NIGHT', 430, 170, WHITE, delay=.60 * (f.q[2][1] - f.q[2][0]))
    elif i == 4:
        f.big(4, 'ALL IN HER HEAD', 440, 170, RED, delay=.58 * (f.q[4][1] - f.q[4][0]))
    elif i == 7:
        f.big(7, 'ONE PIPE', 330, 200, GOLD, delay=.42)
    elif i == 9:
        f.big(9, "IT'S HIM", 420, 220, RED, delay=.0)
    elif i == 10:
        a, b = f.k(10, .05, .15), f.k(10, .50 * (f.q[10][1] - f.q[10][0]), .15)
        f.tag('HIS', LAMP['att'][0] + 2.0, LAMP['att'][1] + 1.9, GOLD, a, 84)
        f.tag('HERS', LAMP['par'][0] + 1.7, LAMP['par'][1] + 1.0, '#8fd0c0', b, 84)
    elif i == 12:
        f.big(12, 'SHE WAS RIGHT', 420, 190, GOLD, delay=.38)


def cover(f):
    lv = dict(kit=.35, par=.30, bed=.25, att=1.35)
    f.view(-1.4, 17.4, 40, 1225)
    outside(f)
    smoke(f)
    ground(f)
    rooms(f, lv)
    with f.world() as p:
        furniture(p, f.t, lv)
    pipes(f, lv, .9)
    with f.world() as p:
        for n in ROOMS:
            lamp(p, n, lv[n], f.t)
        chair(p, -5.4, 2.2)
        table_for_two(p)
        lady(p, -5.1, 3.15, 5.4, 1, ((-48, 12), (-40, 2)), sit=True, look=18)
        searcher(p, .2, 1.6, 1.)
    f.art(shell())
    finish(f, .95, 160)
    f.s.text('THE LAMP', 540, 365, 215, WHITE, outline=.07, fit=980)
    f.s.text('KNEW', 540, 585, 235, GOLD, outline=.07, fit=980)


def sound(m):
    m.score('noir')
    n = lambda i, k: m.at(i) + k * (m.q[i][1] - m.q[i][0])
    hiss = lambda d, g, t, pan=0.: m.fx(m.rush(d, 2200, 7000), t, g, pan)
    m.fx(m.boom(2.4, 38), 0, .7)
    hiss(1.5, .20, .05)
    m.fx(m.whoosh(.9, 250, 1800, False), .10, .45)
    m.fx(m.whoosh(1.1, 200, 1600), m.at(1) - .15, .45)                         # curtains, and an audience
    m.fx(m.crowd(1.9), m.at(1) + .1, .5)
    m.fx(m.bell(2.4, 523), n(1, .45), .5)
    m.fx(m.whoosh(.7), m.at(2) - .15, .4)
    for k in range(4):
        m.fx(m.knock(150), m.at(2) + .12 + k * .28, .45, .2 + .15 * k)
    m.fx(m.knock(80), n(2, .50), 1., .5)
    m.fx(m.clank(240), n(2, .50) + .05, .25, .5)
    m.fx(m.whoosh(1.0, 200, 1500, False), n(2, .60), .5)
    for k, t in enumerate(t_ for t_ in boots(m.q)):
        m.fx(m.knock(92), t, 1.0, -.3 + .12 * k)
        m.fx(m.groan(.5, 130, 105), t + .03, .35, -.3 + .12 * k)
    m.fx(m.boom(1.8, 40), m.at(4), .6)
    m.fx(m.groan(1.8, 70, 55), n(4, .5), .5)
    for k, u in enumerate((.18, .42, .68)):
        m.fx(m.ping(74 - 4 * k, 1.6), n(5, u), .32)
        m.fx(m.whoosh(.6, 200, 1400, False), n(5, u), .4)
    for k in range(int((m.q[5][1] - m.at(5)) * 2)):
        m.fx(m.tick(900), m.at(5) + k * .5, .30, .3)
    m.fx(m.whoosh(1.3, 300, 4000), m.at(6), .6)
    hiss(1.8, .28, m.at(6))
    for k in range(4):
        m.fx(m.ping(67 + 4 * k, 1.2), m.at(7) + .30 + .30 * k, .34, -.4 + .25 * k)
        m.fx(m.flames(.5), m.at(7) + .26 + .30 * k, .4)
    m.fx(m.crack(), n(8, .55), .35, -.2)
    m.fx(m.flames(1.2), n(8, .55), .6, -.2)
    m.fx(m.boom(2.6, 34), m.at(9), 1.)
    m.fx(m.flames(2.2), m.at(9), .6)
    for k in range(5):
        m.fx(m.knock(210 + 40 * (k % 2)), m.at(9) + .5 + k * .31, .35, .3)
    m.fx(m.whoosh(.6, 300, 5000), m.at(10) + .08, .6)
    m.fx(m.whoosh(.9, 200, 2500, False), n(10, .52), .6)
    m.fx(m.boom(1.8, 36), n(10, .55), .8)
    m.fx(m.bell(2.6, 330), n(11, .55), .6)
    m.fx(m.rush(2.6, 200, 700), m.at(11), .35)
    for k in range(4):
        m.fx(m.ping(62 + (0, 4, 7, 12)[k], 1.8), m.at(12) + .10 + .09 * k, .36)
    for k in range(int((m.q[13][1] - m.at(13)) * 9)):
        m.fx(m.rush(.07, 2500, 6000), m.at(13) + .05 + k * .11, .24 * (k % 5 != 4), .1)
    for k in range(5):
        m.fx(m.tick(2100), m.at(13) + k * .4, .28, .4)
    m.fx(m.clank(300), m.at(14) - .05, .35, .3)
    m.fx(m.rush(2.0, 200, 800), m.at(14), .3)
    m.fx(m.whoosh(1.2, 250, 2400, False), m.at(15) - .05, .5)


def boots(q):
    class T:
        pass
    T.q = q
    return steps(T)
