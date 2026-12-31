"""A shadow theatre: a room that stands on a single pivot. When everybody in it agrees, the floor tilts, and you slide towards the wrong answer.

Units: the room is 128 wide, its floor is y = 0, the pivot is at (0, -5). Everything is black paper in front of a glowing screen.
The seven others hang on puppet rods. You are the only one without a rod, and the only one with a colour.
"""
import functools
import math

import numpy as np

from studio.cut import C, Art, cl, col, eo, mix, ss
from studio.mind import curve, mix_hex

ID = 'room-that-tilts'
TOPIC = 'Conformity: the line test of Solomon Asch and the single ally'
KIND = 'is it you'
OBJECT = 'a room that tilts toward the crowd'
TITLE = "Why You'd Say the Wrong Answer Out Loud"
ABOUT = ('Solomon Asch asked 123 American college students, one at a time, to compare lines in a group of actors who agreed on a wrong answer. The students went along in 36.8 percent of the '
         'trick rounds, about a quarter never did, and one honest partner cut the pressure to a fourth. A 2023 study in Switzerland with 202 people found 33 percent. '
         'So most answers stayed right, even under pressure. The tilting room is a picture.')
TAGS = ['Dark Psychology', 'Asch Experiment', 'Conformity', 'Peer Pressure', 'Psychology Facts']
SOURCES = [
    ('123 students, 12 trick rounds of 18, 36.8 percent wrong, under 1 percent without a group, about a quarter fully independent, one partner cuts the pressure to one fourth (Asch, 1955)', 'https://shortcutstv.com/wp-content/uploads/2016/04/aschtest.pdf'),
    ('Repeated in Switzerland with 202 people: 33 percent errors in the line test (Franzen and Mader, 2023)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10686423/'),
    ('Some of those who yielded thought they were wrong, others did not want to spoil the results (Asch, 1955)', 'https://shortcutstv.com/wp-content/uploads/2016/04/aschtest.pdf'),
]
LINES = [
    ("*Seven* people are wrong,|and you're about to *agree.*", None, .28),
    ('The test is easy. Which line|is as long as *this* one?', None, .26),
    ('The *middle* one.|A child could see it.', None, .28),
    ('Then the first man says: *the short one.*|So does the second. And the third.', None, .30),
    ("They were *told* to say it.|You're the only one who wasn't.", None, .32),
    ('And now the floor|starts to *tilt.*', None, .36),
    ('In the fifties, *123* students|sat in that chair.', 'In the fifties, a hundred and twenty-three students sat in that chair.', .24),
    ('On the trick rounds, they gave in|*37 percent* of the time.', 'On the trick rounds, they gave in thirty-seven percent of the time.', .28),
    ('With no group around,|almost nobody gets it *wrong.*', None, .28),
    ('A Swiss team tried it again.|Published in 2023: *33 percent.*', 'A Swiss team tried it again. Published in twenty twenty-three: thirty-three percent.', .30),
    ('But about *one in four*|never gave in. Not once.', None, .30),
    ('Now add one person|who sees what *you* see.', None, .34),
    ('The pressure drops|to a *fourth.*', None, .32),
    ('So when a room looks wrong to you,|say it *early.* Someone else is sliding.', None, .32),
    ('Somebody has to go first.|Because right now...', None, .08),
]
BLACK, SOOT, LIME, GLOW, MOSS, FERN, YOU, EMBER = '#11140b', '#232a14', '#d2f53a', '#fbffe0', '#6d9410', '#a9d41f', '#ff4632', '#ff9a3c'
PIVOT, TOP = (0, -5), 69


def cue(q, i, n=1):
    w = [len(p.replace('*', '')) + 3 for p in LINES[i][0].split('|')]
    return q[i][0] + (q[i][1] - q[i][0]) * sum(w[:n]) / sum(w)


def word(p, text, x, y, size, colour=BLACK, a=1., turn=0., fit=None):
    if not text or a <= 0:
        return
    c = p.c
    c.save()
    c.translate(x, y)
    c.rotate(math.radians(turn))
    c.select_font_face('Anton', C.FONT_SLANT_NORMAL, C.FONT_WEIGHT_NORMAL)
    c.scale(1, -1)
    c.set_font_size(size)
    w = c.text_extents(text)[4]
    if fit and w > fit:
        c.set_font_size(size * fit / w)
        w = fit
    c.move_to(-w / 2, 0)
    c.set_source_rgba(*col(colour, a))
    c.show_text(text)
    c.restore()


def stencil(f, i, text, y=320, size=190, delay=.05, end=None, still=False, turn=None, warm=False):
    """A strip of black paper with the letters cut out, so that the light of the screen comes through. It hangs at the angle of the room."""
    if f.clean and not still:
        return
    t0 = f.q[i][0] + delay
    t1 = end if end else f.q[i + 1][0] - .06 if i + 1 < len(f.q) else f.total + 1
    if not still and not t0 <= f.t < t1:
        return
    s, c = f.s, f.s.c
    size = min(size, size * 860 / s.width(text, size))
    w = s.width(text, size)
    u = 9 if t0 < .1 or still else (f.t - t0) / .26
    turn = (1.2 * math.sin(f.t * 1.3)) if turn is None else turn
    c.save()
    c.translate(540, y - size * .40 - 700 * (1 - eo(min(1, u))))
    c.rotate(-math.radians(turn + (5 * math.exp(-u) * math.sin(u * 5) if u < 8 else 0)))
    r = np.random.default_rng(len(text) * 7 + i)
    x0, x1, h = -w / 2 - 54, w / 2 + 54, size * .70
    pts = [(mix(x0, x1, k / 16), -h + 7 * r.normal()) for k in range(17)] + [(mix(x1, x0, k / 16), h + 7 * r.normal()) for k in range(17)]
    for k in (-1, 1):                                                          # the threads it hangs from
        c.move_to(k * (w / 2 - 10), -h)
        c.line_to(k * (w / 2 - 10), -900)
        c.set_source_rgba(*col(BLACK))
        c.set_line_width(5)
        c.stroke()
    for d, a in ((16, .28), (0, 1.)):
        c.new_path()
        for q in pts:
            c.line_to(q[0] + d, q[1] + d)
        c.close_path()
        c.set_source_rgba(*col(BLACK, a))
        c.fill()
    s.font(size)
    c.move_to(-w / 2, size * .40)
    c.text_path(text)
    g = C.RadialGradient(0, 0, 10, 0, 0, w * .62)
    for v, tone in ((0, '#ffffff'), (.5, GLOW if not warm else '#ffe0b8'), (1, LIME if not warm else YOU)):
        g.add_color_stop_rgba(v, *col(tone))
    c.set_source(g)
    c.fill()
    x = -w / 2                                                                  # bridges of the stencil
    for ch in text:
        n = c.text_extents(ch)[4]
        if ch in 'OQDBPRA0468%9':
            c.rectangle(x + n * .47, -size * .52, size * .032, size * .98)
            c.set_source_rgba(*col(BLACK))
            c.fill()
        x += n
    c.restore()


# --- the screen ----------------------------------------------------------------------------------------------------------------
@functools.lru_cache(None)
def linen():
    def paint(p):
        p.box(-80, -140, 80, 140, p.shade(0, 140, 0, -140, [(0, MOSS), (.45, FERN), (1, '#4a650c')]))
        p.lamp(0, 20, 105, (.98, 1., .80), 1.)
        p.lamp(0, 20, 62, (1, 1, .92), .8)
        r = np.random.default_rng(2)
        for a, b, c in r.random((520, 3)):                                        # threads
            x, y = -80 + 160 * a, -140 + 280 * b
            if c < .5:
                p.line([(x, y), (x + 9 + 10 * c, y + .3)], MOSS, .10, .30)
            else:
                p.line([(x, y), (x + .3, y - 9 - 10 * c)], '#ffffff', .10, .30)
    return Art(-80, -140, 80, 140, 8, paint, grain=.05)


@functools.lru_cache(None)
def stage():
    """Paper leaves and folds of a curtain along the edge."""
    def paint(p):
        for side in (-1, 1):
            for n, (w, tone, a) in enumerate(((8.4, '#5d7d12', .6), (5.4, '#33450f', .9), (2.6, BLACK, 1.))):
                pts = [(side * 80, 140)] + [(side * (66 - w + 3.2 * math.sin(y * .11 + n * 2) + 1.4 * math.sin(y * .33)), y) for y in np.arange(140, -141, -5)] + [(side * 80, -140)]
                p.poly(pts, tone, a)
            for k in range(13):                                                    # cut-out dots in the front fold
                p.disc(side * 64.6, 128 - k * 21, .7, LIME, .9)
    return Art(-80, -140, 80, 140, 8, paint)


def screen(f, dim=0., warm=0., cx=None):
    f.sky([(f.cy - 1000 / f.z, MOSS), (f.cy + 960 / f.z, MOSS)])
    s = 8.2 / f.z
    x, y = f.cx, f.cy
    f.art(linen(), x, y, scale=s * 1.02)
    with f.world() as p:
        g = 50 / f.z * (8.2 + .4 * math.sin(f.t * 7) + .25 * math.sin(f.t * 17))          # the lamp behind the screen breathes
        p.lamp(x + 2 * s * math.sin(f.t), y + 2 * s, g, (1, 1, .9), .35)
        if warm:
            p.lamp(x, y, 640 / f.z, (1, .55, .25), .55 * warm)
        if dim:
            p.box(x - 900 / f.z, y - 1300 / f.z, x + 900 / f.z, y + 1300 / f.z, BLACK, dim)


def wings(f):
    f.art(stage(), f.cx + .6 * math.sin(f.t * .8) * 8.2 / f.z, f.cy, scale=8.2 / f.z)


# --- puppets -----------------------------------------------------------------------------------------------------------------------
KINDS = (dict(hair='flat', chin=0, tie=1), dict(hair='bald', chin=1, pipe=1), dict(hair='wave', chin=0, glasses=1), dict(hair='flat', chin=1, tie=1), dict(hair='curl', chin=0, glasses=1),
         dict(hair='hat', chin=1, tie=1), dict(hair='wave', chin=0, pipe=1))


def limb(p, pts, tone, w):
    p.line(pts, tone, w)
    for q in pts[1:-1]:
        p.disc(*q, w * .20, GLOW, .9)


def puppet(p, x, y, h, n=0, tone=BLACK, sit=True, arm=0., face=1, lean=0., chair=True, step=0., mouth=0., brace=0., a=1., rod=False, hole=GLOW):
    """A paper figure in profile, facing right. arm 0: hand on the knee, 1: raised. h is the standing height."""
    k = KINDS[n % 7]
    d = -.235 if sit else 0
    with p.at(x, y, 0, h, sx=h * face):
        if rod:
            p.line([(.0, .52 + d), (.0, -3.0)], tone, .022)
        if chair and sit:
            p.line([(-.17, .02), (-.17, .60)], tone if tone == BLACK else BLACK, .034)
            p.line([(-.17, .26), (.17, .26)], BLACK, .045)
            p.line([(.15, .26), (.15, .0)], BLACK, .034)
            p.line([(-.17, .44), (-.17, .60)], BLACK, .055)
        with p.at(0, .30 if sit else .46, lean):
            o = .30 if sit else .46
            v = lambda u, w: (u, w + d - o)
            tail = [v(-.13, .43), v(-.145, .60), v(-.10, .765), v(.03, .80), v(.10, .73), v(.115, .60), v(.10, .43)]
            p.poly(curve(tail, 6), tone, a)
            p.poly([v(-.035, .78), v(.055, .78), v(.05, .86), v(-.03, .86)], tone, a)
            face_ = [v(-.075, .87), v(-.095, .95), v(-.07, 1.03), v(.0, 1.06), v(.065, 1.035), v(.085, .985), v(.082, .955), v(.118, .925), v(.088, .912), v(.094, .892 - .010 * mouth), v(.078, .882 - .022 * mouth), v(.084, .862 - .030 * mouth), v(.05 + .012 * k['chin'], .835 - .022 * mouth), v(.0, .845), v(-.03, .85)]
            p.poly(curve(face_, 5), tone, a)
            if mouth > .2:
                p.poly([v(.07, .888), v(.12, .895), v(.12, .87), v(.07, .872)], hole, .9 * a)
            if k['hair'] == 'flat':
                p.poly(curve([v(-.10, .92), v(-.10, 1.03), v(.0, 1.085), v(.09, 1.05), v(.03, 1.03), v(-.04, .98)], 5), tone, a)
            elif k['hair'] == 'wave':
                p.poly(curve([v(-.09, .90), v(-.125, .99), v(-.05, 1.09), v(.05, 1.09), v(.115, 1.10), v(.075, 1.03), v(-.02, 1.0)], 5), tone, a)
            elif k['hair'] == 'curl':
                for u, w in ((-.09, .95), (-.085, 1.01), (-.04, 1.06), (.02, 1.07), (.07, 1.045)):
                    p.disc(*v(u, w), .042, tone, a)
            elif k['hair'] == 'hat':
                p.poly([v(-.09, 1.02), v(-.075, 1.14), v(.065, 1.14), v(.08, 1.02)], tone, a)
                p.line([v(-.15, 1.02), v(.16, 1.02)], tone, .035, a)
                p.line([v(-.082, 1.052), v(.076, 1.052)], hole, .014, .9 * a)
            if k.get('glasses'):
                p.disc(*v(.052, .955), .022, hole, .95 * a)
                p.line([v(.03, .957), v(-.05, .965)], hole, .008, .9 * a)
            else:
                p.poly(curve([v(.035, .955), v(.055, .965), v(.072, .955), v(.055, .949)], 4), hole, .95 * a)
            if k.get('pipe'):
                p.line([v(.085, .872), v(.16, .845), v(.165, .87)], tone, .018, a)
            if k.get('tie'):
                p.poly([v(.045, .77), v(.075, .765), v(.09, .62), v(.072, .585), v(.052, .62)], hole, .9 * a)
            else:
                p.line(curve([v(.04, .78), v(.075, .68), v(.08, .50)], 5, False), hole, .010, .9 * a)
            for w in (.70, .64, .58):                                             # cut-outs in the jacket
                p.poly([v(-.09, w), v(-.045, w + .014), v(-.045, w - .006), v(-.09, w - .02)], hole, .85 * a)
        if sit:
            for s, tn in ((-.012, 0), (.014, 1)):
                knee, foot = (.21 + s + .02 * brace, .275), (.215 + s + .13 * brace, .03)
                limb(p, [(-.03, .27), knee, foot], tone, .085)
                p.poly([(foot[0] - .035, 0), (foot[0] + .10, 0), (foot[0] + .08, .04), (foot[0] - .03, .05)], tone, a)
        else:
            for s in (-1, 1):
                foot = (.02 + .15 * step * s, .03 + .03 * max(0, step * s))
                limb(p, [(0, .47), (.045 + .09 * step * s, .25), foot], tone, .082)
                p.poly([(foot[0] - .035, foot[1] - .03), (foot[0] + .10, foot[1] - .03), (foot[0] + .08, foot[1] + .01), (foot[0] - .03, foot[1] + .02)], tone, a)
        sx, sy = -.01 - .5 * math.sin(math.radians(lean)), .72 + d
        elbow = (mix(.07, .15, arm) + sx, mix(sy - .19, sy - .02, arm))
        hand = (mix(.21, .20, arm) + sx, mix(sy - .19, sy + .22, arm))
        limb(p, [(sx, sy), elbow, hand], tone, .062)
        p.disc(*hand, .034, tone, a)
        p.disc(sx, sy, .013, hole, .9 * a)


def bubble(p, x, y, s, text, tone=BLACK, k=1., ink=GLOW, face=1):
    if k <= 0:
        return
    with p.at(x, y, 0, s * k):
        p.poly(curve([(-.6, .1), (-.5, .62), (0, .78), (.5, .62), (.6, .1), (.45, -.32), (0, -.44), (-.45, -.32)], 6), tone)
        p.poly([(-.16 * face, -.32), (.14 * face, -.34), (-.30 * face, -.80)], tone)
        word(p, text, 0, -.22, .78, ink, fit=.9)


def card(p, x, y, w, lines, marks='ABC', hot=None, k=1., tone=GLOW):
    """The test cards: one line on the left card, three on the right."""
    h = w * .92
    p.box(x - w / 2 - w * .03, y - h / 2 - w * .03, x + w / 2 + w * .03, y + h / 2 + w * .03, BLACK)
    p.box(x - w / 2, y - h / 2, x + w / 2, y + h / 2, tone)
    n = len(lines)
    for m, v in enumerate(lines):
        u = x + (m - (n - 1) / 2) * w * .28
        on = hot == m
        p.line([(u, y - h * .32), (u, y - h * .32 + h * .66 * v)], YOU if on else BLACK, w * (.065 if on else .045), k, round_=False)
        if marks:
            word(p, marks[m], u, y - h * .465, h * .12, YOU if on else BLACK, k)


LENGTHS = (.62, .96, .74)                                                         # A is short, B is right, C is a bit longer than A


# --- the room -------------------------------------------------------------------------------------------------------------------------
def shell(p):
    """Floor, walls and ceiling as one piece of cut paper."""
    p.box(-66, -5, 66, 0, BLACK)
    p.box(-66, TOP, 66, TOP + 5, BLACK)
    p.box(-66, -5, -62, TOP + 5, BLACK)
    p.box(62, -5, 66, TOP + 5, BLACK)
    for k in range(21):                                                            # a frieze of holes
        p.disc(-60 + k * 6, TOP + 2.4, 1.0, LIME)
        p.poly([(-61.4 + k * 6, -2.0), (-60 + k * 6, -1.0), (-58.6 + k * 6, -2.0), (-60 + k * 6, -3.0)], LIME)
    for s in (-1, 1):
        p.poly([(s * 62, TOP), (s * 62, TOP - 9), (s * 53, TOP)], BLACK)
        p.poly([(s * 60.4, TOP - 1.6), (s * 60.4, TOP - 5.6), (s * 56.4, TOP - 1.6)], LIME)
    p.box(-58, 34, -34, 62, BLACK)                                                   # a window
    p.box(-56.4, 35.6, -46.8, 60.4, FERN)
    p.box(-45.2, 35.6, -35.6, 60.4, FERN)
    for x in (-56.4, -45.2):
        p.line([(x, 48), (x + 9.6, 48)], BLACK, 1.2)


def fulcrum(p, t, tilt):
    p.poly([(-15, -31), (15, -31), (3.4, -7), (-3.4, -7)], BLACK)
    p.poly([(-9, -28.6), (9, -28.6), (2.2, -13), (-2.2, -13)], LIME, .9)
    p.box(-20, -34, 20, -30.6, BLACK)
    p.disc(0, -5, 4.6, BLACK)
    p.disc(0, -5, 2.0, LIME)


def lamp_(p, x, tilt, t, length=9):
    """Hangs straight down, whatever the room does: that is how one sees the tilt."""
    with p.at(x, TOP, -tilt + 2.5 * math.sin(t * 2.1)):
        p.lamp(0, -length - 6, 16, (1, 1, .85), .55)
        p.line([(0, 0), (0, -length)], BLACK, .6)
        p.poly([(-6, -length - 5), (6, -length - 5), (2, -length), (-2, -length)], BLACK)
        p.disc(0, -length - 5.4, 1.8, '#ffffff')


def chamber(f, t, tilt=0., said=(0,) * 7, you=True, slide=0., arm=0., speak=0., text='', rods=True, crowd=7, ally=0., ally_say=0., extra=None, hot=None, sweat=0., brace=1., board=True):
    """The whole machine. tilt in degrees, positive: left side down. said: how loud each of the seven is saying A."""
    with f.world() as p:
        with p.at(*PIVOT, tilt):
            p.c.translate(-PIVOT[0], -PIVOT[1])
            if rods and crowd:
                for n in range(crowd):
                    x = -52 + n * 11.6
                    p.line([(x, 0), (x - (.25 * (x + 30) if rods == 2 else 0), -60 if rods == 2 else -190)], BLACK, .85)
        fulcrum(p, t, tilt)
        with p.at(*PIVOT, tilt):
            p.c.translate(-PIVOT[0], -PIVOT[1])
            p.box(-62, 0, 62, TOP, p.shade(0, TOP, 0, 0, [(0, LIME, .55), (.5, GLOW, .85), (1, LIME, .55)]))
            shell(p)
            lamp_(p, -10, tilt, t)
            lamp_(p, 26, tilt, t + 1)
            if board:
                p.line([(45, TOP), (45, 58)], BLACK, .5)
                p.line([(55, TOP), (55, 58)], BLACK, .5)
                card(p, 50, 51, 21.5, LENGTHS, 'ABC', hot)
            for n in range(crowd):
                x = -52 + n * 11.6
                puppet(p, x, 0, 42 + 1.6 * math.sin(n * 2.3), n, mouth=said[n] * (.5 + .5 * math.sin(t * 13 + n)), lean=1.2 * math.sin(t * 1.4 + n))
            for n in range(crowd):
                if said[n] > 0:
                    x = -52 + n * 11.6
                    bubble(p, x + 2.4, 48.6 + 3.2 * (n % 2), 9.8, 'A', k=eo(said[n]))
            if you:
                x = 38 - slide
                puppet(p, x, 0, 43, 2, YOU, arm=arm, lean=-tilt * .9, brace=brace * cl(tilt / 8), mouth=speak * (.5 + .5 * math.sin(t * 12)), hole='#ffffff')
                if sweat:
                    for n in range(3):
                        v = (t * 1.3 + n / 3) % 1
                        p.disc(x - 4 - 5 * v, 36 + 5 * math.sin(math.pi * v) - 4 * v, .9, YOU, (1 - v) * sweat)
                if text:
                    bubble(p, x + 2, 52, 12, text, YOU, speak, '#ffffff')
            if ally > 0:
                puppet(p, mix(84, 53, eo(ally)), 0, 43, 4, EMBER, lean=-tilt * .5, mouth=ally_say * (.5 + .5 * math.sin(t * 12)), hole='#ffffff', arm=ally_say * .8)
                if ally_say > 0:
                    bubble(p, 55, 53, 11.5, 'B', EMBER, eo(ally_say), '#ffffff', face=-1)
            if extra:
                extra(p)


def draw(f):
    i, t, q = f.i, f.t, f.q
    late = cue(q, i) if '|' in LINES[i][0] else q[i][0]
    ang = 0.
    if i in (0, 14):
        s = f.since(i)
        tt = t if i == 0 else t - f.total
        ang = 9 + 1.6 * math.sin(tt * 1.9) if i == 0 else mix(1, 9, ss(s / 1.6)) + 1.6 * math.sin(tt * 1.9) * ss(s / 1.6)
        k = ss((t - late) / .8) if i == 0 else 0
        f.view(0, 24, mix(7.5, 7.9, ss(t / 3)) if i == 0 else mix(8.4, 7.5, ss(s / 1.6)))
        screen(f)
        chamber(f, t, ang, (1,) * 7, slide=mix(1, 6, k) if i == 0 else mix(-6, 1, ss(s / 1.6)), sweat=1, speak=1, text='A?' if i == 0 and k > .3 else 'B?' if i == 0 else 'B', hot=None)
        wings(f)
        f.bloom(.25, 232)
        stencil(f, i, '7 AGAINST 1', 300, 190, delay=-1 if i == 0 else .1, turn=ang * .35)
    elif i in (1, 2):
        k = ss((t - late + .1) / .5)
        if i == 1:
            f.view(mix(-22, 0, k), 32, mix(11.5, 8.6, k))
        else:
            f.view(mix(0, 14, ss(f.since(2) / .8)), 32, mix(8.6, 9.6, ss(f.since(2) / .8)))
        screen(f)
        with f.world() as p:
            for x in (-30, -20, 6, 46):                                                       # strings
                p.line([(x, 40), (x, 160)], BLACK, .5)
            sway = 1.4 * math.sin(t * 1.5)
            with p.at(0, 120, sway):
                p.c.translate(0, -120)
                card(p, -30, 38, 38, (.96,), None, hot=0 if i == 1 else None)
                card(p, 24, 38, 56, LENGTHS, 'ABC', hot=1 if i == 2 else None)
                if i == 1:                                                                      # which one? the light walks along
                    m = int(t * 3.2) % 3
                    u = 24 + (m - 1) * 56 * .28
                    p.poly([(u - 4, 72), (u + 4, 72), (u, 66)], YOU, k)
                else:                                                                             # a paper ruler proves it
                    v = ss(f.since(2, .1) / .5)
                    y = 38 - 56 * .92 * .32
                    p.line([(-44, 60.0), (mix(-44, 50, v), 60.0)], YOU, .9, dash=[2.6, 1.8])
                    p.line([(-44, y), (mix(-44, 50, v), y)], YOU, .9, dash=[2.6, 1.8])
            n = 6
            for m in range(n):                                                                        # the back row looks up
                puppet(p, -46 + m * 18.4, -44, 46, m if m != 4 else 2, YOU if m == 4 else BLACK, sit=False, arm=1 if (m == 4 and i == 2) else 0, hole='#ffffff' if m == 4 else GLOW, lean=-6)
            p.box(-160, -190, 160, -26, BLACK)
            for m in range(27):
                p.disc(-65 + m * 5, -29, .8, LIME)
        wings(f)
        f.bloom(.25, 232)
        if i == 1:
            stencil(f, 1, 'WHICH ONE?', 290, 190, delay=late - q[1][0])
        else:
            stencil(f, 2, 'B. DONE.', 290, 200, delay=.15)
    elif i == 3:
        z = f.track([(3, (-38, 25, 12.4)), ((3, late - q[3][0] - .1), (-28, 25, 11.0)), ((3, late - q[3][0] + .7), (-12, 24, 9.2))], .7)
        f.view(*z)
        n0 = [q[3][0] + .75, late + .35, late + 1.0, late + 1.25, late + 1.42, late + 1.55, late + 1.65]
        said = tuple(cl((t - v) / .16) for v in n0)
        screen(f)
        chamber(f, t, .6 * math.sin(t * 2), said, speak=0)
        wings(f)
        f.bloom(.25, 232)
        stencil(f, 3, 'A?!', 290, 220, delay=n0[0] - q[3][0] + .1, end=late - .05)
        stencil(f, 3, 'A. A. A.', 290, 200, delay=n0[1] - q[3][0])
    elif i == 4:
        k = ss((t - late + .2) / .7)
        z = f.track([(4, (-14, -6, 8.6)), ((4, .05), (-24, -36, 9.8)), ((4, late - q[4][0] - .1), (20, 28, 11.6))], .8)
        f.view(*z)
        screen(f)

        chamber(f, t, 0, (0,) * 7, speak=0, rods=2)
        with f.world() as p:                                                                                # under the floor
            p.box(-160, -190, 160, -66, BLACK)
            p.box(-60, -68, 8, -65, FERN)
            puppet(p, -31, -66, 47, 1, sit=False, arm=1 - .1 * abs(math.sin(t * 5)), lean=-4)
            p.poly([(-58, -34), (-34.5, -30), (-34.5, -50), (-58, -54)], BLACK)
            p.poly([(-56.4, -35.6), (-36, -32), (-36, -48), (-56.4, -51.6)], GLOW)
            word(p, 'SAY: A', -46.2, -45.4, 8.4, BLACK, turn=9, fit=17)
            p.line([(-48, -58), (-3, -52)], BLACK, 3.0)                                                         # the bar that holds every rod
        with f.world() as p:
            if k > 0:
                p.disc(37, 22, 26, None, k, edge=YOU, ew=1.5, squash=1.1)
        wings(f)
        f.bloom(.25, 232)
        stencil(f, 4, 'ACTORS', 290, 210, delay=.45, end=late - .05)
        stencil(f, 4, 'NO SCRIPT', 290, 190, delay=late - q[4][0] + .15, warm=True)
    elif i == 5:
        k = ss((t - late + .35) / 1.3)
        ang = 13 * k + 1.0 * math.sin(t * 9) * k * (1 - k) * 4
        f.view(mix(8, 0, k), 20, mix(9.6, 7.6, k))
        f.shake(5 * (0 < k < 1))
        screen(f)

        def cups(p):                                                                                              # everything loose slides down
            for n in range(5):
                x = mix(28 - n * 3, -56 + n * 3.4, cl(k * 1.5 - .08 * n))
                p.poly([(x - 1.6, 0), (x + 1.6, 0), (x + 2.2, 4), (x - 2.2, 4)], BLACK)
                p.disc(x + 2.6, 2.2, 1.1, None, edge=BLACK, ew=.6)
        chamber(f, t, ang, (1,) * 7, slide=13 * k, sweat=1, extra=cups)
        wings(f)
        f.bloom(.25, 232)
        stencil(f, 5, 'HOLD ON', 300, 210, delay=late - q[5][0], turn=ang * .5)
    elif i == 6:
        n = int(round(123 * cl(f.since(6, .05) / max(.6, late + .3 - q[6][0]))))
        f.view(0, 30, mix(8.8, 8.2, f.k(6, 0, 2.4)))
        screen(f)
        with f.world() as p:
            for m in range(123):
                row, c = divmod(m, 14)
                if m >= n:
                    continue
                on = eo(cl((123 * cl(f.since(6, .05) / max(.6, late + .3 - q[6][0])) - m) / 4))
                hot = t > late + .1 and m == 60
                puppet(p, -51 + c * 7.9 + (row % 2) * 1.2, 66 - row * 10.8, 10.4 * on * (1.0 if not hot else 1.25), m, YOU if hot else BLACK, hole='#ffffff' if hot else GLOW)
        wings(f)
        f.bloom(.25, 232)
        stencil(f, 6, f'{n} STUDENTS', 270, 180, delay=.08)
    elif i == 7:
        k = cl((t - q[7][0] - .1) / max(.8, late + .4 - q[7][0]))
        f.view(0, 30, mix(8.2, 8.8, f.k(7, 0, 2.6)))
        screen(f)
        with f.world() as p:                                                                                              # one hundred answers
            order = np.random.default_rng(5).permutation(100)
            bad = set(order[:37].tolist())
            for m in range(100):
                row, c = divmod(m, 10)
                on = eo(cl((k * 112 - m) / 10))
                if on <= 0:
                    continue
                wrong = m in bad
                x, y = -45 + c * 10, 78 - row * 9.5
                drop = ss((t - late - .1) / .5) * (0 if wrong else 1)
                with p.at(x, y, 8 * math.sin(t * 3 + m) * (wrong and t > late)):
                    p.disc(0, 0, 4.6 * on, BLACK if wrong else YOU, 1 - .30 * drop)
                    word(p, 'A' if wrong else 'B', 0, -2.5, 6.6 * on, GLOW if wrong else '#ffffff', 1 - .3 * drop)
        wings(f)
        f.bloom(.25, 232)
        stencil(f, 7, 'THEY SAID...', 255, 170, delay=.1, end=late - .05)
        stencil(f, 7, '37% WRONG', 255, 190, delay=late - q[7][0])
    elif i == 8:
        k = ss((t - late + .1) / .5)
        f.view(mix(30, 14, k), 24, mix(11.6, 8.8, k))
        screen(f)
        chamber(f, t, 0, crowd=0, rods=False, arm=1, speak=eo(cl(f.since(8, .15) / .2)), text='B', hot=1, brace=0)
        wings(f)
        f.bloom(.25, 232)
        stencil(f, 8, 'ALONE', 290, 210, delay=.1, end=late - .05, warm=True)
        stencil(f, 8, 'UNDER 1%', 290, 200, delay=late - q[8][0], warm=True)
    elif i == 9:
        k = ss((t - late + .1) / .5)
        ang = mix(1, 8.5, k) + math.sin(t * 2)
        f.view(0, 21, mix(8.4, 7.7, k))
        screen(f)
        with f.world() as p:                                                                                                # mountains cut from thinner paper
            for tone, a, pts in (('#86ad18', .8, ((-90, -30), (-60, 84), (-44, 60), (-22, 93), (4, 62), (30, 90), (52, 60), (74, 86), (95, -30))),
                                 ('#5d7d12', .8, ((-90, -30), (-72, 62), (-48, 76), (-26, 50), (4, 78), (34, 48), (58, 74), (92, -30)))):
                p.poly(pts, tone, a)
            for x, y in ((-22, 93), (30, 90), (-60, 84), (74, 86)):
                p.poly([(x, y), (x - 6.6, y - 11), (x - 2, y - 8), (x + 1.6, y - 12.6), (x + 6.4, y - 10.6)], GLOW)
        chamber(f, t, ang, (k,) * 7 if k > 0 else (0,) * 7, slide=8 * k, sweat=k)
        wings(f)
        f.bloom(.25, 232)
        stencil(f, 9, 'ONCE MORE', 290, 200, delay=.1, end=late - .05)
        stencil(f, 9, '2023: 33%', 290, 200, delay=late - q[9][0] + .2, turn=3)
    elif i == 10:
        k = ss((t - q[10][0] - .15) / 1.1)
        ang = 17
        f.view(0, 22, mix(8.6, 9.2, f.k(10, 0, 2.4)))
        screen(f)
        with f.world() as p:
            with p.at(0, 14, ang):
                p.box(-160, -260, 160, 0, BLACK)
                for m in range(24):
                    p.poly([(-61 + m * 6, -3), (-59.6 + m * 6, -2), (-58.2 + m * 6, -3), (-59.6 + m * 6, -4)], LIME)
                for m in range(4):
                    stay = m == 3
                    x = 19 if stay else mix(-14 + m * 14, -48 + m * 10, k)
                    if stay:
                        for s, u in ((-17, -9), (-9, -17), (0, -21), (9, -17), (17, -9)):                                            # roots
                            g = ss(f.since(10, .1) / .8)
                            p.line(curve([(x + 1 + s * .12, .5), (x + s * .55 * g, u * .42 * g), (x + s * g, u * g)], 6, False), YOU, 2.0)
                        p.lamp(x, 20, 36, (1, .6, .4), .6 * k)
                        puppet(p, x, 0, 46, 2, YOU, sit=False, step=.55, arm=k, hole='#ffffff', lean=-ang * .8)
                        bubble(p, x + 30, 47, 13, 'B', YOU, eo(cl((t - late + .1) / .2)), '#ffffff')
                    else:
                        puppet(p, x, 0, 38, m * 2, mix_hex(YOU, BLACK, k * .8), sit=False, lean=-ang + 22 * k, step=.6 + .2 * math.sin(t * 9 + m), hole='#ffffff', arm=.4)
                        p.line([(x + 6, 1.0), (x + 6 + 16 * k, 1.0)], LIME, .8, k)
        wings(f)
        f.bloom(.25, 232)
        stencil(f, 10, '1 IN 4', 290, 220, delay=.15, warm=True)
    elif i == 11:
        k = cl(f.since(11, .1) / .7)
        say = cl((t - late - .1) / .2)
        ang = 10 - 3 * ss((k - .7) / .3)
        z = f.track([(11, (4, 21, 7.8)), ((11, late - q[11][0] - .2), (34, 23, 11.6))], .8)
        f.view(*z)
        screen(f, warm=.35 * say)
        chamber(f, t, ang, (1,) * 7, slide=11 - 3 * say, sweat=1 - say, ally=k, ally_say=say, board=k < .02 or True)
        wings(f)
        f.bloom(.3, 228)
        stencil(f, 11, 'ONE MORE', 300, 200, delay=.2, end=late - .05, turn=3, warm=True)
        stencil(f, 11, 'SAME EYES', 300, 190, delay=late - q[11][0] + .15, warm=True)
    elif i == 12:
        k = ss((t - q[12][0] - .15) / 1.2)
        ang = mix(9, 1.6, k) + 2.4 * math.sin(f.since(12) * 6) * math.exp(-1.6 * f.since(12))
        f.view(0, 17, mix(8.2, 7.6, ss(f.since(12) / 1.4)))
        screen(f, warm=.35)
        chamber(f, t, ang, (mix(1, .8, k),) * 7, slide=mix(8, -1, k), ally=1, ally_say=1, speak=ss((k - .5) / .3), text='B', arm=.8 * ss((k - .5) / .3))
        with f.world() as p:                                                                                                       # a gauge on the pivot
            y = -13
            n = mix(100, 25, k)
            p.disc(-40, y - 6, 17, BLACK)
            p.disc(-40, y - 6, 15, GLOW)
            a0, a1 = math.radians(210), math.radians(210 - 240 * n / 100)
            p.poly([(-40, y - 6)] + [(-40 + 13 * math.cos(v), y - 6 + 13 * math.sin(v)) for v in np.linspace(a0, a1, 30)], BLACK, .85)
            p.disc(-40, y - 6, 8.4, GLOW)
            word(p, f'{n:.0f}', -40, y - 9.6, 9.4, YOU)
            word(p, 'PRESSURE', -40, y - 18.8, 4.2, BLACK)
        wings(f)
        f.bloom(.3, 228)
        stencil(f, 12, 'DOWN TO 1/4', 295, 180, delay=late - q[12][0] - .1, warm=True, turn=ang * .4)
    else:
        k = ss((t - late + .1) / .5)
        wave = cl((t - late - .1) / 1.3)
        ang = mix(7, 0, ss(wave * 1.2))
        f.view(mix(20, 0, k), 21, mix(10.4, 7.8, k))
        screen(f, warm=.2 + .4 * wave)

        def joined(p):                                                                                                                 # others find their colour
            for n in range(6, 1, -1):
                x = -52 + n * 11.6
                v = ss(wave * 2.4 - .30 * (6 - n))
                if v > 0:
                    puppet(p, x, 0, 42 + 1.6 * math.sin(n * 2.3), n, mix_hex(BLACK, EMBER if n % 2 else YOU, v), mouth=v * (.5 + .5 * math.sin(t * 12 + n)), hole='#ffffff')
                    if v > .5:
                        bubble(p, x + 2.4, 48.6 + 3.2 * (n % 2), 9.8, 'B', EMBER if n % 2 else YOU, eo(v * 2 - 1), '#ffffff')
        chamber(f, t, ang, (1, 1) + (0,) * 5 if wave > .05 else (1,) * 7 if t < late else (1, 1, 0, 0, 0, 0, 0), slide=mix(6, -1, wave), arm=k, speak=eo(cl((t - late + .2) / .2)), text='B!', extra=joined, rods=wave < .3)
        wings(f)
        f.bloom(.3, 228)
        stencil(f, 13, 'LOOKS WRONG?', 295, 170, delay=.1, end=late - .05)
        stencil(f, 13, 'SAY IT EARLY', 295, 175, delay=late - q[13][0], warm=True)


def cover(f):
    f.t = .8
    f.view(0, 54.8, 7.75)
    screen(f)
    chamber(f, .8, 11, (1,) * 7, slide=5, sweat=1, speak=1, text='B?')
    wings(f)
    f.bloom(.3, 228)
    stencil(f, 0, 'SAID A', 632, 190, still=True, turn=4, warm=True)
    stencil(f, 0, 'THEY ALL', 375, 190, still=True, turn=4)


def sound(m):
    q, at = m.q, m.at
    m.score('deep', energy=.8)
    creak = lambda t, d=.8, g=.6, a=70, b=54: m.fx(m.groan(d, a, b), t, g)
    say = lambda t, g=.6, pan=-.4, f=150: (m.fx(m.knock(f), t, g, pan), m.fx(m.horn(.55, f * .8), t, g * .45, pan))
    m.fx(m.boom(2.2, 36), 0, .8)
    creak(.05, 2.2, .9)
    m.fx(m.heart(), .7, .6)
    for k in range(6):
        m.fx(m.tick(1200), at(1) + .2 + .31 * k, .4, (k % 3 - 1) * .4)
    m.fx(m.whoosh(.5, 300, 2600), cue(q, 1) - .2, .4)
    m.fx(m.rush(.4, 1500, 6000), at(2) + .1, .4)
    m.fx(m.bell(1.6, 784), at(2) + .4, .5)
    late = cue(q, 3)
    for k, t0 in enumerate((q[3][0] + .75, late + .35, late + 1.0, late + 1.25, late + 1.42, late + 1.55, late + 1.65)):
        say(t0, .9, -.6 + .15 * k, 150 - 6 * k)
    m.fx(m.whoosh(.9, 150, 1500, False), at(4) + .15, .7)
    for k in range(5):
        m.fx(m.clank(500 + 60 * k), at(4) + .8 + .12 * k, .2, -.4)
    m.fx(m.whoosh(.8, 250, 3500), cue(q, 4) - .2, .6)
    m.fx(m.heart(), cue(q, 4) + .5, .8)
    late = cue(q, 5)
    creak(late - .5, 1.9, 1.2, 80, 44)
    m.fx(m.rumble(1.6, 110), late - .3, 1.)
    for k in range(6):
        m.fx(m.clank(700 + 80 * (k % 3)), late + .1 + .13 * k, .25, .5 - .2 * k)
    end = cue(q, 6) + .3
    for k in range(41):
        m.fx(m.knock(220 + 20 * (k % 6)), at(6) + .05 + (end - at(6)) * k / 41, .22, k / 20 - 1)
    m.fx(m.ping(72, 1.2), cue(q, 6) + .15, .5)
    late = cue(q, 7)
    for k in range(25):
        m.fx(m.tick(1000 + 60 * (k % 6)), at(7) + .1 + (late + .3 - at(7)) * k / 25, .28, (k % 5 - 2) * .2)
    m.fx(m.boom(2., 38), late, .9)
    m.fx(m.bell(1.6, 1046), at(8) + .15, .4)
    m.fx(m.whoosh(.6, 300, 3000), cue(q, 8) - .1, .4)
    m.fx(m.rush(1.4, 200, 900), at(9), .4)
    late = cue(q, 9)
    creak(late - .1, 1.5, 1., 74, 50)
    say(late + .1, .9, -.5)
    say(late + .22, .8, -.2, 140)
    m.fx(m.whoosh(1.0, 200, 2200, False), at(10) + .15, .7)
    m.fx(m.crack(), at(10) + .35, .35, .4)
    m.fx(m.bell(1.6, 659), cue(q, 10), .5, .3)
    for k in range(4):
        m.fx(m.knock(200), at(11) + .1 + .16 * k, .5, .7 - .1 * k)
    for k in range(3):
        m.fx(m.ping((67, 74, 79)[k], 1.6), cue(q, 11) + .1 + .06 * k, .4, .3)
    creak(at(12), 1.3, .8, 50, 78)
    for k in range(5):
        m.fx(m.ping(84 - 4 * k, .6), at(12) + .2 + .2 * k, .35, -.4)
    m.fx(m.boom(1.6, 44), cue(q, 12) + .1, .6)
    m.fx(m.heart(), at(13) + .1, .7)
    late = cue(q, 13)
    for k in range(6):
        m.fx(m.bell(1.3, (523, 587, 659, 784, 880, 1046)[k]), late + .05 + .2 * k, .36, .5 - .2 * k)
    creak(at(14) + .1, 1.6, 1., 66, 50)
    m.fx(m.heart(), at(14) + .8, .6)
