"""A snowed-in campus stands on the face of a wristwatch, and the orange second hand sweeps people past a man in a doorway.

Units: the watch face has a radius of 50 and lies in the snow, seen from above at an angle: P() folds its floor into the picture. The doorway seen from the front lies at x = 400,
the flat dial with the results at x = 800, the pop-up book at x = 1200, the tug of war at x = 1600, the ice figure at x = 2000.
"""
import functools
import math

import numpy as np

from studio.cut import C, WHITE, Art, cl, col, eo, mix, ss
from studio.mind import curve, mix_hex

ID = 'late-good-samaritan'
TOPIC = 'Time pressure and helping: From Jerusalem to Jericho'
KIND = 'is it you'
OBJECT = 'an alley inside a wristwatch'
TITLE = 'They Stepped Over Him on the Way to a Talk About Kindness'
ABOUT = ('December 1970, Princeton: students training for the ministry walked past a man who seemed ill. Of those told they had time, 63 percent offered help. Of those told '
         'they were late, 10 percent did. On several occasions a student on his way to speak about the Good Samaritan stepped over the man, who was part of the study. '
         'It is one small study with 40 students, so take the direction, not the decimals. The watch is a picture.')
TAGS = ['Dark Psychology', 'Good Samaritan Experiment', 'Time Pressure', 'Social Psychology', 'Bystander Effect']
SOURCES = [
    ('40 students analyzed; 63, 45 and 10 percent helped in low, intermediate and high hurry; topic of the talk made no significant difference; December 14 to 16, 1970 (Darley and Batson, 1973)', 'https://greatergood.berkeley.edu/images/uploads/Darley-JersualemJericho.pdf'),
    ('On several occasions a student going to give his talk on the Good Samaritan stepped over the victim; the authors speak of conflict rather than callousness', 'https://greatergood.berkeley.edu/images/uploads/Darley-JersualemJericho.pdf'),
    ('The same results in a summary by Stanford SPARQ', 'https://sparq.stanford.edu/solutions/take-time-be-good-samaritan'),
    ('Scammers pressure you to act immediately, before you have time to think', 'https://consumer.ftc.gov/articles/how-avoid-scam'),
]
LINES = [
    ("You're a good person.|Until you're running *late.*", None, .28),
    ('Princeton, *1970.* Students training|to be *ministers.*', 'Princeton, nineteen seventy. Students training to be ministers.', .22),
    ('One at a time, they cross campus|to give a *talk.*', None, .22),
    ('For some of them, the topic is|the *Good Samaritan.*', None, .20),
    ('The traveler who *stops*|for a stranger in trouble.', None, .30),
    ('And in the alley, on their way,|a man sits *slumped.* Groaning.', None, .30),
    ('Told they had *time?*|Sixty-three percent helped.', None, .24),
    ('Told they were *late?*|*Ten.*', None, .46),
    ('A few, off to give that very talk,|stepped right *over* him.', None, .36),
    ('Same alley. Same *training.*|A different *clock.*', None, .26),
    ("Were they *cold?*|The researchers didn't think so.", None, .24),
    ('They saw people *torn.*|Somebody ahead was *waiting.*', None, .28),
    ('Forty students. One *small* study.|But you know that *feeling.*', None, .26),
    ('So do scammers:|*act now,* last chance, hurry.', None, .26),
    ('When someone rushes you,|*stop* the hand. Then look *down.*', None, .34),
    ("You'd have stopped, *of course...*", None, .08),
]
SNOW, SHADE, SLATE, NIGHT, ORANGE, STEEL = '#f6f9fd', '#c3d0e2', '#56637c', '#232d42', '#ff6a1f', '#8d9bb3'


def cue(q, i, n=1):
    w = [len(p.replace('*', '')) + 3 for p in LINES[i][0].split('|')]
    return q[i][0] + (q[i][1] - q[i][0]) * sum(w[:n]) / sum(w)


def word(p, text, x, y, size, colour, a=1., turn=0., align='c'):
    c = p.c
    c.save()
    c.translate(x, y)
    c.rotate(math.radians(turn))
    c.scale(size / 100, -size / 100)
    c.select_font_face('Anton', C.FONT_SLANT_NORMAL, C.FONT_WEIGHT_NORMAL)
    c.set_font_size(100)
    w = c.text_extents(text)[4]
    c.move_to(-w / 2 if align == 'c' else -w if align == 'r' else 0, 0)
    c.set_source_rgba(*col(colour, a))
    c.show_text(text)
    c.restore()


def P(x, y, z=0.):
    return x, y * .5 + z


# --- people in winter coats, plain and faceless -----------------------------------------
def walker(p, x, y, h, coat=SLATE, t=0., pace=1., lean=0., face=1, scarf=None, book=None, skin='#d9a985', hat=NIGHT, arms=None, a=1., head=0.):
    """A person in a long coat. pace 0 stands. arms: two (elbow, hand) pairs in body units, front one first."""
    s = math.sin(t) * pace
    bob = abs(math.cos(t)) * .02 * pace
    with p.at(x, y, -lean * face, h, sx=h * face):
        dark = mix_hex(coat, '#101828', .35)
        for k in (-1, 1):
            v = k * s
            hip, foot = (.0, .42 + bob), (.02 + .26 * v, .03 + .10 * max(0, -v) * pace)
            knee = (.07 * pace + .13 * v, .22 + .04 * max(0, -v))
            p.line([hip, knee, foot], NIGHT if k > 0 else '#3b4660', .085, a)
            p.line([foot, (foot[0] + .07, foot[1])], '#141b2a', .055, a)
        if arms is None:
            arms = (((.07 - .13 * s, .60), (.15 - .22 * s, .47)), ((-.05 + .13 * s, .60), (.02 + .24 * s, .47)))
        q = lambda pt: (pt[0], pt[1] + bob)
        p.line([q((-.02, .76)), q(arms[1][0]), q(arms[1][1])], dark, .082, a)
        p.disc(*q(arms[1][1]), .034, skin, a)
        tail = .05 * s
        p.poly(curve([q((-.10, .80)), q((.09, .80)), q((.125, .62)), q((.15 + tail, .30)), q((-.17 + tail, .30)), q((-.125, .62))], 6), coat, a)
        p.line([q((.05, .78)), q((.06 + tail * .5, .32))], dark, .014, a)
        p.box(-.03, .79 + bob, .03, .85 + bob, skin, a)
        with p.at(0, .86 + bob, head):
            p.disc(.012, .055, .078, skin, a, squash=1.12)
            p.poly(curve([(-.082, .06), (-.075, .13), (0, .168), (.075, .135), (.088, .075), (.0, .095)], 7), hat, a)
        if scarf:
            wag = .03 * math.sin(t * 2.3)
            p.line([q((-.07, .82)), q((.08, .815))], scarf, .06, a)
            p.line(curve([q((-.06, .815)), q((-.20, .83 + wag)), q((-.36 - .06 * pace, .80 - wag))], 8, False), scarf, .055, a)
        p.line([q((.03, .755)), q(arms[0][0]), q(arms[0][1])], mix_hex(coat, '#ffffff', .10), .082, a)
        if book:
            hx, hy = q(arms[0][1])
            p.box(hx - .07, hy - .05, hx + .10, hy + .075, book, a, edge='#141b2a', ew=.012, r=.012)
            p.line([(hx + .015, hy - .02), (hx + .015, hy + .05)], '#ffffff', .014, a)
            p.line([(hx - .012, hy + .025), (hx + .042, hy + .025)], '#ffffff', .014, a)
        p.disc(*q(arms[0][1]), .034, skin, a)


def slumped(p, x, y, h, t, face=1, warm=0.):
    """The man in the doorway: sitting, head down, legs across the way."""
    b = .012 * math.sin(t * 3.2)
    with p.at(x, y, 0, h, sx=h * face):
        coat, dark = '#7a6a5c', '#54483f'
        p.line([(-.02, .10), (.24, .15), (.46, .045)], '#454f66', .10)
        p.line([(-.02, .09), (.22, .10), (.52, .045)], '#5a657e', .10)
        for q in ((.48, .05), (.54, .05)):
            p.line([q, (q[0] + .035, q[1] + .075)], '#2a2320', .062)
        p.poly(curve([(-.17, .02), (-.18, .28), (-.11, .47 + b), (.02, .49 + b), (.12, .36), (.13, .03)], 7), coat)
        p.line([(-.01, .42 + b), (.13, .25), (.24, .16)], dark, .078)
        p.disc(.25, .15, .033, '#d9a985')
        p.line([(-.12, .41 + b), (-.05, .22), (.09, .13)], mix_hex(coat, '#ffffff', .12), .080)
        with p.at(.055, .52 + b, -34):
            p.disc(.012, .055, .080, '#d9a985', squash=1.12)
            p.poly(curve([(-.088, .04), (-.08, .13), (0, .172), (.08, .135), (.092, .065), (0, .085)], 7), '#3d4557')
        if warm > 0:                                                             # a blanket
            p.poly(curve([(-.22, .02), (-.22, .30), (-.12, .50), (.04, .50), (.16, .34), (.34, .20), (.34, .03)], 7), ORANGE, .95 * warm)


def flakes(f, n=110, speed=9., a=.95, still=0.):
    """Snow in front of everything. still 1 freezes it."""
    r, s = np.random.default_rng(4), f.s
    for b, d, e in r.random((n, 3)):
        u = (b + (f.t * speed * (.5 + .8 * e) / 100) * (1 - still)) % 1
        x = (d * 1180 - 50 + 46 * math.sin(f.t * 1.4 * (1 - still) + 12 * b)) % 1180 - 50
        s.dot(x, 1960 * u - 20, 2.2 + 6.4 * e * e, (1, 1, 1), a * (.45 + .55 * e))


# --- the watch ---------------------------------------------------------------------------
@functools.lru_cache(None)
def snowfield():
    def paint(p):
        p.box(-90, -130, 90, 130, p.shade(0, 130, 0, -130, [(0, '#aebfd6'), (.42, '#dfe8f3'), (.62, '#eef3fa'), (1, '#b4c4da')]))
        r = np.random.default_rng(2)
        for a, b, c in r.random((70, 3)):
            p.disc(-90 + 180 * a, -130 + 260 * b, 5 + 16 * c, '#ffffff', .16, squash=.32)
    return Art(-90, -130, 90, 130, 7, paint, grain=.02)


@functools.lru_cache(None)
def watch():
    """Strap, case with its front cut away, and the white face."""
    def paint(p):
        p.disc(3, -9, 61, '#7d8ea8', .35, squash=.56)
        for up in (1, -1):                                                         # the strap
            y0, y1 = (14, 128) if up > 0 else (-22, -128)
            pts = [(-25, y0), (25, y0), (21 if up > 0 else 29, y1), (-21 if up > 0 else -29, y1)]
            p.poly([(x + 2.4, y - 2) for x, y in pts], '#7d8ea8', .5)
            p.poly(pts, p.shade(-26, 0, 26, 0, [(0, '#8e3a12'), (.25, '#d9591c'), (.75, '#c94f17'), (1, '#8e3a12')]))
            for s in (-1, 1):
                p.line([(s * 21.4, y0), (s * (18 if up > 0 else 25), y1)], '#ffd9b8', .7, .9, dash=[2.6, 2.2])
            for k in range(5):
                y = y0 + up * (26 + 17 * k)
                p.disc(0, y, 2.6, '#5c230b', squash=.7)
        for s in (-1, 1):                                                          # lugs
            for up in (-1, 1):
                p.poly([(s * 27, up * 13), (s * 36, up * 11), (s * 33, up * 31), (s * 27, up * 32)], p.shade(s * 26, 0, s * 37, 0, [(0, '#c3cfdf'), (1, '#76849c')]), edge='#4a566c', ew=.5)
        rim = lambda r, d=0.: [(r * math.cos(u), r * .5 * math.sin(u) + d) for u in np.linspace(0, 2 * math.pi, 120)]
        low = [(56 * math.cos(u), 28 * math.sin(u)) for u in np.linspace(math.pi, 2 * math.pi, 70)]
        side = low + [(x, y - 15) for x, y in reversed(low)]
        p.poly(side, p.shade(-56, 0, 56, 0, [(0, '#5b687f'), (.2, '#dfe7f2'), (.5, '#a9b6ca'), (.8, '#e9eff7'), (1, '#56637a')]), edge='#3f4a5f', ew=.6)
        cut = [(46 * math.cos(u), 23.6 * math.sin(u) - 3.6) for u in np.linspace(math.pi * 1.14, math.pi * 1.86, 50)]
        window = cut + [(x, y - 9.4) for x, y in reversed(cut)]
        p.poly(window, '#121826', edge=ORANGE, ew=.8)                              # the works show here
        p.box(56, -10, 64, 3, p.shade(0, 3, 0, -10, [(0, '#e9eff7'), (.5, '#a9b6ca'), (1, '#5b687f')]), edge='#3f4a5f', ew=.5, r=1.5)
        for k in range(6):
            p.line([(57.5, -8.6 + k * 2.1), (63, -8.6 + k * 2.1)], '#66748c', .45)
        p.poly(rim(56), p.shade(-56, 28, 56, -28, [(0, '#ffffff'), (.35, '#a9b6ca'), (.6, '#eef3fa'), (1, '#66748c')]), edge='#3f4a5f', ew=.5)
        p.poly(rim(51.4, -.4), '#66748c')
        p.poly(rim(50.6, -1.0), p.shade(0, 25, 0, -26, [(0, '#dbe5f1'), (.5, SNOW), (1, '#ffffff')]))
        for k in range(60):
            u = math.pi * k / 30
            a, b = (47.6, 45.6) if k % 5 else (47.6, 42.6)
            p.line([(a * math.cos(u), a * .5 * math.sin(u) - 1), (b * math.cos(u), b * .5 * math.sin(u) - 1)], '#8795ad' if k % 5 else NIGHT, .35 if k % 5 else 1.0, round_=False)
        for k, n in ((3, '6'), (2, '5'), (4, '7'), (1, '4'), (5, '8')):
            u = -math.pi * k / 6
            word(p, n, 38.4 * math.cos(u), 38.4 * .5 * math.sin(u) - 3.4, 5.6, '#73829b')
    return Art(-70, -130, 70, 130, 12, paint, grain=.02)


def gear(p, x, y, r, a, tone='#c98a3a', squash=1., teeth=12):
    with p.at(x, y, 0, 1):
        p.c.scale(1, squash)
        with p.at(0, 0, a):
            for k in range(teeth):
                u = 2 * math.pi * k / teeth
                p.line([(r * .8 * math.cos(u), r * .8 * math.sin(u)), (r * 1.13 * math.cos(u), r * 1.13 * math.sin(u))], tone, r * .26, round_=False)
            p.disc(0, 0, r * .92, tone, edge='#4a2e10', ew=r * .05)
            for k in range(4):
                u = math.pi * k / 2
                p.disc(r * .5 * math.cos(u), r * .5 * math.sin(u), r * .2, '#121826')
            p.disc(0, 0, r * .16, '#ffe7b8')


@functools.lru_cache(None)
def campus():
    """The row of buildings along the alley: seminary, the doorway house, lecture hall. Their fronts stand on y = 13 of the face."""
    def paint(p):
        def house(x0, x1, h, roof, tone, windows, y=6.5):
            p.box(x0, y, x1, y + h, p.shade(x0, 0, x1, 0, [(0, mix_hex(tone, '#ffffff', .12)), (1, mix_hex(tone, '#101828', .22))]), edge=NIGHT, ew=.35)
            for j in range(int(h / 1.3)):
                for k in range(int((x1 - x0) / 3) + 1):
                    x = x0 + k * 3 + (j % 2) * 1.5
                    if x + 2 < x1:
                        p.line([(x + .3, y + .9 + j * 1.3), (x + 2.0, y + .9 + j * 1.3)], '#ffffff', .14, .28)
            if roof:
                p.poly([(x0 - 1.4, y + h), (x1 + 1.4, y + h), (x1 - 2.4, y + h + roof), (x0 + 2.4, y + h + roof)], '#3d4a63', edge=NIGHT, ew=.35)
                p.poly(curve([(x0 - 1.8, y + h - .2), (x0 + 2.0, y + h + roof + .9), (x1 - 2.0, y + h + roof + .9), (x1 + 1.8, y + h - .2), ((x0 + x1) / 2, y + h + roof * .34)], 7), SNOW)
            for wx, wy, lit in windows:
                p.box(wx - 1.15, y + wy, wx + 1.15, y + wy + 3.0, '#ffb45c' if lit else '#1d2739', edge='#e9eff7', ew=.3)
                p.disc(wx, y + wy + 3.0, 1.15, '#ffb45c' if lit else '#1d2739', edge='#e9eff7', ew=.3)
                p.line([(wx, y + wy), (wx, y + wy + 4)], '#e9eff7', .22)
                if lit:
                    p.lamp(wx, y + wy + 1.8, 4.6, (1, .7, .35), .5)
        house(-45, -17, 17, 5, '#6d7a94', [(-41, 9, 1), (-36, 9, 0), (-31, 9, 1), (-26, 9, 1), (-21, 9, 0), (-41, 2.4, 0), (-36, 2.4, 1), (-26, 2.4, 0), (-21, 2.4, 1)])
        house(-37, -28, 30, 0, '#7a87a1', [(-32.5, 22, 1), (-32.5, 15.6, 0)])             # its tower
        p.poly([(-38, 36.5), (-27, 36.5), (-32.5, 52)], '#3d4a63', edge=NIGHT, ew=.35)
        p.poly([(-35.4, 43.6), (-29.6, 43.6), (-32.5, 52)], SNOW)
        p.line([(-32.5, 51), (-32.5, 57)], NIGHT, .6)
        p.line([(-34.3, 55), (-30.7, 55)], NIGHT, .6)
        house(19, 45, 20, 6, '#66738d', [(23.4, 11.6, 1), (28.4, 11.6, 1), (35.6, 11.6, 1), (40.6, 11.6, 0), (23.4, 3.4, 1), (40.6, 3.4, 1)])
        p.box(29, 6.5, 35, 14, '#ffcf94', edge='#e9eff7', ew=.5)
        p.disc(32, 14, 3, '#ffcf94', edge='#e9eff7', ew=.5)
        p.lamp(32, 11, 9, (1, .7, .35), .7)
        house(-17, 19, 13, 4, '#7f8ca6', [(-13, 5, 0), (-7.6, 5, 1), (9.6, 5, 0), (15, 5, 1)], y=6.0)
        p.box(-5, 6, 5, 14.6, '#1a2234', edge='#e9eff7', ew=.7)                           # the doorway
        p.disc(0, 14.6, 5, '#1a2234', edge='#e9eff7', ew=.7)
        p.box(-5, 6, 5, 14.6, '#1a2234')
        p.poly(curve([(-6.8, 14.6), (-4, 20.2), (0, 21.6), (4, 20.2), (6.8, 14.6), (0, 19.8)], 7), SNOW)
        p.box(-46, 5.0, 46, 6.9, '#ffffff')
        for x, h in ((-48.4, 13), (48.2, 12)):                                             # bare trees
            p.line([(x, 3), (x, 3 + h)], '#3d3a48', .9)
            for k in range(5):
                for s in (-1, 1):
                    p.line([(x, 6 + k * 2), (x + s * (4.4 - .5 * k), 9 + k * 2.2)], '#3d3a48', .42)
                    p.line([(x + s * 1.2, 7.4 + k * 2), (x + s * (4.2 - .5 * k), 9.4 + k * 2.2)], '#ffffff', .22)
    return Art(-56, 2, 56, 66, 17, paint, grain=.02)


def hand(p, deg, r=43., w=2.3, tone=ORANGE, z=1.4, tail=9.):
    """The second hand lies just above the snow; deg runs clockwise from twelve."""
    u = math.radians(90 - deg)
    dx, dy = math.cos(u), math.sin(u)
    nx, ny = -dy, dx
    q = lambda a, b, h: (a * dx + b * nx, (a * dy + b * ny) * .5 + h - 1)
    p.poly([q(-tail, -w, .2), q(r, -w * .35, .2), q(r, w * .35, .2), q(-tail, w, .2)], '#5a6a86', .35)
    p.poly([q(-tail, -w, z - 1.1), q(r, -w * .35, z - 1.1), q(r, -w * .35, z), q(-tail, -w, z)], mix_hex(tone, '#40140a', .45))
    p.poly([q(-tail, -w, z), q(r, -w * .35, z), q(r + 1.6, 0, z), q(r, w * .35, z), q(-tail, w, z)], tone, edge='#7c2a08', ew=.3)


def hub(p):
    p.disc(0, .6, 4.0, '#7c2a08', squash=.55)
    p.disc(0, 1.6, 4.0, ORANGE, edge='#7c2a08', ew=.3, squash=.55)
    p.disc(0, 1.9, 1.6, '#ffe7d2', squash=.55)


def works(p, t, speed=1.):
    """Wheels seen through the cut in the case."""
    cut = [(46 * math.cos(u), 23.6 * math.sin(u) - 3.6) for u in np.linspace(math.pi * 1.14, math.pi * 1.86, 50)]
    with p.clip(cut + [(x, y - 9.4) for x, y in reversed(cut)]):
        p.lamp(0, -31, 30, (1, .55, .2), .35)
        for x, r, k in ((-36, 5.4, 1), (-26.5, 6.4, -.85), (-15, 6.8, .8), (-3, 6.2, -.88), (8, 6.8, .8), (20, 6.4, -.85), (30, 5.6, .97), (39, 5.2, -1.05)):
            y = 23.6 * math.sin(-math.acos(cl(x / 46, -1, 1))) - 8.4
            gear(p, x, y, r, t * 110 * k * speed, '#c98a3a' if k > 0 else '#a9b6ca', .82)


def scene(f, deg, t=None, run=None, speed=1., man=True, others=0, big=1.):
    """The whole watch. run: angle of the student on the minute track, None for nobody."""
    t = f.t if t is None else t
    f.art(snowfield(), f.cx * .4, f.cy * .3)
    f.art(watch())
    d = deg % 360
    back = d < 90 or d > 270
    with f.world() as p:
        works(p, t, speed)
        if back:
            hand(p, deg)
    f.art(campus())
    with f.world() as p:
        if man:
            p.disc(3, 5.0, 8, '#8fa1bd', .5, squash=.24)
            slumped(p, -1.4 - 2 * (big - 1) * 4, 5.2, 13 * big, t)
            for k in range(3):                                                      # his breath
                u = (t * .7 + k / 3) % 1
                p.disc(2.4 + 5 * u, 12.4 + 4.5 * u, .5 + 1.5 * u, '#ffffff', .6 * (1 - u))
        for n in range(others):
            x = -33 + n * 7.4
            walker(p, x, 1.2 + (n % 2) * 1.6, 12.5, (SLATE, '#3f5a86', '#7a6a5c', '#46506a')[n % 4], t * 7 + n * 1.7, .7, 3, book=(ORANGE, '#ffffff')[n % 2])
        if not back:
            hand(p, deg)
        hub(p)
        if run is not None:
            u = math.radians(90 - run)
            x, y = 34 * math.cos(u), 17 * math.sin(u) - 1
            face = -1                                                               # clockwise: along the front that is to the left
            p.disc(x, y, 4.4, '#8fa1bd', .55, squash=.3)
            walker(p, x, y, 15.5 * (1 + 1.5 * (big - 1)), NIGHT, t * 15 * speed, 1.15, 14, face, scarf=ORANGE, book='#ffffff')
            for k in range(5):
                v = (t * 2.4 + k / 5) % 1
                p.disc(x - face * (3 + 6 * v), y + .4 + 2.6 * v * (1 - v) * 4 * .5, .4 + .9 * v, '#ffffff', .9 * (1 - v))


# --- the doorway from the front, x = 400 -----------------------------------------------------
@functools.lru_cache(None)
def alley():
    def paint(p):
        p.box(-75, 0, 75, 120, p.shade(-75, 0, 75, 0, [(0, '#6b7892'), (.5, '#8896b0'), (1, '#5f6c86')]))
        r = np.random.default_rng(7)
        for j in range(30):
            for k in range(17):
                x, y = -75 + k * 9 + (j % 2) * 4.5, j * 4
                p.box(x + .3, y + .3, x + 8.7, y + 3.7, mix_hex('#7f8da8', ('#5a6780', '#a3b0c8', '#8a7480')[int(r.integers(3))], .45 * r.random()), r=.3)
        p.box(-21, 0, 21, 48, '#e2e9f3', edge='#4a566c', ew=.6)                         # stone frame
        p.disc(0, 48, 21, '#e2e9f3', edge='#4a566c', ew=.6)
        p.box(-20.6, 0, 20.6, 48, '#e2e9f3')
        p.box(-15.6, 0, 15.6, 48, p.shade(0, 62, 0, 0, [(0, '#0e1422'), (1, '#273350')]))
        p.disc(0, 48, 15.6, '#0e1422')
        for k in range(4):
            p.box(-13 + k * 6.8, 6, -8.2 + k * 6.8, 46, '#1d2842', edge='#0a0f1a', ew=.4)
        p.disc(10.4, 26, 1.2, '#c98a3a')
        for k in range(7):
            u = math.pi * (k + .5) / 7
            p.line([(15.8 * math.cos(u), 48 + 15.8 * math.sin(u)), (20.8 * math.cos(u), 48 + 20.8 * math.sin(u))], '#8d9bb3', .5)
        p.poly(curve([(-24, 48), (-17, 66), (0, 73.5), (17, 66), (24, 48), (13, 65), (0, 69.4), (-13, 65)], 8), '#ffffff')
        for s in (-1, 1):                                                                # lanterns
            p.line([(s * 31, 58), (s * 31, 64), (s * 25, 64)], NIGHT, 1.0)
            p.lamp(s * 31, 53, 22, (1, .66, .3), .75)
            p.poly([(s * 31 - 3, 57), (s * 31 + 3, 57), (s * 31 + 2.2, 49), (s * 31 - 2.2, 49)], '#ffd591', edge=NIGHT, ew=.7)
            p.poly([(s * 31 - 4, 57), (s * 31 + 4, 57), (s * 31, 61)], NIGHT)
            p.disc(s * 31, 60.4, 2.6, '#ffffff', squash=.5)
        for s in (-1, 1):
            p.box(s * 56 - 9, 34, s * 56 + 9, 66, '#1d2739', edge='#e2e9f3', ew=1.4)
            p.line([(s * 56, 34), (s * 56, 66)], '#e2e9f3', 1)
            p.line([(s * 56 - 9, 50), (s * 56 + 9, 50)], '#e2e9f3', 1)
            p.poly(curve([(s * 56 - 12, 33), (s * 56 - 10, 37), (s * 56, 36), (s * 56 + 10, 37.4), (s * 56 + 12, 33)], 6), '#ffffff')
        p.box(-75, -70, 75, 0, p.shade(0, 0, 0, -60, [(0, '#dfe8f3'), (.25, '#ffffff'), (1, '#a9bad2')]))
        p.poly(curve([(-75, -2), (-50, 3.4), (-26, 1.0), (-20, -1), (20, -1), (30, 1.4), (54, 4), (75, 1), (75, -5), (-75, -5)], 7), '#ffffff')
        for a, b, c in r.random((40, 3)):
            p.disc(-75 + 150 * a, -6 - 50 * b, 1 + 5 * c, '#b9c8dd', .35, squash=.25)
    return Art(-75, -70, 75, 120, 11, paint, grain=.03)


def doorway(f, t, warm=0.):
    f.art(alley(), 400, 0)
    with f.world() as p:
        p.disc(406, -3.2, 27, '#8fa1bd', .55, squash=.13)
        slumped(p, 397, -4, 46, t, 1, warm)
        for k in range(4):
            u = (t * .6 + k / 4) % 1
            p.disc(409 + 13 * u, 21 + 14 * u, 1.2 + 4 * u, '#ffffff', .55 * (1 - u))


# --- the flat dial with the results, x = 800 ----------------------------------------------------
def dial(f, part, sweep, tone, t, hot=0.):
    """part: the share that is lit, 0..1, as minutes on the face."""
    f.sky([(-90, '#8fa3c0'), (0, '#cfdbea'), (90, '#f3f7fc')] if not hot else [(-90, '#6b3a34'), (0, '#c9654a'), (90, '#ffc9a6')])
    with f.world() as p:
        p.disc(803, -4, 50, '#3f4a5f', .4)
        p.disc(800, 0, 49.5, p.shade(760, 40, 840, -40, [(0, '#ffffff'), (.4, '#a9b6ca'), (.7, '#eef3fa'), (1, '#5b687f')]), edge='#3f4a5f', ew=.6)
        p.disc(800, 0, 44.4, '#5b687f')
        p.disc(800, 0, 43.6, '#ffffff')
        if part > 0:
            wedge = [(800, 0)] + [(800 + 43 * math.sin(u), 43 * math.cos(u)) for u in np.linspace(0, 2 * math.pi * part, 80)]
            p.poly(wedge, tone)
            p.poly(wedge, p.shade(800, 40, 800, -40, [(0, '#ffffff', .25), (1, '#000000', .10)]))
        for k in range(60):
            u = math.pi * k / 30
            a, b = 42, 40 if k % 5 else 36.6
            p.line([(800 + a * math.sin(u), a * math.cos(u)), (800 + b * math.sin(u), b * math.cos(u))], NIGHT, .45 if k % 5 else 1.3, round_=False)
        r = 25.5
        for n in range(10):                                                              # ten students around the dial, 36 degrees each
            u = 2 * math.pi * (n + .5) / 10
            x, y = 800 + r * math.sin(u), r * math.cos(u) - 7.4
            lit = (n + .5) / 10 < part
            if lit:
                walker(p, x, y, 15.5, NIGHT, 0, 0, 24, 1, scarf='#ffffff', arms=(((.17, .58), (.30, .50)), ((.13, .54), (.26, .44))), head=-14)
            else:
                walker(p, x, y, 15.5, '#aebbd0', t * (9 if hot else 5) + n, 1. if hot else .5, 10 if hot else 2, 1, skin='#cfd9e6', hat='#8d9bb3')
        with p.at(800, 0, -sweep):
            p.poly([(-1.5, -9), (1.5, -9), (.6, 40), (-.6, 40)], ORANGE, edge='#7c2a08', ew=.35)
        p.disc(800, 0, 3.4, ORANGE, edge='#7c2a08', ew=.4)
        p.disc(800, 0, 1.3, '#ffe7d2')


# --- the pop-up book, x = 1200 ---------------------------------------------------------------------
def popup(f, t, open_, kneel):
    f.sky([(-90, '#7d93b5'), (-10, '#dfe8f3'), (90, '#b7c8de')])
    with f.world() as p:
        p.disc(1200, -34, 66, '#ffffff', .8, squash=.26)
        k = eo(open_)
        for s in (-1, 1):                                                                # pages
            p.poly([(1200, -34), (1200 + s * 50 * k, -30), (1200 + s * 46 * k, -4), (1200, -8)], '#8e3a12')
            for d in range(4):
                p.poly([(1200, -32.6 + d * .6), (1200 + s * 48 * k, -28.6 + d * .6), (1200 + s * 44.4 * k, -4.4 + d * .6), (1200, -7.4 + d * .6)], '#fff8ea' if d % 2 else '#e6d9c2', edge='#c9b89c', ew=.15)
        with p.at(1200, -8, 0, 1, sx=1):
            p.c.scale(1, max(.02, k))
            for x0, tone, pts in ((0, '#9db2d0', [(-44, 0), (-44, 26), (-30, 40), (-14, 30), (2, 46), (20, 32), (34, 42), (44, 28), (44, 0)]),
                                  (0, '#c5d3e6', [(-46, -2), (-46, 14), (-26, 24), (-6, 15), (14, 25), (32, 17), (46, 22), (46, -2)])):
                p.poly([(x + .8, y - .8) for x, y in pts], '#4a566c', .35)
                p.poly(pts, tone, edge='#ffffff', ew=.8)
            p.poly(curve([(-10, -20), (-2, -4), (10, 6), (6, 14), (12, 16), (18, 6), (12, -4), (18, -20)], 7), '#fff8ea', edge='#d9c9a8', ew=.4)   # the road
            p.disc(-30, 46, 5, ORANGE, edge='#ffffff', ew=.7)
            for x, h in ((-38, 17), (38, 19), (31, 14)):
                p.line([(x, -4), (x, h - 4)], '#54483f', 1.2)
                p.disc(x, h, 5.4, '#7f9a72', edge='#ffffff', ew=.7)
        if k > .7:
            slumped(p, 1196, -19, 26 * k, t, 1)
            x = mix(1238, 1219, eo(kneel))
            walker(p, x, -22, 31, ORANGE, t * 7, 1 - kneel, 15 * kneel + 3, -1, skin='#b98560', hat='#fff8ea',
                   arms=(((.16, .58), (.32, .44)), ((.12, .54), (.30, .38))) if kneel > .6 else None, head=-12 * kneel)


# --- the tug of war, x = 1600 ------------------------------------------------------------------------
def rope(p, a, b, slack, tone='#c9a06a'):
    pts = curve([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - slack), b], 16, False)
    p.line(pts, '#6e4a22', 2.1)
    p.line(pts, tone, 1.4)
    for k in range(1, len(pts) - 1, 2):
        p.line([(pts[k][0] - .6, pts[k][1] - .6), (pts[k][0] + .6, pts[k][1] + .6)], '#6e4a22', .35)


def torn(f, t, ahead):
    f.sky([(-90, '#8fa3c0'), (-14, '#ffffff'), (-13.9, '#c9d6e8'), (90, '#8da4c6')])
    with f.world() as p:
        p.lamp(1564, 10, 46, (1, .75, .45), .5)
        p.lamp(1640, 14, 52, (1, .45, .15), .6 * (.4 + .6 * ahead))
        p.box(1546, -14, 1566, 30, '#e2e9f3', edge='#4a566c', ew=.6)                         # the doorway
        p.disc(1556, 30, 10, '#e2e9f3', edge='#4a566c', ew=.6)
        p.box(1549, -14, 1563, 30, '#1a2234')
        p.disc(1556, 30, 7, '#1a2234')
        slumped(p, 1557, -18, 32, t, 1)
        p.box(1616, -14, 1668, 2, '#5b687f', edge='#3f4a5f', ew=.6)                              # the stage with a desk and a clock
        p.box(1615, 1, 1668, 3.6, '#ffffff')
        p.poly([(1630, 3.6), (1648, 3.6), (1646, 20), (1632, 20)], '#8e3a12', edge='#4a1c08', ew=.6)
        p.box(1627, 20, 1651, 23.4, '#d9591c', edge='#4a1c08', ew=.6)
        p.disc(1639, 39, 14.6, '#ffffff', edge=NIGHT, ew=1.6)
        for k in range(12):
            u = math.pi * k / 6
            p.line([(1639 + 13 * math.cos(u), 39 + 13 * math.sin(u)), (1639 + 11.4 * math.cos(u), 39 + 11.4 * math.sin(u))], NIGHT, .8)
        for r_, w_ in ((11, t * 5), (7, t * .8)):
            p.line([(1639, 39), (1639 + r_ * math.sin(w_), 39 + r_ * math.cos(w_))], ORANGE if r_ > 8 else NIGHT, 1.3)
        pull = 3.4 * math.sin(t * 3.1)
        x = 1600 + pull
        hands = (((.17, .70), (.34, .70 + .02 * math.sin(t * 9))), ((-.17, .70), (-.34, .70 - .02 * math.sin(t * 9))))
        rope(p, (x + 15.6, 15), (1631, 13), 2.0 - pull * .5)
        rope(p, (x - 15.6, 15), (1565.4, -13), 2.0 + pull * .5)
        p.disc(x, -17, 13, '#8fa1bd', .6, squash=.2)
        walker(p, x, -17, 46, NIGHT, 1.2, .55, -pull * 2.2, 1, scarf=ORANGE, arms=hands)
        for n in range(6):                                                                    # the people who wait
            walker(p, 1617 + n * 7.6, -19 - 2 * (n % 2), 20, ('#3f5a86', SLATE, '#7a6a5c')[n % 3], 0, 0, 0, -1, arms=(((.10, .62), (.05, .72)), ((-.05, .60), (.02, .47))), hat='#8d9bb3')


# --- the figure of ice, x = 2000 ------------------------------------------------------------------------
def ice(f, t, crack):
    f.sky([(-90, '#33507c'), (-20, '#8fb4dc'), (90, '#d7e8f8')])
    with f.world() as p:
        p.disc(2000, -34, 50, '#ffffff', .75, squash=.22)
        glow = ss(crack)
        p.lamp(2000, 6, 60, (1, .6, .25), .7 * glow)
        walker(p, 2000, -36, 76, NIGHT, 1.1, .5, 0, 1, scarf=ORANGE, book='#ffffff')
        r = np.random.default_rng(12)
        for n in range(26):                                                                   # the block falls off in pieces
            a, b, c, d = r.random(4)
            x, y = 1978 + 44 * ((n % 4) + .5) / 4 + 4 * (a - .5), -36 + 84 * ((n // 4) + .5) / 7
            u = max(0., crack * 1.5 - .4 * d)
            dx, dy = (x - 2000) * 1.3 * u, 12 * u - 95 * u * u
            with p.at(x + dx, y + dy, 200 * (a - .5) * u):
                w, h = 6.6 + 1.2 * b, 7.4 + 1.2 * c
                p.poly([(-w, -h), (w * .9, -h * .9), (w, h * .8), (-w * .8, h)], p.shade(-w, h, w, -h, [(0, '#f4fbff', .85), (.5, '#a9d4f5', .60), (1, '#6fa6d9', .72)]), 1 - cl(u * 1.1 - .3), edge='#ffffff', ew=.45)


# --- the film ----------------------------------------------------------------------------------------------
def pop(p, x, y, w, text, size, k, turn=0., back=ORANGE, front='#ffffff'):
    if k <= 0:
        return
    with p.at(x, y, turn, eo(k) * (1 + .12 * math.sin(math.pi * cl(k)))):
        p.box(-w / 2 + .7, -size * .75 - .7, w / 2 + .7, size * .75 - .7, '#232d42', .5, r=1)
        p.box(-w / 2, -size * .75, w / 2, size * .75, back, edge='#ffffff', ew=.5, r=1)
        word(p, text, 0, -size * .37, size, front)


def draw(f):
    i, t, q = f.i, f.t, f.q
    if i in (0, 15):
        t0 = t if i == 0 else t - f.total
        cx, cy, z = f.track([(0, (0, 3.4, 9.9)), ((0, .6), (0, 4.6, 10.4))], 2.6) if i == 0 else (0, 3.4, mix(12.2, 9.9, ss(f.since(15) / 1.3)))
        f.view(cx, cy, z)
        scene(f, 126 + 24 * t0, run=152 + 24 * t0, speed=1., big=1.3)
        flakes(f)
        f.bloom(.25, 236)
        if i == 0:
            f.big(0, "YOU'D STOP.", 290, 185, WHITE, delay=-.3)
            f.big(0, 'RIGHT?', 470, 200, (1, .47, .16), delay=-.3)
    elif i == 1:
        f.view(mix(-18, -13, cl(f.since(1) / 3)), 24, mix(14.2, 15.6, eo(f.since(1) / 2.6)))
        scene(f, 150 + 6 * t, others=9, man=False, speed=.4)
        flakes(f)
        f.bloom(.3, 232)
        f.big(1, '1970', 360, 260, WHITE, delay=.15)
    elif i == 2:
        u = cl(f.since(2) / (q[2][1] - q[2][0]))
        f.view(mix(-14, 12, ss(u)), 19, 13.4)
        scene(f, 175 + 5 * t, man=False, speed=.4)
        with f.world() as p:
            pts = curve([(-32, 3.4), (-14, -3), (6, -2), (22, 1), (32, 6)], 20, False)
            n = max(2, int(len(pts) * cl(u * 1.15)))
            for k in range(0, n, 5):
                p.disc(*pts[k], .8, ORANGE, squash=.6)
            x, y = pts[min(n, len(pts)) - 1]
            p.disc(x, y, 4.2, '#8fa1bd', .5, squash=.3)
            walker(p, x, y, 19, NIGHT, t * 8, 1, 4, 1, scarf=ORANGE, book='#ffffff')
            pop(p, 32, 27, 22, 'YOUR TALK', 4.6, (t - cue(q, 2) + .1) / .2, -3)
        flakes(f)
        f.bloom(.3, 232)
        f.big(2, 'ONE AT A TIME', 330, 175, WHITE, delay=.1)
    elif i in (3, 4):
        k = f.k(4, .1, .9)
        f.view(mix(1200, 1206, k), mix(2, -4, k), mix(10.6, 15.0, k) + .2 * f.since(i))
        popup(f, t, cl(f.since(3, -.05) / .5), ss((t - q[4][0] - .2) / 1.0))
        flakes(f, 60)
        f.bloom(.25, 236)
        if i == 3:
            f.big(3, 'THE TOPIC', 330, 195, WHITE, delay=.35)
        else:
            f.big(4, 'HE STOPS', 330, 215, (1, .47, .16), delay=.45)
    elif i == 5:
        late = cue(q, 5)
        k = ss((t - late + .3) / .6)
        f.view(mix(384, 404, k), mix(32, 17, k), mix(10.6, 17.6, k))
        doorway(f, t)
        flakes(f)
        f.bloom(.4, 218)
        if t > late:
            f.big(5, 'HE GROANS', 330, 200, WHITE, delay=late - q[5][0] + .25)
    elif i in (6, 7):
        late = cue(q, i)
        if i == 6:
            u = eo((t - q[6][0] - .15) / max(.5, late - q[6][0] + .35))
            f.view(800, 4, mix(10.4, 10.9, u))
            dial(f, .63 * u, 360 * .63 * u, '#ffc58f', t)
            f.big(6, 'NO RUSH' if t < late else '63%', 300, 210 if t < late else 270, WHITE, delay=0 if t < late else late - q[6][0])
        else:
            u = eo((t - late + .1) / .3)
            f.view(800, 4, mix(10.9, 11.5, u))
            f.shake(3 + 8 * max(0, 1 - abs(t - late - .05) / .15))
            dial(f, .10 * u, 900 * t if t < late else 36, ORANGE, t, 1)
            f.big(7, 'LATE' if t < late - .05 else '10%', 300, 230 if t < late - .05 else 300, WHITE if t < late - .05 else (1, .86, .3), delay=0 if t < late - .05 else late - q[7][0] - .05)
        flakes(f, 50)
        f.bloom(.25, 236)
    elif i == 8:
        late = cue(q, 8)
        end = q[8][1]
        u = cl((t - q[8][0]) / (late + .1 - q[8][0]))
        v = cl((t - late - .1) / max(.3, end + .1 - late))
        x = mix(mix(372, 398, u), 434, ss(v))
        lift = 11 * math.sin(math.pi * v)
        f.view(mix(396, 413, ss(v)), 19, mix(12.0, 14.6, ss((t - late + .3) / .6)))
        doorway(f, t)
        with f.world() as p:
            p.disc(x, -5, 10, '#8fa1bd', .5, squash=.2)
            if v <= 0 or v >= 1:
                walker(p, x, -5, 46, NIGHT, t * 11, 1.1, 9, 1, scarf=ORANGE, book='#ffffff')
            else:                                                                    # the long step
                walker(p, x, -5 + lift, 46, NIGHT, math.pi / 2 + (v - .5) * .9, 1.75, 8, 1, scarf=ORANGE, book='#ffffff', arms=(((.10, .62), (.22, .56)), ((-.14, .64), (-.24, .54))))
        flakes(f)
        f.bloom(.4, 218)
        if t < late:
            with f.world() as p:
                pop(p, max(x + 1, 377), 52, 38, 'THE GOOD SAMARITAN', 4.8, f.since(8) / .2, 2, '#ffffff', NIGHT)
        else:
            f.big(8, 'OVER HIM', 330, 220, (1, .47, .16), delay=late - q[8][0] + .15)
    elif i == 9:
        late = cue(q, 9)
        s = f.s
        base = []
        for n, (tone, run) in enumerate((((.86, .92, 1.0), 0), ((1.0, .74, .58), 1))):
            f.view(406, 24, 10.6, MID_)
            doorway(f, t, warm=1 - run)
            with f.world() as p:
                if run:
                    walker(p, 417 + 2 * math.sin(t * 1.2), -9, 44, NIGHT, t * 15, 1.1, 12, 1, scarf=ORANGE, book='#ffffff')
                else:
                    walker(p, 426, -8, 44, NIGHT, 0, 0, 16, -1, scarf=ORANGE, arms=(((.17, .58), (.30, .46)), ((.13, .54), (.27, .40))), head=-16)
            f._bake()
            base.append((f.img.astype(np.float32) * np.float32([tone[2], tone[1], tone[0]])).clip(0, 255).astype(np.uint8)[:, 270:810])
        f.img = np.ascontiguousarray(np.hstack(base))
        s = f.s
        s.poly([(536, 0), (544, 0), (544, 1920), (536, 1920)], (1, 1, 1))
        k = ss((t - late + .15) / .25)
        for n, (cx_, tone, sp) in enumerate(((270, (.25, .33, .47), .6), (810, (1, .42, .12), 9))):
            r_ = 128 * (.0 + eo(k)) + .1
            s.dot(cx_, 560, r_ + 14, (1, 1, 1))
            s.dot(cx_, 560, r_, tone)
            if k > .5:
                for m in range(12):
                    a = math.pi * m / 6
                    s.dashed(cx_ + 100 * math.cos(a), 560 + 100 * math.sin(a), cx_ + 118 * math.cos(a), 560 + 118 * math.sin(a), 1, 7, (40, .1))
                a = t * sp
                s.dashed(cx_, 560, cx_ + 88 * math.sin(a), 560 - 88 * math.cos(a), 1, 12, (200, .1))
        flakes(f)
        f.big(9, 'SAME ALLEY', 300, 190, WHITE, delay=0) if t < late - .1 else f.big(9, 'NOT THE SAME CLOCK', 330, 170, (1, .86, .3), delay=late - q[9][0] - .1)
    elif i == 10:
        late = cue(q, 10)
        f.view(2000, 4, mix(10.6, 12.4, f.k(10, 0, 2.6)))
        crack = cl((t - late - .10) / 1.1)
        f.shake(7 * max(0, 1 - abs(t - late - .15) / .15))
        ice(f, t, crack)
        flakes(f, 60)
        f.bloom(.35, 228)
        if t < late:
            f.big(10, 'ICE COLD?', 290, 210, WHITE, delay=.0)
        else:
            f.big(10, 'NO.', 290, 270, (1, .47, .16), delay=late - q[10][0] + .1)
    elif i == 11:
        late = cue(q, 11)
        k = ss((t - late + .2) / .5)
        f.view(mix(1594, 1604, k), mix(12, 15, k), mix(11.8, 10.2, k))
        torn(f, t, k)
        flakes(f, 70)
        f.bloom(.3, 232)
        if t < late:
            f.big(11, 'TORN', 330, 250, WHITE, delay=.05)
        else:
            f.big(11, 'THEY WAIT', 300, 200, (1, .47, .16), delay=late - q[11][0])
    elif i == 12:
        late = cue(q, 12)
        k = ss((t - late) / .6)
        f.view(0, mix(-2, 2, k), mix(12.6, 10.6, k))
        f.art(snowfield(), 0, 0)
        f.art(watch())
        with f.world() as p:
            works(p, t, .5)
            n = 0
            spots = []
            for ring, count in ((41, 16), (29, 13), (17, 8), (6, 3)):
                for m in range(count):
                    u = 2 * math.pi * (m + .5 * (ring % 2)) / count
                    spots.append((ring * math.cos(u), ring * math.sin(u), len(spots)))
            for x, y, n in sorted(spots, key=lambda v: -v[1]):
                on = cl(f.since(12, .03 * (n * 7 % 40) - .05) / .16)
                if on > 0:
                    p.disc(x, y * .5 - 1, 3.0, '#8fa1bd', .5 * on, squash=.3)
                    look = math.sin(t * 2 + n)
                    walker(p, x, y * .5 - 1 + 5 * (1 - on) ** 2, 11.6, (SLATE, '#3f5a86', '#7a6a5c', NIGHT)[n % 4], t * 5 + n, .25, 0, 1 if look > 0 else -1,
                           scarf=ORANGE if n % 5 == 0 else None, skin=('#d9a985', '#8d5a3c', '#f0cfb2')[n % 3])
        flakes(f)
        f.bloom(.25, 236)
        f.big(12, '40 STUDENTS', 330, 200, WHITE, delay=.0) if t < late else f.big(12, 'YOU KNOW IT TOO', 330, 175, (1, .47, .16), delay=late - q[12][0])
    elif i == 13:
        f.view(mix(30, 33, f.k(13, 0, 2)), mix(4, 3, f.k(13, 0, 2)), mix(12.6, 13.8, f.k(13, 0, 1.8)))
        f.shake(2.5)
        scene(f, 200 + 260 * t, speed=5, man=False)
        with f.world() as p:
            late = cue(q, 13)
            for n in range(6):                                                       # the crown turns
                y = -9.4 + ((t * 9 + n * 2.1) % 12)
                p.line([(57.2, y), (63.2, y)], '#4a566c', .6)
            w = 1.6 * math.sin(t * 14)
            for dy, turn in ((7.5 + w, -16), (-15.5 + w, 18)):                       # and somebody's fingers turn it
                with p.at(66, dy, turn):
                    p.line([(-4, 0), (24, 0)], '#141b2a', 7.4)
                    p.line([(-4, 1.6), (22, 1.6)], '#3b4660', 1.4)
            for n, (text, x, y, w, turn) in enumerate((('ACT NOW!', 14, 24, 30, -5), ('LAST CHANCE', 33, 9.5, 37, 4), ('HURRY!', 12, -5, 26, 3))):
                pop(p, x, y, w, text, 7.6, (t - late - .02 - n * .46) / .16, turn + 1.2 * math.sin(t * 9 + n), ORANGE if n != 1 else '#d3243a')
        flakes(f, 90, 26)
        f.bloom(.35, 226)
        f.big(13, 'WHO WINDS IT?', 330, 180, WHITE, delay=.05)
    else:
        late = cue(q, 14)
        stop = late + .22
        deg = 212 - 44 * (1 - eo(cl((t - q[14][0]) / (stop - q[14][0]))))
        down = ss((t - stop - .55) / .45)
        if down < .02:
            f.view(mix(-8, -14, ss(f.since(14) / 1.5)), 2, mix(13, 16.5, ss(f.since(14) / 1.4)))
            f.shake(9 * max(0, 1 - abs(t - stop) / .14))
            scene(f, deg, speed=1 if t < stop else 0)
            with f.world() as p:
                u = math.radians(90 - deg - 13)
                r_ = 33
                x, y = r_ * math.cos(u) - 3, r_ * .5 * math.sin(u) - 1
                lean = 4 + 14 * (t > stop - .3)
                p.disc(x, y, 4.6, '#8fa1bd', .5, squash=.3)
                walker(p, x, y, 20, NIGHT, -t * 9 if t < stop else 1.2, .5, lean, 1, scarf=ORANGE, arms=(((.15, .66), (.30, .62)), ((.12, .58), (.28, .52))))
            f.big(14, 'STOP', 330, 280, WHITE, delay=stop - q[14][0] - .02)
        else:
            f.view(411, mix(23, 18, down), mix(12.6, 15.0, down))
            doorway(f, t, warm=ss((t - stop - .8) / .4))
            with f.world() as p:
                walker(p, 431, -7, 46, NIGHT, 0, 0, 14 * down, -1, scarf=ORANGE, arms=(((.17, .58), (.32, .44)), ((.13, .54), (.29, .36))), head=-18 * down)
                p.lamp(408, 14, 40, (1, .7, .35), .45 * down)
            f.big(14, 'LOOK DOWN', 330, 205, (1, .47, .16), delay=stop - q[14][0] + .6)
        flakes(f, still=1. if t > stop and down < .02 else 0.)
        f.bloom(.3, 230)


MID_ = 960


def cover(f):
    f.t = 1.0
    f.view(1, 0.0, 12.4, 1230)
    f.art(snowfield(), 0, 20)
    f.art(watch())
    with f.world() as p:
        works(p, 1.0)
        p.lamp(0, 10, 22, (1, .7, .35), .5)
    f.art(campus())
    with f.world() as p:
        p.lamp(0, 12, 14, (1, .72, .36), .55)
        slumped(p, -13, 4.6, 19, .4)
        hand(p, 124)
        hub(p)
        p.disc(15, -15, 8, '#8fa1bd', .55, squash=.3)
        walker(p, 15, -15.4, 29, NIGHT, 1.35, 1.25, 12, -1, scarf=ORANGE, book='#ffffff')
    flakes(f)
    f.bloom(.25, 236)
    f.s.text('GOOD PERSON,', 540, 350, 190, WHITE, outline=.07, fit=960)
    f.s.text('BAD TIMING', 540, 560, 220, (1, .47, .16), outline=.07, fit=960)


def sound(m):
    q, at = m.q, m.at
    m.score('clock', energy=.9)
    step = lambda t, g=.3, pan=0.: m.fx(m.rush(.09, 900, 5000), t, g, pan)
    tock = lambda t, g=.4: (m.fx(m.tick(1900), t, g, -.2), m.fx(m.tick(1300), t + .25, g * .8, .2))
    m.fx(m.boom(1.8, 44), 0, .7)
    m.fx(m.whoosh(1.2, 250, 2200), .02, .5)
    for k in range(5):
        tock(.05 + .5 * k)
    for k in range(9):
        step(.1 + .23 * k, .35, (-1) ** k * .3)
    m.fx(m.bell(2.6, 392), at(1) + .1, .7)
    m.fx(m.bell(2.6, 330), at(1) + 1.0, .5)
    for k in range(9):
        step(at(2) + .1 + .26 * k, .4, k * .1 - .4)
    m.fx(m.ping(79, 1.), cue(q, 2) + .1, .4)
    m.fx(m.rush(.6, 1200, 8000), at(3) + .05, .6)
    m.fx(m.knock(190), at(3) + .6, .5)
    for k in range(3):
        m.fx(m.ping((67, 71, 74)[k], 1.4), at(4) + .5 + .2 * k, .4)
    m.fx(m.rush(2.8, 180, 900), at(5), .6)
    late = cue(q, 5)
    m.fx(m.groan(.9, 150, 105), late + .3, .5)
    m.fx(m.groan(.7, 140, 96), late + 1.3, .4)
    n = 14
    late = cue(q, 6)
    for k in range(n):
        m.fx(m.tick(1100 + 60 * k), at(6) + .15 + (late + .2 - at(6)) * k / n, .4, k / n - .5)
    m.fx(m.bell(1.8, 660), late + .15, .6)
    late = cue(q, 7)
    for k in range(int((late - at(7)) / .055)):
        m.fx(m.tick(2100 if k % 2 else 1700), at(7) + k * .055, .45, (-1) ** k * .3)
    m.fx(m.boom(2.4, 34), late, 1.)
    m.fx(m.knock(80), late, .9)
    late = cue(q, 8)
    for k in range(6):
        step(at(8) + .05 + .28 * k, .5, k * .12 - .5)
    m.fx(m.whoosh(.9, 200, 2400), late + .1, .7)
    m.fx(m.boom(1.6, 40), q[8][1] + .05, .8)
    late = cue(q, 9)
    m.fx(m.whoosh(.3, 500, 4500), at(9) - .1, .5)
    for k in range(3):
        tock(at(9) + .1 + .5 * k, .5)
    for k in range(12):
        m.fx(m.tick(2200), late + .05 + .09 * k, .5, .5)
    m.fx(m.clank(560), late, .5)
    late = cue(q, 10)
    m.fx(m.rush(1.0, 2500, 9000), at(10), .3)
    m.fx(m.crack(), late + .1, .9)
    for k in range(8):
        m.fx(m.ping(91 - 2 * k, .5), late + .16 + .07 * k, .3, (-1) ** k * .5)
    m.fx(m.groan(1.2, 110, 160), at(11) + .1, .8)
    m.fx(m.groan(1.2, 170, 110), cue(q, 11), .7)
    for k in range(10):
        m.fx(m.tick(1600), cue(q, 11) + .1 * k, .35, .5)
    for k in range(20):
        m.fx(m.knock(300 + 14 * (k * 7 % 20)), at(12) + .05 + .058 * k, .28, (k * 7 % 20) / 10 - 1)
    m.fx(m.heart(), cue(q, 12) + .1, .8)
    late = cue(q, 13)
    for k in range(int((q[13][1] - at(13)) / .07)):
        m.fx(m.tick(1500 + 20 * k), at(13) + k * .07, .4, (-1) ** k * .4)
    for k in range(3):
        m.fx(m.alarm(.22, 660 + 120 * k), late + .02 + .46 * k, .9)
        m.fx(m.knock(120), late + .02 + .46 * k, .7)
    stop = cue(q, 14) + .22
    for k in range(int((stop - at(14)) / .22)):
        m.fx(m.tick(1700 - 60 * k), at(14) + k * .22, .5)
    m.fx(m.knock(70), stop, 1.)
    m.fx(m.clank(190), stop, .9)
    m.fx(m.boom(2, 38), stop, .8)
    for k in range(3):
        m.fx(m.ping((72, 76, 79)[k], 1.6), stop + .7 + .12 * k, .4)
    m.fx(m.whoosh(1.0, 300, 3000), at(15), .5)
    for k in range(3):
        tock(at(15) + .1 + .5 * k)
