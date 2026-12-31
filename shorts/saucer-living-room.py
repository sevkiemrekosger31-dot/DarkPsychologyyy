"""A flying saucer cut open over a snowy suburb: a living room full of believers upstairs, and a hidden deck with note-takers under the carpet.

Units: the saucer is 132 wide around (0, 0), its floor is y = 1. Looks like a painted lobby card of a 1950s science fiction picture: black night, mint beam, mustard lamps.
"""
import functools
import math

import numpy as np

from studio.cut import C, Art, cl, col, eo, mix, ss
from studio.mind import curve, mix_hex

ID = 'saucer-living-room'
TOPIC = 'The failed prophecy of 1954 and the observers inside the group'
KIND = 'case file'
OBJECT = 'a flying saucer with a living room inside'
TITLE = 'Almost a Third of This UFO Cult Were Undercover Researchers'
ABOUT = ('In December 1954 a small group near Chicago waited for a flying saucer, and at times almost a third of it were secret observers. When Prophecy Fails (1956) made the night famous. A 2025 paper by Thomas Kelly, based on the '
         'researchers\' own archive, says observers steered the group and that the faithful soon scattered. Other scholars agree about the ethics but think the wider idea, '
         'cognitive dissonance, survives. The saucer with a hidden deck is a picture.')
TAGS = ['Dark Psychology', 'Cults', 'When Prophecy Fails', 'Cognitive Dissonance', 'Psychology Facts', 'UFO']
SOURCES = [
    ('The archive study: a researcher treated as a spiritual authority, an observer inventing dreams and automatic writing, the group dissolving, the prophecy given up (Kelly, 2025)', 'https://gwern.net/doc/psychology/cognitive-bias/2025-kelly.pdf'),
    ('Midnight, the metal removed from clothes, the slower clock, the message at 4:45 a.m.; almost one third of the members were participant observers', 'https://en.wikipedia.org/wiki/When_Prophecy_Fails'),
    ('Observers about a third of the membership, and a historian who disagrees with parts of the critique', 'https://thedebrief.org/alarm-bells-went-off-new-research-takes-a-critical-look-at-the-landmark-ufo-cult-study-when-prophecy-fails/'),
]
LINES = [
    ('Almost a *third* of this UFO cult|was *undercover.*', None, .28),
    ('December 1954, near Chicago.|A woman says a great *flood* is coming.', 'December, nineteen fifty-four, near Chicago. A woman says a great flood is coming.', .22),
    ('But at *midnight,* a visitor will knock|and lead the faithful to a *saucer.*', None, .26),
    ('So they pull the *metal*|out of their clothes. Even zippers.', None, .28),
    ('Midnight. *Nobody.*|Then someone finds a *slower* clock.', None, .32),
    ('Near five in the morning, a new message:|your light *saved the world.*', None, .30),
    ('A famous book told the rest.|The proof failed, and the faith *grew.*', None, .32),
    ('Now look under the *carpet.*', None, .50),
    ('The spies were *psychologists,*|and observers they *paid.*', None, .28),
    ('The leader even took one of them|for a *holy messenger.*', None, .28),
    ("In 2025, someone read the scientists' notes.|One observer had *faked* visions.", "In twenty twenty-five, someone read the scientists' notes. One observer had faked visions.", .30),
    ('And that growing faith?|The group soon fell *apart.*', None, .30),
    ('People do cling to bad ideas.|But this was never *clean* proof.', None, .30),
    ('So when a whole room is certain,|ask who *sent* them.', None, .32),
    ('Because that *night...*', None, .08),
]
INK, NIGHT, PINE, MINT, PALE, MUSTARD, CREAM, CORAL, OLIVE, BARK = '#07100e', '#0b1f1b', '#17443a', '#7dffc4', '#d9ffe9', '#f2b632', '#f7ecc9', '#ef6148', '#6f7a34', '#4a2d1c'
SKINS = ('#efc39a', '#b87a4e', '#f6d6b4', '#8a5533')
HAIR = ('#2a1a12', '#7a4522', '#c9a15a', '#3b3a38', '#a33f24')
COATS = (CORAL, OLIVE, '#c98a2e', '#3f7f6d', '#8c3f35', '#d9c79a', '#5c6b7a', '#a8602c')


def cue(q, i, n=1):
    w = [len(p.replace('*', '')) + 3 for p in LINES[i][0].split('|')]
    return q[i][0] + (q[i][1] - q[i][0]) * sum(w[:n]) / sum(w)


def word(p, text, x, y, size, colour=CREAM, a=1., turn=0., fit=None):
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
    c.move_to(-w / 2, 0)
    c.set_source_rgba(*col(colour, a))
    c.show_text(text)
    c.restore()


def theremin(f, i, text, y=320, size=190, tone=MUSTARD, delay=.05, end=None, still=False):
    """Lobby-card lettering: every letter floats on its own, as if somebody played it on a theremin."""
    if f.clean and not still:
        return
    t0 = f.q[i][0] + delay
    t1 = end if end else f.q[i + 1][0] - .06 if i + 1 < len(f.q) else f.total + 1
    if not still and not t0 <= f.t < t1:
        return
    s, c = f.s, f.s.c
    size = min(size, size * 950 / s.width(text, size))
    u = 9 if t0 < .1 or still else (f.t - t0) / .3
    x = 540 - s.width(text, size) / 2
    s.font(size)
    spots = []
    for k, ch in enumerate(text):
        w = c.text_extents(ch)[4]
        rise = 0 if u > 1 + k * .12 else (1 - eo(cl(u - k * .08))) * 160
        spots.append((ch, x + w / 2, y + 13 * math.sin(k * .95 + f.t * 3.2) + rise, 3.2 * math.sin(k * 1.7 + f.t * 2.3), w))
        x += w
    for layer in range(3):
        for ch, cx, cy, turn, w in spots:
            c.save()
            c.translate(cx, cy)
            c.rotate(math.radians(turn))
            c.transform(C.Matrix(1, 0, -.10, 1, 0, 0))
            if layer == 0:
                c.move_to(-w / 2 + size * .045, size * .055)
                c.text_path(ch)
                c.set_line_join(C.LINE_JOIN_ROUND)
                c.set_source_rgba(*col('#1f8f68'))
                c.set_line_width(size * .12)
                c.stroke_preserve()
                c.fill()
            elif layer == 1:
                c.move_to(-w / 2, 0)
                c.text_path(ch)
                c.set_line_join(C.LINE_JOIN_ROUND)
                c.set_source_rgba(*col(INK))
                c.set_line_width(size * .11)
                c.stroke()
            else:
                c.move_to(-w / 2, 0)
                c.text_path(ch)
                g = C.LinearGradient(0, -size * .85, 0, 0)
                g.add_color_stop_rgba(0, *col(mix_hex(tone, '#ffffff', .55)))
                g.add_color_stop_rgba(.55, *col(tone))
                g.add_color_stop_rgba(1, *col(mix_hex(tone, CORAL, .45)))
                c.set_source(g)
                c.fill()
            c.restore()


# --- the night -------------------------------------------------------------------------------------------------
def night(f, glow=.5, tone=PINE, stars=.9, mid=0.):
    f.sky([(f.cy - 1000 / f.z, INK), (mid - 60, tone), (mid + 20, NIGHT), (f.cy + 960 / f.z, '#030706')], 0)
    r = np.random.default_rng(12)
    x_ = f.s
    for a, b, c in r.random((150, 3)):
        tw = .55 + .45 * math.sin(f.t * 3 + a * 40)
        x_.dot(a * 1080, b * 1000, 1.2 + 2.0 * c ** 3, col(PALE if c < .8 else MUSTARD)[:3], stars * tw * (1 - b * .75))


def house(p, x, y, w, seed=0, lit=False):
    r = np.random.default_rng(seed)
    h, tone = w * .42, ('#2b4038', '#3d3a2a', '#4a3027', '#24403f')[seed % 4]
    p.box(x + w * .22, y + h, x + w * .34, y + h * 1.75, '#3a221a', edge=INK, ew=.35)              # chimney
    p.box(x + w * .20, y + h * 1.72, x + w * .36, y + h * 1.86, PALE)
    p.box(x - w / 2, y, x + w / 2, y + h, tone, edge=INK, ew=.5)
    for k in range(5):
        p.line([(x - w / 2, y + h * k / 5), (x + w / 2, y + h * k / 5)], INK, .2, .4)
    p.poly([(x - w * .60, y + h), (x + w * .60, y + h), (x + w * .06, y + h * 1.62), (x - w * .06, y + h * 1.62)], '#1b2b27', edge=INK, ew=.5)
    p.poly(curve([(x - w * .62, y + h * .98), (x - w * .30, y + h * 1.24), (x - w * .06, y + h * 1.70), (x + w * .06, y + h * 1.70), (x + w * .32, y + h * 1.22), (x + w * .62, y + h * .98), (x + w * .3, y + h * 1.10), (x, y + h * 1.36), (x - w * .3, y + h * 1.12)], 5), PALE, edge=INK, ew=.35)
    for k in (-.30, .30):
        on = lit or r.random() < .35
        p.box(x + w * (k - .10), y + h * .32, x + w * (k + .10), y + h * .72, MUSTARD if on else '#0d1a17', edge=INK, ew=.4)
        p.line([(x + w * k, y + h * .32), (x + w * k, y + h * .72)], INK, .3)
        if on:
            p.lamp(x + w * k, y + h * .5, w * .4, (1, .75, .3), .35)
    p.box(x - w * .08, y, x + w * .08, y + h * .62, CORAL if lit else '#5a2f24', edge=INK, ew=.4)


@functools.lru_cache(None)
def suburb():
    def paint(p):
        for k in range(9):                                                          # the far row
            house(p, -124 + k * 31, 15 + 1.5 * math.sin(k * 2.1), 17, k + 20)
        p.poly([(-150, 15)] + [(x, 15 + 1.8 * math.sin(x * .06)) for x in np.arange(-150, 151, 5)] + [(150, -60), (-150, -60)], '#5f8f7e')
        for k in (-3, -2, -1, 1, 2, 3):
            house(p, k * 38, 2 + 1.2 * math.sin(k), 27, k + 4)
        house(p, 0, 1, 32, 5, True)
        p.poly([(-150, 2)] + [(x, 2.2 + 1.6 * math.sin(x * .05 + 1)) for x in np.arange(-150, 151, 5)] + [(150, -130), (-150, -130)], p.shade(0, 4, 0, -60, [(0, '#cfeedd'), (.35, '#7fb8a0'), (1, '#1c4a3e')]))
        r = np.random.default_rng(5)
        for x in (-88, -57, -20, 20, 58, 92):                                       # bare trees
            for a in (-26, -9, 10, 27):
                u = math.radians(90 + a)
                p.line([(x, 0), (x, 9), (x + 15 * math.cos(u), 9 + 14 * math.sin(u))], INK, .9)
                p.line([(x + 9 * math.cos(u), 9 + 8 * math.sin(u)), (x + 9 * math.cos(u) + 4 * r.normal(), 22)], INK, .45)
    return Art(-150, -130, 150, 46, 9, paint, grain=.05)


def snow(f, a=.8, n=90):
    f.rain(n, 11, .42, PALE, f.cy + 940 / f.z, f.cy - 1000 / f.z, f.cx - 90, f.cx + 90, a, seed=6, slant=.12)


# --- people of 1954: hats, coats, no faces ------------------------------------------------------------------------
def ol(p, pts, tone, w, edge=.022):
    p.line(pts, INK, w + 2 * edge)
    p.line(pts, tone, w)


def soul(p, x, y, h, n=0, face=1, arms=((.18, .30), (-.16, .32)), hat=False, lady=None, tone=None, sit=False, step=0., lean=0., phones=False, shirt=False):
    """n picks coat, hair and skin. arms are the two hands, in heights, measured from the feet."""
    lady = n % 2 == 1 if lady is None else lady
    tone, hair, skin = tone or COATS[n % 8], HAIR[(n * 3 + 1) % 5], SKINS[(n * 5 + 2) % 4]
    dark, d = mix_hex(tone, INK, .4), -.20 if sit else 0
    with p.at(x, y, lean, h, sx=h * face):
        if sit:
            for k in (.02, .07):
                ol(p, [(0, .28), (.22 + k, .28), (.23 + k, .03)], '#2c2a26', .075)
        else:
            for k in (-1, 1):
                ol(p, [(.03 * k, .42), (.06 * k + .10 * step * k, .03)], '#2c2a26' if not lady else skin, .07 if not lady else .045)
                p.line([(.06 * k + .10 * step * k - .02, .02), (.06 * k + .10 * step * k + .06, .02)], INK, .05)
        p.line([(-.06, .70 + d), (arms[1][0] * .6 - .05, (arms[1][1] + .70 + d) / 2 - .02), arms[1]], INK, .115)
        p.line([(-.06, .70 + d), (arms[1][0] * .6 - .05, (arms[1][1] + .70 + d) / 2 - .02), arms[1]], dark, .075)
        low = .26 + d if not shirt else .40 + d
        body = curve([(-.10, .77 + d), (.10, .77 + d), (.14, .62 + d), (.12 if not lady else .10, .48 + d), (.17 if not shirt else .12, low), (-.17 if not shirt else -.12, low), (-.12 if not lady else -.10, .48 + d), (-.14, .62 + d)], 5)
        p.poly(body, p.shade(-.15, 0, .16, 0, [(0, mix_hex(tone, '#ffffff', .22)), (.6, tone), (1, dark)]), edge=INK, ew=.024)
        if not shirt:
            p.line([(.02, .76 + d), (.03, low)], INK, .014)
            for v in (.66, .56, .46):
                p.disc(.06, v + d, .012, CREAM)
        p.line([(0, .76 + d), (0, .82 + d)], skin, .07)
        p.disc(.01, .89 + d, .092, skin, edge=INK, ew=.022, squash=1.1)
        if lady:
            p.poly(curve([(-.10, .82 + d), (-.13, .92 + d), (-.05, 1.01 + d), (.07, 1.0 + d), (.10, .94 + d), (.02, .95 + d), (-.03, .88 + d), (-.05, .80 + d)], 6), hair, edge=INK, ew=.016)
        else:
            p.poly(curve([(-.09, .85 + d), (-.10, .95 + d), (0, 1.0 + d), (.09, .97 + d), (.06, .93 + d), (-.04, .93 + d), (-.05, .85 + d)], 6), hair, edge=INK, ew=.014)
        if hat:
            p.poly([(-.085, .955 + d), (-.07, 1.07 + d), (.08, 1.07 + d), (.095, .955 + d)], dark, edge=INK, ew=.02)
            p.line([(-.15, .955 + d), (.16, .955 + d)], INK, .055)
            p.line([(-.14, .955 + d), (.15, .955 + d)], dark, .026)
        if phones:
            p.line(curve([(-.03, .90 + d), (-.05, 1.0 + d), (.03, 1.03 + d), (.06, .96 + d)], 6, False), CREAM, .026)
            p.disc(-.01, .88 + d, .045, MINT, edge=INK, ew=.018)
        ax, ay = arms[0]
        p.line([(.05, .70 + d), (ax * .55 + .06, (ay + .70 + d) / 2 - .02), (ax, ay)], INK, .12)
        p.line([(.05, .70 + d), (ax * .55 + .06, (ay + .70 + d) / 2 - .02), (ax, ay)], tone, .078)
        p.disc(ax, ay, .042, skin, edge=INK, ew=.016)


def notebook(p, x, y, s, turn=0., tone=MINT):
    with p.at(x, y, turn, s):
        p.box(-.5, -.65, .5, .65, tone, edge=INK, ew=.09)
        for k in range(4):
            p.line([(-.32, .34 - k * .24), (.32 - .2 * (k == 3), .34 - k * .24)], INK, .07)
        for k in range(5):
            p.disc(-.4 + k * .2, .65, .06, CREAM, edge=INK, ew=.03)


# --- the saucer ---------------------------------------------------------------------------------------------------------
TOP = curve([(-66, 0), (-55, 8), (-41, 21), (-24, 30.5), (0, 33.5), (24, 30.5), (41, 21), (55, 8), (66, 0)], 8, False)
LOW = curve([(66, 0), (54, -11.5), (38, -22), (18, -28), (-18, -28), (-38, -22), (-54, -11.5), (-66, 0)], 8, False)
CUT = [(-47, 1), (-44, 9), (-39, 14.5), (-34, 22), (-24, 25.5), (-10, 28.8), (4, 28.0), (17, 28.6), (28, 24.6), (36, 20.5), (41, 12), (46, 8), (48, 1)]
DECK = [(-46, -1.4), (47, -1.4), (45, -9), (37, -15.4), (29, -21.4), (15, -25), (-14, -25.2), (-28, -21.8), (-37, -15.8), (-45, -9.4)]


@functools.lru_cache(None)
def hull():
    """Riveted skin and dome, without the two openings."""
    def paint(p):
        dome = curve([(-19, 31), (-16, 41), (0, 48), (16, 41), (19, 31)], 8, False)
        p.poly(dome, p.shade(-16, 46, 16, 30, [(0, '#dfffee'), (.45, '#3fae86'), (1, '#0f3a30')]), edge=INK, ew=1.1)
        p.line(curve([(-13, 35), (-10, 41), (-3, 45)], 6, False), '#ffffff', 1.2, .8)
        p.line([(0, 48), (0, 54)], INK, 1.3)
        p.disc(0, 55, 2.0, CORAL, edge=INK, ew=.6)
        p.poly(TOP + LOW, p.shade(-40, 34, 30, -24, [(0, '#f4fbe9'), (.35, '#a9c4b0'), (.7, '#5a8072'), (1, '#28483f')]), edge=INK, ew=1.3)
        with p.clip(TOP + LOW):
            for q, a in (((-90, 0, 90, 1.6), .5), ((-90, -1.6, 90, 0), .35)):
                p.box(*q, '#ffffff' if q[3] > 1 else INK, a)
            for k in range(-6, 7):                                                    # plates
                p.line(curve([(k * 5.5, 34), (k * 9.4, 14), (k * 11, 0)], 6, False), INK, .3, .45)
                p.line(curve([(k * 11, 0), (k * 7.5, -17), (k * 5, -29)], 6, False), INK, .3, .45)
            for x in np.arange(-60, 61, 4.):
                p.disc(x, 2.6, .42, INK, .6)
                p.disc(x, -2.6, .42, INK, .6)
        p.poly(curve([(-18, -27.6), (-12, -32), (12, -32), (18, -27.6)], 6), '#24473e', edge=INK, ew=.9)
        p.poly([(-11, -31.4), (11, -31.4), (8, -34), (-8, -34)], MINT, edge=INK, ew=.7)
    return Art(-68, -36, 68, 58, 13, paint, grain=.06)


@functools.lru_cache(None)
def parlor():
    """The room of a family house, 1954, wallpaper and all."""
    def paint(p):
        with p.clip(CUT):
            p.box(-50, 0, 50, 32, p.shade(0, 30, 0, 0, [(0, '#8a6a2a'), (1, '#c99638')]))
            for a in range(-7, 8):                                                     # atomic pattern
                for b in range(5):
                    x, y = a * 7.2 + (b % 2) * 3.6, 6 + b * 5.4
                    for k in range(3):
                        u = math.pi * k / 3 + .3
                        p.line([(x - 1.3 * math.cos(u), y - 1.3 * math.sin(u)), (x + 1.3 * math.cos(u), y + 1.3 * math.sin(u))], '#7a5620', .22)
                    p.disc(x, y, .5, CORAL)
            p.box(-50, 1, 50, 3.6, '#5a3a1c', edge=INK, ew=.3)
            p.box(-9, 9.5, 9, 22, '#123a33', edge=INK, ew=.6)                           # window, stars outside
            for a, b in ((-6, 19), (-2, 13), (4, 18), (6, 12), (-5, 11.6)):
                p.disc(a, b, .4, PALE)
            p.line([(0, 9.5), (0, 22)], CREAM, .7)
            p.line([(-9, 15.6), (9, 15.6)], CREAM, .7)
            for s in (-1, 1):
                p.poly(curve([(s * 13, 23.4), (s * 7, 23.4), (s * 9.4, 15), (s * 12.4, 8), (s * 14, 8)], 6), CORAL, edge=INK, ew=.4)
            p.box(-26, 13, -18, 19, CREAM, edge=INK, ew=.5)                               # picture
            p.poly([(-25, 14), (-22.4, 17.4), (-20.6, 15.2), (-19, 16.8), (-19, 14)], PINE)
            p.poly([(-41, 1), (-31, 1), (-36, 19.6)], PINE, edge=INK, ew=.5)              # a small Christmas tree
            for a, b, t in ((-38, 4, CORAL), (-34.6, 5.4, MUSTARD), (-36.8, 8.6, CREAM), (-35, 11, CORAL), (-36.4, 14.4, MUSTARD)):
                p.disc(a, b, .75, t, edge=INK, ew=.2)
            p.disc(-36, 20.4, 1.1, MUSTARD, edge=INK, ew=.3)
            p.line([(33.5, 1), (33.5, 15)], INK, .9)                                       # floor lamp
            p.poly([(29.8, 14), (37.2, 14), (35.4, 19), (31.6, 19)], CREAM, edge=INK, ew=.5)
            p.box(8, 1, 28, 6.2, '#3f7f6d', edge=INK, ew=.6, r=1.4)                          # sofa
            p.box(6.4, 1, 10.4, 9.4, '#4c9680', edge=INK, ew=.6, r=1.6)
            p.box(26, 1, 30, 9.4, '#35705f', edge=INK, ew=.6, r=1.6)
            p.box(10, 5.6, 26.4, 12.4, '#4c9680', edge=INK, ew=.6, r=1.8)
    return Art(-49, 0, 50, 31, 16, paint, grain=.05)


@functools.lru_cache(None)
def under():
    def paint(p):
        with p.clip(DECK):
            p.box(-50, -30, 50, 0, p.shade(0, 0, 0, -26, [(0, '#0f3d33'), (1, '#06201a')]))
            for x in np.arange(-48, 50, 6.):
                p.line([(x, -1), (x, -28)], '#1d5c4c', .3, .7)
            p.line([(-46, -4), (47, -4)], '#2f7a66', .8)
            p.box(-40, -22.4, 40, -21, '#2f7a66', edge=INK, ew=.3)
            for x in (-20, 20):                                                          # tape recorders
                p.box(x - 5.6, -14.2, x + 5.6, -6.2, '#c9bfa0', edge=INK, ew=.5, r=.6)
                p.line([(x - 6.4, -14.6), (x + 6.4, -14.6)], BARK, 1.2)
                p.line([(x - 5, -14.6), (x - 5, -21)], BARK, .9)
                p.line([(x + 5, -14.6), (x + 5, -21)], BARK, .9)
    return Art(-48, -26, 49, 0, 16, paint, grain=.04)


def reels(p, t):
    for x in (-20, 20):
        for k in (-2.5, 2.5):
            p.disc(x + k, -9.6, 2.05, INK)
            for m in range(3):
                a = t * 3 + m * 2.1
                p.line([(x + k, -9.6), (x + k + 1.6 * math.cos(a), -9.6 + 1.6 * math.sin(a))], CREAM, .45)
        p.disc(x + 4.2, -13, .55, CORAL if t % .8 < .4 else '#5a1f18')


def believers(p, t, up=0., n=7):
    """The faithful. up lifts their arms."""
    b = lambda k: .5 * math.sin(t * 2.2 + k * 1.7)
    hand = lambda k: ((mix(.16, .20, up), mix(.34, 1.02 + .02 * math.sin(t * 7 + k), up)), (mix(-.14, -.20, up), mix(.32, .98, up)))
    soul(p, -28, 1.2 + .15 * b(0), 17.4, 0, 1, hand(0), hat=True)
    soul(p, -19.4, 1.2 + .15 * b(1), 15.8, 1, 1, hand(1))
    soul(p, 14.6, 3.8, 15.6, 4, 1, ((.24, .24), (.20, .22)) if up < .1 else hand(2), sit=True, lady=False)
    soul(p, 21.6, 3.8, 15.0, 3, 1, ((.22, .24), (.20, .22)) if up < .1 else hand(3), sit=True)
    soul(p, -9.8, 1.2 + .15 * b(4), 16.6, 5, 1, hand(4))
    soul(p, 2.0, 1.2 + .15 * b(5), 17.6, 2, -1, hand(5), hat=True, lady=False)
    if n > 6:
        soul(p, 40, 1.2 + .15 * b(6), 14.4, 7, -1, hand(6))


def moles(p, t):
    """The people under the carpet."""
    scribble = .03 * math.sin(t * 17)
    for x, n, face in ((-8.6, 2, -1), (8.6, 4, 1), (-31.5, 6, 1), (32, 8, -1)):
        h = 17.4 if abs(x) < 20 else 14
        y = -21 if abs(x) < 20 else -17.8
        soul(p, x, y, h, n, face, ((.30 + scribble, .46), (.20, .42)), shirt=True, tone=CREAM if n != 4 else '#bfe8d4', lady=False, phones=True)
        notebook(p, x + face * h * .36, y + h * .54, h * .24, 14 * face)
    p.line([(1.5, -12), (1.5, 6)], INK, 1.3)                                                 # a periscope behind the sofa table
    p.line([(1.5, -12), (1.5, 6)], '#8fb8a4', .7)
    p.line([(1.5, 6), (3.6, 6)], INK, 1.6)
    p.disc(4.0, 6, .7, MINT)


def beam(p, w=56, y=-92, a=.55):
    p.poly([(-9, -34), (9, -34), (w * .62, y), (-w * .62, y)], p.shade(0, -34, 0, y, [(0, MINT, a), (1, MINT, a * .12)]))
    p.poly([(-5, -34), (5, -34), (w * .32, y), (-w * .32, y)], p.shade(0, -34, 0, y, [(0, '#ffffff', a * .7), (1, MINT, 0)]))


def saucer(f, t, open_=1., deck=1., up=0., crew=True, folk=7, tilt=0., extra=None, dim=0., x=0., y=0.):
    """The cut. deck 0..1 rolls the carpet back from the hidden level."""
    f.art(hull(), x, y, turn=tilt)
    if open_ <= 0:
        return
    f.art(parlor(), x, y, turn=tilt)
    with f.world() as p:
        with p.at(x, y, tilt):
            with p.clip(CUT):
                p.lamp(33.5, 16, 30, (1, .85, .5), .55 * (1 - dim))
                if folk:
                    believers(p, t, up, folk)
                if extra:
                    extra(p)
                if dim:
                    p.box(-50, 0, 50, 32, INK, .72 * dim)
            p.poly(CUT, None, edge=INK, ew=1.7)
            p.poly(CUT, None, edge=CREAM, ew=.7)
    if deck > 0:
        f.art(under(), x, y, turn=tilt, keep=(None, mix(-48, 50, deck)) if deck < 1 else None)
        with f.world() as p:
            with p.at(x, y, tilt):
                edge = mix(-48, 50, deck)
                with p.clip([(-60, -30), (edge, -30), (edge, 8), (-60, 8)]):
                    with p.clip(DECK):
                        p.lamp(0, -7, 26, (.5, 1, .75), .42)
                        if crew:
                            reels(p, t)
                            moles(p, t)
                    p.poly(DECK, None, edge=INK, ew=1.7)
                    p.poly(DECK, None, edge=MINT, ew=.7)
    with f.world() as p:
        with p.at(x, y, tilt):
            if deck > 0:                                                                       # the carpet, rolled back
                r = mix(-48, 50, deck)
                p.box(-47, -1.4, 48, 1.2, CORAL, edge=INK, ew=.6)
                if deck < 1:
                    p.disc(r, 1.6, 3.4, CORAL, edge=INK, ew=.7)
                    p.disc(r, 1.6, 1.8, None, edge=INK, ew=.4)
            for k in range(8):                                                                  # rim lights
                u = (-62, -58, -54, -50, 50, 54, 58, 62)[k]
                on = int(t * 6 + k) % 4 < 2
                p.disc(u, .1, 1.2, MUSTARD if on else '#6a4a18', edge=INK, ew=.35)
                if on:
                    p.lamp(u, .1, 5, (1, .75, .25), .5)


# --- close-ups ---------------------------------------------------------------------------------------------------------------
def clockface(p, x, y, r, minutes, tone=CREAM, name=''):
    p.disc(x + r * .06, y - r * .08, r * 1.08, INK)
    p.disc(x, y, r, tone, edge=INK, ew=r * .10)
    p.disc(x, y, r * .86, None, edge=BARK, ew=r * .03)
    for k in range(12):
        a = math.radians(90 - 30 * k)
        p.line([(x + r * .70 * math.cos(a), y + r * .70 * math.sin(a)), (x + r * .82 * math.cos(a), y + r * .82 * math.sin(a))], INK, r * (.07 if k % 3 == 0 else .035))
    for turn, n, w in ((minutes / 720, .44, .10), (minutes / 60, .66, .06)):
        a = math.radians(90 - 360 * turn)
        p.line([(x - r * .12 * math.cos(a), y - r * .12 * math.sin(a)), (x + r * n * math.cos(a), y + r * n * math.sin(a))], INK, r * w)
    p.disc(x, y, r * .07, CORAL)


def wallpaper(f, a='#8a6a2a', b='#c99638', dots=CORAL):
    f.sky([(f.cy - 1000 / f.z, mix_hex(a, INK, .45)), (f.cy, b), (f.cy + 960 / f.z, a)])
    with f.world() as p:
        for i in range(-9, 10):
            for j in range(-9, 11):
                x, y = i * 13 + (j % 2) * 6.5, j * 11
                for k in range(3):
                    u = math.pi * k / 3 + .3
                    p.line([(x - 2.4 * math.cos(u), y - 2.4 * math.sin(u)), (x + 2.4 * math.cos(u), y + 2.4 * math.sin(u))], '#6f4e1c', .4, .75)
                p.disc(x, y, .9, dots, .8)


def wave(p, x, y, h, t, a=1.):
    """The flood that was promised: one curl over the roofs."""
    pts = [(-150, -60), (-150, h * .55)] + [(-150 + k * 7, h * (.55 + .07 * math.sin(k * .7 + t * 1.6))) for k in range(1, 9)]
    crest = [(-84, h * .70), (-56, h * .92), (-22, h * 1.06), (14, h * 1.02), (40, h * .84), (48, h * .60), (34, h * .52), (22, h * .60), (2, h * .70), (-14, h * .54), (-6, h * .30), (30, h * .12), (150, h * .06), (150, -60)]
    q = [(x + a_, y + b_) for a_, b_ in pts[:2] + curve(pts[2:] + crest[:-1], 6, False) + [crest[-1]]]
    p.poly(q, p.shade(0, y + h, 0, y, [(0, '#5fd9b0'), (.35, '#1f8f74'), (1, '#0c3b33')]), a, edge=INK, ew=1.4)
    for k in range(5):
        p.line(curve([(x - 120, y + h * (.40 - k * .07)), (x - 64, y + h * (.60 - k * .09)), (x - 22, y + h * (.86 - k * .13)), (x + 14, y + h * (.86 - k * .10))], 8, False), PALE, 1.0, .65 * a)
    for k in range(11):
        u = k / 10
        p.disc(x + mix(-26, 48, u), y + h * (1.05 - .42 * u ** 2.2) + 1.6 * math.sin(t * 5 + k), 4.2 - 1.4 * u, PALE, a, edge=INK, ew=.7)


def draw(f):
    i, t, q = f.i, f.t, f.q
    late = cue(q, i) if '|' in LINES[i][0] else q[i][0]
    if i in (0, 14):
        s = f.since(i)
        z = mix(7.35, 7.9, ss(t / 3.2)) if i == 0 else mix(9.4, 7.35, ss(s / 1.5))
        f.view(0, mix(-12, -8, ss(t / 3)) if i == 0 else mix(-2, -12, ss(s / 1.5)), z)
        night(f, mid=-40)
        f.art(suburb(), 0, -92)
        bob = 1.2 * math.sin(t * 1.9) if i == 0 else 1.2 * math.sin((t - f.total) * 1.9)
        with f.world() as p:
            with p.at(0, bob):
                beam(p, 60, -88)
        saucer(f, t, y=bob)
        snow(f)
        f.bloom(.7, 180)
        if i == 0:
            theremin(f, 0, 'SPIES INSIDE', 330, 200, delay=-1)
        else:
            theremin(f, 14, 'STILL SURE?', 330, 200, delay=.15)
    elif i == 1:
        k = ss((t - late + .3) / 1.0)
        f.view(mix(0, 3, k), mix(26, 34, k), mix(11.5, 7.0, k))
        night(f, mid=20)
        with f.world() as p:
            if k > 0:
                wave(p, 0, 4, 92 * k, t)
        f.art(suburb(), 0, 0)
        with f.world() as p:
            w = eo(f.k(1, .10, .25))
            if k <= 0 and w > .05:
                p.box(-30 * w, 41, 30 * w, 53, INK, .9, r=2)
                with p.clip([(-29 * w, 40), (29 * w, 40), (29 * w, 54), (-29 * w, 54)]):
                    word(p, 'OAK PARK, ILLINOIS', 0, 43.6, 8.2, MUSTARD, fit=54)
        snow(f)
        f.bloom(.6, 185)
        theremin(f, 1, 'DEC. 1954', 330, 200, delay=.1, end=late - .05)
        theremin(f, 1, 'THE FLOOD', 330, 210, tone=MINT, delay=late - q[1][0])
    elif i == 2:
        k = ss((t - late + .1) / .7)
        f.view(0, mix(38, 42, k), mix(9.6, 8.6, k))
        wallpaper(f)
        with f.world() as p:
            p.box(-80, -160, 80, 2, p.shade(0, 2, 0, -50, [(0, '#8c3f35'), (1, '#2a120e')]), edge=INK, ew=.8)
            p.box(-25, 1, 25, 82, CREAM, edge=INK, ew=1.2)                                       # the front door
            p.box(-21, 1, 21, 78, '#0d2b25', edge=INK, ew=1.0)
            glow = .35 + .65 * k
            p.lamp(0, 42, 62, (.45, 1, .75), .75 * glow)
            with p.clip([(-21, 1), (21, 1), (21, 78), (-21, 78)]):
                if k > 0:                                                                           # the promised visitor, only as an outline
                    a = k * (.65 + .2 * math.sin(t * 9))
                    p.poly([(-30, 1), (30, 1), (12, 90), (-12, 90)], MINT, .20 * k)
                    p.poly(curve([(-8, 47), (8, 47), (12, 34), (9, 8), (-9, 8), (-12, 34)], 6), None, a, edge=PALE, ew=1.3)
                    p.disc(0, 57, 8.4, None, a, edge=PALE, ew=1.3, squash=1.15)
                    p.line([(-5, 65), (-9, 73)], PALE, 1.1, a)
                    p.line([(5, 65), (9, 73)], PALE, 1.1, a)
                    for s in (-9, 9):
                        p.disc(s, 73.6, 1.7, MINT, a)
                    p.line([(11, 40), (17, 47 + 3 * abs(math.sin(t * 9)))], PALE, 1.3, a)
            door = math.cos(math.radians(77 * k))
            p.poly([(-21, 1), (-21 + 42 * door, 1 - 5 * k), (-21 + 42 * door, 78 + 5 * k), (-21, 78)], p.shade(-21, 0, 21, 0, [(0, '#c94f3a'), (1, '#8c2f24')]), edge=INK, ew=1.1)
            for v0, v1 in ((8, 36), (42, 71)):
                p.poly([(-21 + 42 * door * .16, v0), (-21 + 42 * door * .84, v0 - 2 * k), (-21 + 42 * door * .84, v1 + 2 * k), (-21 + 42 * door * .16, v1)], '#e0705a', edge=INK, ew=.6)
            p.disc(-21 + 42 * door * .91, 38, 1.7, MUSTARD, edge=INK, ew=.6)
            for n in range(3):                                                                      # knocks
                u = cl((t - q[2][0] - .35 - .22 * n) / .25)
                if 0 < u < 1 and k <= 0:
                    p.disc(0, 52, 6 + 20 * u, None, 1 - u, edge=CREAM, ew=1.4)
            clockface(p, 45, 66, 12, 717 + 3 * cl(f.since(2) / 1.6))
            soul(p, -44, -12, 46, 1, 1, ((.24, .60), (.20, .56)))
            soul(p, 44, -14, 48, 0, -1, ((.22, .60), (.18, .56)), hat=True)
        f.bloom(.6, 195)
        theremin(f, 2, 'AT MIDNIGHT', 300, 180, delay=.12, end=late - .05)
        theremin(f, 2, 'YOUR RIDE', 300, 200, tone=MINT, delay=late - q[2][0] + .1)
    elif i == 3:
        k = ss((t - late + .1) / .4)
        f.view(0, mix(36, 32, k), mix(8.6, 10.2, k))
        wallpaper(f, '#1b4a3f', '#3f7f6d', MUSTARD)
        with f.world() as p:
            p.box(-80, -160, 80, -6, p.shade(0, -6, 0, -60, [(0, '#8c3f35'), (1, '#2a120e')]), edge=INK, ew=.8)
            soul(p, -36, -8, 66, 0, 1, ((.26, .56 + .02 * math.sin(t * 14)), (.12, .44)), hat=True)
            soul(p, 37, -8, 62, 3, -1, ((.28, .58 + .02 * math.sin(t * 13)), (.12, .46)))
            p.disc(0, 11, 26, INK, .35, squash=.2)
            p.poly(curve([(-20, 24), (-17, 12), (-8, 6), (8, 6), (17, 12), (20, 24)], 6, False), p.shade(-20, 24, 20, 6, [(0, '#e9f3df'), (1, '#4d6f63')]), edge=INK, ew=1.1)
            r = np.random.default_rng(9)
            for n in range(26):                                                                     # everything metal flies into the bowl
                a, b, c = r.random(3)
                v = cl(f.since(3) * .8 - n * .05)
                if v <= 0:
                    continue
                side = -1 if n % 2 else 1
                x, y = mix(side * (27 + 6 * a), -13 + 26 * b, v), mix(34 + 12 * c, 24 + 5 * a * (1 - abs(b - .5)), v) + 26 * math.sin(math.pi * v)
                with p.at(x, y, 400 * v * side + 90 * c):
                    if n % 3 == 0:                                                                    # a zipper
                        p.line([(-6, 0), (6, 0)], INK, 3.4)
                        for m in range(9):
                            p.line([(-5.4 + m * 1.35, -.9 if m % 2 else .9), (-5.4 + m * 1.35, 0)], '#e9f3df', .7)
                        p.box(2, -1.4, 5, 1.4, MUSTARD, edge=INK, ew=.4)
                    elif n % 3 == 1:
                        p.disc(0, 0, 2.3, MUSTARD, edge=INK, ew=.6)
                        p.disc(-.7, 0, .4, INK)
                        p.disc(.7, 0, .4, INK)
                    else:
                        p.line(curve([(-3, 1), (3, 1), (3.6, -1), (-3.4, -1), (-3.6, .4)], 5, False), INK, 1.4)
                        p.line(curve([(-3, 1), (3, 1), (3.6, -1), (-3.4, -1), (-3.6, .4)], 5, False), '#e9f3df', .7)
            p.poly(curve([(-20, 24), (-17, 12), (-8, 6), (8, 6), (17, 12), (20, 24), (0, 21)], 6), p.shade(-20, 24, 20, 6, [(0, '#f7fff0'), (.5, '#8fae9c'), (1, '#3a5a4f')]), edge=INK, ew=1.1)
        f.bloom(.45, 210)
        theremin(f, 3, 'NO METAL', 300, 210, delay=.15)
    elif i == 4:
        k = ss((t - late + .1) / .5)
        f.view(mix(-20, 0, k), mix(52, 44, k), mix(11.4, 8.4, k))
        wallpaper(f)
        with f.world() as p:
            clockface(p, -29, 57, 25, 725)
            word(p, '12:05', -29, 21.6, 10, CREAM, 1)
            on = eo((t - late) / .3)
            if on > 0:
                with p.at(31, 57 + 60 * (1 - on), 5 * math.sin(t * 9) * math.exp(-2 * (t - late))):
                    clockface(p, 0, 0, 23, 715, '#bff5d9')
                word(p, '11:55', 31, 21.6, 10, MINT, on)
            for n in range(6):                                                                      # heads that look from one to the other
                x = -54 + n * 21.5
                soul(p, x, -58 - 2 * (n % 2), 62, n + 1, 1 if k > .3 else -1, ((.18, .34), (-.14, .34)), hat=n % 3 == 0)
        f.bloom(.5, 205)
        theremin(f, 4, 'NOBODY', 300, 220, tone=CORAL, delay=.42, end=late - .05)
        theremin(f, 4, 'PHEW', 300, 220, tone=MINT, delay=late - q[4][0] + .35)
    elif i == 5:
        k = f.k(5, 0, 2.6)
        f.view(mix(-4, 2, k), mix(34, 36, k), mix(9.6, 10.4, k))
        f.sky([(f.cy - 900 / f.z, '#1c0f09'), (f.cy, '#5a3a1c'), (f.cy + 960 / f.z, '#2a190e')])
        with f.world() as p:
            for y in np.arange(-70, 140, 15):
                p.line([(-80, y), (80, y + 4)], INK, .7, .5)
            p.lamp(-20, 60, 90, (1, .8, .4), .6)
            with p.at(0, 34, -4):
                p.box(-38.4, -34, 41, 31, INK, .4)
                p.box(-40, -32, 40, 34, CREAM, edge=INK, ew=1.0)
                for n in range(8):
                    p.line([(-40, 25 - n * 7.4), (40, 25 - n * 7.4)], '#b7cdb0', .4)
                p.line([(-32, -32), (-32, 34)], CORAL, .5)
                u = cl(f.since(5, .1) / max(.4, late - q[5][0]))
                pen = (-28, 24)
                for n in range(3):                                                                    # first lines: only strokes
                    v = cl(u * 3 - n)
                    if v > 0:
                        pts = [(-28 + 60 * w, 27 - n * 7.4 + 1.9 * math.sin(w * 46 + n) * (.5 + .5 * math.sin(w * 9 + n))) for w in np.linspace(0, v, 60)]
                        p.line(pts, '#1f4a7a', .9)
                        pen = pts[-1]
                m = eo((t - late + .02) / .5)
                word(p, 'WORLD', 3, -7.4, 21, '#1f4a7a', m, fit=62)
                word(p, 'SAVED', 3, -27.6, 21, CORAL, cl(m * 2 - 1), fit=62)
                if t > late:
                    pen = (mix(-28, 37, m), mix(-24, -4, m) + 3 * math.sin(t * 20) * (1 - m))
                p.line([pen, (pen[0] + 15, pen[1] - 22)], INK, 4.4)
                p.line([(pen[0] + 2.4, pen[1] - 3.5), (pen[0] + 15, pen[1] - 22)], MUSTARD, 3.0)
                hx, hy = pen[0] + 13, pen[1] - 19                                                         # a hand in a cardigan
                p.line([(hx + 12, hy - 14), (hx + 104, hy - 152)], INK, 23)
                p.line([(hx + 12, hy - 14), (hx + 104, hy - 152)], '#3f7f6d', 20.6)
                p.line([(hx + 6, hy - 18), (hx + 20, hy - 9)], '#2c5a4d', 4)
                p.poly(curve([(hx - 6, hy + 3), (hx + 4, hy + 8), (hx + 15, hy + 1), (hx + 19, hy - 13), (hx + 8, hy - 19), (hx - 5, hy - 10)], 7), SKINS[0], edge=INK, ew=1.0)
                for w in range(3):
                    p.line(curve([(hx + 11 - w * 2, hy + 3 - w * 5), (hx + 1 - w, hy + 3 - w * 5), (hx - 5, hy - 1 - w * 4.6)], 5, False), INK, .8)
        f.bloom(.4, 215)
        theremin(f, 5, '4:45 A.M.', 290, 200, delay=.12, end=late - .05)
        theremin(f, 5, 'YOU DID IT', 290, 200, tone=MINT, delay=late - q[5][0] + .25)
    elif i == 6:
        k = ss((t - late + .1) / .6)
        f.view(0, mix(38, 40, k), mix(8.4, 8.8, k))
        night(f, tone='#5a2a1e', mid=0)
        with f.world() as p:
            for n in range(18):
                u = 2 * math.pi * n / 18 + t * .1
                p.poly([(0, 42), (150 * math.cos(u), 42 + 150 * math.sin(u)), (150 * math.cos(u + .17), 42 + 150 * math.sin(u + .17))], MUSTARD, .16)
            with p.at(0, 40, -3 + 1.5 * math.sin(t * 1.5)):                                              # the book
                p.box(-31, -39, 38, 38, INK, .5)
                p.poly([(32, -36), (37, -33), (37, 41), (32, 38)], CREAM, edge=INK, ew=.8)
                for n in range(5):
                    p.line([(33 + n * .9, -35 + n * .7), (33 + n * .9, 38 + n * .7)], BARK, .25)
                p.poly([(-34, 38), (32, 38), (37, 41), (-29, 41)], '#fffbe9', edge=INK, ew=.8)
                p.box(-34, -36, 32, 38, p.shade(-34, 38, 32, -36, [(0, '#e8614a'), (1, '#9c3224')]), edge=INK, ew=1.2)
                p.line([(-28, -36), (-28, 38)], '#7a2418', 1.4)
                for n, w in enumerate(('WHEN', 'PROPHECY', 'FAILS')):
                    word(p, w, 2, 23.5 - n * 13.4, 12.6, CREAM, fit=50)
                p.poly(curve([(-13, -19), (0, -15), (15, -19), (0, -22.6)], 6), MINT, edge=INK, ew=.8)
                p.poly(curve([(-6, -16.6), (0, -11), (6, -16.6)], 6), PALE, edge=INK, ew=.7)
                word(p, '1956', 2, -32.4, 6.4, MUSTARD)
            if k > 0:                                                                                      # what it claimed: faith goes up
                x = 45
                p.line([(x, 16), (x, 16 + 58 * k)], INK, 9.4)
                p.line([(x, 16), (x, 16 + 58 * k)], MINT, 6.4)
                p.poly([(x - 9.4, 10 + 62 * k), (x + 9.4, 10 + 62 * k), (x, 24 + 62 * k)], MINT, edge=INK, ew=1.4)
                x = -46
                p.line([(x, 82), (x, 74 - 48 * k)], INK, 9.4)
                p.line([(x, 82), (x, 74 - 48 * k)], CORAL, 6.4)
                p.poly([(x - 9.4, 76 - 48 * k), (x + 9.4, 76 - 48 * k), (x, 62 - 48 * k)], CORAL, edge=INK, ew=1.4)
                word(p, 'PROOF', -45, 1, 10, CORAL, k)
                word(p, 'FAITH', 45, 1, 10, MINT, k)
        f.bloom(.5, 200)
        theremin(f, 6, 'THE LEGEND', 290, 200, delay=.1)
    elif i == 7:
        s = f.since(7)
        f.view(mix(0, -4, ss(s / 1.4)), mix(6, -2, ss(s / 1.2)), mix(8.2, 10.6, ss(s / 1.5)))
        night(f, mid=-40)
        saucer(f, t, deck=ss((s - .25) / 1.0))
        f.bloom(.6, 185)
        theremin(f, 7, 'UNDER IT', 330, 200, tone=MINT, delay=.55)
    elif i == 8:
        k = cl((t - q[8][0] - .35) / 1.1)
        f.view(0, mix(39, 37, ss(f.since(8) / 2)), mix(8.0, 8.7, ss(f.since(8) / 2.6)))
        night(f, mid=0, stars=.5)
        with f.world() as p:
            spy = {1, 4, 8, 12, 15, 19, 21, 25, 28}                                                       # 9 of 30: almost a third
            for row in range(3):
                y, h = 52 - row * 27, 27 + 2 * row
                p.disc(0, y, 72, '#1f5c4c', .55, squash=.05)
                for c in range(10):
                    n = row * 10 + c
                    on = ss(k * 2.2 - .04 * (n * 7 % 30)) if n in spy else 0
                    x = (c - 4.5) * 12.2 + (row % 2) * 1.6
                    if on > 0:
                        p.lamp(x, y + h * .5, 15, (.5, 1, .75), .75 * on)
                    soul(p, x, y + .3 * math.sin(t * 3 + n), h, n, 1 if n % 3 else -1, ((.18, mix(.34, .52, on)), (-.14, mix(.34, .46, on))), hat=n % 4 == 0 and on < .5,
                         tone=mix_hex(COATS[n % 8], MINT, on) if on > 0 else mix_hex(COATS[n % 8], INK, .25 * ss(k * 2)), phones=on > .5, shirt=on > .5)
                    if on > 0:
                        notebook(p, x + (h * .19 if n % 3 else -h * .19), y + h * .54, h * .22 * on, 10, PALE)
        f.bloom(.7, 180)
        theremin(f, 8, 'ALMOST 1 IN 3', 290, 185, tone=MINT, delay=.3)
    elif i == 9:
        k = ss((t - late + .15) / .5)
        f.view(mix(-6, 2, k), mix(36, 38, k), mix(8.8, 9.8, k))
        wallpaper(f)
        with f.world() as p:
            p.box(-80, -160, 80, -4, p.shade(0, -4, 0, -60, [(0, '#8c3f35'), (1, '#2a120e')]), edge=INK, ew=.8)
            x = 22
            if k > 0:
                p.lamp(x, 50, 66 * k, (1, .95, .6), .8 * k)
                for n in range(20):
                    u = 2 * math.pi * n / 20 + t * .4
                    p.poly([(x + 17 * math.cos(u), 58 + 17 * math.sin(u)), (x + 54 * k * math.cos(u - .06), 58 + 54 * k * math.sin(u - .06)), (x + 54 * k * math.cos(u + .06), 58 + 54 * k * math.sin(u + .06))], CREAM, .55 * k)
                p.disc(x, 58, 16 * k, None, k, edge=MUSTARD, ew=2.4)
            soul(p, x, -4, 70, 2, -1, ((.16, .34), (-.30, .42)), tone='#5c6b7a', lady=False)
            notebook(p, x + 70 * .32, 27, 15, -14)                                                          # behind his back
            p.disc(x + 70 * .30, 25.4, 2.6, SKINS[0], edge=INK, ew=1.0)
            soul(p, -29, -6 + .5 * math.sin(t * 3), 60, 1, 1, ((.20, .66), (.18, .64)), tone=CORAL, lean=-3)
            for n in range(5):
                v = (t * .6 + n / 5) % 1
                p.disc(mix(-14, 10, v), 40 + 6 * math.sin(n * 2.2) + 8 * v, 1.0, CREAM, k * math.sin(math.pi * v))
        f.bloom(.5, 200)
        theremin(f, 9, 'A SCIENTIST', 290, 185, delay=.12, end=late - .05)
        theremin(f, 9, 'A SAINT?', 290, 200, tone=CREAM, delay=late - q[9][0] + .1)
    elif i == 10:
        k = ss((t - late + .15) / .5)
        if k < .5:
            s = f.since(10)
            f.view(0, mix(34, 40, ss(s / 2)), mix(9.2, 9.9, ss(s / 2.4)) + 6 * k)
            f.sky([(f.cy - 900 / f.z, '#05120f'), (f.cy, '#1b4a3f'), (f.cy + 960 / f.z, '#0b1f1b')])
            with f.world() as p:
                for a in range(-3, 4):
                    for b in range(-2, 5):
                        if (a, b) == (0, 1):
                            continue
                        x, y = a * 27, b * 24
                        p.box(x - 12.4, y - 10.6, x + 12.4, y + 10.6, p.shade(0, y + 10, 0, y - 10, [(0, '#5f8f7e'), (1, '#2f5f52')]), edge=INK, ew=.9)
                        p.box(x - 6, y + .5, x + 6, y + 6, CREAM, edge=INK, ew=.5)
                        p.box(x - 4, y - 6, x + 4, y - 3.4, MUSTARD, edge=INK, ew=.5, r=1)
                o = eo(cl((s - .2) / .7))
                w = mix(12.4, 31, o)
                p.lamp(0, 34, 60, (1, .85, .5), .5 * o)
                p.box(-w, 6, w, 24 + 6 * o, INK, edge=INK, ew=1)
                for n in range(5):                                                                             # pages rise out of the drawer
                    rise = eo(cl((s - .45 - .12 * n) / .5)) * (40 - 5 * n)
                    if rise > 0:
                        with p.at((n - 2) * 8.6 * o, 14 + rise, (n - 2) * -7 + 2 * math.sin(t * 2 + n)):
                            p.box(-11, -18, 11, 15, CREAM if n % 2 else '#fffbe9', edge=INK, ew=.7)
                            for m in range(6):
                                p.line([(-8, 4 - m * 3.2), (8 - 5 * (m == 5), 4 - m * 3.2)], '#5a6a5a', .7)
                            word(p, 'NOTES', 0, 7.6, 5.2, CORAL)
                p.box(-w * 1.05, -14, w * 1.05, 13, p.shade(0, 13, 0, -14, [(0, '#7fb8a0'), (1, '#2f5f52')]), edge=INK, ew=1.1)
                p.box(-14, -2, 14, 8, CREAM, edge=INK, ew=.7)
                word(p, '1954', 0, -.4, 8.4, INK)
                p.box(-8, -10, 8, -5.4, MUSTARD, edge=INK, ew=.7, r=1.6)
        else:
            f.view(mix(14, -2, k), mix(4, 2, k), mix(12.6, 11.0, k))
            night(f, mid=-40)

            def bait(p):                                                                                       # a star letter on a fishing line, from below the carpet
                y = 21 + 1.4 * math.sin(t * 3)
                p.line([(1.5, 0), (1.5, 8), (-4, 27)], INK, 1.2)
                p.line([(1.5, 0), (1.5, 8), (-4, 27)], MUSTARD, .6)
                p.line([(-4, 27), (-14, y + 3)], PALE, .3)
                with p.at(-14, y, 6 * math.sin(t * 2.4)):
                    p.lamp(0, 0, 11, (.6, 1, .8), .8)
                    p.box(-6.4, -3.6, 6.4, 3.6, PALE, edge=INK, ew=.6)
                    word(p, 'A SIGN!', 0, -1.9, 5.0, CORAL, fit=11)
            saucer(f, t, up=k, extra=bait)
        f.bloom(.6, 188)
        theremin(f, 10, 'THE NOTES', 300, 200, delay=.15, end=late - .05)
        theremin(f, 10, 'FAKED', 320, 230, tone=CORAL, delay=late - q[10][0] + .2)
    elif i == 11:
        k = ss((t - late + .1) / .5)
        s = f.since(11)
        f.view(0, mix(2, -41, k), mix(9.0, 7.2, k))
        night(f, mid=-40)
        f.art(suburb(), 0, -92)
        fall = eo(cl((t - late) / .7))
        saucer(f, t, deck=1, crew=False, folk=0 if k > .3 else 7, up=1 - k, tilt=mix(0, -13, fall), y=mix(0, -14, fall), dim=fall)
        with f.world() as p:
            if k > 0:                                                                                              # everybody walks away, in every direction
                r = np.random.default_rng(3)
                for n in range(9):
                    side = -1 if n % 2 else 1
                    u = (t - late) * 9
                    x, y = side * (4 + 5.6 * n + u), -84 - 1.5 * (n % 3)
                    soul(p, x, y, 25, n, side, ((.16, .36), (-.16, .38)), hat=n % 3 == 0, step=math.sin(t * 8 + n))
                    p.box(x + side * 4.4 - 3, y + 4.4, x + side * 4.4 + 3, y + 8.8, BARK, edge=INK, ew=.6, r=.6)
        f.burst(20, -20, late + .5, 40, 40, PALE, .8, 1.0, seed=3)
        f.shake(6 * max(0, 1 - abs(t - late - .55) / .2))
        snow(f)
        f.bloom(.6, 185)
        theremin(f, 11, 'GROWING?', 310, 200, tone=MINT, delay=.1, end=late - .05)
        theremin(f, 11, 'IT EMPTIED', 290, 190, tone=CORAL, delay=late - q[11][0] + .2)
    elif i == 12:
        k = ss((t - late + .15) / .5)
        f.view(0, mix(14, 8, k), mix(7.6, 8.8, k))
        f.sky([(f.cy - 900 / f.z, '#3a2a10'), (f.cy, '#d99f2c'), (f.cy + 960 / f.z, '#8a6a2a')])
        with f.world() as p:
            for n in range(24):
                u = 2 * math.pi * n / 24 + t * .06
                p.poly([(0, 8), (170 * math.cos(u), 8 + 170 * math.sin(u)), (170 * math.cos(u + .13), 8 + 170 * math.sin(u + .13))], CREAM, .16)
            p.box(-34, -46, 34, -38, BARK, edge=INK, ew=1.0, r=1)                                                      # a stand, as in a lab
            p.line([(0, -38), (0, -20)], INK, 4.4)
            p.line([(0, -38), (0, -20)], '#c9bfa0', 2.6)
            p.disc(0, -20, 30, INK, .25, squash=.12)
        saucer(f, t, open_=0)
        with f.world() as p:
            mx, my = mix(-44, 6, k) + 6 * math.sin(t * 1.3), mix(34, 8, k) + 3 * math.sin(t * 1.9)
            glass = [(mx + 25 * math.cos(u), my + 25 * math.sin(u)) for u in np.linspace(0, 2 * math.pi, 60)]
            p.line([(mx + 18, my - 18), (mx + 42, my - 44)], INK, 9)
            p.line([(mx + 20, my - 20), (mx + 42, my - 44)], CORAL, 6)
            with p.clip(glass):
                p.box(-80, -60, 80, 80, '#a9c4b0', .92)
                for a, b, s, turn in ((-34, 14, 1.1, 20), (0, 9, 1.5, -12), (30, 20, 1.2, 30), (24, -9, 1.2, -40), (-20, -10, 1.3, 70), (-52, 34, 1.2, 0), (4, 34, 1.1, 50)):
                    with p.at(a, b, turn, s * 1.25):                                                                       # fingerprints everywhere
                        for m in range(5):
                            p.disc(0, 0, 1.3 + m * 1.45, None, .85, edge='#0f5c48', ew=.75, squash=1.35)
                        p.line([(-6, -9), (6, -9)], '#a9c4b0', 1.0)
            p.poly(glass, None, edge=INK, ew=4.4)
            p.poly(glass, None, edge=MUSTARD, ew=2.2)
            p.line(curve([(mx - 19, my + 5), (mx - 15, my + 14), (mx - 6, my + 19)], 6, False), '#ffffff', 2.0, .85)
        f.bloom(.4, 215)
        theremin(f, 12, 'IT HAPPENS', 310, 190, tone=CREAM, delay=.1, end=late - .05)
        theremin(f, 12, 'FINGERPRINTS', 310, 170, tone=MINT, delay=late - q[12][0] + .1)
    else:
        k = ss((t - late + .15) / .5)
        f.view(0, mix(30, 24, k), mix(7.8, 9.6, k))
        f.sky([(f.cy - 900 / f.z, INK), (f.cy - 200 / f.z, '#5a2a1e'), (f.cy + 960 / f.z, '#1c0f09')])
        with f.world() as p:
            p.poly([(-40, 44), (40, 44), (130, 200), (-130, 200)], MUSTARD, .18)
            p.lamp(0, 70, 60, (1, .85, .5), .8)
            p.box(-30, 48, 30, 80, CREAM, edge=INK, ew=1.2)                                                                # a lit stage
            word(p, 'IT IS TRUE', 0, 58, 12, CORAL, fit=50)
            for row in range(4):
                y, h, m = 14 - row * 21, 40 + row * 5, 8 - row
                for c in range(m):
                    n = row * 9 + c
                    x = (c - (m - 1) / 2) * (15.5 + row * 3.0)
                    clap = .03 * math.sin(t * 12 + n)
                    soul(p, x, y, h, n + row, 1, ((.20, 1.06 + clap), (-.20, 1.04 - clap)), hat=False)
                    p.disc(x + h * .005, y + h * .905, h * .098, HAIR[((n + row) * 3 + 1) % 5], edge=INK, ew=h * .018, squash=1.12)
                    a = t * 2.4 * k + n                                                                                     # the key in every back
                    if k > 0:
                        s = math.cos(a)
                        with p.at(x, y + h * .67, 0, h * .165 * k):
                            p.line([(0, 0), (0, -.1)], INK, .4)
                            p.c.scale(max(.15, abs(s)), 1)
                            for w in (-1, 1):
                                p.disc(w * .62, 0, .56, MUSTARD, edge=INK, ew=.22)
                                p.disc(w * .62, 0, .2, INK)
                            p.box(-.2, -.24, .2, .24, MUSTARD, edge=INK, ew=.12)
        f.bloom(.5, 200)
        theremin(f, 13, 'SO CERTAIN', 300, 190, delay=.1, end=late - .05)
        theremin(f, 13, 'WHO SENT THEM?', 300, 170, tone=MINT, delay=late - q[13][0] + .05)


def cover(f):
    f.t = .9
    f.view(0, -13, 7.7, 1040)
    night(f, mid=-40)
    f.art(suburb(), 0, -92)
    with f.world() as p:
        beam(p, 64, -88, .7)
    saucer(f, .9)
    f.bloom(.8, 175)
    theremin(f, 0, 'WHO IS', 370, 190, tone=CREAM, still=True)
    theremin(f, 0, 'UNDERNEATH?', 590, 210, tone=MINT, still=True)


def sound(m):
    q, at = m.q, m.at
    m.score('space', energy=.75)
    wail = lambda t, a, b, d=.9, g=.35: m.fx(np.sin(2 * np.pi * np.cumsum(np.linspace(a, b, int(d * 48000)) * (1 + .012 * np.sin(np.arange(int(d * 48000)) / 48000 * 38))) / 48000) * np.hanning(int(d * 48000)) * .5, t, g)
    m.fx(m.boom(2.2, 36), 0, .8)
    wail(.02, 420, 660, 1.0, .5)
    m.fx(m.rush(1.8, 200, 800), .05, .3)
    m.fx(m.bell(2.0, 523), at(1) + .1, .3)
    late = cue(q, 1)
    m.fx(m.rush(2.2, 100, 900), late - .2, 1.0)
    m.fx(m.rumble(2.0, 80), late - .1, .9)
    for k in range(3):
        m.fx(m.knock(130), at(2) + .35 + .22 * k, 1.)
    late = cue(q, 2)
    m.fx(m.groan(.8, 180, 130), late - .1, .5)
    wail(late, 330, 880, 1.4, .5)
    for k in range(13):
        m.fx(m.clank(620 + 90 * (k * 5 % 7)), at(3) + 1.0 + .13 * k, .30, (-1) ** k * .3)
        m.fx(m.rush(.10, 2500, 9000), at(3) + .15 + .13 * k, .25, (-1) ** k * .4)
    for k in range(4):
        m.fx(m.bell(1.6, 392), at(4) - .05 + .24 * k, .4)
    late = cue(q, 4)
    for k in range(5):
        m.fx(m.tick(1300 if k % 2 else 1000), late - .9 + .2 * k, .5)
    m.fx(m.knock(170), late + .05, .8)
    m.fx(m.ping(79, 1.2), late + .4, .5)
    late = cue(q, 5)
    for k in range(int((late - at(5)) / .09)):
        m.fx(m.rush(.07, 2600, 7000), at(5) + .1 + .09 * k, .26)
    for k in range(5):
        m.fx(m.ping((67, 71, 74, 79, 83)[k], 1.2), late + .15 + .08 * k, .32)
    m.fx(m.knock(90), at(6) + .05, 1.)
    late = cue(q, 6)
    m.fx(m.whoosh(.8, 250, 5000), late - .1, .6)
    m.fx(m.boom(1.8, 40), late + .4, .6)
    m.fx(m.rush(1.1, 300, 1800), at(7) + .2, .9)
    m.fx(m.boom(2.4, 34), at(7) + .9, 1.)
    for k in range(9):
        m.fx(m.ping(76, .25), at(8) + .4 + .11 * k, .4, k / 5 - .8)
    m.fx(m.crowd(2.0), at(8), .3)
    late = cue(q, 9)
    m.fx(m.crowd(1.4), late, .3)
    for k in range(4):
        m.fx(m.bell(1.8, (523, 659, 784, 1046)[k]), late + .06 * k, .3)
    m.fx(m.rush(.7, 200, 900), at(10) + .2, .9)
    m.fx(m.knock(100), at(10) + .85, .8)
    for k in range(5):
        m.fx(m.rush(.12, 1500, 8000), at(10) + .95 + .12 * k, .4)
    late = cue(q, 10)
    wail(late, 700, 520, 1.1, .5)
    m.fx(m.boom(1.8, 40), late + .2, .8)
    late = cue(q, 11)
    m.fx(m.whoosh(.7, 200, 3000, False), late - .1, .8)
    m.fx(m.explosion(1.8), late + .5, .5)
    for k in range(8):
        m.fx(m.knock(230 + 20 * (k % 3)), late + .7 + .17 * k, .25, (-1) ** k * .5)
    m.fx(m.whoosh(.6, 300, 2500), cue(q, 12) - .1, .5)
    for k in range(4):
        m.fx(m.ping(70 - 2 * k, .8), cue(q, 12) + .15 + .15 * k, .35)
    m.fx(m.crowd(2.4), at(13), .9)
    late = cue(q, 13)
    for k in range(9):
        m.fx(m.clank(500 + 40 * (k % 2)), late + .12 * k, .35, (k % 3 - 1) * .4)
    wail(at(14) + .1, 660, 420, 1.3, .5)
