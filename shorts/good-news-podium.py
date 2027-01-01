"""A winners' podium, sawn open from the front. Your friend stands on one, you stand on two, and your step is a trapdoor.

Printed like a cheap stadium poster with three inks: pink, blue, yellow. Everything is drawn as ink densities (pink, blue, yellow);
press() lays the three plates over each other on paper, each with its own dot screen and never quite in register.
Units: feet. The ground is y = 0, step one is 17 high, step two 10, step three 6. A person is 21.
"""
import functools
import math

import cv2
import numpy as np

from studio.cut import C, H, W, cl, cloud_plate, col, eo, mix, ss
from studio.mind import curve

ID = 'good-news-podium'
TOPIC = 'Self-evaluation maintenance: when a friend does well'
KIND = 'why you do this'
OBJECT = "a winners' podium with a trapdoor under second place"
TITLE = "Why Your Best Friend's Good News Stings"
ABOUT = ('We compare ourselves most with people who are close, and it hurts most where we wanted to do well ourselves. Abraham Tesser called this self-evaluation maintenance. '
         'In his experiment with Jonathan Smith (1980), male students gave clues to a friend and to a stranger. When the task was called a game, friends usually got the easier clues; '
         'when it was said to measure an important skill, strangers did in 10 of 13 groups. One small study of men. The podium is a picture.')
TAGS = ['Dark Psychology', 'Jealousy', 'Friendship', 'Social Comparison', 'Psychology Facts']
SOURCES = [
    ('52 male students gave clues to a friend and a stranger; low relevance: friends got easier clues in most groups; high relevance: strangers did in 10 of 13', 'https://files.eric.ed.gov/fulltext/ED182646.pdf'),
    ('The same experiment in a review by Tesser, with the other studies on closeness and relevance', 'https://files.eric.ed.gov/fulltext/ED267303.pdf'),
    ("A close other's better performance threatens us where the field matters to us", 'https://sk.sagepub.com/ency/edvol/embed/socialpsychology/chpt/selfevaluation-maintenance'),
    ('Word game: harder clues for a friend than for a stranger when the task was said to matter', 'https://socialsci.libretexts.org/Bookshelves/Psychology/Introductory_Psychology/Psychology_(Noba)/Chapter_12%3A_Social_Part_II/12.7%3A_Social_Comparison'),
]
LINES = [
    ('Your best friend got the *job.*|You said congrats. It *stung.*', None, .28),
    ("You're on the podium, *too.*|One step *down.*", None, .30),
    ('When a *stranger* wins,|your floor *holds.*', None, .24),
    ('When your *friend* wins,|somebody pulls the *bolt.*', None, .32),
    ('But only for a prize|*you* wanted, too.', None, .32),
    ('In one experiment, men gave *clues*|in a word game.', None, .26),
    ("Called *just a game,*|friends got the *easy* ones.", None, .28),
    ("Called a *test of skill,*|strangers *did.*", None, .36),
    ("So the sting isn't *hate.*|It's a *ruler.*", None, .28),
    ('And you hold it up|to the people *closest* to you.', None, .32),
    ("So say both: *'I'm jealous.*|*And I'm so happy for you.'*", "So say both. I'm jealous. And I'm so happy for you.", .28),
    ('Then clap like you *mean* it.', None, .12),
]

# ink densities: pink, blue, yellow
PAPER, NIGHT, BLUE, PINK, YEL = (0, 0, 0), (.95, 1, .25), (0, 1, 0), (1, 0, 0), (0, 0, 1)
RED, GREEN, PLUM, SKY_, LEMON = (1, 0, .95), (0, .85, 1), (.85, .9, 0), (0, .30, 0), (0, 0, .45)
PEACH, BROWN = (.44, .0, .55), (.62, .42, .75)
B1, B2, B3 = (-9., 9., 17.), (-27., -9., 10.), (9., 27., 6.)                         # left, right, height of the three steps
PIT = -10.


# --- the press ------------------------------------------------------------------------------
@functools.lru_cache(None)
def screens():
    """Three dot screens at three angles, thresholds from .05 to .95."""
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    out = []
    for deg, pitch in ((75, 10.5), (15, 10.5), (45, 12.)):
        a = math.radians(deg)
        u, v = (x * math.cos(a) + y * math.sin(a)) * 2 * math.pi / pitch, (-x * math.sin(a) + y * math.cos(a)) * 2 * math.pi / pitch
        out.append(.5 - .45 * (np.cos(u) + np.cos(v)) / 2)
    return out


@functools.lru_cache(None)
def stock_():
    """Paper with fibres, and the patchy lay of each ink."""
    r = np.random.default_rng(4)
    fine = cv2.GaussianBlur(r.normal(size=(H, W)).astype(np.float32), (0, 0), .8)
    sheet = np.float32([.875, .945, .972]) * (1 + .035 * fine[..., None] + .05 * (cloud_plate(8, 5)[..., None] - .5))
    lay = [np.clip(.93 + .16 * (cloud_plate(s, 11) - .5) - .10 * (cv2.GaussianBlur(r.normal(size=(H, W)).astype(np.float32), (0, 0), 1.1) > .62), .5, 1) for s in (21, 22, 23)]
    return sheet, lay


INKS = ((1, .22, .55), (.06, .30, .74), (1, .87, .02))                              # pink, blue, yellow as light that comes back


def press(f):
    """Turn densities into a print."""
    f._bake()
    beat = int(f.t * 7)
    r = np.random.default_rng(beat % 11)
    j = r.integers(-1, 2, 6)
    sheet, lay = stock_()
    out = sheet.copy()
    for n, (ch, (dx, dy)) in enumerate(((2, (4 + j[0], -3 + j[1])), (1, (-3 + j[2], 2 + j[3])), (0, (1 + j[4], 5 + j[5])))):
        d = cv2.warpAffine(f.img[:, :, ch], np.float32([[1, 0, dx], [0, 1, dy]]), (W, H), borderMode=cv2.BORDER_REPLICATE).astype(np.float32) / 255
        k = np.clip((d - screens()[n]) * 5.5 + .5, 0, 1) * lay[n]
        k[d < .02] = 0
        cr, cg, cb = INKS[n]
        for c, v in ((0, cb), (1, cg), (2, cr)):
            out[:, :, c] *= 1 - k * (1 - v)
    f.img = np.clip(out * 255, 0, 255).astype(np.uint8)


def word(p, text, x, y, size, colour, a=1., turn=0.):
    """Letters cut into the plate, y is their middle."""
    if a <= 0 or size <= 0:
        return
    c = p.c
    c.save()
    c.translate(x, y)
    c.rotate(math.radians(turn))
    c.scale(1, -1)
    c.select_font_face('Anton', C.FONT_SLANT_NORMAL, C.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)
    w = c.text_extents(text)[4]
    c.move_to(-w / 2, size * .42)
    c.text_path(text)
    c.set_source_rgba(*col(colour, a))
    c.fill()
    c.restore()


def title(f, i, rows, y=300, size=200, delay=-.6, until=None, gap=.98):
    """Headline: paper-white or one ink, with a dark key line."""
    if f.clean:
        return
    j = i if until is None else until
    t0, t1 = f.q[i][0] + delay, f.q[j + 1][0] - .06 if j + 1 < len(f.q) else f.total + 1
    a = cl((f.t - t0) / .10) * (1 - ss((f.t - t1 + .1) / .1))
    if a <= 0:
        return
    for k, (text, tone) in enumerate(rows):
        n = min(size, size * 950 / f.s.width(text, size)) * (1.16 - .16 * eo(cl((f.t - t0) / .2)))
        yy = y + k * size * gap
        f.s.text(text, 540 + 9, yy + 9, n, (1, .22, .55) if tone != 'pink' else (1, .87, .02), a, outline=0, shadow=False)
        f.s.text(text, 540, yy, n, dict(white=(1, .99, .95), pink=(1, .22, .55), yellow=(1, .87, .02))[tone], a, outline=.11, shadow=False)


# --- people ------------------------------------------------------------------------------------
def guy(p, x, y, h, shirt=BLUE, legs=NIGHT, skin=PEACH, hair=NIGHT, face=1, arms=((-70, -60), (-110, -120)), step=0., lean=0., bun=False, hat=None, a=1.):
    """A long-legged, faceless poster person with a rim of bare paper. Arms: (upper, lower) in degrees, 0 forward, 90 up."""
    ray = lambda x0, y0, deg, n: (x0 + n * math.cos(math.radians(deg)), y0 + n * math.sin(math.radians(deg)))
    with p.at(x, y, lean * face, h, sx=h * face):
        for rim in (.036, 0):
            ink = (lambda c: PAPER) if rim else (lambda c: c)
            def arm(pair, w, tone, sx=0.):
                s = (sx, .765)
                e = ray(*s, pair[0], .17)
                v = ray(*e, pair[1], .155)
                p.line([s, e, v], ink(tone), w + rim, a)
                p.disc(*ray(*v, pair[1], .024), .042 + rim / 2, ink(skin), a)
            arm(arms[1], .082, shirt, -.07)
            for s in (-1, 1):
                g = s * (.06 + .16 * step)
                k = [(s * .035, .49), (g * .8 + .02 * abs(step), .26), (g, .035)]
                p.line(k, ink(legs), .118 + rim, a)
                fx, fy = k[-1]
                shoe = curve([(fx - .065, fy - .035), (fx + .125, fy - .035), (fx + .115, fy + .005), (fx + .02, fy + .045), (fx - .06, fy + .035)], 5)
                p.poly(shoe, ink(RED), a, edge=PAPER if rim else None, ew=rim)
            p.poly(curve([(-.125, .815), (0, .845), (.125, .815), (.135, .70), (.095, .46), (-.095, .46), (-.135, .70)], 6), ink(shirt), a, edge=PAPER if rim else None, ew=rim)
            p.line([(0, .80), (.005, .87)], ink(skin), .066 + rim, a)
            if bun:
                p.disc(-.088, .995, .056 + rim / 2, ink(hair), a)
            p.disc(.008, .92, .084 + rim / 2, ink(skin), a, squash=1.12)
            p.poly(curve([(-.094, .89), (-.097, .975), (-.01, 1.03), (.08, 1.005), (.094, .953), (.0, .965), (-.046, .90)], 6), ink(hair), a, edge=PAPER if rim else None, ew=rim)
            if hat:
                p.poly(curve([(-.09, .955), (-.07, 1.06), (.07, 1.06), (.09, .955)], 6), ink(hat), a)
                p.line([(-.16, .96), (.17, .96)], ink(hat), .034 + rim, a)
            arm(arms[0], .09, shirt, .05)


def cup(p, x, y, s, k=1., mark=None):
    """A trophy; mark is painted on it."""
    with p.at(x, y, 0, s):
        for d in (-1, 1):
            p.line(curve([(d * .8, 2.9), (d * 1.9, 3.0), (d * 1.7, 1.8), (d * .7, 1.4)], 6, False), NIGHT, .5)
        p.poly(curve([(-1.25, 3.4), (1.25, 3.4), (1.0, 1.6), (.3, .9), (-.3, .9), (-1.0, 1.6)], 6), YEL, edge=NIGHT, ew=.28)
        p.poly(curve([(.3, 3.3), (1.2, 3.35), (.95, 1.6), (.3, .95)], 6), (.45, 0, 1))
        p.line([(0, .9), (0, .2)], YEL, .5)
        p.box(-.9, -.25, .9, .3, RED)
        if mark:
            word(p, mark, 0, 2.4, 1.3, NIGHT)


def badge(p, x, y, s, text, tone=PINK, turn=0., k=1.):
    """A prize card on a ribbon."""
    if k <= 0:
        return
    with p.at(x, y, turn, s * (.5 + .5 * eo(k))):
        w = .58 * len(text) + .9
        p.box(-w / 2, -.95, w / 2, .95, PAPER, r=.3)
        p.box(-w / 2, -.95, w / 2, .95, tone, r=.3)
        word(p, text, 0, 0, 1.25, PAPER if tone in (PINK, BLUE, NIGHT, RED, PLUM) else NIGHT)


# --- the stadium -------------------------------------------------------------------------------
def stadium(f, glow=1., tint=SKY_, sun=True, sx=0., sy=26.):
    """Sky, a low sun, stands full of people as printed dots."""
    f.sky([(-60, tint), (22, (.10, .10, .25)), (60, tint)])
    t = f.t
    with f.world() as p:
        if sun:
            p.disc(sx, sy, 25, PAPER)
            p.disc(sx, sy, 25, p.shade(0, sy + 25, 0, sy - 25, [(0, (.0, 0, .95)), (1, (.55, 0, .75))]))
        for side in (-1, 1):                                                         # two curved stands
            for row in range(7):
                y = 1 + row * 3.4
                x0 = 13 + row * 2.6
                q = [(side * (x0 + 46 * u), y + 9 * u ** 1.6) for u in np.linspace(0, 1, 12)]
                p.line(q, (0, .55 - .05 * row, 0), 3.5)
                for k in range(15):
                    u = (k + .5 * (row % 2)) / 15
                    jump = .7 * abs(math.sin(t * 6 + k * 1.7 + row * 2.3)) * glow
                    tone = ((.9, 0, 0), (0, 0, .9), PAPER, (.5, .5, 0))[(k * 7 + row * 3) % 4]
                    p.disc(side * (x0 + 46 * u), y + 9 * u ** 1.6 + 1.5 + jump, 1.0, tone)
            x = side * 29
            p.line([(x, 0), (x, 50)], (0, .9, 0), 1.0)                                # flood lights
            p.box(x - 5, 48, x + 5, 54, (0, .9, 0), r=.6)
            for k in range(6):
                p.disc(x - 3.2 + 3.2 * (k % 3), 49.6 + 2.8 * (k // 3), 1.1, (0, 0, .5 + .4 * math.sin(t * 5 + k)))


def confetti(p, t, x0=-26, x1=26, top=62, bottom=6, n=70, a=1., seed=3):
    r = np.random.default_rng(seed)
    for a_, b, c, d in r.random((n, 4)):
        u = (b + t * (.16 + .1 * d)) % 1
        with p.at(x0 + (x1 - x0) * a_ + 1.6 * math.sin(t * 3 + 9 * c), mix(top, bottom, u), 360 * c + 260 * t * (d - .5)):
            w = abs(math.cos(t * 5 + 9 * d)) * .55 + .12
            p.box(-.85, -w, .85, w, (PINK, YEL, BLUE, RED)[int(4 * c)], a)


def block(p, x0, x1, h, n, tone):
    """A step of the podium with its front sawn off: thick walls, a pale inside."""
    p.box(x0, 0, x1, h, PAPER)
    p.box(x0, 0, x1, h, (0, .16, 0))
    for y in np.arange(1.4, h - 1, 2.6):
        p.line([(x0 + 1, y), (x1 - 1, y)], (0, .28, 0), .14)
    p.box(x0, 0, x0 + 1.1, h, tone)
    p.box(x1 - 1.1, 0, x1, h, tone)


def podium(p, t, drop=0., pull=0., press_=0., hinge=1., pin=None, numbers=1., pit=True):
    """drop: how far the trapdoor is open. pull: the bolt is out. press_: the plate under the winner is down."""
    p.box(-80, -60, 80, 0, NIGHT)                                                     # the ground, and the shaft in it
    p.box(-80, -.9, 80, 0, PINK)
    for k in range(40):
        x, y = -58 + (k * 37) % 116, -3 - (k * 13) % 34
        p.disc(x, y, .5 + .5 * ((k * 7) % 3) / 3, (.55, .8, 0), squash=.6)
    for n, d in enumerate((-13.5, -19, -26)):
        p.line([(x, d + 1.1 * math.sin(x * .21 + n * 2)) for x in range(-60, 62, 2)], (1, .45 - .1 * n, 0), .5, .55)
    for x, y, s, a_ in ((6, -17, 1.5, 28), (22, -23, 1.9, -35), (-25, -23.5, 1.7, 150), (-4, -29, 1.5, -70), (31, -14, 1.2, 100)):
        with p.at(0, 0):
            p.c.save()
            p.c.translate(x, y)
            p.c.rotate(math.radians(a_))
            cup(p, 0, 0, s)
            p.c.restore()
    block(p, *B3, 3, GREEN)
    block(p, *B2, 2, BLUE)
    block(p, *B1, 1, RED)
    p.box(B3[0], B3[2] - 1.1, B3[1], B3[2], GREEN)
    if pit:
        top = mix(.3, 9.4, cl(drop * 3))                                             # once the floor is gone, the step is a shaft
        p.box(B2[0] + 1.1, PIT, B2[1] - 1.1, top, p.shade(0, top, 0, PIT, [(0, (.62, .30, 0)), (.55, (.9, .72, 0)), (1, NIGHT)]))
        if drop > .5:
            for k in range(7):                                                         # rush of air
                x, y = -25 + 2.35 * k, 8 - ((t * 26 + k * 5.3) % 17)
                p.line([(x, y), (x, y + 2.6)], PAPER, .3, .8)
        for s in (-1, 1):
            x = -18 + s * 7.9
            p.line([(x, 9), (x, PIT)], PINK, .5)
        for k in range(5):                                                             # marks of earlier falls
            p.line([(-25.4, -1.5 - k * 1.8), (-23.6, -1.5 - k * 1.8)], PAPER, .22)
    dy = -.9 * press_
    p.box(B1[0], 15.9 + dy, B1[1], 17 + dy, RED)                                       # the plate the winner stands on
    for k in range(7):                                                                 # its spring
        y0 = 11.2 + k * (4.6 + dy) / 7
        p.line([(3.0, y0), (6.4, y0 + (4.6 + dy) / 14), (3.0, y0 + (4.6 + dy) / 7)], NIGHT, .42)
    p.box(2.4, 10.4, 7.0, 11.2, BLUE)
    p.line([(0, 16 + dy), (0, 9.4 + dy)], NIGHT, .9)                                   # plunger and the lever
    a = mix(14, -12, press_)
    cx, cy = -2.5, 8.6
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
    p.line([(cx + 5.6 * c, cy + 5.6 * s), (cx - 5.4 * c, cy - 5.4 * s)], RED, 1.15)
    p.line([(cx, cy), (cx - 2.2, .4)], BLUE, .8)
    p.line([(cx, cy), (cx + 2.2, .4)], BLUE, .8)
    p.disc(cx, cy, 1.0, YEL, edge=NIGHT, ew=.35)
    end = (cx - 5.4 * c, cy - 5.4 * s)
    bx = mix(-15.5, -9.4, pull)                                                        # the bolt under your feet
    p.line([end, (end[0], 7.4), (bx + 5.5, 7.4)], NIGHT, .5)
    p.box(bx, 6.8, bx + 6.6, 8.2, YEL, edge=NIGHT, ew=.35, r=.4)
    for k in range(2):
        p.box(-12.4 + 2.2 * k, 6.3, -11.5 + 2.2 * k, 8.7, NIGHT)
    for s in (-1, 1):                                                                  # two leaves of the trapdoor
        hx = -18 + s * 7.9
        ang = (1 if s < 0 else -1) * -(84 * eo(drop) + 6 * math.sin(t * 13) * drop * max(0, 1 - drop)) + (180 if s > 0 else 0)
        with p.at(hx, 9.6, ang):
            p.box(0, -.6, 7.9, .6, PINK if drop > .02 else BLUE)
            for k in range(4):
                p.line([(1 + k * 1.9, -.5), (1.8 + k * 1.9, .5)], PAPER, .22)
        p.disc(hx, 9.5, .95 * hinge, YEL, edge=NIGHT, ew=.35)
    p.box(B2[0], 8.9, B2[0] + 2.2, 10, BLUE)
    p.box(B2[1] - 2.2, 8.9, B2[1], 10, BLUE)
    if numbers:
        for (x0, x1, h), n, tone in ((B1, '1', RED), (B3, '3', GREEN)):
            word(p, n, x1 - 3.2 if n == '1' else (x0 + x1) / 2, 4.2 if n == '1' else 2.4, 4.6 if n == '1' else 3.6, tone)


def you(p, x, y, t, mood='clap', h=21., lean=0., face=1, step=0.):
    k = abs(math.sin(t * 11))
    arms = {'clap': ((mix(-34, -8, k), mix(40, 62, k)), (mix(-20, -6, k), mix(22, 46, k))), 'rest': ((-78, -58), (-102, -112)), 'grip': ((66, 20), (118, 160)),
            'phone': ((-52, 62), (-100, -96)), 'up': ((48, 74), (134, 108)), 'reach': ((58, 64), (-80, -70))}[mood]
    guy(p, x, y, h, BLUE, PLUM, PEACH, NIGHT, face, arms, step, lean, bun=True)


def friend(p, x, y, t, h=21., arms=((52, 84), (130, 98)), face=-1, lean=0., step=0.):
    guy(p, x, y, h, RED, NIGHT, BROWN, NIGHT, face, arms, step, lean)


def stranger(p, x, y, t, h=21., arms=((52, 84), (130, 98)), face=-1, lean=0., step=0.):
    guy(p, x, y, h, LEMON, GREEN, PEACH, GREEN, face, arms, step, lean, hat=GREEN)


def winner_up(t, x=0., y=17., h=21., face=-1):
    """Where the raised hand of the winner holds the prize."""
    return x + face * h * .10, y + h * 1.06


# --- time ----------------------------------------------------------------------------------------
def cue(q, i, n=1):
    w = [len(x.replace('*', '')) + 3 for x in LINES[i][0].split('|')]
    return q[i][0] + (q[i][1] - q[i][0]) * sum(w[:n]) / sum(w)


HOME = (-1.0, 20.0, 17.0)


def opening(f, t, drop=1., sink=0.):
    """Friend on top with the job, you half way through the floor, still clapping."""
    stadium(f)
    with f.world() as p:
        podium(p, t, drop, 1, 1)
        confetti(p, t)
        bob = .5 * math.sin(t * 9)
        friend(p, 1.5, 16.1 + .6 * abs(math.sin(t * 7)), t)
        x, y = winner_up(t, 1.5, 16.1 + .6 * abs(math.sin(t * 7)))
        badge(p, x + .2, y + 2.0, 1.75, 'NEW JOB', PINK, 5 * math.sin(t * 5))
        you(p, -18 + .3 * math.sin(t * 8), -2.4 - sink + .4 * bob, t, 'clap', lean=5 * math.sin(t * 6), step=.55 * math.sin(t * 12))
        for s in (-1, 1):                                                            # the jolt of the leaves
            p.line([(-18 + s * 9.6, 11.6), (-18 + s * 11.6, 13.4)], NIGHT, .5, cl(1.4 - t * 1.2))
            p.line([(-18 + s * 10.3, 10.4), (-18 + s * 12.8, 10.8)], NIGHT, .5, cl(1.4 - t * 1.2))


def lane(f):
    """The hall of the experiment: flat floor, a wall with a big printed arch."""
    f.sky([(-60, (0, 0, .18)), (60, (0, 0, .18))])
    with f.world() as p:
        p.disc(0, 8, 31, (.20, 0, .10))
        p.disc(0, 8, 24.5, PAPER)
        p.box(-60, -60, 60, -6, (.0, .78, .0))
        p.box(-60, -6.8, 60, -6, NIGHT)
        for k in range(-8, 9):
            p.line([(k * 4, -6.8), (k * 11, -40)], PAPER, .22)


def card(p, x, y, text, tone, s=1., turn=0.):
    with p.at(x, y, turn, s):
        p.box(-4.2, -2.9, 4.2, 2.9, PAPER, r=.7)
        p.box(-4.2, -2.9, 4.2, 2.9, tone, r=.7)
        p.box(-3.6, -2.3, 3.6, 2.3, None, edge=PAPER if tone != YEL else NIGHT, ew=.25, r=.5)
        word(p, text, 0, 0, 3.4, PAPER if tone != YEL else NIGHT)


def game(f, t, i, flip=0.):
    """Three people and a board. flip 0: just a game, 1: a test of skill."""
    lane(f)
    with f.world() as p:
        side = abs(math.cos(math.pi * flip))                                          # the board turns over
        text, tone = (('JUST A GAME', BLUE), ('TEST OF SKILL', RED))[flip > .5]
        with p.at(0, 33, 0, 1, sx=1):
            p.line([(-9, 4), (-9, 24)], NIGHT, .35)
            p.line([(9, 4), (9, 24)], NIGHT, .35)
            h = 4.6 * max(.06, side)
            p.box(-17.5, -h, 17.5, h, PAPER, r=.8 * side)
            p.box(-17.5, -h, 17.5, h, tone, r=.8 * side)
            with p.at(0, 0, 0, max(.05, side), sx=1):
                word(p, text if i > 5 else 'WORD GAME', 0, 0, 6.4, PAPER)
        for x, who, tag_, tone in ((-17.5, friend, 'FRIEND', RED), (17.5, stranger, 'STRANGER', GREEN)):
            who(p, x, -6, t, 23, arms=((48, 76), (-96, -80)), face=1 if x < 0 else -1)
            p.box(x - 7.5, -13.2, x + 7.5, -8.2, PAPER, r=.8)
            word(p, tag_, x, -10.7, 3.5, tone)
        k = math.sin(t * 5)
        guy(p, 0, -6, 25, BLUE, PLUM, PEACH, NIGHT, 1, ((mix(20, 32, k), 40), (mix(160, 148, k), 140)), bun=False)


def ruler(p, x, y0, y1, k=1., w=3.4, tone=YEL, step=1.):
    """A wooden ruler standing up between two heights."""
    if k <= 0:
        return
    y1 = mix(y0, y1, k)
    p.box(x - w / 2, y0, x + w / 2, y1, PAPER)
    p.box(x - w / 2, y0, x + w / 2, y1, tone, edge=NIGHT, ew=.3)
    for n in range(int((y1 - y0) / step)):
        y = y0 + n * step
        p.line([(x + w / 2, y), (x + w / 2 - (w * .55 if n % 5 == 0 else w * .3), y)], NIGHT, .22)


def draw(f):
    i, t, q = f.i, f.t, f.q
    if i in (0, 11):
        back = ss(f.since(11) / (f.total - q[11][0] - .2)) if i == 11 else 1
        z = HOME[2] + (.5 * f.since(0) if i == 0 else mix(1.6, 0, back))
        f.view(HOME[0], HOME[1], z)
        f.shake(8 * max(0, 1 - t / .35) if i == 0 else 0)
        opening(f, t if i == 0 else t - q[11][0], 1. if i == 0 else eo(cl((f.since(11) - .25) / .25)), sink=0 if i == 0 else mix(-8.8, 0, eo(cl((f.since(11) - .25) / .28))))
        press(f)
        title(f, 0, [('CONGRATS!', 'white'), ('(OUCH)', 'pink')], 278, 200)
        if i == 11:
            title(f, 11, [('CONGRATS!', 'white'), ('(OUCH)', 'pink')], 278, 200, delay=.45)
    elif i == 1:
        late = cue(q, 1)
        cx, cy, z = f.track([(1, (-5, 19, 17.6)), ((1, late - q[1][0] - .2), (-13, 15.5, 21.0))], .7)
        f.view(cx, cy, z)
        stadium(f, .5)
        with f.world() as p:
            podium(p, t, 1, 1, 1)
            friend(p, 1.5, 16.1, t)
            x, y = winner_up(t, 1.5, 16.1)
            badge(p, x + .2, y + 2.0, 1.75, 'NEW JOB', PINK)
            slip = ss((t - late) / .8)
            guy(p, -18, mix(-2.4, -9.0, slip) + .2 * math.sin(t * 7), 21, BLUE, PLUM, PEACH, NIGHT, 1, ((mix(50, 62, slip), mix(80, 24, slip)), (mix(66, 118, slip), mix(100, 156, slip))), step=.5 * math.sin(t * 10) * slip, bun=True)
        press(f)
        title(f, 1, [('SECOND PLACE', 'white')], 262, 180, delay=late - q[1][0] - .1)
    elif i in (2, 3):
        late = cue(q, i)
        if i == 2:
            cx, cy, z = f.track([(2, (-4, 20.5, 16.0)), ((2, late - q[2][0] - .1), (-11, 17.5, 19.5))], .8)
        else:
            cx, cy, z = f.track([(3, (-5, 20, 16.4)), ((3, late - q[3][0] - .45), (-8.5, 17.5, 22.5))], .7)
        f.view(cx, cy, z)
        hit = late + .42 if i == 3 else 1e9
        down = ss((t - (late - .05 if i == 3 else q[2][0] + .1)) / .25)
        go = cl((t - hit) / .22)
        f.shake(9 * max(0, 1 - (t - hit) / .3) if t > hit else 0)
        stadium(f, .6, sun=True, tint=SKY_ if i == 2 else (.25, 0, .2))
        with f.world() as p:
            pull = ss((t - late - .12) / .28) if i == 3 else 0
            podium(p, t, go, pull, down if i == 3 else .0)
            hop = .5 * abs(math.sin(t * 7))
            if i == 2:
                stranger(p, 1.5, 17 + hop, t)
            else:
                friend(p, 1.5, 17 - .9 * down + hop, t)
            x, y = winner_up(t, 1.5, 17 - (.9 * down if i == 3 else 0) + hop)
            cup(p, x + .2, y + .4, 1.5)
            you(p, -18, 10 - 12.4 * go * go, t, 'phone' if i == 2 else 'rest' if go == 0 else 'up', step=.55 * math.sin(t * 12) * (go > 0))
            if i == 2:
                for k in range(3):                                                     # solid: a tap with the foot
                    u = ((t - late) * 1.6 - k * .3)
                    if 0 < u < 1:
                        p.line([(-18 - 4 - 3 * u, 11 + u), (-18 - 5.6 - 3 * u, 11.6 + u)], NIGHT, .4, 1 - u)
                        p.line([(-18 + 4 + 3 * u, 11 + u), (-18 + 5.6 + 3 * u, 11.6 + u)], NIGHT, .4, 1 - u)
            else:
                u = (t - late - .1) / .5
                if 0 < u < 1:
                    p.disc(-12.5, 7.5, 2 + 5 * u, None, 1 - u, edge=PINK, ew=.7)
        press(f)
        if i == 2:
            title(f, 2, [('SOLID', 'white')], 330, 240, delay=late - q[2][0])
        else:
            title(f, 3, [('CLUNK', 'yellow')], 290, 230, delay=late - q[3][0] + .16)
    elif i == 4:
        late = cue(q, 4)
        a = q[4][0]
        f.view(*f.track([(4, (-5, 20.0, 15.8)), ((4, late - a), (-8, 19.0, 17.2))], .6))
        swap = ss((t - late + .28) / .22)
        go = cl((t - late - .22) / .22)
        f.shake(9 * max(0, 1 - (t - late - .22) / .3) if go > 0 else 0)
        stadium(f, .7)
        with f.world() as p:
            podium(p, t, go, ss((t - late) / .2), 1 if swap > .5 else .35)
            hop = .5 * abs(math.sin(t * 7))
            friend(p, 1.5, 16.6 + hop, t)
            x, y = winner_up(t, 1.5, 16.6 + hop)
            if swap < .5:
                badge(p, x + .2, y + 2.0, 1.75 * (1 - swap * 2) + .01, 'PIE CONTEST', BLUE, 4 * math.sin(t * 5))
            else:
                badge(p, x + .2, y + 2.0, 1.75, 'YOUR DREAM JOB', PINK, 4 * math.sin(t * 5), swap * 2 - 1)
            you(p, -18, 10 - 12.4 * go * go, t, 'clap' if swap < .5 else 'up', step=.55 * math.sin(t * 12) * (go > 0))
        press(f)
        title(f, 4, [('NO STING', 'white')], 330, 220, delay=.05) if swap < .5 else title(f, 4, [('STING', 'pink')], 330, 250, delay=late - a + .12)
    elif i in (5, 6, 7):
        flip = ss((t - q[7][0] + .1) / .45) if i == 7 else 0.
        f.view(*f.track([(5, (0, 7.6, 18.6)), (6, (0, 6.6, 19.8)), (7, (0, 7.6, 18.8)), ((7, .9), (0, 6.4, 20.2))], .8))
        game(f, t, i, flip)
        with f.world() as p:
            if i == 5:                                                               # cards leave both hands
                for k in range(6):
                    u = (t * .9 + k / 6) % 1
                    d = -1 if k % 2 else 1
                    card(p, d * mix(6, 15, u), 13.5 + 9 * u * (1 - u), '?', (BLUE, PINK)[k % 2], .8, d * 40 * u)
            else:
                late = cue(q, i)
                k = ss((t - late + .15) / .4) if i == 6 else 1
                x = mix(0, 1, ss((t - cue(q, 7) + .30) / .45)) if i == 7 else 0
                up = 7 * math.sin(math.pi * x)
                card(p, mix(-17.5, 17.5, x) * mix(.35, 1, k), 21.8 + up * .6, 'EASY', YEL, (.75 + .25 * k) * 1.5, 4 * math.sin(t * 4))
                card(p, mix(17.5, -17.5, x) * mix(.35, 1, k), 21.8 - up * .9, 'HARD', NIGHT, (.75 + .25 * k) * 1.5, -4 * math.sin(t * 4))
        press(f)
        if i == 7:
            title(f, 7, [('SWAPPED', 'pink')], 252, 180, delay=cue(q, 7) - q[7][0] + .2)
    elif i == 8:
        late = cue(q, 8)
        k = eo(cl((t - late + .05) / .5))
        f.view(*f.track([(8, (-8, 19, 16.4)), ((8, late - q[8][0] - .1), (-8, 21.0, 18.0))], .7))
        stadium(f, .3, tint=(0, .20, .15))
        with f.world() as p:
            podium(p, t, 0, 0, .5, numbers=0)
            friend(p, 1.5, 16.6, t, arms=((-50, 30), (-100, -96)))
            you(p, -19.5, 10, t, 'rest' if k < .5 else 'reach')
            ruler(p, -10.6, 10, 40, k, 4.4)
            if k > .6:
                a = ss((k - .6) / .4)
                for y in (31.4, 38):
                    p.line([(-17.5 if y < 35 else -8, y), (-8.4 if y < 35 else 0, y)], PINK, .55, a, dash=[1.2, .9])
                p.line([(-15.4, 32.6), (-15.4, 37)], PINK, 1.2, a)
                for y, d in ((38.2, -1), (31.4, 1)):
                    p.poly([(-15.4, y), (-17.2, y + 2.3 * d), (-13.6, y + 2.3 * d)], PINK, a)
        press(f)
        title(f, 8, [('YOUR RULER', 'yellow')], 300, 210, delay=late - q[8][0])
    elif i == 9:
        late = cue(q, 9)
        f.view(*f.track([(9, (4, 12, 17.0)), ((9, late - q[9][0] - .2), (-5, 12.5, 20.5))], .9))
        f.sky([(-60, (.16, 0, .3)), (60, (.0, 0, .3))])
        with f.world() as p:
            for n in range(5):                                                        # rings of distance, you in the middle
                p.disc(-8, 8, 58 - n * 11.5, [(0, .10, 0), (0, .2, 0), (.15, .1, 0), (.34, 0, 0), (.62, 0, .1)][n])
            p.box(-60, -60, 60, -4, NIGHT)
            for n, (x, s, d) in enumerate(((27, 8.2, .0), (21.5, 9.2, .3), (-30, 8.6, .6), (32, 9.2, .9))):
                stranger(p, x, 3.5 - n * .6, t, s, arms=((-70, -60), (-110, -104)), face=-1 if x > 0 else 1, step=.3 * math.sin(t * 4 + n))
            you(p, -15, -4, t, 'reach', 27)
            x = mix(18, .5, ss((t - q[9][0] + .1) / .9))
            friend(p, x, -4, t, 28.5, arms=((-60, -20), (-104, -98)), face=-1, step=.6 * math.sin(t * 8) * (x > .6))
            ruler(p, -7.4, -4, 27, ss((t - late + .35) / .45), 4.0)
            p.line([(-5.4, 23.6), (x - 2, 23.6)], PINK, .5, ss((t - late - .1) / .2), dash=[1.2, .9])
        press(f)
        title(f, 9, [('UP CLOSE', 'white')], 330, 220, delay=late - q[9][0] - .1)
    else:
        late = cue(q, 10)
        k = ss((t - late + .1) / .55)
        f.view(*f.track([(10, (-9, 16.5, 19.0)), ((10, late - q[10][0]), (-6, 20.0, 17.0))], .8))
        stadium(f, 1. * k, sx=-8, sy=24)
        with f.world() as p:
            podium(p, t, 1 - k, 1 - k, 1 - .7 * k, numbers=k > .5)
            y = mix(-5.0, 10, k)
            friend(p, mix(-3.0, 1.5, k), 16.4, t, arms=((mix(-62, 62, k), mix(-76, 100, k)), (mix(-80, -60, k), mix(-90, -20, k))), face=-1, lean=mix(22, -6, k))
            guy(p, mix(-16.0, -16.5, k), y, 21, BLUE, PLUM, PEACH, NIGHT, 1, ((mix(66, 42, k), mix(64, 30, k)), (mix(104, 120, k), mix(96, 80, k))), lean=mix(-8, -4, k), step=.5 * math.sin(t * 9) * (1 - k), bun=True)
            if k > .5:
                confetti(p, t, a=ss(k * 2 - 1), n=50, seed=8)
        press(f)
        bubble(f, 'JEALOUS', 300, 330, 'pink', f.k(10, .45, .15), -5)
        bubble(f, 'SO HAPPY', 720, 430, 'yellow', ss((t - late - .15) / .15), 4)


def bubble(f, text, x, y, tone, k, turn):
    """A word balloon on top of the print."""
    if k <= 0 or f.clean:
        return
    c, s = f.s.c, f.s
    c.save()
    c.translate(x, y)
    c.rotate(math.radians(turn))
    c.scale(.7 + .3 * eo(k), .7 + .3 * eo(k))
    w = s.width(text, 110) + 70
    ink = dict(pink=(1, .22, .55), yellow=(1, .87, .02))[tone]
    s.poly([(-w / 2 + 60, 60), (-w / 2 + 120, 60), (-w / 2 + 70, 130)], (.07, .08, .25), k)
    s.pill(-w / 2 - 7, -87, w + 14, 164, (.07, .08, .25), k, 40)
    s.pill(-w / 2, -80, w, 150, ink, k, 34)
    s.text(text, 0, 38, 110, (1, .99, .95) if tone == 'pink' else (.07, .08, .25), k, outline=0, shadow=False)
    c.restore()


def cover(f):
    f.t = .2
    f.view(-2.5, 17.5, 17.4, 1160)
    opening(f, .2, 1.)
    press(f)
    f.q = list(f.q)
    for text, y, tone, n in (('HAPPY', 408, (1, .99, .95), 245), ('FOR YOU?', 645, (1, .22, .55), 245)):
        n = min(n, n * 960 / f.s.width(text, n))
        f.s.text(text, 550, y + 10, n, (1, .87, .02), 1, outline=0, shadow=False)
        f.s.text(text, 540, y, n, tone, 1, outline=.11, shadow=False)


def sound(m):
    m.score('carnival', energy=.75)
    q, at = m.q, m.at
    claps = lambda a, n, gap=.17, g=.4: [m.fx(m.noise(.05) * np.exp(-np.arange(int(.05 * 48000)) / 48000 * 70) * .7, a + k * gap, g, -.4) for k in range(n)]
    fall = lambda t: (m.fx(m.clank(190), t, .7, -.4), m.fx(m.boom(1.6, 44), t + .05, .9), m.fx(m.whoosh(.45, 300, 2400, False), t + .02, .6, -.3))
    m.fx(m.crowd(3.), 0, .5)
    fall(.02)
    claps(.3, 10)
    for k in range(4):
        m.fx(m.bell(.9, (784, 988, 1175, 1568)[k]), .12 + k * .09, .22, .3)
    m.fx(m.groan(.8, 120, 80), cue(q, 1), .6, -.3)
    m.fx(m.crowd(1.4), at(2), .3)
    for k in range(2):
        m.fx(m.knock(140), cue(q, 2) + .05 + k * .22, .8, -.3)
    late = cue(q, 3)
    m.fx(m.knock(100), late - .05, .7)
    for k in range(5):
        m.fx(m.tick(1100 + 120 * k), late + .1 + k * .05, .4, -.2)
    m.fx(m.clank(310), late + .34, .8, -.3)
    fall(late + .42)
    late = cue(q, 4)
    m.fx(m.ping(79, .8), at(4) + .1, .35)
    claps(at(4) + .1, 5)
    m.fx(m.whoosh(.25, 500, 5000), late - .28, .5)
    fall(late + .22)
    for k in range(7):
        m.fx(m.rush(.08, 1800, 9000), at(5) + .15 + k * .22, .5, (-1) ** k * .5)
    m.fx(m.ping(76, 1.), cue(q, 6) - .05, .4, -.5)
    m.fx(m.knock(90), cue(q, 6) + .05, .7, .5)
    m.fx(m.whoosh(.45, 300, 3800), at(7) - .1, .7)
    m.fx(m.boom(1.2, 52), at(7) + .3, .6)
    m.fx(m.whoosh(.45, 600, 5000), cue(q, 7) - .3, .6, .3)
    m.fx(m.ping(76, 1.), cue(q, 7) + .18, .4, .5)
    m.fx(m.boom(1.6, 40), cue(q, 7) + .2, .8, -.4)
    late = cue(q, 8)
    for k in range(12):
        m.fx(m.tick(900 + 70 * k), late - .05 + k * .038, .35)
    m.fx(m.knock(120), late + .42, .8)
    m.fx(m.ping(70, 1.), late + .5, .35)
    for k in range(5):
        m.fx(m.knock(170), at(9) + .05 + k * .17, .3, .6 - .2 * k)
    m.fx(m.whoosh(.4, 400, 3000), cue(q, 9) - .35, .5)
    m.fx(m.ping(67, .7), at(10) + .5, .4, -.4)
    late = cue(q, 10)
    m.fx(m.whoosh(.6, 300, 4200), late - .1, .6)
    m.fx(m.clank(260), late + .42, .5, -.3)
    for k in range(5):
        m.fx(m.bell(1., (784, 988, 1175, 1319, 1568)[k]), late + .2 + k * .08, .24, k * .2 - .4)
    m.fx(m.crowd(2.), late + .1, .45)
    claps(at(11), 7, .15, .45)
