"""A head cut open: inside is a slot machine, and somebody else holds the lever. Units: the head is 100 high, chin at y = 0, facing right."""
import functools
import math

import numpy as np

from studio.cut import GOLD, RED, SKY, WHITE, Art, cl, eo, mix, ss
from studio.mind import BLOOD, ICE, curve, flake, glove, head, heart, mix_hex

ID = 'slot-machine'
TOPIC = 'Intermittent reinforcement'
KIND = 'why you do this'
OBJECT = 'a slot machine inside a head'
TITLE = "Why You Can't Leave Someone Who Hurts You"
ABOUT = ('Cold, cold, cold, and then suddenly kind. Unpredictable rewards hold on harder than constant ones. This is what psychologists call '
         'intermittent reinforcement, and why leaving can feel impossible. The machine in the head is a picture, not anatomy.')
TAGS = ['Dark Psychology', 'Trauma Bond', 'Manipulation', 'Toxic Relationships', 'Psychology Facts']
SOURCES = [
    ('More than 10,000 responses in extinction after an intermittent schedule, nothing of the sort after continuous reinforcement (B. F. Skinner, 1953)', 'https://www.bfskinner.org/wp-content/uploads/2014/02/ScienceHumanBehavior.pdf'),
    ('75 women who had recently left abusive relationships; intermittency of abuse among the strongest predictors of attachment', 'https://www.ojp.gov/ncjrs/virtual-library/abstracts/emotional-attachments-abusive-relationships-test-traumatic-bonding'),
    ('Attachment measured right after separation and again after six months', 'https://www.proquest.com/scholarly-journals/emotional-attachments-abusive-relationships-test/docview/208562870/se-2'),
]
LINES = [
    ('Some people run your brain|like a *slot machine.*', None, .26),
    ('*Cold.*|*Cold.*|*Cold.*', 'Cold. Cold. Cold.', .22),
    ('Then, out of nowhere... *love.*', None, .34),
    ('B. F. Skinner saw this|in *pigeons.*', None, .24),
    ('Food *every* time?|When it stopped, they soon *quit.*', None, .26),
    ('Food only *sometimes?*|One pecked *ten thousand* more times.', None, .16),
    ('For *nothing.*', None, .34),
    ('Now, people. *Seventy-five women*|who had left abusive partners.', None, .24),
    ('The more *hot and cold* it was,|the stronger the pull. *Six months later.*', None, .30),
    ("That's not *weakness.*|That's the *machine.*", None, .28),
    ("So don't count the *good* days.|Count *all* of them.", None, .30),
    ('Because...', None, .08),
]


X = (-25.5, -5.5, 14.5)                                                    # centres of the three reels
Y0, Y1 = 50.5, 72.5


def machine(p, t, reels, glow=0., cold=0.):
    """reels: for each of the three, (turn, symbol at rest or None while spinning)."""
    warm = p.shade(0, 88, 0, 40, [(0, '#c21f3a'), (.5, '#8e1230'), (1, '#4d0a22')])
    p.box(-37.5, 41.5, 26.5, 78, warm, edge='#f0b43c', ew=1.0, r=4)
    arch = [(-31, 77)] + [(-5.5 + 25.5 * math.cos(u), 77.5 + 13.5 * math.sin(u)) for u in np.linspace(math.pi, 0, 30)] + [(20, 77)]
    p.poly(arch, p.shade(0, 91, 0, 77, [(0, '#e23350'), (1, '#8e1230')]), edge='#f0b43c', ew=1.0)
    for k in range(13):                                                    # chasing bulbs
        u = math.pi * (k + .5) / 13
        on = (int(t * 9) + k) % 3 == 0 or glow > .5 and int(t * 14 + k) % 2 == 0
        x, y = -5.5 + 23 * math.cos(u), 77.5 + 11.2 * math.sin(u)
        if on:
            p.lamp(x, y, 4.2, (1, .8, .35), .55)
        p.disc(x, y, 1.05, '#fff0b8' if on else '#a0702a')
    p.box(-35.2, 48.2, 24.2, 74.8, '#1b0711', edge='#f0b43c', ew=.7, r=2)
    for n, (x, (turn, rest)) in enumerate(zip(X, reels)):
        q = [(x - 9.1, Y0), (x + 9.1, Y0), (x + 9.1, Y1), (x - 9.1, Y1)]
        p.poly(q, p.shade(0, Y1, 0, Y0, [(0, '#8c7a66'), (.25, '#f6ead6'), (.5, '#fffaf0'), (.75, '#f6ead6'), (1, '#8c7a66')]))
        with p.clip(q):
            step = 14.5
            if rest is None:                                               # a blur of symbols
                for k in range(-2, 3):
                    y = 61.5 + (k + turn % 1) * step
                    s = (k - math.floor(turn)) % 3
                    for d, a in ((-3, .25), (0, .5), (3, .25)):
                        heart(p, x, y + d, 6, a=a) if s == 0 else flake(p, x, y + d, 6, '#3a9fe0', a)
            else:
                drop = turn * step                                         # settles from above with a small bounce
                for k, s in ((0, rest), (1, 1 - rest), (-1, 1 - rest)):
                    y = 61.5 + k * step + drop
                    heart(p, x, y, 7.2, edge='#7a0f22') if s else flake(p, x, y, 6.8, '#1f86d0')
        p.poly(q, None, edge='#5a3010', ew=.6)
        if rest is not None and turn == 0:
            p.poly(q, None, edge='#ffd24a' if rest else ICE, ew=1.3)
    p.box(-20, 43.2, 9, 46.4, '#12040b', edge='#f0b43c', ew=.5, r=1.2)      # tray
    if cold > 0:
        p.box(-37.5, 41.5, 26.5, 91, '#2f8fe0', .22 * cold, r=4)
    if glow > 0:
        p.lamp(-5.5, 62, 62, (1, .72, .30), .50 * glow)


def lever(p, k, hand=True):
    """k: 0 up, 1 pulled down."""
    p.box(-57, 57, -47, 69, '#b98a2c', edge='#5a3a0c', ew=.7, r=2)
    u = math.radians(mix(108, 196, k))
    x, y = -53 + 33 * math.cos(u), 63 + 33 * math.sin(u)
    p.line([(-53, 63), (x, y)], '#4a4654', 4.4)
    p.line([(-53, 63), (x, y)], '#d9d6e2', 2.6)
    p.disc(-53, 63, 3.6, '#f0b43c', edge='#5a3a0c', ew=.7)
    p.disc(x, y, 6.6, '#e0263c', edge='#5a0a18', ew=.7)
    p.disc(x - 2, y + 2.4, 1.7, '#ffb0b8', .8)
    if hand:
        glove(p, x, y, mix(-38, 14, k))


def room(f, a, b='#07040d', glow=(0, 60), tone='#7a2350', k=.5):
    f.sky([(f.cy - 170, b), (f.cy - 20, a), (f.cy + 70, a), (f.cy + 190, b)])
    with f.world() as p:
        p.lamp(*glow, 130, tone, k)


def pull(t, t0, down=.16, hold=.10, up=.30):
    u = t - t0
    return ss(u / down) if u < down + hold else 1 - ss((u - down - hold) / up)


def reel(t, stop, rest, n=0):
    if t < stop:
        return (t * 7.5 + n * .37, None)
    u = t - stop
    return (max(0., .32 * (1 - u / .16)) if u < .16 else 0, rest)


def slots(f, reels, k, glow=0., cold=0., eye=0., hand=True):
    with f.world() as p:
        if glow > 0:
            p.lamp(0, 60, 135, (1, .62, .25), .45 * glow)
    f.art(head())
    with f.world() as p:
        machine(p, f.t, reels, glow, cold)
        if eye > 0:                                                        # the eye opens on a win
            p.poly(curve([(36.4, 55.6), (39.4, 55.6 + 2.5 * eye), (42.6, 55.8), (39.4, 54.2)], 8), '#fff4e2', edge='#170e26', ew=.8)
            p.disc(40.8, 56, 1.3 * eye, '#170e26')
            p.lamp(40, 56, 9, (1, .85, .5), .6 * eye)
        else:
            p.line(curve([(35.8, 56.4), (39, 54.6), (42.8, 55.4)], 6, False), '#170e26', 1.4)
        lever(p, k, hand)


# --- the pigeon box, units are inches ---------------------------------------------
@functools.lru_cache(None)
def box():
    def paint(p):
        p.box(-9, -1.2, 8.6, 14.4, '#59606f', edge='#20242e', ew=.25)
        p.box(-8.2, -.2, 7.8, 13.6, p.shade(0, 14, 0, 0, [(0, '#c9b98f'), (1, '#8f7d58')]))
        for y in np.arange(1.6, 13.4, 1.9):
            p.line([(-8.2, y), (7.8, y)], '#7f6e4c', .05, .6)
        p.box(-8.2, -.2, 7.8, .35, '#6b6f7a')
        for x in np.arange(-8, 7.8, .55):
            p.line([(x, .35), (x, -.2)], '#3c404a', .08)
        p.box(8.6, -1.2, 15.4, 14.4, '#2c313d', edge='#14171e', ew=.25)      # the works behind the wall
        p.box(9.2, 9.4, 14.8, 13.8, '#efe6d0', edge='#14171e', ew=.15)        # paper of the recorder
        for x in np.arange(9.6, 14.8, .7):
            p.line([(x, 9.4), (x, 13.8)], '#b9c4d6', .03)
        for x, y, r in ((10.4, 6.6, 1.3), (12.7, 7.2, 1.0), (13.9, 5.3, .8), (11.7, 4.5, .95)):
            p.disc(x, y, r, '#8b93a6', edge='#14171e', ew=.12)
            p.disc(x, y, r * .35, '#2c313d')
            for t in np.linspace(0, 2 * math.pi, 10, endpoint=False):
                p.line([(x + r * .92 * math.cos(t), y + r * .92 * math.sin(t)), (x + r * 1.16 * math.cos(t), y + r * 1.16 * math.sin(t))], '#8b93a6', .22)
        p.poly([(9.6, 3.0), (13.2, 3.0), (12.0, 1.0), (10.2, 1.0)], '#a8742c', edge='#14171e', ew=.12)       # grain hopper
        p.poly([(10.2, 1.0), (12.0, 1.0), (8.6, .4), (7.9, .4), (7.9, 1.0)], '#7d5520')
        p.disc(7.75, 8.4, .95, '#2c313d', edge='#14171e', ew=.12, squash=1)
        p.box(7.2, .5, 7.9, 2.6, '#1b1e26', edge='#14171e', ew=.1)
    return Art(-10, -2, 16.5, 15.4, 62, paint, grain=.03)


def pigeon(p, x, y, s=1., nod=0., face=1, step=0.):
    """nod 0 looking, 1 beak on the key."""
    with p.at(x, y, 0, s, sx=s * face):
        for k in (-1, 1):
            p.line([(-.3 + .3 * k, 1.6), (-.2 + (.5 + step) * k * .6, .55), (.3 + (.5 + step) * k * .6, .4)], '#d0604a', .20)
        body = curve([(-4.6, 2.9), (-2.8, 4.0), (-.4, 4.9), (1.6, 5.0), (2.5, 3.9), (2.0, 2.4), (.4, 1.4), (-1.8, 1.5)], 10)
        p.poly([(-2.6, 3.6), (-6.6, 1.9), (-6.3, 1.2), (-2.4, 1.9)], '#6d7788')
        p.line([(-5.7, 2.0), (-5.9, 1.4)], '#2f3542', .5)
        hx, hy = mix(2.5, 4.35, nod), mix(7.7, 7.45, nod)
        neck = curve([(.6, 4.6), (hx - .95, hy - .3), (hx, hy + .3), (hx + .75, hy - .6), (2.65, 4.2), (1.9, 3.3)], 8)
        p.poly(neck, p.shade(0, 8, 0, 3.4, [(0, '#8792a6'), (.45, '#3f8f7a'), (.75, '#8a5a9a'), (1, '#8792a6')]))
        p.poly(body, p.shade(0, 5, 0, 1.4, [(0, '#a4afc0'), (1, '#75809a')]))
        p.poly(curve([(1.2, 4.2), (-.8, 4.5), (-3.0, 3.6), (-5.0, 2.5), (-2.6, 2.1), (.2, 2.5)], 8), '#8c97ab', edge='#5d6779', ew=.08)
        for u in (0, .9):
            p.line([(-.6 - u * 1.4, 4.1 - u * .35), (-1.2 - u * 1.4, 2.4)], '#3b4250', .34)
        p.disc(hx, hy, .98, '#8792a6')
        p.poly([(hx + .8, hy + .22), (hx + 2.15, hy - .28), (hx + .8, hy - .36)], '#d9c9a8', edge='#4a4238', ew=.07)
        p.disc(hx + .78, hy + .22, .22, '#f3efe6')
        p.disc(hx + .3, hy + .22, .30, '#f08a24')
        p.disc(hx + .3, hy + .22, .14, '#120c0a')


@functools.lru_cache(None)
def wall():
    """The rest of the laboratory: more boxes on shelves."""
    def paint(p):
        for row in range(-1, 3):
            y = -9.5 + row * 12.4
            p.box(-40, y - 1.1, 44, y - .3, '#2b2436')
            for k in range(6):
                x = -36 + k * 13.4 + (row % 2) * 4
                p.box(x, y - .3, x + 10.4, y + 8.4, '#221d30', edge='#3c3450', ew=.2, r=.4)
                p.box(x + .8, y + .6, x + 7.0, y + 7.4, p.shade(0, y + 7, 0, y, [(0, '#5a4a38'), (1, '#372c2c')]))
                p.disc(x + 8.7, y + 5.4, .5, '#ffb03a')
                p.lamp(x + 8.7, y + 5.4, 2.4, (1, .6, .2), .35)
                pigeon(p, x + 3.4, y + .5, .62, (k + row) % 2 * .6, face=1 if (k * 7 + row) % 3 else -1)
    return Art(-40, -24, 44, 30, 26, paint, grain=.02)


def lab(f):
    f.sky([(-30, '#06050c'), (4, '#15132a'), (12, '#1d1a34'), (40, '#06050c')])
    f.art(wall(), a=.55, tone=(.62, .62, .85))
    f.veil('#0a0716', .35)
    with f.world() as p:
        p.lamp(3, 6, 24, (1, .80, .5), .34)
    f.art(box())


def record(p, level, wiggle):
    """The pen of the cumulative recorder: the line climbs with every peck."""
    pts = [(9.3 + 5.2 * u, 9.7 + min(3.8, level * u ** 1.02 * 3.8) + wiggle * .05 * math.sin(u * 60)) for u in np.linspace(0, 1, 40)]
    p.line(pts, '#c01f33', .16)
    p.disc(*pts[-1], .2, '#14171e')


def woman(p, x, y, h, skin, dress, lean=0., step=0.):
    with p.at(x, y, lean, h):
        for k in (-1, 1):
            p.line([(.05 * k, .34), (.055 * k + .05 * step * k, .02)], skin, .055)
        p.poly([(-.055, .80), (.055, .80), (.10, .60), (.19, .30), (-.19, .30), (-.10, .60)], dress)
        for k in (-1, 1):
            p.line([(.06 * k, .77), (.13 * k, .60), (.12 * k, .46)], skin, .042)
        p.disc(0, .905, .105, '#1c1230')                       # hair
        p.box(-.105, .80, .105, .91, '#1c1230', r=.03)
        p.disc(0, .89, .068, skin)


def women(f, k=0., pull_=0.):
    """75 plain figures; `pull_` stretches a cord from each back to the hand."""
    r = np.random.default_rng(8)
    hx, hy = -31, 62
    with f.world() as p:
        for row in range(5):
            y = -row * 16.4
            p.disc(3, y, 62, '#120a22', .5, squash=.05)
            for c in range(15):
                a, b, j = r.random(), r.random(), r.normal()
                x = -48.6 + c * 6.9 + (row % 2) * 1.6 + j * .3
                on = cl((k * 1.5 - (c / 15 * .6 + row * .08 + .1 * a)) / .16)
                if on <= 0:
                    continue
                strong = b > .45
                u = pull_ * strong
                if pull_ > 0:
                    w = (.42 + .22 * math.sin(f.t * 9 + b * 20)) if strong else .09
                    q = [(mix(x, hx, v), mix(y + 10.8, hy, v) - 9 * v * (1 - v) * (1.5 - strong)) for v in np.linspace(0, eo(pull_), 14)]
                    p.line(q, '#ff3b52' if strong else '#8f86a8', w, .9 if strong else .5)
                woman(p, x, y + 5 * (1 - on) ** 2, 13.6 * (.7 + .3 * on), mix_hex('#cdb7da', '#ffe3d8', u), mix_hex('#6f56a0', '#e0263c', u) if strong else '#4f4478',
                      lean=9 * u + 1.5 * u * math.sin(f.t * 9 + a * 9), step=math.sin(f.t * 6 + a * 9) * (1 - pull_) * .8)


GOOD = (4, 13, 24)


def calendar(f, few, all_):
    with f.world() as p:
        p.box(-36, 41, 25, 90, '#f4ead6', edge='#5a3010', ew=.8, r=2.5)
        p.box(-36, 82.5, 25, 90, '#b3152c', r=2.5)
        for k in range(5):
            p.disc(-30 + k * 12.2, 90, 1.5, '#d9d6e2', edge='#4a4654', ew=.4)
        for n in range(30):
            x, y = -31.6 + (n % 6) * 10.5, 77.5 - (n // 6) * 8.0
            good = n in GOOD
            on = few if good else cl(all_ * 34 - n)
            p.box(x - 4.4, y - 3.5, x + 4.4, y + 3.5, '#e2d3b8', r=1)
            if on > 0 and good:
                p.box(x - 4.4, y - 3.5, x + 4.4, y + 3.5, '#ffd24a', on, r=1)
                heart(p, x, y, 3.0 * (.6 + .4 * on), a=on)
            elif on > 0:
                p.box(x - 4.4, y - 3.5, x + 4.4, y + 3.5, '#2f7fc4', on, r=1)
                flake(p, x, y, 2.9, '#dff3ff', on)


def draw(f):
    i = f.i
    if i <= 2 or i == 11:
        a = f.q[1][0]
        n = (f.q[1][1] - a) / 3
        stop = [a + .10 + n * k for k in range(3)]
        love = f.q[2][1] - .42
        t = f.t
        if i == 11:
            f.view(-17, 51, 6.75)
            room(f, '#2a1030')
            slots(f, [(t * 7.5 + n_ * .37, None) for n_ in range(3)], 0)
        else:
            cx, cy, z = f.track([(0, (-17, 51, 6.75)), ((1, -.45), (-7, 61, 12.4)), ((2, .15), (-9, 59, 10.0)), ((2, .9), (-15, 53, 7.5))], .6)
            f.view(cx, cy, z + (.25 * cl(t / 2) if i == 0 else 0))
            win = ss((t - love) / .18) if i == 2 else 0
            cold = ss((t - stop[0]) / .2) * (1 - ss(f.since(2) / .3))
            room(f, '#2a1030' if cold < .5 else '#12223e', tone='#7a2350' if cold < .5 else '#1f5f9a', k=.5 + .4 * win)
            f.shake(9 * max(0, 1 - (t - love) / .5) if win else 0)
            if i < 2:
                reels = [reel(t, s, 0, m) for m, s in enumerate(stop)]
                k = max(pull(t, .20), pull(t, 1.55))
            else:
                go = f.q[2][0] + .10
                reels = [reel(t, s, 0, m) for m, s in enumerate(stop)] if t < go else [reel(t, love - .24 + .12 * m, 1, m) for m in range(3)]
                k = pull(t, go - .12)
            slots(f, reels, k, win, cold, eye=win)
            if cold > 0:
                f.rain(70, 16, .42, ICE, f.cy + 90, f.cy - 90, f.cx - 80, f.cx + 80, .55 * cold, seed=4, slant=.1)
            if win:
                for s in range(3):
                    f.burst(-5, 92, love + s * .2, 26, 95, '#ffd24a', 1.05, 1.6, seed=s + 5, gravity=130)
        f.bloom(.8, 165)
        if i in (0, 11):
            f.big(0, 'WHY YOU', 330, 190, WHITE, delay=-.3)
            f.big(0, "CAN'T LEAVE", 520, 210, RED, delay=-.3)
    elif i in (3, 4, 5, 6):
        t, z = f.t, f.track([(3, (40,)), (4, (43.5,)), (5, (52,)), (6, (76,))], 1.0)[0]
        f.view(mix(3.2, 4.4, cl((z - 43) / 33)), mix(6.6, 7.3, cl((z - 43) / 33)), z + .8 * f.since(i))
        lab(f)
        quit_ = f.k(4, 1.55, .5) if i == 4 else 0
        rate = {3: 2.2, 4: 3.0, 5: 5.2, 6: 5.2}[i]
        beat = (t * rate) % 1
        nod = max(0, 1 - abs(beat - .5) / .28)
        hungry = i >= 5
        if quit_ > 0:
            nod = 0
        with f.world() as p:
            lit = i < 4 or i == 4 and quit_ == 0 or hungry
            p.disc(7.75, 8.4, .62, '#ffb03a' if lit else '#5a4a34')
            if lit:
                p.lamp(7.75, 8.4, 3.4, (1, .7, .25), .55 + .4 * nod)
            fed = i in (3, 4) and quit_ == 0
            if fed:
                for k in range(3):
                    u = (t * rate / 1 + k * .33) % 1
                    p.disc(7.0 - .9 * u + .2 * k, mix(1.9, .55, u), .17, '#ffd24a')
                p.lamp(7.3, 1.4, 2.6, (1, .8, .3), .6)
            pigeon(p, mix(1.35, -3.8, quit_), .1, 1., nod, face=1 if quit_ < .4 else -1, step=.6 * math.sin(t * 9) * (quit_ > 0))
            level = f.k(3, 0, 2.5) * .35 if i == 3 else .35 + .2 * f.k(4, 0, 1.5) if i == 4 else mix(.15, 1, f.k(5, .1, 3.2))
            record(p, level, 0)
        if i == 6:
            f.veil('#05030a', .30 * f.k(6, 0, .5))
        f.bloom(.6, 172)
        if i == 3:
            f.big(3, 'THE PIGEON BOX', 470, 140, WHITE, delay=0)
        elif i == 4:
            f.big(4, 'FOOD EVERY TIME' if quit_ == 0 else 'GAVE UP', 470, 150, GOLD if quit_ == 0 else SKY, delay=0)
        else:
            go = f.q[5][0] + .55 * (f.q[5][1] - f.q[5][0]) - .5
            n = int(10000 * eo(cl((t - go) / 1.5)))
            if t > go:
                f.hud('PECKS AFTER THE FOOD STOPPED', f'{n:,}' + ('+' if n >= 10000 else ''), colour=RED if i == 6 else GOLD)
            if i == 6:
                f.big(6, 'NO FOOD', 580, 170, RED, delay=.05)
    elif i in (7, 8):
        g = f.k(8, .1, 1.0)
        f.view(0, mix(-28, -22, g), mix(9.7, 8.7, g))
        f.sky([(-150, '#07040d'), (-40, '#1d1030'), (40, '#2c1540'), (140, '#07040d')])
        with f.world() as p:
            p.lamp(0, -20, 90, '#5a3a8a', .35)
            if g > 0:
                p.lamp(-31, 62, 60 * g, '#c01f33', .5)
        women(f, k=.42 + .6 * ss(f.since(7) / 1.3) if i == 7 else 1.05, pull_=g)
        if g > 0:
            with f.world() as p:
                glove(p, -31, mix(110, 62, eo(g)), -62, 1.35)
        f.bloom(.7, 168)
        if i == 7:
            f.big(7, f'{int(75 * eo(cl((f.since(7) + .3) / .75)))} WOMEN', 440, 190, WHITE, delay=-.05)
        half = f.q[8][0] + .72 * (f.q[8][1] - f.q[8][0]) - f.q[8][0]
        if i == 8:
            k = ss(f.since(8, half - .3) / .2)
            f.s.text('6 MONTHS', 735, 300, 150 * (1.2 - .2 * k), WHITE, k, fit=560)
            f.s.text('LATER', 735, 440, 150 * (1.2 - .2 * k), RED, k, fit=560)
    elif i == 9:
        cx, cy, z = f.track([(9, (-14, 40, 6.3)), ((9, .9), (-7, 60, 10.6))], .8)
        f.view(cx, cy, z)
        room(f, '#2a1030')
        k = f.k(9, .9, .4)
        slots(f, [(f.t * 3.5 + m * .37, None) for m in range(3)], 0, hand=True)
        f.bloom(.8, 165)
        f.big(9, 'NOT WEAKNESS', 400, 160, WHITE, delay=.0) if k < .5 else f.big(9, 'A MACHINE', 400, 180, RED, delay=.95)
    else:
        half = (f.q[10][1] - f.q[10][0]) * .56
        f.view(-6, mix(56, 60, f.k(10, 0, 1.5)), mix(8.6, 9.6, f.k(10, 0, 2.5)))
        room(f, '#20183a', tone='#3a4a9a')
        f.art(head())
        calendar(f, f.k(10, .25, .4), f.k(10, half, 1.0))
        with f.world() as p:
            p.line(curve([(35.8, 56.4), (39, 54.6), (42.8, 55.4)], 6, False), '#170e26', 1.4)
        f.bloom(.5, 185)
        if f.since(10) < half:
            f.big(10, '3 GOOD DAYS', 390, 160, GOLD, delay=.3)
        else:
            f.big(10, '27 COLD ONES', 390, 160, SKY, delay=half + .35)


def cover(f):
    f.view(-15, 47, 7.0, 1205)
    room(f, '#3a1238', k=.75)
    slots(f, [(0, 0), (0, 0), (0, 1)], .12, .35, 0, 1)
    f.bloom(.8, 165)
    f.s.text('WHY YOU', 540, 385, 235, WHITE, outline=.07, fit=1000)
    f.s.text("CAN'T LEAVE", 540, 615, 250, RED, outline=.07, fit=1010)


def sound(m):
    m.score('night')
    m.fx(m.boom(2), 0, .7)
    for t0 in (.20, 1.55, m.at(2) - .02):
        m.fx(m.clank(210), t0 + .12, .7, -.5)
        m.fx(m.whoosh(.4, 300, 2500, False), t0, .4, -.5)
    for k in range(int((m.at(1) + .1) * 14)):
        m.fx(m.tick(1500), k / 14, .16)
    n = (m.q[1][1] - m.q[1][0]) / 3
    for k in range(3):
        m.fx(m.knock(120 - 14 * k), m.at(1) + .10 + n * k, .9, k * .5 - .5)
        m.fx(m.ping(86 - 3 * k, 1.0), m.at(1) + .12 + n * k, .22, k * .5 - .5)
    love = m.q[2][1] - .42
    for k in range(10):
        m.fx(m.tick(1700), m.at(2) + .1 + k * .07, .2)
    m.fx(m.boom(2.2, 40), love, .9)
    for k in range(14):
        m.fx(m.bell(1.0, 988 if k % 2 else 1318), love + k * .085, .30, (-1) ** k * .5)
    m.fx(m.whoosh(.7), m.at(3) - .15, .5)
    for k in range(5):
        m.fx(m.knock(420), m.at(3) + .25 + k / 2.2, .35, .5)
    for k in range(4):
        m.fx(m.knock(420), m.at(4) + .2 + k / 3, .4, .5)
        m.fx(m.ping(79, .5), m.at(4) + .27 + k / 3, .22, .5)
    m.fx(m.whoosh(.8, 200, 2000, False), m.at(4) + 1.5, .5)
    end = m.q[6][1]
    for k in range(int((end - m.at(5)) * 5.2)):
        m.fx(m.knock(430), m.at(5) + .1 + k / 5.2, .34, .5)
    m.fx(m.boom(2.2, 36), m.at(6) + .05, .9)
    m.fx(m.rush(1.8, 200, 900), m.at(7), .3)
    m.fx(m.groan(2.2, 80, 60), m.at(8) + .2, .8)
    m.fx(m.heart(), m.at(8) + 1.6, .9)
    m.fx(m.heart(), m.at(9) - .1, .8)
    m.fx(m.clank(160), m.at(9) + .95, .9)
    m.fx(m.boom(2, 40), m.at(9) + .95, .8)
    for k in range(3):
        m.fx(m.ping(76 + 4 * k, 1.2), m.at(10) + .25 + k * .1, .35)
    half = (m.q[10][1] - m.q[10][0]) * .56
    for k in range(27):
        m.fx(m.tick(1300 + 20 * k), m.at(10) + half + k * .036, .24)
    m.fx(m.whoosh(.6, 300, 4000), m.at(11) - .1, .5)
