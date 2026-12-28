"""A cream telephone as tall as a wall, cut open like a puppet theater: a stranger works a puppet that has your voice.

Units: the phone is 72 wide and stands on a kitchen table at y = 0. Your own home lies around x = 400, the posted video around x = 800, the listening test around x = 1200.
"""
import functools
import math

import numpy as np

from studio.cut import C, GOLD, WHITE, Art, cl, col, eo, mix, ss
from studio.mind import curve, mix_hex

ID = 'cloned-voice-phone'
TOPIC = 'AI voice cloning in family emergency scams'
KIND = 'inside the trick'
OBJECT = 'a telephone with a puppet theater inside'
TITLE = "Grandma Got a Call From You. You Never Called."
ABOUT = ('A short clip of somebody talking is enough for a cloning program, warns the FTC. In a 2025 study, listeners took a cloned voice and the real one for the same '
         'person about 80 percent of the time. So the voice proves nothing. The FBI suggests a secret family word, the FTC suggests calling back on a number you know. '
         'The theater in the phone is a picture, not how the software looks.')
TAGS = ['Dark Psychology', 'AI Voice Scam', 'Scam Awareness', 'Grandparent Scam', 'Manipulation']
SOURCES = [
    ('A scammer needs a short audio clip of your family member and a voice-cloning program; clips can come from content posted online; call back on a number you know', 'https://consumer.ftc.gov/node/80688'),
    ('Listeners judged a cloned voice and the real voice as the same person about 80 percent of the time (Barrington, Cooper and Farid)', 'https://arxiv.org/abs/2410.03791v2'),
    ('Published in Scientific Reports in 2025, with 220 speakers and 604 recruited listeners', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11958761/'),
    ('Criminals imitate a loved one in a crisis; create a secret word or phrase with your family', 'https://www.ic3.gov/PSA/2024/PSA241203'),
]
LINES = [
    ("Grandma would know your voice *anywhere.*|That's the *problem.*", None, .26),
    ("The phone rings. It's *you,* crying.|You need *money.* Now.", None, .24),
    ("But you're at home,|eating *cereal.*", None, .34),
    ('So *open* the phone.', None, .50),
    ('A cloning program only needs|a *short clip* of you talking.', None, .22),
    ('A video you *posted* will do.', None, .26),
    ('It learns the *shape* of your voice.|Then it can say *anything.*', None, .30),
    ('In one study, people compared|a voice with its *clone.*', None, .22),
    ('Eight times out of ten,|they said: *same person.*', None, .32),
    ('So an ear is not a *lock* anymore.', None, .28),
    ('And the crying is a *curtain.*|It keeps her from looking *behind.*', None, .32),
    ('So pick a *family word.* Tonight.|And never *post* it.', None, .26),
    ('No word? *Hang up.*|Call the number you already *have.*', None, .30),
    ('Because the next time it *rings...*', None, .08),
]
LIME, CREAM, PEACH, HOOD, PLUM, CORAL = '#b9ff3f', '#fff0d4', '#f7c4a0', '#2f63c9', '#1a1226', '#ea4f3b'


def cue(q, i, n=1):
    """When the nth caption break of line i is spoken."""
    w = [len(p.replace('*', '')) + 3 for p in LINES[i][0].split('|')]
    return q[i][0] + (q[i][1] - q[i][0]) * sum(w[:n]) / sum(w)


def word(p, text, x, y, size, colour, a=1., turn=0., align='c', family='Anton'):
    c = p.c
    c.save()
    c.translate(x, y)
    c.rotate(math.radians(turn))
    c.scale(size / 100, -size / 100)
    c.select_font_face(family, C.FONT_SLANT_NORMAL, C.FONT_WEIGHT_NORMAL)
    c.set_font_size(100)
    w = c.text_extents(text)[4]
    c.move_to(-w / 2 if align == 'c' else -w if align == 'r' else 0, 0)
    c.set_source_rgba(*col(colour, a))
    c.show_text(text)
    c.restore()


def bars(p, x0, x1, y, h, t, tone, n=26, seed=3, a=1., w=.55, live=1.):
    """A voice as upright bars. The same seed is the same voice."""
    r = np.random.default_rng(seed)
    step = (x1 - x0) / n
    for k, v in enumerate(r.random(n)):
        u = (k + .5) / n
        s = h * (.12 + .88 * v * math.sin(math.pi * u) ** .6) * (1 - live * .45 * (.5 + .5 * math.sin(t * 13 + k * 1.7)))
        p.line([(x0 + (k + .5) * step, y - s / 2), (x0 + (k + .5) * step, y + s / 2)], tone, step * w, a)


# --- the kitchen ----------------------------------------------------------------------
@functools.lru_cache(None)
def kitchen():
    def paint(p):
        p.box(-130, -80, 110, 140, p.shade(-130, 140, 90, 0, [(0, '#ffdcb8'), (.5, PEACH), (1, '#e79c7c')]))
        for j in range(22):                                                    # little sprigs on the wallpaper
            for k in range(26):
                x, y = -128 + k * 9.4 + (j % 2) * 4.7, 4 + j * 7.0
                p.line([(x, y), (x + .5, y + 1.6)], '#d98a6a', .28, .55)
                for d in (-1, 0, 1):
                    p.disc(x + .5 + d * .7, y + 1.9 + .5 * (d == 0), .42, '#e8674f' if (j + k) % 3 else '#fff0d4', .55)
        p.box(-104, 34, -60, 104, '#fff4df', edge='#c98260', ew=1.2, r=1)          # window
        p.box(-101, 37, -63, 101, p.shade(0, 101, 0, 37, [(0, '#8fd3e8'), (1, '#fdf2cf')]))
        p.lamp(-74, 84, 26, (1, .95, .7), .9)
        p.disc(-74, 84, 5, '#fff8dc')
        for x, y, r in ((-96, 42, 9), (-86, 39, 11), (-72, 41, 10), (-63, 40, 7)):
            with p.clip([(-101, 37), (-63, 37), (-63, 101), (-101, 101)]):
                p.disc(x, y, r, '#7fae5c')
        p.line([(-82, 37), (-82, 101)], '#fff4df', 1.6)
        p.line([(-101, 70), (-63, 70)], '#fff4df', 1.6)
        for s in (-1, 1):                                                      # curtains
            x = -82 + s * 23
            for n in range(5):
                p.poly(curve([(x + s * (3 - n * 2.4), 106), (x + s * (1 - n * 2.4), 106), (x + s * (2.4 - n * 1.2), 62), (x + s * (4 - n * 1.6), 34), (x + s * (6 - n * 1.2), 34)], 5), mix_hex('#e8674f', '#b5402f', n / 5), .96)
        p.line([(-110, 107), (-54, 107)], '#8a4a34', 1.4)
        p.box(44, 78, 100, 80.5, '#8a4a34')                                    # shelf with jars
        for n, (w, h, tone) in enumerate(((8, 14, '#8fc4b7'), (7, 10, '#f3d06a'), (9, 17, '#e8674f'), (7, 12, '#fff0d4'))):
            x = 47 + n * 12
            p.box(x, 80.5, x + w, 80.5 + h, tone, r=1.4)
            p.box(x + .6, 80.5 + h, x + w - .6, 82.5 + h, '#8a4a34', r=.6)
            p.box(x + 1, 82, x + 2, 78.5 + h, '#ffffff', .35)
        p.box(-130, -4.5, 110, 0, p.shade(0, 0, 0, -4.5, [(0, '#b9683f'), (1, '#8d4626')]))                 # table
        p.box(-130, -80, 110, -4.5, p.shade(0, -4.5, 0, -46, [(0, '#7a3a24'), (1, '#2e130f')]))
        for k in range(-3, 4):
            p.box(k * 34 - 14, -34, k * 34 + 14, -9, '#6a2f1d', edge='#3d180f', ew=.6, r=1)
            p.disc(k * 34, -14, 1.5, '#e7b25a')
        for k in range(40):                                                    # the lace mat
            u = math.pi * 2 * k / 40
            p.disc(44 * math.cos(u), -1.9 + 1.7 * math.sin(u), 2.3, '#fff8ea')
        p.disc(0, -1.6, 44, '#fff8ea', squash=.055)
    return Art(-130, -80, 110, 140, 9.5, paint, grain=.03)


SHELL = [(-36, 3), (-33.5, 34), (-27, 60), (-22, 66), (22, 66), (27, 60), (33.5, 34), (36, 3), (32, 0), (-32, 0)]
HOLE = [(-31.5, 5), (-29.4, 33), (-23.6, 58), (-19.5, 62), (19.5, 62), (23.6, 58), (29.4, 33), (31.5, 5)]


def feet(p):
    p.box(-30, -1.4, -21, 1, '#4a2a22', r=.8)
    p.box(21, -1.4, 30, 1, '#4a2a22', r=.8)


def cradle(p, up=0.):
    for s in (-1, 1):
        p.box(s * 12 - 3, 65, s * 12 + 3, 70 + 1.6 * up, '#e2c79c', edge='#a07850', ew=.5, r=1)
        p.poly([(s * 12 - 5.6, 69 + 1.6 * up), (s * 12 + 5.6, 69 + 1.6 * up), (s * 12 + 7, 74 + 1.6 * up), (s * 12 + 4.4, 71.5 + 1.6 * up), (s * 12 - 4.4, 71.5 + 1.6 * up), (s * 12 - 7, 74 + 1.6 * up)], CREAM, edge='#a07850', ew=.5)


@functools.lru_cache(None)
def closed():
    def paint(p):
        feet(p)
        p.poly(curve(SHELL, 6), p.shade(-36, 60, 36, 0, [(0, '#fffaf0'), (.5, '#fbe6c4'), (1, '#d9b184')]), edge='#9c7048', ew=.7)
        p.line(curve([(-29, 8), (-27.5, 34), (-21, 58), (-17, 61.5), (15, 61.8)], 8, False), '#ffffff', 1.1, .8)
        p.disc(0, 31, 24.2, '#c79a68', .55)
        p.disc(0, 32, 23.4, p.shade(-20, 52, 20, 12, [(0, '#fffdf6'), (1, '#e7c899')]), edge='#9c7048', ew=.7)
        for k in range(10):
            u = math.radians(62 + 29.5 * k)
            x, y = 16.6 * math.cos(u), 32 + 16.6 * math.sin(u)
            p.disc(x, y, 4.1, '#7b2f28', edge='#5a1d1a', ew=.5)
            p.disc(x + .4, y - .5, 3.3, '#a8402f')
            word(p, str((k + 1) % 10), x, y - 1.5, 4.2, CREAM)
        p.disc(0, 32, 9.4, CORAL, edge='#9c2f22', ew=.6)
        p.disc(0, 32, 7.6, '#fff8ea')
        word(p, 'HOME', 0, 30.2, 4.6, '#7b2f28')
        p.line([(19.4, 17.5), (14.6, 20.6)], '#8c8577', 1.7)
        for k in range(5):
            p.line([(-9 + k * 4.5, 3.4), (-9 + k * 4.5, 5.6)], '#9c7048', .9)
    return Art(-40, -3, 40, 78, 13, paint, grain=.02)


@functools.lru_cache(None)
def opened():
    """The same phone without its face: gantry, stage and engine room."""
    def paint(p):
        feet(p)
        p.poly(curve(SHELL, 6), p.shade(-36, 60, 36, 0, [(0, '#fffaf0'), (.5, '#fbe6c4'), (1, '#d9b184')]), edge='#9c7048', ew=.7)
        p.poly(HOLE, '#b9402f')
        inner = [(x * .965, 5.9 + (y - 5) * .97) for x, y in HOLE]
        p.poly(inner, p.shade(0, 62, 0, 5, [(0, '#150d20'), (.45, '#2a1838'), (1, '#0f1a1c')]))
        with p.clip(inner):
            for x in np.arange(-31, 32, 3.1):                                  # back wall of the stage
                p.line([(x, 22), (x, 46)], '#3a2149', .22, .8)
            p.lamp(0, 34, 22, (.62, .95, .30), .30)
            p.box(-34, 19.4, 34, 22.4, p.shade(0, 22.4, 0, 19.4, [(0, '#c98a52'), (1, '#6e3c22')]))           # stage floor
            for x in np.arange(-32, 33, 5.2):
                p.line([(x, 22.3), (x * 1.06, 19.5)], '#5a2f1a', .25)
                p.disc(x + 2.6, 19.0, .8, '#ffe9a0')
                p.lamp(x + 2.6, 19.6, 3.4, (1, .85, .45), .45)
            p.box(-34, 45.6, 34, 47.4, p.shade(0, 47.4, 0, 45.6, [(0, '#8d8496'), (1, '#3d364a')]))           # gantry
            for x in np.arange(-26, 27, 4):
                p.line([(x, 47.4), (x, 51.4)], '#6d6479', .35)
            p.line([(-28, 51.4), (28, 51.4)], '#8d8496', .55)
            for x, tone in ((-19, '#3b2b4e'), (15, '#3b2b4e')):                # racks up there
                p.box(x, 47.4, x + 6, 59, tone, edge='#120a1c', ew=.3)
                for j in range(5):
                    p.box(x + .7, 48.6 + j * 2.1, x + 5.3, 49.9 + j * 2.1, '#1d1430')
                    p.disc(x + 4.4, 49.25 + j * 2.1, .32, LIME if j % 2 else '#ff7a5a')
            for s in (-1, 1):                                                  # side curtains
                for n in range(6):
                    x = s * (30 - n * 1.9)
                    p.poly(curve([(x - 1.3, 46), (x + 1.3, 46), (x + 1.0 + s * .8 * (n < 3), 33), (x + 1.5, 22.4), (x - 1.5, 22.4), (x - 1.0, 33)], 5), mix_hex('#f0604a', '#7c1d22', (n % 3) / 2.4))
            for k in range(13):                                                # top drape
                x = -30 + k * 5
                p.poly(curve([(x - 3, 46), (x + 3, 46), (x + 1.8, 42.4), (x, 41.2), (x - 1.8, 42.4)], 5), CORAL if k % 2 else '#c93a2c')
                p.disc(x, 41.0, .55, '#ffe08a')
            p.box(-34, 4, 34, 6.6, '#2c3a3a')                                  # engine room
            p.box(-27, 7, -7, 17.6, '#20302f', edge='#5c7a74', ew=.5, r=1)
            p.box(-25.4, 14.4, -8.6, 16.2, '#0a1211', edge=LIME, ew=.35, r=.6)
            word(p, 'VOICE CLIP', -17, 9.0, 3.2, LIME)
            for x, r in ((1.5, 4.0), (9.5, 3.0), (16.3, 3.6)):
                p.disc(x, 12, r + .9, '#5c7a74')
                for k in range(12):
                    u = math.pi * k / 6
                    p.line([(x + r * math.cos(u), 12 + r * math.sin(u)), (x + (r + 1.6) * math.cos(u), 12 + (r + 1.6) * math.sin(u))], '#5c7a74', 1.0)
                p.disc(x, 12, r * .62, '#20302f')
            p.line([(22, 8), (22, 17), (28.8, 17), (28.8, 24)], '#8aa39c', 1.9)
            p.line([(22, 8), (22, 17), (28.8, 17), (28.8, 24)], '#cfe0d8', .5)
            p.line([(-7, 10), (-3, 10)], '#8aa39c', 1.5)
        p.poly(inner, None, edge='#5a1518', ew=.6)
    return Art(-40, -3, 40, 78, 15, paint, grain=.02)


def coil(p, pts, n=17, r=1.7, tone='#e9cf9f', w=1.0, pulse=None):
    """The curly cord through the points."""
    path = np.array(curve(pts, 40, False))
    seg = np.hypot(*np.diff(path, axis=0).T).cumsum()
    at = np.linspace(0, seg[-1], n * 14)
    xs, ys = np.interp(at, seg, path[1:, 0]), np.interp(at, seg, path[1:, 1])
    dx, dy = np.gradient(xs), np.gradient(ys)
    m = np.hypot(dx, dy) + 1e-6
    u = np.linspace(0, 2 * math.pi * n, len(at))
    q = [(x - b * r * math.sin(v) + a * r * .9 * math.cos(v), y + a * r * math.sin(v) + b * r * .9 * math.cos(v)) for x, y, a, b, v in zip(xs, ys, dx / m, dy / m, u)]
    p.line(q, '#8a5a38', w + .7)
    p.line(q, tone, w)
    if pulse is not None:
        for k in range(3):
            j = int(((pulse + k / 3) % 1) * (len(q) - 1))
            p.lamp(*q[j], 6.5, (.72, 1, .25), .9)
            p.disc(*q[j], .9, LIME)


def handset(p, x, y, turn=0., s=1., flash=0.):
    with p.at(x, y, turn, s):
        arc = curve([(-21, 0), (-17, 6.6), (0, 9.2), (17, 6.6), (21, 0), (12.6, 1.8), (0, 3.8), (-12.6, 1.8)], 8)
        p.poly(arc, p.shade(0, 9, 0, 0, [(0, '#fffaf0'), (1, '#e0bd8e')]), edge='#9c7048', ew=.7)
        for k in (-1, 1):
            p.poly([(k * 22.4, 1.6), (k * 10.6, 1.6), (k * 12, -4.4), (k * 21.2, -4.4)], '#f3d9b0', edge='#9c7048', ew=.7)
            p.box(min(k * 20, k * 13), -5.4, max(k * 20, k * 13), -4.2, '#7b2f28', r=.4)
        p.line(curve([(-14, 6.6), (0, 8.4), (14, 6.6)], 8, False), '#ffffff', .8, .8)
        if flash:
            p.lamp(16.5, -5, 12, (.72, 1, .25), flash)


def granny(p, x, y, h, t, phone=1., worry=0., face=1, arm=None):
    """Plain and faceless: a bun, a cardigan, a flowered dress. phone 0..1 lifts the hand to the ear."""
    sway = 1.4 * math.sin(t * 2.1) * (1 + worry)
    with p.at(x, y, sway, h, sx=h * face):
        p.box(-.075, .0, -.005, .16, '#e6bfa2', r=.02)
        p.box(.015, .0, .085, .16, '#e6bfa2', r=.02)
        p.box(-.10, -.005, .01, .045, CORAL, r=.02)
        p.box(.005, -.005, .125, .045, CORAL, r=.02)
        dress = curve([(-.13, .62), (.13, .62), (.165, .40), (.215, .13), (-.215, .13), (-.165, .40)], 7)
        p.poly(dress, '#2c8c86')
        with p.clip(dress):
            for k in range(26):
                p.disc(-.2 + (k * .083) % .42, .15 + (k * .061) % .44, .014, '#ffe7b8' if k % 2 else '#f7a07a')
        p.poly(curve([(-.145, .80), (0, .83), (.145, .80), (.165, .60), (.15, .40), (.045, .40), (.03, .74), (-.03, .74), (-.045, .40), (-.15, .40), (-.165, .60)], 6), '#f0b43f')
        ax, ay = (.10 + .02 * phone, .55)
        if arm is None:
            hand = (mix(.24, .10, phone), mix(.42, .895, phone))
            elbow = (mix(.20, .30, phone), mix(.58, .66, phone))
        else:
            elbow, hand = arm
        p.line([(-.13, .76), (-.20, .60), (-.10, .50 + .02 * math.sin(t * 6) * worry)], '#d99a2b', .075)
        p.disc(-.09, .50, .032, '#e6bfa2')
        p.box(-.03, .78, .03, .86, '#e6bfa2')
        p.disc(0, .915, .088, '#eecdb2', squash=1.1)
        p.poly(curve([(-.105, .90), (-.09, 1.0), (0, 1.035), (.085, 1.0), (.092, .945), (.03, .975), (-.04, .95), (-.062, .86)], 8), '#e9e6ea')
        p.disc(-.035, 1.045, .052, '#f5f3f6', edge='#c9c4ce', ew=.008)
        p.disc(.055, .905, .026, None, edge='#7b2f28', ew=.009)                     # glasses, no eyes
        p.line([(.03, .908), (-.055, .92)], '#7b2f28', .009)
        p.line([(.12, .765), elbow, hand], '#f0b43f', .078)
        p.disc(*hand, .034, '#e6bfa2')
    s, c = math.sin(math.radians(sway)), math.cos(math.radians(sway))
    hx, hy = hand[0] * h * face, hand[1] * h
    return x + hx * c - hy * s, y + hx * s + hy * c


def kid(p, x, y, h, arms, step=0., sit=False, tone=HOOD, hair='#3a2014'):
    """The real you: same hoodie as the puppet, but with hair and no joints. arms: two (elbow, hand) pairs in body units."""
    with p.at(x, y, 0, h):
        dark = mix_hex(tone, '#0c1430', .35)
        if sit:
            for s in (-1, 1):
                p.line([(s * .05, .36), (.22 + s * .03, .36), (.24 + s * .03, .06)], '#3b4660', .10)
                p.box(.20 + s * .03, 0, .34 + s * .03, .06, '#f6f1e8', r=.02)
        else:
            for s in (-1, 1):
                p.line([(s * .045, .46), (s * (.055 + .07 * step), .05)], '#3b4660', .10)
                p.box(s * (.055 + .07 * step) - .05, 0, s * (.055 + .07 * step) + .08, .055, '#f6f1e8', r=.02)
        e, k = arms[1]
        p.line([(-.09, .73), e, k], dark, .085)
        p.disc(*k, .036, '#d9a985')
        p.poly(curve([(-.12, .80), (.12, .80), (.15, .62), (.13, .40), (-.13, .40), (-.15, .62)], 7), tone)
        p.box(-.075, .46, .075, .55, dark, r=.02)
        p.poly(curve([(-.11, .79), (0, .755), (.11, .79), (.09, .84), (-.09, .84)], 6), dark)
        p.disc(0, .90, .088, '#e0b18d', squash=1.08)
        p.poly(curve([(-.10, .90), (-.10, .985), (-.02, 1.03), (.08, 1.0), (.098, .93), (.03, .955), (-.05, .93), (-.07, .87)], 8), hair)
        e, k = arms[0]
        p.line([(.09, .73), e, k], tone, .085)
        p.disc(*k, .036, '#d9a985')


def puppet(p, x, y, h, t, bar_y, life=1., loud=1., seed=3):
    """The false you: a wooden doll with a loudspeaker for a face. life 0 drops it in a heap."""
    s = lambda a, b=0: math.sin(t * a + b) * life
    yy = y + mix(-.36, .02 + .015 * s(9), eo(life)) * h
    lean = 5 * s(5.5) + (1 - life) * 34
    joints = {}
    with p.at(x, yy, lean, h):
        wood, dark = '#d8a566', '#8a5a2c'
        knee = .06 * s(7) + .12 * (1 - life)
        for sgn in (-1, 1):
            hip, kn, ft = (sgn * .05, .44), (sgn * (.075 + knee * (1 if sgn > 0 else -.4)), .25), (sgn * .07 + .03 * s(8, sgn), .04)
            p.line([hip, kn], '#3b4660', .075)
            p.line([kn, ft], '#3b4660', .068)
            p.disc(*kn, .036, wood, edge=dark, ew=.01)
            p.box(ft[0] - .045, ft[1] - .045, ft[0] + .075, ft[1] + .012, '#f6f1e8', r=.02)
        p.poly(curve([(-.12, .78), (.12, .78), (.15, .62), (.13, .40), (-.13, .40), (-.15, .62)], 7), HOOD)
        bars(p, -.115, .115, .59, .26, t, LIME, 11, seed, live=.9 * life)
        p.poly(curve([(-.11, .77), (0, .735), (.11, .77), (.09, .82), (-.09, .82)], 6), '#1f4490')
        for sgn in (-1, 1):
            lift = mix(-.30, .10 + .10 * s(6.3, sgn * 1.2), life)
            sh, el = (sgn * .125, .73), (sgn * .235, .66 + lift * .55)
            ha = (sgn * (.20 + .05 * s(7.1, sgn)), .72 + lift * 1.5)
            p.line([sh, el], HOOD, .078)
            p.line([el, ha], HOOD, .07)
            p.disc(*sh, .034, wood, edge=dark, ew=.01)
            p.disc(*el, .034, wood, edge=dark, ew=.01)
            p.disc(*ha, .040, wood, edge=dark, ew=.01)
            joints[sgn] = ha
        p.line([(0, .80), (0, .84)], dark, .045)
        p.box(-.105, .825, .105, 1.01, wood, edge=dark, ew=.014, r=.05)            # the face is a loudspeaker
        k = 1 + .10 * loud * abs(math.sin(t * 17)) * life
        p.disc(0, .915, .074, '#2a1838')
        p.disc(0, .915, .060 * k, LIME, .28 + .5 * loud * life)
        p.disc(0, .915, .038 * k, '#2a1838')
        p.poly(curve([(-.115, .97), (-.10, 1.04), (0, 1.07), (.10, 1.04), (.115, .97), (0, 1.0)], 6), '#3a2014')
    r = math.radians(lean)
    out = lambda q: (x + (q[0] * math.cos(r) - q[1] * math.sin(r)) * h, yy + (q[0] * math.sin(r) + q[1] * math.cos(r)) * h)
    tilt = 5 * s(6.3)
    ends = [(joints[-1], -7.5), (joints[1], 7.5), ((0, 1.05), 0.)]
    for q, bx in ends:                                                             # strings
        a, b = out(q), (x + bx * h / 17, bar_y + bx * h / 17 * math.sin(math.radians(tilt)))
        mid = ((a[0] + b[0]) / 2 + (1 - life) * 5 * math.sin(t * 2 + bx), (a[1] + b[1]) / 2)
        p.line(curve([a, mid, b], 8, False), '#f4f7d8', .16 * h / 17, .85)
    with p.at(x, bar_y, tilt, h / 17):
        p.line([(-8.5, 0), (8.5, 0)], '#8a5a2c', 1.5)
        p.line([(-8.2, .35), (8.2, .35)], '#d8a566', .5)


def stranger(p, x, y, h, t, life=1.):
    """Only an outline, leaning over the rail."""
    dark, edge = '#0b0713', '#5e4b78'
    bob = .6 * math.sin(t * 5.5) * life
    for tone, g in ((edge, .045), (dark, 0)):
        with p.at(x, y, -7, h):
            p.line([(-.05, .0), (-.05, .45)], tone, .13 + g)
            p.line([(.07, .0), (.04, .45)], tone, .13 + g)
            p.line([(0, .42), (.03, .74)], tone, .24 + g)
            p.line([(-.08, .74), (-.24, .52), (-.30, .30 + .02 * bob)], tone, .085 + g)
            p.line([(.12, .74), (.30, .55), (.32, .30 - .02 * bob)], tone, .085 + g)
            p.disc(.045, .93, .10 + g / 2, tone)
            p.poly(curve([(-.12, .93 - g / 2), (.24 + g / 2, .93 - g / 2), (.17, 1.02), (.12, 1.09 + g / 2), (-.05, 1.08 + g / 2)], 6), tone)


def bubble(p, x, y, w, h, text, size, tail, tone='#ffffff', ink='#7b2f28', k=1.):
    if k <= 0:
        return
    with p.at(x, y, 0, eo(k)):
        p.poly([(tail[0] - x, tail[1] - y), (-w * .12, -h * .3), (w * .16, -h * .3)] if tail[1] < y else [(tail[0] - x, tail[1] - y), (-w * .12, h * .3), (w * .16, h * .3)], tone, edge=ink, ew=.6)
        p.box(-w / 2, -h / 2, w / 2, h / 2, tone, edge=ink, ew=.6, r=h * .32)
        p.poly([(tail[0] - x, tail[1] - y), (-w * .11, -h * .25 if tail[1] < y else h * .25), (w * .15, -h * .25 if tail[1] < y else h * .25)], tone)
        for n, row in enumerate(text):
            word(p, row, 0, (len(text) - 1) * size * .56 - n * size * 1.12 - size * .37, size, ink)


def theater(f, t, life=1., loud=1., peel=None, doll=True):
    """The open phone with everything that moves in it."""
    f.art(opened())
    with f.world() as p:
        with p.clip([(x * .965, 5.9 + (y - 5) * .97) for x, y in HOLE]):
            p.poly([(-6, 45), (6, 45), (15, 22.4), (-15, 22.4)], LIME, .13 + .05 * math.sin(t * 11) * life)
            p.disc(0, 22.6, 14, LIME, .20, squash=.10)
            stranger(p, 0, 47.4, 13.5, t, life)
            for x, r, d in ((1.5, 4.0, 1), (9.5, 3.0, -1.35), (16.3, 3.6, 1.1)):
                for k in range(3):
                    u = t * 2.2 * d * life + 2.09 * k
                    p.line([(x, 12), (x + r * .85 * math.cos(u), 12 + r * .85 * math.sin(u))], '#a9c7bd', .7)
                p.disc(x, 12, 1.0, LIME)
            bars(p, -24.6, -9.4, 15.3, 1.5, t, LIME, 22, 3, live=life)
            if doll:
                puppet(p, 0, 22.4, 18.4, t, 47.6, life, loud)
    if peel is not None:
        f.art(closed(), keep=(peel, None), rough=1.2)


def room(f):
    f.art(kitchen())


def sparkle(f, k):
    f.bloom(k, 205)


# --- your own home, around x = 400 -----------------------------------------------------
@functools.lru_cache(None)
def home():
    def paint(p):
        p.box(-60, -60, 60, 140, p.shade(0, 140, 0, 0, [(0, '#d6f0ea'), (1, '#7fc3bd')]))
        for x in np.arange(-60, 60, 10):
            p.box(x, 0, x + 5, 140, '#ffffff', .13)
        p.box(-46, 46, -18, 82, '#ffffff', edge='#2c6d74', ew=1.2)                 # posters
        p.disc(-32, 64, 9, '#ffb13f')
        p.poly([(-44, 48), (-34, 62), (-26, 53), (-20, 60), (-20, 48)], '#2c6d74')
        p.box(18, 52, 42, 84, '#2c6d74', r=1)
        p.disc(30, 72, 7, '#ff7a5a')
        p.disc(30, 72, 2.4, '#2c6d74')
        word(p, 'LOUD', 30, 55, 7, '#ffffff')
        p.box(-60, -60, 60, -2, p.shade(0, 0, 0, -40, [(0, '#d99a62'), (1, '#7c4a30')]))
        p.box(-60, -3, 60, 1, '#f0bd84')
    return Art(-60, -60, 60, 140, 11, paint, grain=.02)


def breakfast(f, t):
    with f.world() as p:
        flick = .5 + .5 * math.sin(t * 7) * math.sin(t * 3.1)
        p.lamp(404, 40, 60, (1, .95, .7), .25 + .15 * flick)
    f.art(home(), 400, 0)
    with f.world() as p:
        bite = .5 + .5 * math.sin(t * 5.2)
        kid(p, 398, -8, 78, (((.30, .60), (.17 - .03 * bite, .66 + .16 * bite)), ((-.24, .58), (-.10, .47))))
        hx, hy = 398 + (.17 - .03 * bite) * 78, -8 + (.66 + .16 * bite) * 78
        p.line([(hx, hy), (hx - 5, hy + 3)], '#d5dde2', 1.1)
        p.disc(hx - 6, hy + 3.6, 2.1, '#eef3f5', squash=.6)
        if bite < .6:
            p.disc(hx - 6, hy + 4.4, 1.0, '#ffb13f')
        p.box(330, -10, 470, 16, p.shade(0, 16, 0, -10, [(0, '#fff3dd'), (1, '#e2b98a')]), edge='#a8713f', ew=.8)
        p.poly(curve([(382, 31), (418, 31), (413, 19), (406, 16), (394, 16), (387, 19)], 6), '#ea4f3b', edge='#9c2f22', ew=.7)      # the bowl
        p.disc(400, 31, 18, '#fff8ea', squash=.20)
        r = np.random.default_rng(5)
        for a, b in r.random((26, 2)):
            p.disc(400 + 15 * (2 * a - 1), 31.4 + 2 * (2 * b - 1) + .5 * math.sin(t * 4 + 9 * a), 1.5, '#ffb13f' if b > .4 else '#c98a3a')
        p.box(428, 16, 452, 56, '#ffb13f', edge='#a8602a', ew=.8, r=1)                 # cereal box, invented
        word(p, 'O-LOOPS', 440, 45, 6.4, '#7b2f28')
        for n in range(6):
            p.disc(434 + (n % 3) * 6, 26 + (n // 3) * 8, 2.8, None, edge='#fff8ea', ew=1.5)
        p.box(346, 14, 366, 18, '#22303c', r=1)                                     # a silent phone
        p.lamp(356, 18, 10, (.6, .8, 1), .25)


# --- the posted video, around x = 800 ----------------------------------------------------
def video(f, t, out):
    f.sky([(-90, '#e8674f'), (10, '#f58f6c'), (110, '#ffd7a8')])
    with f.world() as p:
        for n in range(9):
            u = (t * .16 + n / 9) % 1
            p.disc(748 + n * 13, -70 + 190 * u, 3.6, '#fff0d4', .35 * (1 - u))
        with p.at(796, 26, -4 + 1.2 * math.sin(t * 1.7)):
            p.box(-31, -52, 31, 56, '#1b1424', r=6)
            p.box(-28, -46, 28, 50, p.shade(0, 50, 0, -46, [(0, '#4a3c8c'), (1, '#d4688c')]), r=3)
            with p.clip([(-28, -46), (28, -46), (28, 50), (-28, 50)]):
                for n in range(8):
                    p.disc(-26 + n * 7.4, 41 - 4 * abs(math.sin(n)), 2.4, ('#ffd24a', '#ff7a5a', '#7fe0d0')[n % 3])
                p.line([(-30, 46), (-10, 42), (12, 42), (30, 47)], '#ffffff', .3)
                kid(p, -2, -38, 66, (((.26, .66), (.30, .86 + .03 * math.sin(t * 9))), ((-.26, .66), (-.30, .88 + .03 * math.sin(t * 9 + 1)))))
                p.box(-20, -46, 20, -22, '#fff0d4', edge='#c98260', ew=.6, r=2)             # cake
                p.box(-20, -30, 20, -22, '#ff8fa0', r=2)
                for n in range(5):
                    p.line([(-14 + n * 7, -22), (-14 + n * 7, -16)], '#7fe0d0', 1.3)
                    p.lamp(-14 + n * 7, -14, 6, (1, .8, .35), .8)
                    p.disc(-14 + n * 7, -14.4 + .4 * math.sin(t * 15 + n), 1.2, '#ffe08a', squash=1.7)
            p.box(-28, 40, 28, 50, '#000000', .25)
            p.disc(-22, 45, 2.4, '#ff3b52', .6 + .4 * math.sin(t * 6))
            word(p, 'POSTED', -17, 43, 5.4, '#ffffff', align='l')
        for n in range(4):                                                         # hearts float up
            u = (t * .55 + n * .27) % 1
            x, y = 822 + 4 * math.sin(u * 6 + n), -8 + 46 * u
            p.disc(x - 1.1, y, 1.5, '#ff5a6e', 1 - u)
            p.disc(x + 1.1, y, 1.5, '#ff5a6e', 1 - u)
            p.poly([(x - 2.5, y - .3), (x + 2.5, y - .3), (x, y - 3.4)], '#ff5a6e', 1 - u)
        if out > 0:                                                                # the voice is pulled off the screen
            for n in range(26):
                u = n / 25
                k = cl(out * 1.5 - u * .5)
                r_ = np.random.default_rng(3).random(26)[n]
                x = mix(796 - 22 + 44 * u, 846 + 10 * u, eo(k))
                y = mix(12, -18 + 30 * u * 0, eo(k)) - 26 * math.sin(math.pi * k) * .3
                s = (4 + 22 * r_ * math.sin(math.pi * (u * .96 + .02)) ** .6)
                p.line([(x, y - s / 2), (x, y + s / 2)], LIME, 1.25)
                p.lamp(x, y, 5, (.72, 1, .25), .25)


# --- learning the shape ------------------------------------------------------------------
def drum(f, t, k):
    """A cylinder on which a needle cuts the voice, seen from close."""
    f.sky([(-60, '#0d1517'), (0, '#1f2f30'), (60, '#120c1c')])
    with f.world() as p:
        for n in range(7):
            p.line([(-50, -34 + n * 12), (50, -34 + n * 12)], '#2f4846', .5)
        p.lamp(0, 2, 60, (.62, 1, .3), .30)
        p.box(-46, -15, 46, 17, p.shade(0, 17, 0, -15, [(0, '#4b2d18'), (.25, '#d8a566'), (.5, '#f7d79c'), (.8, '#a06a34'), (1, '#4b2d18')]), edge='#2a160c', ew=.6)
        r, n = np.random.default_rng(3).random(26), 52
        for j in range(n):
            u = (j + .5) / n
            if u > k:
                break
            v = r[int(u * 26)]
            s = 26 * (.12 + .88 * v * math.sin(math.pi * u) ** .6)
            x = -43 + 86 * u
            p.line([(x, 1 - s / 2), (x, 1 + s / 2)], '#2a160c', 1.15)
            p.line([(x + .25, 1 - s / 2), (x + .25, 1 + s / 2)], LIME, .55, .9)
        for s in (-1, 1):
            p.box(s * 49 - 3, -21, s * 49 + 3, 23, '#5c7a74', edge='#20302f', ew=.6, r=1)
        x = -43 + 86 * min(1, k)
        shake = .6 * math.sin(t * 60) * (k < 1)
        p.poly([(x - 5, 42), (x + 5, 42), (x + 5, 28), (x, 17.5 + shake), (x - 5, 28)], '#cfe0d8', edge='#20302f', ew=.6)
        p.line([(-60, 40), (60, 40)], '#8aa39c', 2.6)
        p.lamp(x, 17, 11, (1, .95, .5), .9 * (k < 1))
        for j in range(8):                                                     # shavings
            v = (t * 1.8 + j / 8) % 1
            if k < 1:
                p.disc(x - 3 - 13 * v, 17 + 12 * v - 34 * v * v, .8 * (1 - v) + .2, '#f7d79c')


def says(f, t, i, start):
    """The puppet on its stage, and the words it can be given."""
    theater(f, t)
    r = [("I'M IN JAIL", -13.6, 41, 17, 4), ('SEND CASH', 13.8, 36.5, 16.4, -4), ("DON'T TELL MOM", -11.6, 27.6, 22.6, -3)]
    with f.world() as p:
        for n, (text, x, y, w, turn) in enumerate(r):
            k = cl((t - start - n * .28) / .16)
            if k > 0:
                with p.at(x, y, turn, .6 + .4 * eo(k)):
                    p.box(-w / 2, -2.3, w / 2, 2.3, LIME, edge=PLUM, ew=.4, r=.8)
                    word(p, text, 0, -1.45, 3.8, PLUM)


# --- the listening test, around x = 1200 ---------------------------------------------------
def booth(f):
    f.sky([(-70, '#8c3a2c'), (0, '#ea8a5e'), (90, '#ffd7a8')])
    with f.world() as p:
        for j in range(12):                                                    # foam on the wall
            for k in range(14):
                x, y = 1140 + k * 9 + (j % 2) * 4.5, -50 + j * 13
                p.poly([(x - 4, y), (x, y + 6), (x + 4, y), (x, y - 6)], '#c9583f', .35)


def speaker(p, x, y, t, tone, name, on, seed=3):
    p.box(x - 19, y - 27, x + 19, y + 27, '#2a1838', edge='#120a1c', ew=.8, r=3)
    p.box(x - 16.6, y - 4, x + 16.6, y + 24.5, '#150d20', r=2)
    bars(p, x - 14.5, x + 14.5, y + 10, 24, t, tone, 20, seed, .35 + .65 * on, live=on)
    k = 1 + .05 * on * abs(math.sin(t * 16))
    p.disc(x, y - 15, 8.4, '#0d0716', edge='#4b3a62', ew=.8)
    p.disc(x, y - 15, 6.0 * k, tone, .35 + .4 * on)
    p.disc(x, y - 15, 2.4 * k, '#0d0716')
    p.box(x - 13, y + 29, x + 13, y + 38, tone, r=2)
    word(p, name, x, y + 30.7, 7, '#120a1c' if tone == LIME else '#ffffff')


def listeners(p, t, lit, base=0.):
    """Ten plain people with headphones in two rows; `lit` of them raise the same card."""
    for n in range(10):
        row, c = divmod(n, 5)
        x, y = 1160 + c * 20 + (4 if row else -1), 8 - row * 27 + base
        on = cl((lit - n) * 1.) if n < 8 else 0
        up = eo(on)
        tone = ('#2c8c86', '#f0b43f', '#7c4a8c', '#ea4f3b', '#33507c')[(n * 3 + row) % 5]
        skin = ('#e0b18d', '#9c6a48', '#f0cfb2', '#c48a62')[n % 4]
        hair = ('#3a2014', '#120c14', '#c98a3a', '#e9e6ea')[(n * 3 + 1) % 4]
        bob = .5 * math.sin(t * 5 + n * 1.9)
        p.poly(curve([(x - 7.6, y - 12), (x - 6.6, y - 2), (x - 3, y + 1), (x + 3, y + 1), (x + 6.6, y - 2), (x + 7.6, y - 12)], 6), tone)
        p.disc(x, y + 6 + bob, 5.2, skin, squash=1.08)
        p.poly(curve([(x - 5.7, y + 5.4 + bob), (x - 5.2, y + 10.4 + bob), (x, y + 12.4 + bob), (x + 5.2, y + 10.4 + bob), (x + 5.7, y + 5.4 + bob), (x + 3.4, y + 8.6 + bob), (x - 3.4, y + 8.6 + bob)], 6), hair)
        p.line([(x + 6.2 * math.cos(u), y + 6.6 + bob + 6.6 * math.sin(u)) for u in np.linspace(.1, math.pi - .1, 14)], '#1b1424', 1.0)
        for s in (-1, 1):
            p.box(x + s * 6 - 1.3, y + 3.4 + bob, x + s * 6 + 1.3, y + 8.6 + bob, '#1b1424', r=1)
        if up > 0:
            p.line([(x + 6, y - 5), (x + 7.6, y + 4 * up)], tone, 2.4)
            with p.at(x + 1, y - 6 + 7.5 * 0, -4 + 8 * (n % 2), up):
                p.box(-8, -4.4, 8, 4.4, LIME, edge='#1b1424', ew=.5, r=1)
                word(p, 'SAME', 0, -2.2, 6, '#1b1424')
        elif lit > 9:
            with p.at(x + 1, y - 6, 3, 1):
                p.box(-6, -4, 6, 4, '#fff0d4', .9, edge='#1b1424', ew=.5, r=1)
                word(p, 'NO', 0, -2.1, 6, '#7b2f28')


# --- the ear that was a lock ----------------------------------------------------------------
def ear(f, t, turn, wide):
    f.sky([(-70, '#5a1f2c'), (0, '#d9694c'), (80, '#ffc794')])
    with f.world() as p:
        p.lamp(4, 10, 74, (1, .85, .6), .45)
        outer = curve([(-14, -42), (-20, -14), (-27, 14), (-17, 44), (8, 53), (30, 39), (33, 14), (20, -8), (15, -28), (4, -45)], 12)
        for d, tone in ((2.2, '#8c3a34'), (0, '#eab491')):
            p.poly([(x + d, y - d) for x, y in outer], tone)
        p.poly(outer, None, edge='#8c4a3a', ew=1.3)
        p.line(curve([(-15, 24), (-7, 40), (9, 44), (22, 32), (24, 14), (14, -2), (9, -16)], 10, False), '#b9705a', 3.4)
        p.line(curve([(-6, 27), (4, 33), (13, 26), (14, 14), (6, 5)], 10, False), '#b9705a', 2.6)
        with p.at(-3, 4):                                                          # the lock where the ear canal is
            p.disc(0, 0, 15.5, '#5c4a32')
            p.disc(0, 0, 14.3, p.shade(-10, 12, 10, -12, [(0, '#ffe7a8'), (1, '#b07a2c')]), edge='#5c3c14', ew=.7)
            with p.at(0, 0, -55 * turn):
                p.disc(0, 0, 9.6, '#8c5f22', edge='#5c3c14', ew=.5)
                p.disc(0, 1.6, 3.2, '#150d20')
                p.poly([(-1.8, 1), (1.8, 1), (2.8, -7), (-2.8, -7)], '#150d20')
        x = mix(-48, -3, eo(wide))                                                 # the key is a voice
        with p.at(x, 4, -55 * turn):
            p.line([(-34, 0), (-1, 0)], '#20302f', 5.4)
            p.line([(-34, 0), (-1, 0)], LIME, 3.6)
            r = np.random.default_rng(3).random(12)
            for n in range(12):
                p.line([(-19 + n * 1.5, 0), (-19 + n * 1.5, -2 - 8 * r[n])], LIME, 1.1)
            p.disc(-39, 0, 9.4, '#20302f')
            p.disc(-39, 0, 8.2, LIME)
            p.disc(-39, 0, 4.0, '#d9694c')
        if turn > .6:
            p.lamp(-3, 4, 40, (.75, 1, .3), .7 * (turn - .6) / .4)


# --- the family word ---------------------------------------------------------------------------
def jar(p, x, y, lid, note):
    if note < 1:                                                               # the folded note drops in
        with p.at(x + 3 * math.sin(note * 5), mix(y + 62, y + 14, note ** 1.5), 14 * math.sin(note * 7)):
            p.box(-9, -6, 9, 6, '#ffffff', edge='#7b2f28', ew=.5)
            word(p, 'OUR WORD', 0, .4, 4.2, '#7b2f28')
            p.box(-7, -4.4, 7, -1.2, '#7b2f28')
    p.poly(curve([(x - 13, y), (x - 16, y + 12), (x - 13, y + 26), (x + 13, y + 26), (x + 16, y + 12), (x + 13, y)], 7), '#8fd6cc', .60, edge='#2c6d74', ew=.8)
    for n in range(9):
        p.disc(x - 9.6 + (n % 5) * 4.8, y + 3.4 + (n // 5) * 5.4, 3.1, '#c98a4a', edge='#7c4a24', ew=.4)
        p.disc(x - 10.2 + (n % 5) * 4.8, y + 4.2 + (n // 5) * 5.4, .6, '#4b2612')
    if note >= 1:
        with p.at(x + 1, y + 15.6, -7):
            p.box(-9, -5, 9, 5, '#ffffff', edge='#7b2f28', ew=.5)
            word(p, 'OUR WORD', 0, .6, 4.0, '#7b2f28')
            p.box(-7, -3.6, 7, -.8, '#7b2f28')
    p.box(x - 12, y + 6, x - 9.6, y + 22, '#ffffff', .45, r=1)
    with p.at(x + mix(20.5, 0, lid), y + mix(14, 26.4, eo(lid)) + 16 * math.sin(math.pi * lid), mix(-74, 0, lid)):
        p.box(-14, 0, 14, 4.6, CORAL, edge='#9c2f22', ew=.6, r=1.4)
        p.disc(0, 6, 2.2, CORAL, edge='#9c2f22', ew=.6)


def pose(t, k=0.):
    return ((.30, .62), (.20, .50 + .02 * math.sin(t * 5 + k)))


# --- the film ------------------------------------------------------------------------------------
def draw(f):
    i, t, q = f.i, f.t, f.q
    gx = -49
    if i in (0, 13):
        last = i == 13
        cx, cy, z = f.track([(0, (-10, 34.5, 10.35)), ((0, .9), (-7, 35.5, 11.3))], 2.4) if not last else (-10, 34.5, 10.35 + .5 * (1 - ss((f.total - t) / 1.2)))
        f.view(cx, cy, z)
        ring = last and f.since(13) > .15
        if ring:
            f.shake(5)
        room(f)
        if last:
            shut = 1 - ss((t - q[13][0] - .55) / .5)
            theater(f, t, 1, .4, mix(48, -44, shut) if shut > 0 else None)
            with f.world() as p:
                cradle(p)
                hop = abs(math.sin(t * 24)) * 1.2
                handset(p, 0, 76.4 + hop, 3 * math.sin(t * 40))
                for s in (-1, 1):
                    for n in range(3):
                        r = 30 + n * 5 + 2 * math.sin(t * 30)
                        a = [math.pi / 2 + s * v for v in np.linspace(.62, 1.05, 8)]
                        p.line([(r * math.cos(v), 58 + r * math.sin(v)) for v in a], '#ea4f3b', 1.2, .9 - .2 * n)
                granny(p, gx, 0, 41, t, .25, .4)
        else:
            theater(f, t)
            with f.world() as p:
                cradle(p, 1)
                hx, hy = granny(p, gx, 0, 41, t, 1., .6)
                coil(p, [(-35, 7), (-39, 4), (-34, 12), (-31.5, 22), (hx + 3, hy - 10)], 15, 1.5, pulse=t * .9)
                handset(p, hx + 1.2, hy - 1.6, -78, .43, .8)
        sparkle(f, .55)
        if not last:
            f.big(0, "THAT'S", 330, 200, WHITE, delay=-.3)
            f.big(0, 'NOT YOU', 520, 225, (.74, 1, .27), delay=-.3)
    elif i == 1:
        late = cue(q, 1) - .55
        up = ss((t - q[1][0] - .85) / .3)
        z = mix(11.2, 16.6, ss((t - late) / .7))
        f.view(mix(-12, -26, ss((t - late) / .7)), mix(42, 36, ss((t - late) / .7)), z)
        ring = 1 - up
        f.shake(7 * ring * (math.sin(t * 9) > -.5))
        room(f)
        f.art(closed())
        with f.world() as p:
            cradle(p, up)
            hx, hy = granny(p, gx + 8 * ss(f.since(1) / .8), 0, 41, t, up, 1)
            if up < 1:
                handset(p, mix(0, hx + 1, up), mix(76 + ring * abs(math.sin(t * 25)), hy, up), mix(3 * math.sin(t * 41), -78, up), mix(1, .43, up))
            else:
                coil(p, [(-35, 7), (-36, 14), (-30, 22), (hx + 3, hy - 10)], 11, 1.5, pulse=t * .9)
                handset(p, hx + 1.2, hy - 1.6, -78, .43, .8)
            if ring > .3:
                for s in (-1, 1):
                    for n in range(3):
                        a = [math.pi / 2 + s * v for v in np.linspace(.5, .95, 8)]
                        r = 34 + n * 5 + 2 * math.sin(t * 30)
                        p.line([(r * math.cos(v), 54 + r * math.sin(v)) for v in a], CORAL, 1.5, .9 - .2 * n)
            k = cl((t - q[1][0] - 1.15) / .2)
            first = t < cue(q, 1) - .05
            bubble(p, -15, 55, 33, 15, ['GRANDMA?', "IT'S ME!"] if first else ['I NEED', 'MONEY NOW'], 5.6, (hx + 5, hy + 2), k=k if first else cl((t - cue(q, 1) + .05) / .16))
            if k > 0:
                for n in range(5):                                                 # tears fall out of the bubble
                    v = (t * 1.1 + n / 5) % 1
                    p.disc(-26 + n * 6, 45.5 - 22 * v * v, 1.2, '#4aa8e8', 1 - v, squash=1.5)
        sparkle(f, .3)
        if t < q[1][0] + 1.0:
            f.big(1, 'RING!', 330, 230, (1, .36, .28), delay=.02)
    elif i == 2:
        late = cue(q, 2) - q[2][0]
        z = mix(10.4, 12.4, f.k(2, late - .15, .5)) + .4 * f.since(2)
        f.view(400, mix(40, 41, f.k(2, late, .5)), z)
        breakfast(f, t)
        sparkle(f, .3)
        f.big(2, 'THE REAL YOU', 330, 185, WHITE, delay=0)
    elif i == 3:
        go = q[3][0] + .06
        k = ss((t - go) / .95)
        f.view(mix(-3, 0, k), mix(33, 35, k), mix(12.0, 13.8, k))
        f.shake(3.5 * (0 < k < 1))
        room(f)
        x = mix(-42, 46, k)
        theater(f, t, 1, 1, x)
        with f.world() as p:
            cradle(p, 1)
            granny(p, gx - 4, 0, 41, t, 1., 0)
            if 0 < k < 1:
                p.line([(x, 0), (x + 1.4, 68)], '#fff7c0', .9)
                p.lamp(x, 34, 34, (1, .95, .6), .75)
        for n in range(4):
            f.burst(mix(-42, 46, n / 3.5), 30, go + .22 * n, 18, 60, '#fff0d4', .8, .7, seed=n, gravity=90)
        sparkle(f, .55)
    elif i == 4:
        late = cue(q, 4) - .15
        k = ss((t - late) / .55)
        f.view(mix(3, -13, ss(f.since(4) / .8)), mix(20, 17.5, k), mix(17, 25.5, ss(f.since(4) / .9)))
        room(f)
        theater(f, t)
        with f.world() as p:
            y = mix(34, 15.3, k)
            glow = .5 + .5 * math.sin(t * 12)
            p.lamp(-17, 15.3, 12, (.72, 1, .25), .5 * glow)
            with p.at(-17, y, 9 * (1 - k) * math.sin(t * 9), mix(1.35, .9, k)):
                if k < 1:
                    p.box(-8.6, -3.8, 8.6, 3.8, '#fff8ea', edge='#7b2f28', ew=.4, r=.8)
                    p.poly([(-7.0, -1.8), (-7.0, 1.8), (-4.0, 0)], CORAL)
                    bars(p, -3, 7.6, 0, 5.4, t, HOOD, 15, 3, live=.6)
        sparkle(f, .55)
        f.big(4, 'ONE SHORT CLIP', 360, 175, WHITE, delay=late - q[4][0])
    elif i == 5:
        f.view(800, mix(20, 23, cl(f.since(5) / 2)), mix(9.4, 10.6, eo(f.since(5) / 1.8)))
        video(f, t, cl((f.since(5) - .45) / .8))
        sparkle(f, .4)
        f.big(5, 'YOUR OWN VIDEO', 280, 165, WHITE, delay=.0)
    elif i == 6:
        late = cue(q, 6)
        if t < late - .12:
            u = cl((t - q[6][0]) / max(.4, late - .35 - q[6][0]))
            f.view(mix(-6, 6, u), 4, mix(12.6, 11.4, u))
            drum(f, t, u * 1.02)
            sparkle(f, .5)
            f.big(6, 'THE SHAPE OF YOU', 330, 160, (.74, 1, .27), delay=0)
        else:
            f.view(0, 34.5, 20.4 + .9 * (t - late))
            room(f)
            says(f, t, 6, late + .05)
            sparkle(f, .5)
            f.big(6, 'ANY SENTENCE', 300, 175, WHITE, delay=late - q[6][0] - .05)
    elif i == 7:
        late = cue(q, 7)
        s = ss((t - late + .45) / .4)
        f.view(1200 + mix(-6, 4, s), mix(16, 17, s), mix(12.2, 11.4, f.k(7, 0, 1.6)))
        booth(f)
        with f.world() as p:
            p.box(1130, -28, 1270, -12, '#7c3a28')
            p.box(1130, -13, 1270, -10.6, '#ffd7a8')
            speaker(p, 1177, 16.5, t, '#3f7df0', 'REAL', 1 - .75 * s)
            speaker(p, 1223, 16.5, t, LIME, 'CLONE', .15 + .85 * s)
            if s > .1:
                p.lamp(1223, 14, 40, (.72, 1, .25), .35 * s)
        sparkle(f, .5)
        f.big(7, 'HEAR THEM BOTH', 330, 175, WHITE, delay=.1)
    elif i == 8:
        late = cue(q, 8)
        n = 8 * cl((t - q[8][0] - .10) / max(.4, late - .1 - q[8][0])) + (2 if t > late - .1 else 0)
        f.view(1201, 11, mix(10.9, 10.3, f.k(8, 0, 1.4)))
        booth(f)
        with f.world() as p:
            near = ss((t - q[8][0] - .1) / .9)                                 # the two voices slide over each other
            p.box(1152, 27, 1248, 51, '#1b1024', edge='#120a1c', ew=.8, r=3)
            for tone, d in (('#3f7df0', -22), (LIME, 22)):
                x = 1200 + d * (1 - near)
                bars(p, x - 22, x + 22, 39 + (.0 if d < 0 else .6) * near, 21, t, tone, 24, 3, live=.8, w=.62 if d < 0 else .3)
            if near > .9:
                p.lamp(1200, 39, 34, (.72, 1, .25), .35)
            listeners(p, t, n)
        sparkle(f, .3)
        if t < late:
            f.big(8, '8 OUT OF 10', 330, 210, WHITE, delay=0)
        else:
            f.big(8, '"SAME PERSON"', 330, 190, (.74, 1, .27), delay=late - q[8][0])
    elif i == 9:
        inn, turn = f.k(9, .02, .45), f.k(9, .85, .35)
        f.view(mix(-9, -4, turn), 10, mix(10.6, 12.0, f.k(9, 0, 1.6)))
        f.shake(5 * max(0, 1 - abs(f.since(9, .47)) / .12) + 6 * max(0, 1 - abs(f.since(9, 1.2)) / .12))
        ear(f, t, turn, inn)
        sparkle(f, .5)
        f.big(9, 'IT OPENS', 300, 210, (.74, 1, .27), delay=1.05)
    elif i == 10:
        late = cue(q, 10) - .1
        k = ss((t - late) / .8)
        f.view(0, mix(33.5, 51.5, k), mix(20, 29, k))
        room(f)
        theater(f, t)
        with f.world() as p:
            shut = f.k(10, .1, .8)
            with p.clip([(-29, 22.4), (29, 22.4), (26.4, 45.6), (-26.4, 45.6)]):
                for s in (-1, 1):                                              # a curtain of tears
                    for n in range(9):
                        x = s * mix(30 + n * 1.2, 1.6 + n * 3.3, shut)
                        p.poly(curve([(x - 1.9, 46), (x + 1.9, 46), (x + 1.5 + .4 * math.sin(t * 3 + n), 34), (x + 2.1, 22), (x - 2.1, 22), (x - 1.5, 34)], 5), mix_hex('#6fc0f5', '#2a62b8', (n % 3) / 2.2))
                r = np.random.default_rng(9)
                for a, b, c in r.random((34, 3)):
                    v = (b + t * (.5 + .5 * c)) % 1
                    p.disc(-28 + 56 * a, 46 - 25 * v, .75, '#dff3ff', .9 * shut, squash=1.6)
            if k > 0:
                p.lamp(1, 55, 17, (1, .5, .35), .55 * k)
                stranger(p, 0, 47.4, 13.5, t)
        sparkle(f, .5)
        f.big(10, 'ALL YOU HEAR', 300, 180, (.55, .82, 1), delay=.1) if t < late else f.big(10, 'WHO IS THIS?', 330, 190, (1, .42, .32), delay=late - q[10][0] + .2)
    elif i == 11:
        late = cue(q, 11)
        drop = cl(f.since(11, .15) / 1.1)
        lid = ss((t - late + .15) / .4)
        f.view(-5, 33, mix(10.5, 11.0, f.k(11, 0, 2.6)))
        room(f)
        with f.world() as p:
            p.lamp(-8, 26, 60, (1, .95, .75), .4)
            granny(p, -43, 0, 53, t, 0, 0, arm=((.24, .60), (.33, .56 + .01 * math.sin(t * 4))))
            kid(p, 34, 0, 56, (((-.22, .60), (-.32, .54 + .01 * math.sin(t * 5))), ((.22, .58), (.19, .42))))
            jar(p, -8, 0, lid, drop)
            if lid > .95:
                p.lamp(-8, 16, 30, (1, .9, .5), .5)
        sparkle(f, .3)
        f.big(11, 'ONE SECRET WORD', 330, 170, WHITE, delay=.05)
    else:
        late = cue(q, 12)
        slam = q[12][0] + (late - q[12][0]) * .52
        if t < late - .06:
            k = cl((t - slam + .16) / .16)
            f.view(-9, mix(39, 38, ss((t - slam) / .3)), mix(10.4, 11.4, k))
            f.shake(13 * max(0, 1 - (t - slam) / .35) if t > slam else 0)
            room(f)
            theater(f, t, 1 - ss((t - slam - .02) / .32), 1 - k)
            with f.world() as p:
                cradle(p, 1 - k)
                granny(p, gx, 0, 41, t, 1 - k, 0)
                handset(p, mix(-41, 0, k), mix(36, 76, eo(k)) + 6 * math.sin(math.pi * k), mix(-78, 0, k), mix(.5, 1, k))
            for n in range(2):
                f.burst(0, 74, slam + n * .04, 26, 90, '#fff0d4', .9, .8, seed=n + 4, gravity=120)
            sparkle(f, .4)
            f.big(12, 'NO WORD?' if t < slam - .05 else 'CLICK.', 315, 215, WHITE if t < slam - .05 else (1, .36, .28), delay=0 if t < slam - .05 else slam - q[12][0] - .03)
        else:
            u = ss((t - late) / .5)
            f.view(-14, 33, mix(11.8, 13.0, u))
            room(f)
            with f.world() as p:
                p.box(-24, 8, 26, 58, '#fffdf4', edge='#c98260', ew=.8)                 # the old address book
                p.box(-24, 8, -17, 58, CORAL)
                for n in range(6):
                    p.disc(-20.5, 14 + n * 7.6, 1.2, '#7b2f28')
                    p.line([(-14, 14 + n * 6.6), (23, 14 + n * 6.6)], '#f0cfae', .5)
                p.box(-13, 32, 4, 54, '#bfe6de', edge='#2c6d74', ew=.6)
                with p.clip([(-13, 32), (4, 32), (4, 54), (-13, 54)]):
                    kid(p, -4.5, 17, 34, (((.22, .58), (.20, .44)), ((-.22, .58), (-.20, .44))))
                word(p, 'YOU', 14.5, 45, 9, '#7b2f28')
                word(p, '555-0142', 4.8, 20.4, 10.4, HOOD)
                p.line([(-13, 18), (mix(-13, 23, ss((t - late - .3) / .5)), 18)], CORAL, 1.5)
                granny(p, -44, 0, 50, t, 0, 0, arm=((.30, .66), (.44, .56 + .03 * abs(math.sin(t * 8)))))
            sparkle(f, .25)
            f.big(12, 'CALL BACK', 330, 215, WHITE, delay=late - q[12][0])


def cover(f):
    f.t = 1.32
    f.view(0, 34.2, 17.0, 1105)
    room(f)
    theater(f, 1.32, doll=False)
    with f.world() as p:
        cradle(p, 1)
        p.lamp(0, 34, 26, (.72, 1, .25), .35)
        puppet(p, 0, 20.6, 26.5, 1.32, 51.5)
        stranger(p, 0, 53, 12, 1.32)
    f.bloom(.6, 200)
    f.s.text('IT SOUNDS', 540, 345, 205, WHITE, outline=.07, fit=960)
    f.s.text('LIKE YOU', 540, 545, 220, (.74, 1, .27), outline=.07, fit=960)


def sound(m):
    q, at = m.q, m.at
    m.score('tension', energy=.8)
    voice = lambda t, d=.5, g=.5: m.fx(np.sin(2 * np.pi * (420 * np.arange(int(d * 48000)) / 48000 + 2.2 * np.sin(2 * np.pi * 5.5 * np.arange(int(d * 48000)) / 48000))) * np.hanning(int(d * 48000)) * .35, t, g)

    def bell(t0, d=.8, g=.5):
        for k in range(int(d / .05)):
            m.fx(m.bell(.4, 1244 if k % 2 else 1046), t0 + k * .05, g * .5, (-1) ** k * .3)
    m.fx(m.boom(1.8, 46), 0, .7)
    for k in range(5):
        voice(.1 + .42 * k, .36, .45)
        m.fx(m.knock(320 + 30 * k), .15 + .42 * k, .25, .3)
    bell(at(1), .85)
    m.fx(m.clank(520), at(1) + .95, .5, -.4)
    for k in range(4):
        voice(at(1) + 1.25 + .4 * k, .34, .6)
    m.fx(m.whoosh(.35, 500, 5000), at(2) - .12, .6)
    for k in range(5):
        m.fx(m.tick(2400), at(2) + .2 + .33 * k, .4, .2)
        m.fx(m.rush(.09, 1500, 7000), at(2) + .3 + .33 * k, .25)
    m.fx(m.rush(1.0, 900, 7000), at(3) + .02, .7)
    m.fx(m.crack(), at(3) + .05, .4)
    m.fx(m.boom(2, 40), at(3) + .95, .8)
    late = cue(q, 4) - .15
    m.fx(m.whoosh(.5, 300, 3000, False), late, .5)
    m.fx(m.knock(150), late + .5, .9)
    m.fx(m.clank(300), late + .52, .5)
    for k in range(8):
        m.fx(m.tick(900 + 40 * k), late + .6 + k * .07, .35)
    for k in range(4):
        m.fx(m.ping((76, 79, 81, 84)[k], .6), at(5) + .1 + .13 * k, .35)
    m.fx(m.whoosh(.9, 400, 6000), at(5) + .5, .7, .5)
    late = cue(q, 6)
    m.fx(m.rush(max(.4, late - at(6) - .2), 2200, 9000), at(6), .5)
    m.fx(m.groan(max(.5, late - at(6)), 210, 330), at(6), .35)
    for k in range(3):
        m.fx(m.knock(210 - 20 * k), late + .05 + .28 * k, .9, k * .4 - .4)
        voice(late + .1 + .28 * k, .25, .6)
    voice(at(7) + .2, .5, .6)
    voice(at(7) + .75, .4, .6)
    voice(cue(q, 7) - .2, .5, .6)
    voice(cue(q, 7) + .35, .4, .6)
    late = cue(q, 8)
    for k in range(8):
        m.fx(m.ping(67 + 2 * k, .5), at(8) + .1 + (late - .1 - at(8)) * k / 8, .42, k / 4 - 1)
    m.fx(m.boom(1.6, 48), late, .8)
    m.fx(m.whoosh(.4, 400, 4000), at(9), .5, -.4)
    m.fx(m.knock(110), at(9) + .45, .9)
    m.fx(m.clank(240), at(9) + .9, .9)
    m.fx(m.bell(1.6, 660), at(9) + 1.2, .5)
    m.fx(m.rush(1.3, 300, 1600), at(10) + .1, .6)
    m.fx(m.boom(2.4, 36), cue(q, 10) + .1, 1.)
    m.fx(m.heart(), cue(q, 10) + .5, .8)
    m.fx(m.whoosh(.8, 300, 2500, False), at(11) + .2, .4)
    m.fx(m.rush(.12, 2500, 9000), at(11) + 1.25, .6)
    m.fx(m.clank(620), cue(q, 11) + .2, .6)
    m.fx(m.ping(84, 1.2), cue(q, 11) + .28, .4)
    late = cue(q, 12)
    slam = q[12][0] + (late - q[12][0]) * .52
    m.fx(m.knock(90), slam, 1.)
    m.fx(m.bell(.9, 1046), slam, .5)
    m.fx(m.boom(1.6, 42), slam, .9)
    for k in range(5):
        m.fx(m.knock(420 - 50 * k), slam + .12 + .07 * k, .4)
    for k in range(4):
        m.fx(m.tick(1200 + 140 * (k * 7 % 5)), late + .15 + .16 * k, .5)
    bell(at(13) + .15, max(.4, m.seconds - at(13) - .3), .45)
