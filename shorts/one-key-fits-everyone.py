"""A pastel corridor with thirty-nine doors, and one door lock sawn open: the flattering key turns in every lock, because there are no pins inside.

Units: the lock is 68 wide and lies around (0, 0), key coming from the left. Classroom at x = 400, the grid of doors at x = 800, the book at x = 1200, your room at x = 1600,
the fortune teller at x = 2000, the boss's door at x = 2400. Everything is seen straight from the front, like a dolls' house.
"""
import functools
import math

import numpy as np

from studio.cut import C, WHITE, Art, cl, col, eo, mix, ss
from studio.mind import curve, heart, mix_hex

ID = 'one-key-fits-everyone'
TOPIC = 'The Barnum effect and the identical personality reports'
KIND = 'is it you'
OBJECT = 'a door lock with no pins'
TITLE = '39 Students Got the Same Personality Report. 34 Said It Fit.'
ABOUT = ('Bertram Forer gave his class a personality test, then handed everyone the same text as a private result, taken largely from a newsstand astrology book. '
         '34 of 39 students rated it 4 or 5 out of 5. Later reviews agree that vague, friendly statements are widely accepted, though they still argue about why. '
         'The line about outgoing and shy is shortened from his text. The lock without pins is a picture.')
TAGS = ['Dark Psychology', 'Barnum Effect', 'Personality Test', 'Horoscope', 'Psychology Facts']
SOURCES = [
    ('39 students, identical sketches kept private, 34 of 39 ratings at 4 or 5, statements largely from a newsstand astrology book, every hand up at the first item (Forer, 1949)', 'https://raggeduniversity.co.uk/wp-content/uploads/2025/01/10.1037_h0059240.pdf'),
    ('The experiment, later repetitions, and how fortune tellers use such statements', 'https://en.wikipedia.org/wiki/Barnum_effect'),
    ('Review: generic statements are reliably accepted, favorable ones more readily', 'https://cortecs.org/wp-content/uploads/2014/12/the-barnum-effect-in-personality-assessment-a-review-of-the-literature.pdf'),
]
LINES = [
    ('That personality quiz really *got* you.|It got *everybody.*', None, .28),
    ('A professor once gave his class|a personality *test.*', None, .22),
    ('Each student got a report.|*Private,* he said.', None, .24),
    ('Thirty-four out of *thirty-nine*|rated it four or *five* out of five.', None, .26),
    ('Then he read a line *out loud.*|*Every* hand went up.', None, .28),
    ('It was the *same* page.|Mostly from an *astrology* book.', None, .30),
    ('So why did it fit so well?|Saw open the *lock.*', None, .40),
    ('A real lock has *pins.*|The wrong key gets *stuck.*', None, .26),
    ('But read what is on this key:|at times *outgoing,* at times *shy.*', None, .28),
    ('What could that ever bump into?|There are *no pins.*', None, .30),
    ('It turns. And you think:|wow, that is *so me.*', None, .28),
    ('The proof on the walls?|You *hung* it there yourself.', None, .28),
    ('Fortune tellers *live* on this key.', None, .28),
    ("So test it on somebody else.|Say, your *worst boss.*", None, .28),
    ('Still turns? Then it opens *doors.*|It never knew *you.*', None, .30),
    ('But yours was *different,* right?', None, .08),
]
MINT, BUTTER, SKYB, CORAL, LILAC, CREAM = '#a5dcc6', '#ffe19a', '#a9cfee', '#f7a79c', '#cbb8ea', '#fff5e2'
PLUM, TOMATO, BRASS, WALL = '#4b2a47', '#e5473c', '#dba23c', '#f6dfc4'
PASTEL = (MINT, BUTTER, SKYB, CORAL, LILAC)
PINS = (-19, -9.5, 0, 9.5, 19)
CUTS = (3.2, 1.4, 4.2, 2.2, 3.6)                                                 # depth of the right key under each pin


def cue(q, i, n=1):
    w = [len(p.replace('*', '')) + 3 for p in LINES[i][0].split('|')]
    return q[i][0] + (q[i][1] - q[i][0]) * sum(w[:n]) / sum(w)


def word(p, text, x, y, size, colour=PLUM, a=1., turn=0., align='c', family='Anton', fit=None):
    if not text:
        return
    c = p.c
    c.save()
    c.translate(x, y)
    c.rotate(math.radians(turn))
    c.select_font_face(family, C.FONT_SLANT_NORMAL, C.FONT_WEIGHT_NORMAL)
    c.set_font_size(100)
    w = c.text_extents(text)[4]
    if fit:
        size = min(size, 100 * fit / w)
    c.scale(size / 100, -size / 100)
    c.move_to(-w / 2 if align == 'c' else -w if align == 'r' else 0, 0)
    c.set_source_rgba(*col(colour, a))
    c.show_text(text)
    c.restore()


def shadow(p, x0, y0, x1, y1, r=0, d=1.2, a=.22):
    p.box(x0 + d, y0 - d, x1 + d, y1 - d, PLUM, a, r=r)


# --- the lock -----------------------------------------------------------------------------------
@functools.lru_cache(None)
def body():
    """Brass block with five drilled chambers above the keyway. Its front half is gone."""
    def paint(p):
        p.box(-37, -15, 37, 33, PLUM, .20, r=3)
        p.box(-38, -13, 36, 35, p.shade(-38, 35, 36, -13, [(0, '#ffe9a8'), (.4, '#e8b550'), (1, '#b97a24')]), edge=PLUM, ew=.8, r=3)
        for k in range(30):                                                        # sawn metal: fine diagonal hatching
            x = -36 + k * 3.4
            with p.clip([(-37.2, -12.2), (35.2, -12.2), (35.2, 34.2), (-37.2, 34.2)]):
                p.line([(x - 24, -13), (x + 24, 35)], '#fff3cf', .35, .35)
        p.box(-38, -9, 36, 9, p.shade(0, 9, 0, -9, [(0, '#fff0c0'), (.5, '#f0c468'), (1, '#c98d30')]), edge=PLUM, ew=.7)      # the part that turns
        p.box(-38, -6, 30, 3.2, '#5a3350', edge=PLUM, ew=.5)                          # keyway
        for x in PINS:
            p.box(x - 3, 2.6, x + 3, 30, '#5a3350', edge=PLUM, ew=.5)
            p.box(x - 3.6, 30, x + 3.6, 32.6, '#fff0c0', edge=PLUM, ew=.5, r=.6)
        p.line([(-38, 9), (36, 9)], TOMATO, .45, .9)
        for s in ((-34, 31), (32, 31), (-34, -11), (32, -11)):
            p.disc(*s, 1.5, '#fff0c0', edge=PLUM, ew=.4)
            p.line([(s[0] - 1, s[1] - 1), (s[0] + 1, s[1] + 1)], PLUM, .4)
    return Art(-42, -18, 40, 38, 15, paint, grain=.02)


def blade(x, cuts):
    """Upper edge of a key whose tip is at x; cuts are measured from the full height of 2.4."""
    pts = [(x - 74, 2.4)]
    for px, c in zip(PINS, cuts):
        u = px + x - 30
        pts += [(u - 3.4, 2.4), (u - 1.2, 2.4 - c), (u + 1.2, 2.4 - c), (u + 3.4, 2.4)]
    return pts + [(x - 3, 2.4), (x, -.8), (x - 3, -4.6), (x - 74, -4.6)]


def key(p, x, cuts, tone=TOMATO, turn=0., label=None, a=1., lift=0.):
    """x is where the tip is: 30 is fully in. turn 0..1 flattens the blade as it rotates."""
    with p.at(0, lift, 0, 1):
        k = math.cos(math.pi / 2 * turn)
        with p.at(0, -1.1, 0, 1):
            p.c.scale(1, max(.16, k))
            pts = [(u, v + 1.1) for u, v in blade(x, cuts)]
            p.poly([(u + .5, v - .9) for u, v in pts], PLUM, .3 * a)
            p.poly(pts, p.shade(0, 4, 0, -5, [(0, '#fdfdff'), (.5, '#d8dbe8'), (1, '#9fa3bb')]), a, edge=PLUM, ew=.55)
            p.line([(x - 72, -.6), (x - 6, -.6)], '#8b8fa8', .5, a)
        bx = x - 86
        p.disc(bx + .8, -1.9, 15.5, PLUM, .25 * a)
        p.disc(bx, -1.1, 15.5, p.shade(bx - 12, 14, bx + 12, -14, [(0, mix_hex(tone, '#ffffff', .35)), (1, tone)]), a, edge=PLUM, ew=.8)
        p.disc(bx - 9.4, -1.1, 2.6, WALL, a, edge=PLUM, ew=.6)
        heart(p, bx + 2.2, -1.1, 6.4, '#ffffff', a)
        if label:
            word(p, label, bx + 2.2, -3.0, 4.6, tone, a)


def pins(p, tip, cuts, t, jam=0.):
    """Springs and pins; they ride on the key that is in the lock."""
    edge = blade(tip, cuts)
    ex = [u for u, _ in edge[:-3]] + [tip]
    ey = [v for _, v in edge[:-3]] + [-.8]
    for n, x in enumerate(PINS):
        floor = float(np.interp(x, ex, ey)) if x < tip else -5.4
        base = max(floor, -5.4)
        need = CUTS[n]                                                             # the coloured pin ends at the shear line only on the right key
        low = 9 - (2.4 - need)
        y1 = base + low
        shake = .5 * math.sin(t * 70 + n) * jam
        bad = abs(y1 - 9) > .4
        p.poly([(x - 2.4 + shake, base + 1.8), (x + shake, base), (x + 2.4 + shake, base + 1.8), (x + 2.4 + shake, y1), (x - 2.4 + shake, y1)], TOMATO if bad and jam else '#58b795', edge=PLUM, ew=.45)
        p.box(x - 2.4 + shake, y1, x + 2.4 + shake, y1 + 6.4, '#dfe3f0', edge=PLUM, ew=.45)
        top, q = y1 + 6.4, []
        for k in range(15):
            q.append((x + (-2 if k % 2 else 2), mix(top, 30, k / 14)))
        p.line(q, PLUM, .95)
        p.line(q, '#f4f6ff', .5)


def lock(f, tip, cuts=None, tone=TOMATO, full=False, t=None, jam=0., turn=0., bolt=None, label=None, dust=True):
    """The open lock with a key in it. full: with pins."""
    t = f.t if t is None else t
    cuts = cuts or (1.0, 3.6, 1.2, 4.0, 1.4)
    out = 1 - turn if bolt is None else bolt
    with f.world() as p:                                                            # the bolt on the right
        p.box(30 + 12 * out, 10, 40 + 12 * out, 26, p.shade(0, 26, 0, 10, [(0, '#ffffff'), (1, '#a9adc4')]), edge=PLUM, ew=.7, r=1)
        p.box(44, 6, 60, 30, '#8c5a6a', edge=PLUM, ew=.7)
        p.box(44, 10, 53, 26, '#3a1f36')
        if out > .05:
            p.box(36, 10.4, 40 + 12 * out, 25.6, p.shade(0, 26, 0, 10, [(0, '#ffffff'), (1, '#a9adc4')]), edge=PLUM, ew=.7, r=1)
    f.art(body())
    with f.world() as p:
        if full:
            pins(p, tip, cuts, t, jam)
        elif dust:
            for n, x in enumerate(PINS):                                            # nothing in the holes but a cobweb
                y = 28 - 1.2 * (n % 2)
                for k in range(4):
                    p.line(curve([(x - 3, y - k * 1.6), (x, y - 1.6 - k * 1.9), (x + 3, y - k * 1.6)], 5, False), '#ffffff', .22, .65)
                p.line([(x, 30), (x + .6 * math.sin(t * 2 + n), y - 9)], '#ffffff', .22, .65)
        key(p, tip, cuts, tone, turn, label)
        if turn > 0:                                                                 # light runs along the part that turns
            y = mix(8, -8, (turn * 1.0) % 1)
            p.line([(-37.6, y), (35.6, y)], '#ffffff', 1.4, .8 * math.sin(math.pi * cl(turn)))


# --- the corridor -----------------------------------------------------------------------------------
def door(p, x, y, w, h, tone, open_=0., plate=None, lamp=True, key_=False, inside=BUTTER):
    """A panelled door seen from the front; it swings on its left side."""
    p.box(x - w / 2 - 1.6, y, x + w / 2 + 1.6, y + h + 1.8, CREAM, edge=PLUM, ew=.35)
    if open_ > 0:
        p.box(x - w / 2, y, x + w / 2, y + h, p.shade(0, y + h, 0, y, [(0, inside), (1, mix_hex(inside, '#e5733c', .35))]), edge=PLUM, ew=.3)
        p.lamp(x, y + h * .5, h * .7, (1, .9, .6), .5 * open_)
    k = math.cos(math.radians(82 * open_))
    x0, x1 = x - w / 2, x - w / 2 + w * k
    sl = h * .07 * open_
    leaf = [(x0, y), (x1, y - sl), (x1, y + h + sl), (x0, y + h)]
    p.poly(leaf, mix_hex(tone, PLUM, .18 * open_), edge=PLUM, ew=.4)
    for v0, v1 in ((.08, .42), (.50, .92)):
        p.poly([(mix(x0, x1, .16), y + h * v0), (mix(x0, x1, .84), y + h * v0), (mix(x0, x1, .84), y + h * v1), (mix(x0, x1, .16), y + h * v1)], mix_hex(tone, '#ffffff', .28), edge=mix_hex(tone, PLUM, .35), ew=.3)
    if open_ < .3:
        p.disc(x + w * .36, y + h * .46, w * .055, BRASS, edge=PLUM, ew=.2)
        if key_:
            p.line([(x + w * .36, y + h * .46), (x + w * .36, y + h * .36)], '#dfe3f0', w * .05)
            p.disc(x + w * .36, y + h * .31, w * .085, TOMATO, edge=PLUM, ew=.2)
    if plate:
        p.box(x - w * .27, y + h * .80, x + w * .27, y + h * .90, CREAM, edge=PLUM, ew=.25, r=.5)
        word(p, plate, x, y + h * .82, h * .066)
    if lamp:
        p.lamp(x, y + h + 5.4, w * .55, (1, .9, .6), .5)
        p.disc(x, y + h + 4.6, w * .10, '#fff8dc', edge=PLUM, ew=.25)
        p.box(x - w * .05, y + h + 1.8, x + w * .05, y + h + 3.4, BRASS)


@functools.lru_cache(None)
def corridor():
    """Wallpaper, panelling and carpet. Four hundred units of the same good taste."""
    def paint(p):
        p.box(-70, -100, 70, 110, p.shade(0, 110, 0, -30, [(0, '#f9e6cd'), (1, '#f2d3b4')]))
        for k in range(29):
            x = -70 + k * 5
            p.line([(x, -30), (x, 110)], '#ffffff', .5, .55)
            for j in range(9):
                y = -22 + j * 15 + (k % 2) * 7.5
                p.poly(curve([(x + 2.5, y + 2.2), (x + 3.7, y), (x + 2.5, y - 2.2), (x + 1.3, y)], 4), '#eab98f', .6)
        p.box(-70, -48, 70, -30, p.shade(0, -30, 0, -48, [(0, '#b9e4d3'), (1, '#8ccab3')]))
        p.box(-70, -31, 70, -28.6, CREAM, edge=PLUM, ew=.3)
        for k in range(12):
            p.box(-68 + k * 12, -45.6, -58.4 + k * 12, -33.6, '#cdeee1', edge='#6fb59c', ew=.35)
        p.box(-70, -50, 70, -47.6, CREAM, edge=PLUM, ew=.3)
        p.box(-70, -100, 70, -50, p.shade(0, -50, 0, -100, [(0, '#d9604f'), (1, '#8e2f38')]))
        for k in range(24):
            for j in range(5):
                p.disc(-67 + k * 6 + (j % 2) * 3, -55 - j * 8, 1.1, '#ffd9a0', .5)
        p.box(-70, 96, 70, 99, CREAM, edge=PLUM, ew=.3)
    return Art(-70, -100, 70, 110, 10, paint, grain=.02)


def hall(f, x=0.):
    f.sky([(f.cy - 1000 / f.z, '#8e2f38'), (f.cy + 960 / f.z, '#f9e6cd')])
    f.art(corridor(), x, 0)


def front(f, tip, t, turn=0., open_=0., small=1.):
    """The first picture: a huge mint door with a window sawn into its lock, and the neighbours with the same key."""
    hall(f)
    with f.world() as p:
        shadow(p, -47, -48, 47, 58, 1, 2)
        p.box(-47, -48, 47, 58, CREAM, edge=PLUM, ew=.7)
        p.box(-43.6, -48, 43.6, 54.6, p.shade(-44, 54, 44, -48, [(0, '#c4ecdc'), (1, '#86cbb2')]), edge=PLUM, ew=.6)
        p.box(-15, 40, 15, 50, CREAM, edge=PLUM, ew=.6, r=1)
        word(p, 'YOU', 0, 41.8, 8.4)
        p.poly(curve([(-30, -13.6), (-28.4, 30), (-10, 34.4), (8, 32.6), (28, 34.8), (42.4, 30), (41.4, 8), (42.8, -13), (24, -16), (4, -14), (-14, -16.4)], 8), '#e9b98a', edge=PLUM, ew=.8)
        p.poly(curve([(-28.2, -12.2), (-26.8, 28.6), (-10, 32.6), (8, 30.8), (28, 33.0), (40.6, 28.4), (39.8, 8), (41.0, -11.8), (24, -14.2), (4, -12.4), (-14, -14.6)], 8), '#7a4356')
        if small > 0:
            for n in range(6):
                door(p, -40 + n * 16, -47.6, 9.4, 22, PASTEL[(n * 2 + 1) % 5], lamp=False, key_=True)
    f.c0 = f.cx, f.cy, f.z
    f.view((f.cx - 8) / .8, (f.cy - 1) / .8, f.z * .8, f.mid)
    lock(f, tip, turn=turn, t=t)
    f.view(*f.c0, f.mid)


# --- people like paper dolls --------------------------------------------------------------------------
SKIN, HAIR = ('#f0c7a2', '#c98d62', '#8d5a3c', '#f6d9bd', '#b37a50'), ('#4b2a47', '#8c4a2c', '#1f1626', '#c98a3a', '#6b3a2a')


def pupil(p, x, y, h, n, back=True, hand=0., tilt=0., arms=None, tone=None, wide_=1., page=False):
    """n picks the colours. hand 0..1 raises one arm."""
    tone, skin, hair = tone or PASTEL[n % 5], SKIN[(n * 3 + 1) % 5], HAIR[(n * 7 + 2) % 5]
    dark = mix_hex(tone, PLUM, .28)
    with p.at(x, y, tilt, h):
        if hand > 0:
            k = eo(hand)
            e = (mix(.24, .25, k), mix(.42, .92, k))
            q = (mix(.20, .19, k), mix(.20, 1.30, k))
            p.line([(.17, .60), e, q], PLUM, .135)
            p.line([(.17, .60), e, q], dark, .11)
            p.disc(*q, .055, skin, edge=PLUM, ew=.014)
        p.poly(curve([(-.24 * wide_, 0), (-.22 * wide_, .54), (-.12, .70), (.12, .70), (.22 * wide_, .54), (.24 * wide_, 0)], 6), tone, edge=PLUM, ew=.018)
        for v in (.12, .26, .40):
            p.line([(-.21 * wide_, v), (.21 * wide_, v)], mix_hex(tone, '#ffffff', .5), .035)
        p.box(-.05, .66, .05, .76, skin)
        p.disc(0, .88, .145, skin, edge=PLUM, ew=.016, squash=1.1)
        if back:
            p.poly(curve([(-.16, .82), (-.155, .98), (0, 1.07), (.155, .98), (.16, .82), (.08, .77), (-.08, .77)], 7), hair, edge=PLUM, ew=.012)
        else:
            p.poly(curve([(-.16, .86), (-.155, .99), (0, 1.075), (.155, .99), (.16, .86), (.11, .94), (-.02, .985), (-.12, .93)], 7), hair)
        if arms:
            for a in arms:
                p.line([(math.copysign(.18, a[1][0]), .58), a[0], a[1]], PLUM, .125)
                p.line([(math.copysign(.18, a[1][0]), .58), a[0], a[1]], dark, .10)
                p.disc(*a[1], .052, skin, edge=PLUM, ew=.014)
        if page:
            p.box(-.17, .18, .17, .56, CREAM, edge=PLUM, ew=.018)
            for v in range(4):
                p.line([(-.11, .48 - v * .07), (.11 - .06 * (v == 3), .48 - v * .07)], '#c08a98', .018)


def report(p, x, y, w, turn=0., a=1., stamp=None, head='YOUR REPORT'):
    """The page: lines, no real text."""
    h = w * 1.28
    with p.at(x, y, turn, w):
        p.box(-.5 + .02, -.64 - .02, .5 + .02, .64 - .02, PLUM, .25 * a)
        p.box(-.5, -.64, .5, .64, '#fffdf6', a, edge=PLUM, ew=.012)
        word(p, head, 0, .47, .115, TOMATO, a)
        for k in range(8):
            v = .34 - k * .105
            p.line([(-.40, v), (.40 - .22 * (k % 3 == 2), v)], '#caa3ae', .028, a)
        if stamp:
            with p.at(.12, -.36, 12):
                p.box(-.30, -.10, .30, .10, '#fffdf6', a, edge=TOMATO, ew=.024, r=.03)
                word(p, stamp, 0, -.06, .15, TOMATO, a)
    return h


@functools.lru_cache(None)
def schoolroom():
    def paint(p):
        p.box(-70, -100, 70, 110, p.shade(0, 110, 0, -10, [(0, '#dcefff'), (1, '#b5d8f2')]))
        for x in (-49, 49):                                                          # windows
            p.box(x - 12, 22, x + 12, 74, CREAM, edge=PLUM, ew=.5)
            p.box(x - 10, 24, x + 10, 72, p.shade(0, 72, 0, 24, [(0, '#8fd0f0'), (1, '#fff3c8')]))
            p.disc(x, 72, 10, '#8fd0f0', squash=.4)
            p.line([(x, 24), (x, 75)], CREAM, 1.4)
            p.line([(x - 10, 48), (x + 10, 48)], CREAM, 1.4)
        p.box(-31, 24, 31, 66, '#8c5a3c', edge=PLUM, ew=.6, r=1)
        p.box(-29, 26, 29, 64, p.shade(-29, 64, 29, 26, [(0, '#3f8a74'), (1, '#2c6b5a')]))
        p.disc(0, 78, 7, CREAM, edge=PLUM, ew=.6)
        p.line([(0, 78), (0, 82.6)], PLUM, .6)
        p.line([(0, 78), (3, 76)], PLUM, .6)
        p.box(-70, 6, 70, 9, CREAM, edge=PLUM, ew=.35)
        p.box(-70, -100, 70, 6, p.shade(0, 6, 0, -60, [(0, '#f3c48f'), (1, '#b8764c')]))
        for k in range(15):
            p.line([(-70 + k * 10, 6), (-126 + k * 18, -100)], '#d99c66', .4)
        p.box(-22, 0, 22, 10, '#b0623c', edge=PLUM, ew=.5)
        p.box(-24, 10, 24, 12.6, '#d98a54', edge=PLUM, ew=.5)
    return Art(-70, -100, 70, 110, 10, paint, grain=.02)


def classroom(f, t, hands=0., board='TEST', letters=0., page=False):
    f.sky([(f.cy - 1000 / f.z, '#8a5638'), (f.cy + 960 / f.z, '#dcefff')])
    f.art(schoolroom(), 400, 0)
    with f.world() as p:
        word(p, board, 400, 51.6, 11, '#ffffff', .95, fit=52)
        for s in (-1, 1):
            for k in range(4):
                p.line([(400 + s * 12, 46 - k * 4), (400 + s * (25 - 5 * (k == 3)), 46 - k * 4)], '#ffffff', .5, .6)
        pupil(p, 400, 12, 34, 3, False, 0, 0, tone='#8f6fc0', arms=(((.30, .46), (.26, .62 + .02 * math.sin(t * 5))), ((-.28, .44), (-.20, .30))), page=page)
        p.box(376, 10, 424, 12.6, '#d98a54', edge=PLUM, ew=.5)
        p.box(378, 0, 422, 10, '#b0623c', edge=PLUM, ew=.5)
        r = np.random.default_rng(6)
        for row in range(3):
            y, h, m = -4 - row * 13.5, 25 + row * 5.5, 7 - row
            for k in range(m):
                x = 400 + (k - (m - 1) / 2) * (13.6 + row * 3.2)
                n = row * 7 + k
                p.box(x - 6.4 - row, y - 5, x + 6.4 + row, y + 1.4, '#c98454', edge=PLUM, ew=.4)
                up = cl(hands * 1.7 - .7 * r.random()) if hands else 0
                pupil(p, x, y - 3 + .3 * math.sin(t * 3 + n), h, n, True, up)
                if letters > 0:
                    u = cl(letters * 1.8 - .045 * (n * 5 % 18))
                    if u > 0:
                        ex, ey = mix(400, x + 3, eo(u)), mix(34, y + h * .30, u) + 14 * math.sin(math.pi * u)
                        with p.at(ex, ey, 30 * (1 - u) * math.sin(n)):
                            s = 1 + row * .25
                            p.box(-4.6 * s, -3 * s, 4.6 * s, 3 * s, '#fffdf6', edge=PLUM, ew=.35)
                            p.line([(-4.6 * s, 3 * s), (0, -.4 * s), (4.6 * s, 3 * s)], PLUM, .35)
                            p.disc(0, -.4 * s, 1.1 * s, TOMATO)


def grid(f, t, u):
    """39 doors, one for each student, and the score above it."""
    f.sky([(f.cy - 900 / f.z, '#8ccab3'), (f.cy + 960 / f.z, '#fbe9d2')])
    with f.world() as p:
        order = np.random.default_rng(11).permutation(39)
        low = set(order[34:].tolist())
        for n in range(39):
            row, c = divmod(n, 8)
            m = 8 if row < 4 else 7
            x, y = 800 + (c - (m - 1) / 2) * 12.0, 24 - row * 17.0
            on = cl(u * 41 - n)
            bad = n in low
            p.box(x - 5.6, y - 1, x + 5.6, y + 14.6, '#ffffff', .5, r=.6)
            door(p, x, y, 7.4, 10.4, PASTEL[(n * 3 + row) % 5] if not bad or on < 1 else '#d8cfd4', eo(on) * .8 if not bad else 0, lamp=False, key_=on < 1 and not bad)
            if on > 0:
                with p.at(x, y + 12.6, 0, eo(on)):
                    p.disc(0, 0, 2.9, '#58b795' if not bad else '#a69aa4', edge=PLUM, ew=.3)
                    word(p, ('5' if n % 3 else '4') if not bad else '?', 0, -1.5, 4.0, '#ffffff')


# --- other rooms -----------------------------------------------------------------------------------------
def sky_book(f, t, u, one):
    """All the private pages slide into one, and the one comes out of a book about the stars."""
    f.sky([(f.cy - 900 / f.z, '#5a4a9a'), (f.cy, '#8f7fd0'), (f.cy + 960 / f.z, '#cbb8ea')])
    with f.world() as p:
        r = np.random.default_rng(3)
        for a, b, c in r.random((60, 3)):
            x, y, s = 1140 + 120 * a, -70 + 160 * b, (.4 + .8 * c) * (.7 + .3 * math.sin(t * 4 + 20 * a))
            p.line([(x - s, y), (x + s, y)], '#fff3c8', .3)
            p.line([(x, y - s), (x, y + s)], '#fff3c8', .3)
        if one < 1:
            for n in range(38, -1, -1):
                row, c = divmod(n, 8)
                x0, y0 = 1200 + (c - 3.5) * 12.4, 34 - row * 14
                k = eo(cl(u * 1.7 - .017 * n))
                report(p, mix(x0, 1200, k), mix(y0, 6, k), mix(9.6, 42, k * k), mix(8 * math.sin(n * 2.1), 0, k), head='')
        k = eo(one)
        if k > 0:
            p.lamp(1200, 8, 66 * k, (1, .9, .6), .45 * k)
            for s in (-1, 1):                                                       # the open book
                p.poly([(1200, -40), (1200 + s * 49 * k, -34), (1200 + s * 49 * k, 24), (1200, 18)], TOMATO, edge=PLUM, ew=.8)
                p.poly(curve([(1200, -36.6), (1200 + s * 24 * k, -33), (1200 + s * 46 * k, -31.4), (1200 + s * 46 * k, 24.4), (1200 + s * 24 * k, 23.4), (1200, 20)], 6), '#fffdf6', edge=PLUM, ew=.5)
            word(p, 'THE STARS', 1200 - 24 * k, 12, 6.6, PLUM, k, fit=38)
            word(p, 'AND YOU', 1200 - 24 * k, 4, 6.6, PLUM, k, fit=38)
            p.disc(1200 - 24 * k, -14, 9.5 * k, BRASS, edge=PLUM, ew=.5)
            p.disc(1200 - 20.4 * k, -11.6, 8.0 * k, '#fffdf6')
            p.box(1206, 24 + 14 * k, 1206 + 34 * k, 32 + 14 * k, CREAM, edge=PLUM, ew=.5, r=1)
            word(p, 'NEWSSTAND', 1206 + 17 * k, 25.6 + 14 * k, 5.6, TOMATO, k, fit=30)
            report(p, 1200 + 24 * k, -5 + 1.4 * math.sin(t * 3), 32, -5 + 2 * math.sin(t * 2), k, head='YOUR REPORT')


def closeup(p, t, flip):
    """The key as a sign with two sides, both true."""
    k = math.cos(math.pi * flip)
    s = max(.03, abs(k))
    p.line([(-60, -23), (60, -23)], PLUM, .0)
    with p.at(0, 8, 2 * math.sin(t * 2)):
        p.line([(38, -2), (62, -2)], PLUM, 12.6)
        p.line([(38, -2), (62, -2)], '#d8dbe8', 11.0)
        for x in (45, 51):
            p.poly([(x - 2.4, 3.8), (x + 2.4, 3.8), (x, -.4)], CORAL)
        p.c.scale(1, s)
        front_ = k > 0
        tone = BUTTER if front_ else '#5a4a9a'
        p.disc(1.2, -3.2, 41, PLUM, .25)
        p.disc(0, -2, 41, p.shade(-30, 36, 30, -40, [(0, mix_hex(tone, '#ffffff', .3)), (1, tone)]), edge=PLUM, ew=1.1)
        p.disc(0, -2, 37.6, None, edge=PLUM if front_ else CREAM, ew=.5)
        if front_:
            for n in range(12):
                u = 2 * math.pi * n / 12 + t * .5
                p.line([(12.5 * math.cos(u), 17 + 12.5 * math.sin(u)), (16 * math.cos(u), 17 + 16 * math.sin(u))], TOMATO, 1.5)
            p.disc(0, 17, 9.4, TOMATO, edge=PLUM, ew=.7)
            word(p, 'AT TIMES', 0, -13, 9.4)
            word(p, 'OUTGOING', 0, -28.4, 14.5, TOMATO, fit=60)
        else:
            p.disc(0, 17, 11, BUTTER, edge=CREAM, ew=.7)
            p.disc(5, 20, 9.4, '#5a4a9a')
            word(p, 'AT TIMES', 0, -13, 9.4, CREAM)
            word(p, 'SHY', 0, -29, 16.5, BUTTER)


def my_room(f, t, hung):
    """Behind the door: a wall of memories, and you are the one with the hammer."""
    f.sky([(f.cy - 900 / f.z, '#a4502e'), (f.cy - 200 / f.z, '#f7bfae'), (f.cy + 960 / f.z, '#ffe3d3')])
    with f.world() as p:
        for k in range(14):
            p.box(1531 + k * 10, -36, 1535.6 + k * 10, 80, '#ffffff', .22)
        p.box(1530, -80, 1670, -36, p.shade(0, -36, 0, -80, [(0, '#d99468'), (1, '#9c5638')]))
        p.box(1530, -38, 1670, -34.6, CREAM, edge=PLUM, ew=.4)
        p.lamp(1600, 24, 70, (1, .95, .75), .5)
        report(p, 1600, 19, 31, 0, head='SO YOU')
        spots = ((1567, 34, 21, 17), (1633, 36, 20, 18), (1565, 7, 19, 22), (1636, 9, 23, 17))
        for n, (x, y, w, h) in enumerate(spots):
            u = cl(hung * 4.6 - n)
            if u <= 0:
                continue
            with p.at(x, y + 16 * (1 - eo(u)), 7 * (1 - u) * (-1) ** n, eo(u)):
                shadow(p, -w / 2, -h / 2, w / 2, h / 2, 0, .8)
                p.box(-w / 2, -h / 2, w / 2, h / 2, BRASS, edge=PLUM, ew=.5)
                p.box(-w / 2 + 1.8, -h / 2 + 1.8, w / 2 - 1.8, h / 2 - 1.8, (SKYB, MINT, LILAC, BUTTER)[n], edge=PLUM, ew=.35)
                with p.clip([(-w / 2 + 1.8, -h / 2 + 1.8), (w / 2 - 1.8, -h / 2 + 1.8), (w / 2 - 1.8, h / 2 - 1.8), (-w / 2 + 1.8, h / 2 - 1.8)]):
                    if n == 0:                                                     # a party
                        for k in range(3):
                            pupil(p, -5 + k * 5, -8.4, 11, k + 1, False, 1 if k == 1 else 0)
                    elif n == 1:                                                    # alone in the rain
                        pupil(p, 0, -9, 13, 2, True)
                        for k in range(9):
                            v = (t * 1.4 + k * .23) % 1
                            p.line([(-8 + k * 2, 8 - 16 * v), (-8.6 + k * 2, 6 - 16 * v)], '#3f7fb0', .4)
                    elif n == 2:                                                    # a big decision
                        p.line([(0, -9), (0, 5)], '#8c5a3c', 1.4)
                        for s, yy in ((1, 5), (-1, 1.4)):
                            p.poly([(0, yy - 1.4), (s * 5, yy - 1.4), (s * 7, yy), (s * 5, yy + 1.4), (0, yy + 1.4)], CREAM, edge=PLUM, ew=.3)
                    else:                                                            # first car
                        p.box(-7, -4, 7, 0, TOMATO, edge=PLUM, ew=.35, r=1)
                        p.poly([(-4, 0), (4, 0), (2.4, 3.4), (-2.4, 3.4)], CREAM, edge=PLUM, ew=.35)
                        for s in (-4, 4):
                            p.disc(s, -4.4, 1.8, PLUM)
        n = min(3, int(hung * 4.6))
        x = mix(1582, 1618, ss((hung * 4.6 - .8) * 1.2 % 2 if False else float(n % 2)))
        side = -1 if n % 2 == 0 else 1
        hit = abs(math.sin(t * 9))
        pupil(p, 1600 + side * 13, -36, 46, 1, True, tone=TOMATO, tilt=-side * 4, arms=(((side * .30, .74), (side * .36, .92 + .06 * hit)), ((-side * .28, .42), (-side * .24, .22))))
        hx, hy = 1600 + side * (13 + .36 * 46 + 2), -36 + (.92 + .06 * hit) * 46
        with p.at(hx, hy, -side * (25 + 40 * hit)):
            p.line([(0, -3), (0, 7)], '#8c5a3c', 1.4)
            p.box(-3.4, 6, 3.4, 9, '#8b8fa8', edge=PLUM, ew=.35)


def teller(f, t, late):
    f.sky([(f.cy - 900 / f.z, '#3a1f4a'), (f.cy, '#7a3f7a'), (f.cy + 960 / f.z, '#4b2a5a')])
    with f.world() as p:
        for s in (-1, 1):                                                               # tent
            for k in range(6):
                x = 2000 + s * (58 - k * 7.6)
                p.poly(curve([(2000 + s * 2, 78), (x + s * 4, 50), (x + s * 5, -60), (x - s * 4, -60), (x - s * 3.6, 48)], 6), TOMATO if k % 2 else BUTTER, edge=PLUM, ew=.4)
        p.lamp(2000, -2, 60, (.75, .85, 1), .5)
        pupil(p, 2000, -28, 66, 4, False, tone='#5a4a9a', wide_=1.25, arms=(((.36, .42), (.24, .30 + .015 * math.sin(t * 3))), ((-.36, .42), (-.24, .30 + .015 * math.sin(t * 3 + 1)))))
        p.poly([(1984.6, 35), (2015.4, 35), (2004.6, 66), (2001.0, 69), (1998.4, 66)], '#33507c', edge=PLUM, ew=.6)          # a paper hat with stars, as at any fair
        p.box(1981, 32.6, 2019, 36.4, BRASS, edge=PLUM, ew=.5, r=1.6)
        for sx, sy, sr in ((1994, 42, 2.0), (2005, 46, 2.4), (1999.6, 54, 1.7), (2009, 39.6, 1.3)):
            for k in range(3):
                u = math.pi * k / 3 + .3 * math.sin(t * 3)
                p.line([(sx - sr * math.cos(u), sy - sr * math.sin(u)), (sx + sr * math.cos(u), sy + sr * math.sin(u))], '#fff3c8', .6)
        p.poly(curve([(1950, -24), (1964, -15.6), (2036, -15.6), (2050, -24), (2054, -70), (1946, -70)], 6), '#8f6fc0', edge=PLUM, ew=.7)
        for k in range(11):
            p.disc(1950 + k * 10, -26 - 2 * (k % 2), 1.6, BRASS)
        p.box(1990, -17, 2010, -12, BRASS, edge=PLUM, ew=.5, r=1)
        p.disc(2000, 2, 16.6, p.shade(1988, 16, 2012, -14, [(0, '#f4fbff'), (.5, '#a9cfee'), (1, '#6f8fd0')]), edge=PLUM, ew=.8)               # crystal ball, one key in it
        with p.at(2006.5, 2.4 + .7 * math.sin(t * 3), 8 * math.sin(t * 2), .27):
            key(p, 30, (1.0, 3.6, 1.2, 4.0, 1.4))
        p.line(curve([(1989, 8), (1992, 13), (1998, 15.4)], 6, False), '#ffffff', 1.1, .9)
        k = eo(late)
        if k > 0:                                                                         # the queue of customers
            for n in range(5):
                x = 2000 + (n - 2) * 21
                pupil(p, x, -60 + 14 * k, 34, n + 1, True)


def boss(f, t, tip, turn, open_):
    """The same key, a much worse person."""
    hall(f, 2400)
    with f.world() as p:
        p.lamp(2400, 20, 70, (1, .6, .4), .35)
        shadow(p, 2372, -48, 2428, 62, 1, 2)
        p.box(2371, -48, 2429, 62, CREAM, edge=PLUM, ew=.7)
        p.box(2374, -48, 2426, 59, '#3a1f36')
        if open_ > 0:
            p.lamp(2400, 12, 44, (1, .85, .5), .8 * open_)
            pupil(p, 2400, -30, 62, 2, False, tone='#5b6275', wide_=1.35, tilt=2.4 * math.sin(t * 11) * open_, arms=(((.42, .60), (.30, .86 + .05 * math.sin(t * 13))), ((-.42, .60), (-.30, .86 - .05 * math.sin(t * 13)))))
            p.poly([(2397.6, 10), (2402.4, 10), (2403.6, -8), (2400, -14), (2396.4, -8)], TOMATO, edge=PLUM, ew=.5)
            p.box(2376, -48, 2424, -20, '#8c5a3c', edge=PLUM, ew=.6)
            p.box(2374, -20, 2426, -16, '#b0623c', edge=PLUM, ew=.6)
            for k in range(5):
                p.box(2378 + 1.0 * (k % 2), -16 + k * 2.4, 2391 + 1.0 * (k % 2), -13.8 + k * 2.4, '#fffdf6', edge=PLUM, ew=.3)
        k = math.cos(math.radians(84 * open_))
        x1 = 2374 + 52 * k
        s = 5 * open_
        p.poly([(2374, -48), (x1, -48 - s), (x1, 59 + s), (2374, 59)], p.shade(2374, 59, 2426, -48, [(0, '#f3776a'), (1, '#c4352f')]), edge=PLUM, ew=.7)
        if open_ < .2:
            p.box(2383, 39, 2417, 51, CREAM, edge=PLUM, ew=.6, r=1)
            word(p, 'WORST BOSS', 2400, 41.6, 7.6, fit=30)
            p.box(2381, 22, 2419, 34, '#e8574a', edge='#8e2430', ew=.6)
            p.box(2381, -42, 2419, -26, '#e8574a', edge='#8e2430', ew=.6)
    if open_ < .05:
        z, cx, cy = f.z, f.cx, f.cy
        f.view((cx - 2404) / .60, (cy + 6) / .60, z * .60, f.mid)
        lock(f, tip, turn=turn)
        f.view(cx, cy, z, f.mid)


def all_doors(f, t, u):
    """The whole corridor in rows: the key turns, and everything opens."""
    f.sky([(f.cy - 900 / f.z, '#8e2f38'), (f.cy + 960 / f.z, '#f9e6cd')])
    with f.world() as p:
        for row in range(-1, 6):
            y = 34 - row * 24
            p.box(-70, y - 2.4, 70, y, CREAM, edge=PLUM, ew=.3)
            p.box(-70, y - 4.2, 70, y - 2.4, '#d9604f')
            for c in range(9):
                x = -52 + c * 13
                d = math.hypot(x, (y - 6) * 1.1) / 70
                k = cl((u * 1.6 - d) / .3)
                n = (row * 9 + c) * 3 % 7
                door(p, x, y, 8.6, 17, PASTEL[n % 5], ss(k), lamp=False, key_=True, inside=(BUTTER, '#ffd0c4', '#d6f2ff')[n % 3])
                if k > .5:
                    pupil(p, x + 1.4, y + .3, 10.5, n + c, False, 1 if (n + c) % 2 else 0)


# --- signs instead of headlines -------------------------------------------------------------------------------
def plate(f, i, text, y=330, size=170, delay=.05, tone=CREAM, ink=PLUM, until=None, sub=None):
    """An enamel sign that swings down on two chains."""
    if f.clean:
        return
    t0 = f.q[i][0] + delay
    j = i if until is None else until
    t1 = f.q[j + 1][0] - .05 if j + 1 < len(f.q) else f.total + 1
    if not t0 <= f.t < t1:
        return
    u = (f.t - t0) / .30 if t0 > 0.05 else 9
    drop = -620 * (1 - eo(u)) if u < 1 else 0
    swing = 5.5 * math.exp(-3.2 * max(0, u - .7) * .30) * math.sin(u * 5.4) if u < 12 else 0
    s = f.s
    size = min(size, size * 850 / s.width(text, size))
    w = s.width(text, size) + 96
    c = s.c
    c.save()
    c.translate(540, y - size - 260 + drop)
    c.rotate(math.radians(swing))
    c.translate(0, 260)
    for k in (-1, 1):
        x = k * (w / 2 - 60)
        for n in range(24):
            c.new_path()
            c.save()
            c.translate(x, -n * 15 - 12)
            c.scale(.55 if n % 2 else .9, 1)
            c.arc(0, 0, 8, 0, 6.3)
            c.restore()
            c.set_source_rgba(*col(BRASS))
            c.set_line_width(4)
            c.stroke()
    h = size * 1.30
    for d, tone_, a in ((12, PLUM, .35), (0, PLUM, 1.), (-9, tone, 1.)):
        o = 0 if d != 12 else 12
        g = 0 if d >= 0 else 9
        c.new_path()
        x0, y0, x1, y1, r = -w / 2 + g + o * .4, g + o, w / 2 - g + o * .4, h - g + o, 24
        for ax, ay, b in ((x1 - r, y0 + r, -.5), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, .5), (x0 + r, y0 + r, 1)):
            c.arc(ax, ay, r, b * math.pi, (b + .5) * math.pi)
        c.close_path()
        c.set_source_rgba(*col(tone_, a))
        c.fill()
    s.font(size)
    c.move_to(-s.width(text, size) / 2, size * 1.06)
    c.set_source_rgba(*col(ink))
    c.show_text(text)
    c.restore()


# --- the film ---------------------------------------------------------------------------------------------------------
def draw(f):
    i, t, q = f.i, f.t, f.q
    if i in (0, 15):
        z = mix(10.2, 10.5, ss(t / 2.6)) if i == 0 else mix(12.4, 10.2, ss(f.since(15) / 1.2))
        f.view(-4 if i == 0 else mix(0, -4, ss(f.since(15) / 1.2)), 5.5, z, 960)
        glide = 25.5 + 4 * math.sin((t if i == 0 else t - f.total) * 3.2)
        front(f, glide, t)
        f.bloom(.25, 236)
        if i == 0:
            plate(f, 0, "IT'S SO YOU", 352, 185, delay=-1)
    elif i == 1:
        f.view(400, mix(22, 17, f.k(1, 0, 2.4)), mix(10.4, 11.6, f.k(1, 0, 2.6)))
        classroom(f, t, board='PERSONALITY')
        f.bloom(.25, 236)
        plate(f, 1, 'THE TEST', 300, 170, delay=cue(q, 1) - q[1][0])
    elif i == 2:
        late = cue(q, 2)
        k = ss((t - late + .1) / .5)
        f.view(400, mix(12, -4, k), mix(10.8, 14.6, k))
        classroom(f, t, board='', letters=cl(f.since(2) / 1.3))
        f.bloom(.25, 236)
        plate(f, 2, 'PRIVATE', 300, 190, delay=late - q[2][0], tone=TOMATO, ink=CREAM)
    elif i == 3:
        late = cue(q, 3)
        u = cl((t - q[3][0]) / max(.5, late + .5 - q[3][0]))
        f.view(800, -9, mix(10.6, 10.9, u))
        grid(f, t, u)
        f.bloom(.25, 236)
        plate(f, 3, '34 OF 39', 285, 200, delay=.1)
    elif i == 4:
        late = cue(q, 4)
        k = ss((t - late + .1) / .4)
        f.view(400, mix(30, 11, k), mix(15.6, 10.5, k))
        f.shake(4 * max(0, 1 - abs(t - late - .2) / .2))
        classroom(f, t, hands=ss((t - late + .05) / .5), board='LINE ONE', page=True)
        f.bloom(.25, 236)
        plate(f, 4, 'EVERY HAND', 285, 180, delay=late - q[4][0] + .1)
    elif i == 5:
        late = cue(q, 5)
        f.view(1200, 1, mix(10.0, 10.5, f.k(5, 0, 2.5)))
        sky_book(f, t, cl(f.since(5, .1) / (late - q[5][0])), ss((t - late + .05) / .45))
        f.bloom(.3, 226)
        plate(f, 5, 'SAME PAGE' if t < late else 'NOT ABOUT YOU', 285, 170, delay=.15 if t < late else late - q[5][0] + .1, tone=CREAM if t < late else TOMATO, ink=PLUM if t < late else CREAM)
    elif i == 6:
        late = cue(q, 6)
        cut = cl((t - late - .05) / .75)
        f.view(-3, 9, mix(10.8, 12.6, ss(f.since(6) / 2.2)), 930)
        f.shake(4 * (0 < cut < 1))
        hall(f)
        with f.world() as p:
            p.box(-47, -48, 47, 58, CREAM, edge=PLUM, ew=.7)
            p.box(-43.6, -48, 43.6, 54.6, p.shade(-44, 54, 44, -48, [(0, '#c4ecdc'), (1, '#86cbb2')]), edge=PLUM, ew=.6)
        f.view(f.cx / .92 - 3, (f.cy - 2) / .92, f.z * .92, 930)
        if cut > 0:
            with f.world() as p:
                p.box(-44, -19, 42, 41, '#7a4356', edge=PLUM, ew=.8, r=4)
            lock(f, 27, t=t)
        x = mix(-46, 44, cut)
        with f.world() as p:                                                             # the brass plate that covers it
            with p.clip([(x, -30), (60, -30), (60, 60), (x, 60)]):
                p.box(-44, -19, 42, 41, p.shade(-44, 41, 42, -19, [(0, '#ffe9a8'), (.5, '#e8b550'), (1, '#b97a24')]), edge=PLUM, ew=.9, r=4)
                p.box(-41, -16, 39, 38, None, edge='#fff3cf', ew=.6, r=3)
                p.disc(-1, 14, 7.4, '#3a1f36', edge=PLUM, ew=.8)
                p.poly([(-4, 11), (2, 11), (5, -7), (-7, -7)], '#3a1f36')
                for sx in (-37, 35):
                    for sy in (-12, 34):
                        p.disc(sx, sy, 2.1, '#fff0c0', edge=PLUM, ew=.5)
                        p.line([(sx - 1.4, sy - 1.4), (sx + 1.4, sy + 1.4)], PLUM, .5)
            if 0 < cut < 1:
                p.line([(x, -24), (x, 45)], '#fff7c8', 1.0)
                p.lamp(x, 11 + 26 * math.sin(t * 24), 15, (1, .95, .6), .95)
        for n in range(4):
            f.burst(mix(-44, 42, n / 3.4), 11, late + .05 + .19 * n, 22, 60, '#ffe9a8', .7, .6, seed=n, gravity=90, up=False)
        f.bloom(.3, 230)
        if t < late:
            plate(f, 6, 'BUT WHY?', 285, 190, delay=.1)
    elif i == 7:
        late = cue(q, 7)
        push = eo(cl((t - q[7][0] - .1) / 1.0))
        jam = ss((t - late + .1) / .15)
        tip = mix(-36, 30, push) if t < late - .1 else 30 - 3.2 * abs(math.sin((t - late) * 13)) * math.exp(-(t - late) * .9)
        f.view(mix(-3, 0, push), 12, mix(11.4, 13.8, push))
        f.shake(6 * jam * math.exp(-max(0, t - late)))
        f.sky([(f.cy - 900 / f.z, '#d9604f'), (f.cy - 100 / f.z, '#f7bfae'), (f.cy + 960 / f.z, '#fbe9d2')])
        with f.world() as p:
            p.lamp(0, 12, 70, (1, .35, .25), .55 * jam)
            for k in range(9):
                p.box(-60 + k * 14, -80, -53 + k * 14, 100, '#ffffff', .13)
        lock(f, tip, (3.9, 3.8, 1.3, 4.0, 1.2), '#8b8fa8', full=True, jam=jam)
        f.bloom(.25, 236)
        plate(f, 7, '5 PINS' if t < late - .1 else 'STUCK', 290, 200, delay=.15 if t < late - .1 else late - q[7][0] - .05, tone=CREAM if t < late - .1 else TOMATO, ink=PLUM if t < late - .1 else CREAM)
    elif i == 8:
        late = cue(q, 8)
        turnover = late + (q[8][1] - late) * .52
        flip = ss((t - turnover + .12) / .28)
        f.view(0, 3, mix(9.6, 11.0, f.k(8, 0, 2.6)))
        dark = flip
        f.sky([(f.cy - 900 / f.z, mix_hex('#7fc7ae', '#2f2560', dark)), (f.cy + 960 / f.z, mix_hex('#d6f2e6', '#7a6ac0', dark))])
        with f.world() as p:
            for n in range(16):
                u = 2 * math.pi * n / 16 + t * .12
                p.poly([(0, 6), (150 * math.cos(u), 6 + 150 * math.sin(u)), (150 * math.cos(u + .2), 6 + 150 * math.sin(u + .2))], '#ffffff', .12)
            closeup(p, t, flip)
        f.bloom(.25, 236)
        plate(f, 8, 'BOTH ARE TRUE', 270, 150, delay=turnover - q[8][0] + .15)
    elif i == 9:
        late = cue(q, 9)
        push = eo(cl((t - q[9][0] - .15) / 1.3))
        f.view(mix(-6, 0, push), mix(9, 13, ss((t - late + .2) / .5)), mix(11.4, 15.0, ss((t - late + .2) / .5)))
        f.sky([(f.cy - 900 / f.z, '#8ccab3'), (f.cy + 960 / f.z, '#fbe9d2')])
        with f.world() as p:
            p.lamp(0, 18, 70, (1, 1, .85), .5)
            for k in range(9):
                p.box(-60 + k * 14, -80, -53 + k * 14, 100, '#ffffff', .16)
        lock(f, mix(-36, 30, push))
        with f.world() as p:
            k = ss((t - late) / .3)
            for n, x in enumerate(PINS):                                                    # where the pins should be
                if k > 0:
                    a = k * (.55 + .45 * math.sin(t * 8 - n * .8))
                    p.box(x - 2.2, 4, x + 2.2, 24, None, a, edge=TOMATO, ew=.55, r=.8)
        f.bloom(.3, 230)
        plate(f, 9, 'NO PINS', 290, 205, delay=late - q[9][0], tone=TOMATO, ink=CREAM)
    elif i == 10:
        late = cue(q, 10)
        turn = ss(f.since(10, .05) / .45)
        k = ss((t - late + .15) / .5)
        if k < .5:
            f.view(2, 8, mix(12.0, 13.4, turn) + 10 * k)
            f.sky([(f.cy - 900 / f.z, '#8ccab3'), (f.cy + 960 / f.z, '#fbe9d2')])
            with f.world() as p:
                p.lamp(0, 10, 80, (1, .95, .6), .55 * turn)
            lock(f, 30, turn=turn * .999)
        else:                                                                             # a mirror that says yes
            f.view(1600, 8, mix(9.4, 11.4, k))
            f.sky([(f.cy - 900 / f.z, '#d98a7c'), (f.cy + 960 / f.z, '#ffe3d3')])
            with f.world() as p:
                for n in range(18):
                    u = 2 * math.pi * n / 18 + t * .2
                    p.poly([(1600, 14), (1600 + 140 * math.cos(u), 14 + 140 * math.sin(u)), (1600 + 140 * math.cos(u + .17), 14 + 140 * math.sin(u + .17))], '#ffffff', .22)
                p.disc(1600, 13, 35, PLUM, .2, squash=1.25)
                p.disc(1600, 14, 34, BRASS, edge=PLUM, ew=.9, squash=1.25)
                p.disc(1600, 14, 30.6, p.shade(1580, 46, 1620, -20, [(0, '#f4fbff'), (1, '#a9cfee')]), edge=PLUM, ew=.6, squash=1.25)
                with p.clip([(1600 + 30 * math.cos(u), 14 + 37.6 * math.sin(u)) for u in np.linspace(0, 2 * math.pi, 50)]):
                    pupil(p, 1600, -30 + abs(2.4 * math.sin(t * 8)), 58, 1, False, tone=TOMATO, wide_=1.1, arms=(((.36, .58), (.12, .50)), ((-.36, .58), (-.12, .46))))
                    p.poly([(1572, 50), (1584, 56), (1566, 0), (1560, 4)], '#ffffff', .35)
                for n in range(7):
                    v = (t * .55 + n / 7) % 1
                    heart(p, 1600 + 40 * math.sin(n * 2.6), -18 + 66 * v, 3.4 * (1 - .4 * v), TOMATO, 1 - v)
        f.bloom(.25, 236)
        plate(f, 10, 'THAT IS ME!', 285, 180, delay=late - q[10][0] + .25)
    elif i == 11:
        late = cue(q, 11)
        f.view(1600, 8, mix(10.6, 11.2, f.k(11, 0, 2.4)))
        my_room(f, t, cl(f.since(11, -.1) / (q[11][1] - q[11][0] + .1)))
        f.bloom(.25, 236)
        plate(f, 11, 'YOUR PROOF', 270, 170, delay=late - q[11][0])
    elif i == 12:
        f.view(2000, mix(10, 8, f.k(12, 0, 2)), mix(10.2, 10.9, f.k(12, 0, 2.2)))
        teller(f, t, cl(f.since(12, .7) / .5))
        f.bloom(.4, 222)
        plate(f, 12, 'ONE KEY FOR ALL', 285, 150, delay=.35)
    elif i == 13:
        late = cue(q, 13)
        go = q[13][1] - .42
        tip = mix(-52, 30, eo(cl((t - q[13][0] - .1) / 1.1)))
        turn = ss((t - go + .30) / .24)
        open_ = ss((t - go) / .35)
        f.view(2400, mix(10, 6, f.k(13, 0, 2)), mix(10.4, 12.4, f.k(13, 0, 2.4)))
        boss(f, t, tip, turn, open_)
        f.bloom(.25, 236)
        if open_ <= 0:
            plate(f, 13, 'TRY IT HERE', 250, 160, delay=.2)
        else:
            plate(f, 13, 'IT FITS HIM TOO', 250, 150, delay=go - q[13][0] + .02, tone=TOMATO, ink=CREAM)
    else:
        late = cue(q, 14)
        u = cl(f.since(14, .05) / 1.5)
        f.view(0, -4, mix(16.5, 10.2, ss(f.since(14) / 1.4)))
        all_doors(f, t, u)
        f.bloom(.25, 236)
        plate(f, 14, 'NOT YOU' if t > late else 'THEY ALL OPEN', 285, 210 if t > late else 160, delay=late - q[14][0] if t > late else .35, tone=TOMATO if t > late else CREAM, ink=CREAM if t > late else PLUM)


def cover(f):
    f.t = 1.0
    f.view(-2, 11, 10.6, 1200)
    hall(f)
    with f.world() as p:
        p.box(-47, -48, 47, 58, CREAM, edge=PLUM, ew=.7)
        p.box(-43.6, -48, 43.6, 54.6, p.shade(-44, 54, 44, -48, [(0, '#c4ecdc'), (1, '#86cbb2')]), edge=PLUM, ew=.6)
        p.box(-31, -16, 44, 40, '#7a4356', edge=PLUM, ew=.9, r=4)
        for n in range(6):
            door(p, -37 + n * 14.8, -46, 9.6, 22, PASTEL[(n * 2 + 1) % 5], lamp=False, key_=True)
    f.view((f.cx - 7) / .9, (f.cy - 1) / .9, f.z * .9, 1200)
    lock(f, 25)
    with f.world() as p:
        for x in PINS:
            p.lamp(x, 16, 11, (1, .3, .2), .6)
            p.box(x - 2.2, 4, x + 2.2, 26, None, 1, edge=TOMATO, ew=.9, r=.8)
    f.bloom(.3, 230)
    s = f.s
    for text, y, size, tone, ink in (('FITS YOU.', 345, 195, CREAM, PLUM), ('FITS ALL.', 585, 195, TOMATO, CREAM)):
        w = s.width(text, size) + 90
        s.pill(540 - w / 2 + 8, y - size * 1.02 + 10, w, size * 1.24, col(PLUM)[:3], .4, 26)
        s.pill(540 - w / 2, y - size * 1.02, w, size * 1.24, col(PLUM)[:3], 1, 26)
        s.pill(540 - w / 2 + 9, y - size * 1.02 + 9, w - 18, size * 1.24 - 18, col(tone)[:3], 1, 20)
        s.text(text, 540, y, size, col(ink)[:3], outline=0, shadow=False)


def sound(m):
    q, at = m.q, m.at
    m.score('carnival', energy=.85)
    click = lambda t, g=.6, f_=520: (m.fx(m.tick(1500), t, g), m.fx(m.clank(f_), t + .01, g * .45))
    creak = lambda t, d=.6, g=.4: m.fx(m.groan(d, 210, 290), t, g)
    m.fx(m.boom(1.4, 50), .02, .5)
    for k in range(6):
        click(.08 + .33 * k, .5, 480 + 40 * (k % 3))
    m.fx(m.bell(1.6, 1046), at(1) + .05, .5)
    for k in range(9):
        m.fx(m.rush(.09, 2000, 8000), at(1) + .3 + .17 * k, .28, (-1) ** k * .4)
    for k in range(12):
        m.fx(m.rush(.13, 1400, 7000), at(2) + .1 + .1 * k, .38, (k % 5 - 2) * .3)
    m.fx(m.knock(120), cue(q, 2) + .28, .8)
    end = cue(q, 3) + .5
    for k in range(34):
        m.fx(m.ping(67 + (0, 4, 7, 12)[k % 4] + k // 12, .3), at(3) + (end - at(3)) * k / 36, .22, k / 17 - 1)
    m.fx(m.bell(1.5, 880), end, .5)
    late = cue(q, 4)
    m.fx(m.rush(.7, 500, 4200), late, .8)
    m.fx(m.crowd(1.3), late + .1, .7)
    m.fx(m.boom(1.4, 46), late + .1, .6)
    late = cue(q, 5)
    m.fx(m.rush(max(.6, late - at(5)), 1500, 8000), at(5) + .1, .5)
    m.fx(m.knock(140), late + .1, .9)
    for k in range(5):
        m.fx(m.ping((79, 83, 86, 91, 95)[k], 1.0), late + .15 + .09 * k, .3, k * .2 - .4)
    late = cue(q, 6)
    for k in range(10):
        m.fx(m.rush(.08, 2600, 9500), late + .06 + .075 * k, .75, k * .1 - .5)
    m.fx(m.clank(170), late + .85, .9)
    late = cue(q, 7)
    for k in range(5):
        click(at(7) + .25 + .13 * k, .7, 600)
    m.fx(m.knock(85), late - .08, 1.)
    for k in range(5):
        m.fx(m.clank(300), late + .02 + .19 * k, .6, (-1) ** k * .2)
    late = cue(q, 8)
    m.fx(m.whoosh(.5, 300, 3000), at(8) - .1, .4)
    m.fx(m.bell(1.4, 1318), late + .05, .4)
    turnover = late + (q[8][1] - late) * .52
    m.fx(m.whoosh(.35, 700, 6000), turnover - .15, .7)
    m.fx(m.bell(1.6, 523), turnover + .1, .5)
    m.fx(m.rush(1.2, 700, 2600), at(9) + .15, .5)
    late = cue(q, 9)
    for k in range(5):
        m.fx(m.ping(60, .9), late + .05 + .10 * k, .5, k * .3 - .6)
    m.fx(m.boom(1.8, 42), late, .7)
    click(at(10) + .2, .9, 360)
    m.fx(m.clank(210), at(10) + .45, .9)
    late = cue(q, 10)
    for k in range(6):
        m.fx(m.bell(.9, (784, 988, 1175)[k % 3]), late + .2 + .08 * k, .3, (-1) ** k * .4)
    for k in range(int((q[11][1] - at(11)) / .35)):
        m.fx(m.knock(330), at(11) + .1 + .35 * k, .7, (-1) ** (k // 2) * .4)
        m.fx(m.clank(700), at(11) + .1 + .35 * k, .2)
    for k in range(9):
        m.fx(m.ping(72 + (k * 5) % 13, 1.4), at(12) + .05 + .17 * k, .28, (k % 3 - 1) * .5)
    m.fx(m.rush(1.8, 300, 1400), at(12), .3)
    go = q[13][1] - .42
    for k in range(5):
        click(at(13) + .3 + .14 * k, .5, 560)
    m.fx(m.clank(200), go - .1, .9)
    creak(go, .5, .7)
    m.fx(m.horn(.7, 139), go + .12, .7)
    for k in range(16):
        click(at(14) + .1 + 1.4 * (k / 16) ** .8, .45, 420 + 45 * (k * 5 % 7))
    creak(at(14) + .2, 1.0, .4)
    m.fx(m.boom(1.8, 40), cue(q, 14), .8)
    for k in range(3):
        click(at(15) + .1 + .33 * k, .5, 500)
