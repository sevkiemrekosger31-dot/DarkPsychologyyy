"""A black express climbs through a yellow evening. Its firebox is cut open, and the fuel is old receipts: money that is gone already.

Units: rail at y = 0, the engine is 104 long and faces right. Drawn like a railway poster of the 1930s: airbrushed light, hard shapes, no outlines.
"""
import functools
import math

import numpy as np

from studio.cut import C, Art, cl, col, eo, mix, ss
from studio.mind import curve, mix_hex

ID = 'train-that-burns-receipts'
TOPIC = 'Sunk cost: why paid-for things are hard to quit'
KIND = 'why you do this'
OBJECT = 'a locomotive that burns receipts'
TITLE = 'Why You Finish Things You Already Hate'
ABOUT = ('In 1985 Hal Arkes and Catherine Blumer asked students to imagine two prepaid ski trips on the same weekend. 33 of 61 picked the one they expected to enjoy less, because it '
         'had cost more. A later review of 98 effect sizes found the sunk cost effect on average, though its strength varies a lot between studies. The locomotive is a picture. '
         'Quitting a job, a lease or a relationship can have other costs, so think those through as well.')
TAGS = ['Dark Psychology', 'Sunk Cost Fallacy', 'Decision Making', 'Psychology Facts', 'Money']
SOURCES = [
    ('Ski trips for $100 and $50 on the same weekend, the cheaper one expected to be more fun, no refunds: 33 chose the $100 trip, 28 the $50 trip (Arkes and Blumer, 1985)', 'https://cognition.aau.at/bg/BA/Arkes%20%26%20Blumer%201985.pdf'),
    ('The authors trace it to the desire not to appear wasteful', 'https://cognition.aau.at/bg/BA/Arkes%20%26%20Blumer%201985.pdf'),
    ('Meta-analysis: clear evidence for the effect across 98 effect sizes, with large differences between studies', 'https://link.springer.com/article/10.1007/s40685-014-0014-8'),
]
LINES = [
    ('You finished that awful movie|because you already *paid.*', None, .28),
    ("That's like staying on the *wrong train*|because the ticket was expensive.", None, .28),
    ('And look what feeds the fire.|Old *receipts.*', None, .32),
    ('In one study, students pictured|two ski trips. *Same* weekend.', None, .24),
    ('One cost a *hundred* dollars. One, fifty.|And the cheap one sounded more *fun.*', None, .28),
    ('No refunds.|Pick *one.*', None, .30),
    ('Thirty-three out of sixty-one|took the trip they would enjoy *less.*', None, .30),
    ('But the money was gone|*either way.*', None, .28),
    ("It couldn't buy fun anymore.|It could only whisper: *don't waste me.*", None, .30),
    ('Later, a review of ninety-eight results|found the same *pull.*', None, .28),
    ("That's how one bad year|turns into *five.*", None, .32),
    ('So put the ticket away.|Look out the *window.*', None, .30),
    ('If you stood on the platform today,|would you still get *on?*', None, .34),
    ('No? Then the next stop|is *yours.*', None, .30),
    ("The ticket is spent. Your evening isn't.|Remember last *time?*", None, .08),
]
YEL, SUN, ORG, RED, DRED, BLACK, STEELB, CREAM, SMOKE, DUST = '#ffc51f', '#ffe27a', '#ff9414', '#e3281c', '#9c1712', '#12141d', '#39415c', '#fff4d8', '#f6d9a0', '#c98a2a'


def cue(q, i, n=1):
    w = [len(p.replace('*', '')) + 3 for p in LINES[i][0].split('|')]
    return q[i][0] + (q[i][1] - q[i][0]) * sum(w[:n]) / sum(w)


def word(p, text, x, y, size, colour=CREAM, a=1., turn=0., fit=None, align='c'):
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
    c.move_to(-w / 2 if align == 'c' else 0, 0)
    c.set_source_rgba(*col(colour, a))
    c.show_text(text)
    c.restore()


def express(f, i, text, y=320, size=200, ink=BLACK, rim=CREAM, delay=.05, end=None, still=False):
    """Lettering with speed: leaning forward, streaks behind it, arriving like a train."""
    if f.clean and not still:
        return
    t0 = f.q[i][0] + delay
    t1 = end if end else f.q[i + 1][0] - .06 if i + 1 < len(f.q) else f.total + 1
    if not still and not t0 <= f.t < t1:
        return
    s, c = f.s, f.s.c
    size = min(size, size * 900 / s.width(text, size))
    u = 1 if t0 < .1 or still else eo((f.t - t0) / .28)
    w = s.width(text, size)
    c.save()
    c.translate(548 - 1200 * (1 - u) + (10 * math.sin(f.t * 1.6) if not still else 0), y)
    c.transform(C.Matrix(1, 0, -.20, 1, 0, 0))
    r = np.random.default_rng(7)
    for k in range(7):                                                          # streaks
        v, n = -size * (.06 + .12 * k), size * (.5 + 1.4 * r.random())
        x0 = -w / 2 - 12
        g = C.LinearGradient(x0 - n, 0, x0, 0)
        g.add_color_stop_rgba(0, *col(ink, 0))
        g.add_color_stop_rgba(1, *col(ink, .85))
        c.set_source(g)
        c.rectangle(x0 - n, v, n, size * .045)
        c.fill()
    s.font(size)
    c.set_line_join(C.LINE_JOIN_ROUND)
    c.move_to(-w / 2 + size * .04, size * .05)
    c.text_path(text)
    c.set_source_rgba(*col(DRED if ink != RED else BLACK, .9))
    c.set_line_width(size * .13)
    c.stroke()
    c.move_to(-w / 2, 0)
    c.text_path(text)
    c.set_source_rgba(*col(rim))
    c.set_line_width(size * .13)
    c.stroke_preserve()
    c.set_source_rgba(*col(ink))
    c.fill()
    c.restore()


# --- the land -------------------------------------------------------------------------------------------------------
@functools.lru_cache(None)
def hills():
    """One tile, 240 wide, that repeats."""
    def paint(p):
        for y, a, k, tone, low in ((26, 8, 2, '#f7a51c', '#f08a12'), (12, 6, 3, '#e06a14', '#c94c12'), (-4, 4, 2, '#a82a12', '#6d1512')):
            top = [(x, y + a * math.sin(2 * math.pi * k * x / 240 + y) + a * .4 * math.sin(2 * math.pi * (k + 3) * x / 240)) for x in np.arange(-3, 244, 3.)]
            p.poly([(-3, -160)] + top + [(243, -160)], p.shade(0, y + a, 0, y - 40, [(0, tone), (1, low)]))
        r = np.random.default_rng(4)
        for k in range(26):                                                      # poplars, like exclamation marks
            x, y, h = 4 + 232 * r.random(), -2 + 6 * r.random(), 9 + 9 * r.random()
            p.poly(curve([(x - h * .13, y), (x - h * .16, y + h * .45), (x, y + h), (x + h * .16, y + h * .45), (x + h * .13, y)], 5), p.shade(x - 2, 0, x + 2, 0, [(0, '#c23a14'), (1, '#4a0f16')]))
    return Art(-1, -160, 241, 40, 7, paint, grain=.02)


def land(f, t, speed=1., low=0., top='#ffb800', glow=(40, 62), horizon=0.):
    """Yellow air, a white-hot sun, hills that rush by. Far things move slowly."""
    f.sky([(f.cy - 1000 / f.z, '#c23a10'), (horizon - 6, '#ff8a10'), (horizon + 34, '#ffc51f'), (horizon + 130, top)])
    with f.world() as p:
        x, y = glow[0] + f.cx * .7, glow[1] + horizon
        for n in range(26):
            u = 2 * math.pi * n / 26 + t * .03
            p.poly([(x, y), (x + 230 * math.cos(u), y + 230 * math.sin(u)), (x + 230 * math.cos(u + .12), y + 230 * math.sin(u + .12))], SUN, .30)
        p.lamp(x, y, 80, (1, .95, .7), .8)
        p.disc(x, y, 21, '#fff8dc')
    off = (-t * 34 * speed + f.cx * .35) % 240
    for k in (-2, -1, 0, 1):
        f.art(hills(), off + 240 * k, horizon + low)
    with f.world() as p:
        r = np.random.default_rng(9)
        for a, b, d in r.random((16, 3)):                                          # wind
            w = 14 + 40 * d
            x = f.cx + 100 - ((a * 200 + t * (120 + 160 * d) * speed) % 260)
            y = horizon + 16 + 100 * b
            p.poly([(x, y), (x + w, y + .5), (x, y + 1.0)], CREAM, .55)


def viaduct(p, t, speed=1., deep=230):
    """The track runs on arches, so the picture has a depth to fall into."""
    p.box(-150, -8, 150, -2.2, p.shade(0, -2, 0, -8, [(0, '#7a1f16'), (1, '#3a0d14')]))
    p.box(-150, -3.0, 150, -1.6, '#d9541c')
    step, off = 46, -(t * 60 * speed) % 46
    for k in range(-5, 5):
        x = k * step + off
        p.box(x - 7, -deep, x + 7, -7, p.shade(x - 7, 0, x + 7, 0, [(0, '#a83018'), (.35, '#6d1a16'), (1, '#2c0a12')]))
        arc = [(x + 7 + 16 + 16 * math.cos(u), -24 + 16 * math.sin(u)) for u in np.linspace(math.pi, 0, 18)]
        p.poly([(x + 7, -7), (x + 39, -7)] + arc[::-1], '#5a1514')
    for k in range(-12, 13):                                                       # sleepers
        x = k * 11 - (t * 60 * speed) % 11
        p.box(x - 2.4, -1.8, x + 2.4, -.7, '#2c0a12')
    p.line([(-150, -.4), (150, -.4)], CREAM, .7, round_=False)


# --- paper money that is gone --------------------------------------------------------------------------------------------
def slip(p, x, y, h, turn=0., a=1., text='', char=0.):
    """A shop receipt with a torn edge; char burns it brown."""
    w = h * .55
    with p.at(x, y, turn):
        zig = [(-w / 2 + w * k / 8, -h / 2 + (h * .05 if k % 2 else 0)) for k in range(9)]
        p.poly([(-w / 2, h / 2), (w / 2, h / 2)] + zig[::-1], mix_hex('#fffdf2', '#3a1408', char), a)
        for k in range(4):
            p.line([(-w * .34, h * (.18 - .13 * k)), (w * (.30 - .16 * (k % 2)), h * (.18 - .13 * k))], mix_hex('#8a7a66', '#12141d', char), h * .035, a)
        p.line([(-w * .34, h * .34), (w * .34, h * .34)], RED, h * .06, a)
        if text:
            word(p, text, 0, -h * .42, h * .2, BLACK, a, fit=w * .84)


def ticket(p, x, y, w, top, price, turn=0., tone=CREAM, ink=BLACK, a=1., s=1., band=RED):
    """A big travel ticket with punched ends."""
    h = w * .52
    with p.at(x, y, turn, s):
        def shape(d=0.):
            pts = []
            for sx, sy, u0 in ((1, 0, .5), (-1, 0, 1.5)):
                r = h * .15
                e = [(sx * w / 2 + d + r * math.cos(v) * 1, r * math.sin(v) - d) for v in np.linspace(math.pi * u0, math.pi * (u0 + 1), 12)]
                pts += ([(w / 2 + d, h / 2 - d)] + e + [(w / 2 + d, -h / 2 - d)] if sx > 0 else [(-w / 2 + d, -h / 2 - d)] + e + [(-w / 2 + d, h / 2 - d)])
            return pts
        p.poly(shape(w * .022), BLACK, .35 * a)
        p.poly(shape(), p.shade(0, h / 2, 0, -h / 2, [(0, mix_hex(tone, '#ffffff', .5), a), (1, tone, a)]))
        p.box(-w * .40, h * .20, w * .40, h * .42, band, a)
        word(p, top, 0, h * .245, h * .16, CREAM, a, fit=w * .74)
        word(p, price, 0, -h * .36, h * .47, ink, a, fit=w * .74)


# --- the engine -------------------------------------------------------------------------------------------------------------
CUT = [(-15, 19.5), (-15, 48.6), (30, 48.6), (33, 44), (29.5, 40), (33.5, 35), (30, 29.5), (33, 24), (30, 19.5)]
DRIVE = (-26, 2, 30)


@functools.lru_cache(None)
def engine():
    def paint(p):
        body = p.shade(0, 52, 0, 16, [(0, '#5a658c'), (.12, '#aab4d6'), (.24, STEELB), (.6, BLACK), (1, '#05060a')])
        # tender
        p.poly([(-104, 12), (-54, 12), (-54, 40), (-104, 44)], p.shade(0, 44, 0, 12, [(0, '#4a5476'), (.2, STEELB), (1, BLACK)]))
        p.box(-104, 15, -54, 18, RED)
        p.box(-106, 8, -52, 12, '#05060a')
        # frame
        p.box(-52, 11, 56, 16.5, '#05060a')
        p.box(-52, 15.6, 56, 17.4, RED)
        # boiler
        p.box(-18, 17, 50, 51, body)
        for x in (9, 36):
            p.box(x - .9, 17, x + .9, 51, p.shade(0, 51, 0, 17, [(0, '#ffe9a0'), (.3, '#d99a1c'), (1, '#6d3a08')]))
        p.poly(curve([(50, 17), (57, 21), (59, 34), (57, 47), (50, 51)], 8), p.shade(0, 51, 0, 17, [(0, '#7a86ae'), (.3, STEELB), (1, '#05060a')]))
        p.disc(57.4, 34, 4.4, RED)
        p.disc(57.4, 34, 2.4, CREAM)
        p.box(12, 50, 22, 56, body)
        p.disc(17, 56, 5, p.shade(12, 61, 22, 52, [(0, '#ffe9a0'), (.5, '#d99a1c'), (1, '#6d3a08')]), squash=.8)
        p.poly([(39, 50), (47, 50), (48.6, 68), (37.4, 68)], p.shade(38, 0, 48, 0, [(0, '#7a86ae'), (.35, STEELB), (1, '#05060a')]))
        p.box(36.2, 67, 49.8, 71, p.shade(36, 0, 50, 0, [(0, '#ff7a5a'), (.4, RED), (1, DRED)]), r=1)
        p.poly([(56, 14), (68, 3), (56, 3)], RED)                                 # cow catcher
        for k in range(4):
            p.line([(56, 12.4 - k * 2.6), (58.6 + k * 2.6, 11 - k * 2.4)], BLACK, .7)
        p.lamp(60, 45, 20, (1, .95, .7), .7)
        p.box(52, 50, 60, 57, p.shade(0, 57, 0, 50, [(0, '#ffe9a0'), (1, '#b06a10')]), r=1.4)
        p.poly([(60, 50.5), (60, 56.5), (64, 58), (64, 49)], '#fff8dc')
        # cab: back wall and floor, open towards us
        p.box(-52, 16.5, -15, 66, p.shade(-52, 0, -15, 0, [(0, '#7a1f16'), (1, '#c23a14')]))
        p.box(-52, 16.5, -47, 66, BLACK)
        p.box(-47, 46, -35, 60, YEL)
        p.box(-19, 17, -15, 66, BLACK)
        arch = lambda base: [(x, base + 8 * (1 - ((x + 33) / 26) ** 2)) for x in np.linspace(-59, -7, 24)]
        p.poly(arch(66) + arch(62)[::-1], p.shade(0, 75, 0, 62, [(0, '#ff7a5a'), (.5, RED), (1, DRED)]))
        p.box(-52, 14, -13, 18.4, RED)
        for x, y in ((-24, 55), (-24, 47)):                                         # gauges
            p.disc(x, y, 3.2, '#d99a1c')
            p.disc(x, y, 2.4, CREAM)
            p.line([(x, y), (x + 1.4, y + 1.2)], RED, .5)
        # the opening
        p.poly(CUT, p.shade(-15, 0, 32, 0, [(0, '#4a0a08'), (.45, '#2a0808'), (1, '#14080c')]))
        with p.clip(CUT):
            for k in range(6):                                                       # fire tubes
                y = 23 + k * 4.6
                p.box(9, y - 1.2, 40, y + 1.2, p.shade(9, 0, 34, 0, [(0, '#ff8a2a'), (1, '#5a2a22')]))
            p.box(7, 18, 10, 50, '#8a3a1c')
            p.box(-15, 19, 7, 22, '#1a0a0c')
            for k in range(8):
                p.box(-14 + k * 2.7, 20, -12.4 + k * 2.7, 22.6, '#5a2a22')
    return Art(-107, 1, 70, 77, 11, paint, grain=.04)


@functools.lru_cache(None)
def lip():
    """The torn edge of the opening, so that it reads as a cut."""
    def paint(p):
        p.line(CUT + [CUT[0]], CREAM, 1.5)
        p.line(CUT + [CUT[0]], RED, .5)
    return Art(-18, 16, 36, 52, 11, paint)


def wheels(p, t, speed=1.):
    a = -t * 9 * speed
    for x in (-95, -80, -65):
        wheel(p, x, 6.2, 6.2, a * 2)
    for x in DRIVE:
        wheel(p, x, 12.5, 12.5, a, True)
    wheel(p, 51, 5.6, 5.6, a * 2.2)
    pin = [(x + 6.4 * math.cos(a), 12.5 + 6.4 * math.sin(a)) for x in DRIVE]
    p.line([pin[0], pin[-1]], BLACK, 3.6)
    p.line([pin[0], pin[-1]], '#c9d2ea', 2.0)
    p.box(43, 9.5, 56, 17, p.shade(0, 17, 0, 9, [(0, '#5a658c'), (1, BLACK)]), r=1)
    p.line([pin[-1], (47 + 3 * math.cos(a), 13.4)], '#c9d2ea', 1.6)
    for x, y in pin:
        p.disc(x, y, 1.7, RED)


def wheel(p, x, y, r, a, big=False):
    p.disc(x, y, r, BLACK)
    p.disc(x, y, r * .90, None, edge='#c9d2ea', ew=r * .05)
    p.disc(x, y, r * .78, p.shade(x - r, y + r, x + r, y - r, [(0, '#ff6a4a'), (.5, RED), (1, DRED)]))
    n = 10 if big else 6
    for k in range(n):
        u, v = a + 2 * math.pi * k / n, a + 2 * math.pi * (k + .62) / n
        p.poly([(x + r * .24 * math.cos(u), y + r * .24 * math.sin(u)), (x + r * .70 * math.cos(u), y + r * .70 * math.sin(u)), (x + r * .70 * math.cos(v), y + r * .70 * math.sin(v)), (x + r * .24 * math.cos(v), y + r * .24 * math.sin(v))], BLACK, .92)
    if big:
        c = a + math.pi
        p.poly([(x + r * .76 * math.cos(c + v), y + r * .76 * math.sin(c + v)) for v in np.linspace(-.7, .7, 8)], BLACK)
    p.disc(x, y, r * .2, '#c9d2ea')


def stoker(p, x, y, h, swing):
    """You, in a cream shirt and a red scarf. swing 0: at the pile, 1: at the fire door."""
    lean = mix(8, -12, swing)
    with p.at(x, y, 0, h):
        for k, tone in ((-1, '#1c2136'), (1, '#2f3856')):
            p.line([(0, .50), (.11 * k + .02, .26), (.15 * k, .03)], tone, .13)
            p.box(.15 * k - .05, 0, .15 * k + .10, .05, BLACK)
        with p.at(0, .48, lean):
            a, b = (mix(-.34, .30, swing), mix(-.02, .12, swing)), (mix(-.06, .52, swing), mix(.10, .16, swing))
            p.line([(-.04, .30), (mix(-.20, .14, swing), .12), a], '#b9a888', .10)
            p.poly(curve([(-.13, 0), (-.16, .22), (-.12, .36), (.12, .36), (.16, .22), (.13, 0)], 5), p.shade(-.16, 0, .16, 0, [(0, '#ffffff'), (.55, CREAM), (1, '#c9a870')]))
            for s in (-.07, .07):
                p.line([(s, 0), (s * 1.1, .35)], RED, .035)
            sx, sy = mix(-.80, .95, swing), mix(-.22, .16, swing)                          # shovel
            p.line([(b[0] - (sx - b[0]) * .25, b[1] + .1), (sx, sy)], '#7a3a10', .04)
            p.poly([(sx - .12, sy + .07), (sx + .12, sy + .09), (sx + .17, sy - .09), (sx - .14, sy - .09)], '#c9d2ea')
            if swing < .92:
                for k, (ox, oy, tn) in enumerate(((-.05, .10, 20), (.07, .12, -14), (.0, .20, 4))):
                    slip(p, sx + ox, sy + oy + .02, .21, tn + lean)
            p.line([(.04, .30), (mix(-.02, .30, swing), .17), b], CREAM, .10)
            p.disc(*b, .05, '#e9b184')
            p.disc(*a, .05, '#e9b184')
            p.line([(-.09, .36), (.09, .36)], RED, .08)
            p.disc(.02, .50, .105, p.shade(-.08, .6, .12, .4, [(0, '#f6cfa4'), (1, '#c98a5a')]), squash=1.1)
            p.poly(curve([(-.12, .50), (-.10, .62), (.02, .65), (.12, .60), (.12, .555), (-.02, .56), (-.06, .47)], 5), BLACK)
            p.poly([(-.10, .575), (.10, .575), (.20, .545), (.10, .605), (.02, .66), (-.10, .64)], STEELB)


def pile(p, t):
    """The tender: every ticket and receipt you ever felt bad about."""
    r = np.random.default_rng(6)
    for k, (a, b, c) in enumerate(r.random((58, 3))):
        x = -102 + 47 * a
        y = 40 + (3 + 13 * math.sin(math.pi * a) ** .7) * b + .25 * math.sin(t * 22 + k)
        slip(p, x, y, 7.5 + 4 * c, 140 * (c - .5) + 60 * (a - .5), 1)


def tongues(p, t):
    """Poster flames: three flat layers that lick at the receipts."""
    for n, (tone, h, w) in enumerate((('#c4200e', 23, 5.4), ('#ff7a12', 17, 4.6), ('#ffd23a', 10.5, 3.6), ('#fff6cf', 5, 2.4))):
        for k in range(6):
            x = -13 + k * 3.9 + (n % 2) * 1.2
            q = h * (.72 + .28 * math.sin(t * (9 + k) + k * 2.3 + n)) * (1 - .10 * abs(k - 2.4))
            s = 1.6 * math.sin(t * 7 + k * 1.9 + n)
            p.poly(curve([(x - w * .7, 20), (x - w * .62, 20 + q * .35), (x + s * .5 - w * .1, 20 + q * .7), (x + s, 20 + q), (x + w * .34, 20 + q * .55), (x + w * .7, 20 + q * .28), (x + w * .7, 20)], 5), tone, .96)


def flames(f, turn, t, power=1.):
    """Fire inside the opening; the point rides with the tilted engine."""
    c, s = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    at = lambda x, y: (x * c - y * s, x * s + y * c)
    f.fire(*at(-4, 22), 34, 22 * power, 17, 6.4, 1.0, seed=3, rate=1.6)
    f.fire(*at(-4, 22), 20, 14 * power, 13, 5.2, .9, seed=8, rate=2.0)


def smoke(f, x, y, t, turn=0., big=1., n=17, speed=1.):
    """Solid poster smoke that rolls back over the train, with half-burned slips in it."""
    balls, r = [], np.random.default_rng(2)
    for k in range(n):
        u = (k / n + t * .16 * speed) % 1
        a = r.random((n, 3))[k]
        balls.append((u, x - 118 * u ** 1.15 * big - 3 * a[0], y + (7 + 46 * u ** .7) * big * (.8 + .4 * a[1]) + 2 * math.sin(t * 2 + k), (5.5 + 23 * u ** .8) * big * (.85 + .3 * a[2])))
    balls.sort(key=lambda b: -b[0])
    f.cloud([b[1:] for b in balls], '#ffffff', '#a87f86', .98)
    with f.world() as p:
        for k, (a, b, c) in enumerate(r.random((13, 3))):
            u = (a + t * .22 * speed) % 1
            slip(p, x - 112 * u * big, y + (12 + 48 * u ** .7 * (.4 + .9 * b)) * big, (5 + 4 * c) * big, 360 * (c + t * .5 * (b - .5)), min(1, 8 * u) * cl((1 - u) * 5), char=.25 + .5 * c)
            if k % 2:
                p.disc(x - 80 * u, y + 8 + 34 * u * b, .7, '#ff7a1c', 1 - u)


def locomotive(f, t, turn=6., speed=1., shovel=1.):
    """The whole engine on its climbing track."""
    with f.world() as p:
        with p.at(0, 0, turn):
            viaduct(p, t, speed)
            pile(p, t)
    f.art(engine(), 0, 0, turn=turn)
    flames(f, turn, t)
    beat = (t * .9) % 1
    swing = ss(beat / .35) if beat < .5 else 1 - ss((beat - .55) / .35)
    with f.world() as p:
        with p.at(0, 0, turn):
            with p.clip(CUT):
                tongues(p, t)
                r = np.random.default_rng(5)
                for k in range(9):                                                        # receipts catch fire
                    a = r.random(3)
                    v = (a[0] + t * .8) % 1
                    slip(p, mix(-13, 5, a[1]) + 2 * math.sin(t * 5 + k), mix(24, 45, v), 6.5, 90 * a[2] + 200 * v, 1 - v ** 3, char=v)
                p.lamp(-4, 27, 26, (1, .7, .2), .55)
            stoker(p, -35, 18.4, 35, swing * shovel)
            wheels(p, t, speed)
    f.art(lip(), 0, 0, turn=turn)
    c, s = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    f.puffs(48 * c - 8 * s, 48 * s + 8 * c, 9, -3, 14, 5, CREAM, .5, .9, -40, seed=4)


# --- people and a carriage ------------------------------------------------------------------------------------------------------
def rider(p, x, y, h, tone=RED, face=1, arms=((-.10, .40), (.14, .42)), hair=BLACK, hat=None, sit=False, step=0., a=1., skin='#e9b184', bag=False):
    """A traveller cut from three flat shapes, lit from one side."""
    d = -.18 if sit else 0
    lite, dark = mix_hex(tone, '#ffffff', .35), mix_hex(tone, BLACK, .45)
    with p.at(x, y, 0, h, sx=h * face):
        if sit:
            p.line([(-.02, .32), (.24, .32), (.26, .04)], BLACK, .11, a)
            p.box(.22, 0, .38, .05, BLACK, a)
        else:
            for k in (-1, 1):
                p.line([(0, .46), (k * (.05 + .10 * step), .03)], '#2f3856' if k > 0 else BLACK, .10, a)
        q = arms[0]
        p.line([(-.05, .72 + d), ((q[0] - .16) * .6, (q[1] + .66 + d) / 2 - .03), q], dark, .085, a)
        p.poly(curve([(-.12, .77 + d), (.12, .77 + d), (.15, .62 + d), (.16, .34 + d), (-.16, .34 + d), (-.15, .62 + d)], 5), p.shade(-.16, 0, .16, 0, [(0, lite, a), (.45, tone, a), (1, dark, a)]))
        p.line([(0, .74 + d), (0, .82 + d)], skin, .075, a)
        p.disc(.01, .895 + d, .092, p.shade(-.08, .98 + d, .1, .82 + d, [(0, mix_hex(skin, '#ffffff', .35), a), (1, mix_hex(skin, BLACK, .2), a)]), squash=1.1)
        p.poly(curve([(-.10, .86 + d), (-.11, .97 + d), (0, 1.01 + d), (.10, .97 + d), (.09, .935 + d), (-.03, .94 + d), (-.05, .85 + d)], 6), hair, a)
        if hat:
            p.poly([(-.09, .96 + d), (-.07, 1.07 + d), (.08, 1.07 + d), (.095, .96 + d)], hat, a)
            p.poly([(-.16, .945 + d), (.17, .945 + d), (.15, .975 + d), (-.14, .975 + d)], hat, a)
        q = arms[1]
        p.line([(.05, .72 + d), (q[0] * .5 + .10, (q[1] + .66 + d) / 2 - .02), q], lite if face < 0 else tone, .085, a)
        p.disc(*q, .045, skin, a)
        if bag:
            p.box(-.30, .16, -.08, .36, '#7a3a10', a, r=.02)
            p.line([(-.24, .36), (-.22, .41), (-.16, .41), (-.14, .36)], '#7a3a10', .03, a)


def carriage(f, t, sign=0., look=0., away=0., calm=0.):
    """Inside the train: you at the window with an expensive ticket."""
    f.sky([(f.cy - 900 / f.z, '#5a1012'), (f.cy, '#b8240f'), (f.cy + 960 / f.z, '#7a1610')])
    glass = [(-46, -8), (46, -8), (46, 62), (-46, 62)]
    with f.world() as p:
        with p.clip(glass):
            p.box(-60, -20, 60, 80, p.shade(0, 66, 0, -10, [(0, '#ffb800'), (.7, '#ffe27a'), (1, '#ff8a10')]))
            x = 26 - 6 * math.sin(t * .2)
            p.lamp(x, 34, 40, (1, .97, .75), .9)
            p.disc(x, 34, 9, '#fff8dc')
    speed = 1.2 * (1 - calm)
    off = (-t * 60 * speed) % 120
    with f.world() as p:
        with p.clip(glass):
            for k in range(-2, 3):
                for n, (y, a, tone) in enumerate(((10, 6, '#f08a12'), (2, 5, '#c94c12'), (-6, 3, '#7a1a12'))):
                    o = (off * (.4 + .3 * n)) % 120 + k * 120
                    p.poly([(o - 1, -30)] + [(o + u, y + a * math.sin(2 * math.pi * u / 120 * (n + 1) + n)) for u in np.arange(0, 121, 6)] + [(o + 121, -30)], tone)
            if sign > 0:                                                                 # the place you wanted slides away behind you
                x = mix(58, -66, sign)
                p.box(x - 1.6, -20, x + 1.6, 26, BLACK)
                p.poly([(x + 20, 22), (x + 20, 42), (x - 16, 42), (x - 26, 32), (x - 16, 22)], CREAM)
                p.poly([(x + 18.4, 23.6), (x + 18.4, 40.4), (x - 15.4, 40.4), (x - 23.4, 32), (x - 15.4, 23.6)], '#1c5a8a')
                word(p, 'YOUR TOWN', x - 1.5, 28.4, 8.4, CREAM, fit=31)
        for w, tone in ((7.5, '#3a0d10'), (3.6, '#d99a1c'), (1.4, '#ffe9a0')):
            p.poly(glass, None, edge=tone, ew=w)
        p.line([(-46, 27), (46, 27)], '#d99a1c', 1.2, .0)
        for s in (-1, 1):                                                                  # curtains
            p.poly(curve([(s * 52, 66), (s * 28, 66), (s * 33, 34), (s * 42, 4), (s * 43, -10), (s * 52, -10)], 7), p.shade(s * 52, 0, s * 28, 0, [(0, '#3a0d10'), (.5, RED), (1, '#ff6a4a')]))
            p.line([(s * 34, 14), (s * 52, 10)], '#ffe9a0', 1.6)
        p.box(-80, 64, 80, 71, p.shade(0, 71, 0, 64, [(0, '#ffe9a0'), (1, '#b06a10')]))
        p.box(-80, -160, 80, -14, p.shade(0, -14, 0, -90, [(0, '#7a1610'), (1, '#2c0a10')]))
        p.box(-80, -17, 80, -13, p.shade(0, -13, 0, -17, [(0, '#ffe9a0'), (1, '#b06a10')]))


def bigrider(p, x, y, h, t, face=1, ticket_=1., look=0., price='$$$'):
    """You, large, from the side, with the ticket held up in front."""
    with p.at(x, y, 0, h, sx=h * face):
        p.poly(curve([(-.38, -1.4), (-.36, .24), (-.22, .42), (-.02, .46), (.18, .40), (.28, .20), (.30, -2.6), (-.40, -2.6)], 7), p.shade(-.36, 0, .30, 0, [(0, '#4a5476'), (.5, '#262c44'), (1, BLACK)]))
        p.poly([(-.06, .46), (.12, .44), (.10, .24), (.04, .20)], CREAM)
        p.line([(.02, .42), (.03, .54)], '#e9b184', .14)
        with p.at(.04, .55, look):
            p.disc(0, .15, .165, p.shade(-.14, .3, .18, 0, [(0, '#e9b184'), (1, '#fbdcb4')]), squash=1.12)
            p.poly([(.14, .17), (.20, .11), (.14, .08)], '#fbdcb4')
            p.poly(curve([(-.17, .10), (-.18, .26), (-.04, .35), (.12, .32), (.16, .23), (.04, .24), (-.05, .20), (-.07, .06)], 6), BLACK)
        if ticket_ > 0:
            hx, hy = .46, mix(-.28, .30, ticket_) + .008 * math.sin(t * 5)
            p.line([(-.04, .26), (.18, .02), (hx, hy)], BLACK, .15)
            p.line([(-.04, .27), (.18, .035), (hx, hy)], '#4a5476', .10)
            if face > 0:
                ticket(p, hx + .22, hy + .10, .54, 'NO REFUND', price, 7 * math.sin(t * 2), CREAM, RED)
            p.disc(hx + .01, hy + .03, .062, '#fbdcb4')


def platform(p, y=0., tone='#7a1f16'):
    p.box(-160, y - 160, 160, y, p.shade(0, y, 0, y - 60, [(0, tone), (1, '#1f0a10')]))
    p.box(-160, y - 3, 160, y, CREAM)
    p.box(-160, y - 5, 160, y - 3, RED)


def mini_engine(p, x, y, s, tone=BLACK, face=1, t=0.):
    """A small train seen from the side: engine and the first car."""
    with p.at(x, y, 0, s, sx=s * face):
        for n, x0 in enumerate((-58, -104)):
            p.box(x0, 5, x0 + 42, 26, p.shade(0, 26, 0, 5, [(0, mix_hex(tone, '#ffffff', .4)), (.3, tone), (1, mix_hex(tone, BLACK, .6))]), r=2)
            for k in range(4):
                p.box(x0 + 4 + k * 9.4, 13, x0 + 10.6 + k * 9.4, 21, '#fff3c0')
            for k in (8, 34):
                p.disc(x0 + k, 4, 4, BLACK)
                p.disc(x0 + k, 4, 1.6, CREAM)
        p.box(-12, 6, 26, 24, p.shade(0, 24, 0, 6, [(0, mix_hex(tone, '#ffffff', .45)), (.35, tone), (1, mix_hex(tone, BLACK, .6))]), r=3)
        p.box(-14, 6, 2, 32, mix_hex(tone, BLACK, .3))
        p.box(-10, 19, -2, 28, '#fff3c0')
        p.box(-17, 31, 5, 35, RED if tone != RED else BLACK)
        p.poly([(15, 23), (20, 23), (22, 35), (13, 35)], BLACK)
        p.poly([(26, 10), (35, 2), (26, 2)], RED if tone != RED else BLACK)
        for k in (-6, 6, 18):
            p.disc(k, 5.4, 5.4, BLACK)
            p.disc(k, 5.4, 3.2, RED if tone != RED else CREAM)
            p.line([(k - 3 * math.cos(t * 5), 5.4 - 3 * math.sin(t * 5)), (k + 3 * math.cos(t * 5), 5.4 + 3 * math.sin(t * 5))], BLACK, 1.)


def skis(p, x, y, s, turn=0., tone=RED):
    with p.at(x, y, turn, s):
        for k in (-1, 1):
            with p.at(0, 0, 24 * k):
                p.line(curve([(0, -1.0), (0, .8), (.03, 1.0), (.14 * k, 1.12)], 5, False), CREAM, .20)
                p.line(curve([(0, -1.0), (0, .8), (.03, 1.0), (.14 * k, 1.12)], 5, False), tone, .13)
                p.box(-.10, -.2, .10, .12, BLACK)


# --- the film ----------------------------------------------------------------------------------------------------------------------------
def draw(f):
    i, t, q = f.i, f.t, f.q
    late = cue(q, i) if '|' in LINES[i][0] else q[i][0]
    if i in (0, 14):
        s = f.since(i)
        tt = t if i == 0 else t - f.total
        z = mix(7.6, 8.1, ss(t / 3)) if i == 0 else mix(6.4, 7.6, ss(s / 1.8))
        f.view(mix(-2, -4, ss(t / 3)) if i == 0 else mix(6, -2, ss(s / 1.8)), 30, z)
        land(f, tt)
        smoke(f, 35, 74, tt)
        locomotive(f, tt)
        with f.world() as p:
            v = (tt * .45 + .35) % 1                                                        # one ticket you recognise
            ticket(p, mix(-52, -16, ss(v * 1.6)), 47 + 22 * math.sin(math.pi * cl(v * 1.6)), 27, 'MOVIE', '$14', -20 + 60 * v, CREAM, RED, 1 if v < .62 else 0)
        f.bloom(.45, 218)
        express(f, i, 'ALREADY PAID', 325, 200, delay=-1 if i == 0 else .1)
    elif i == 1:
        k = f.k(1, 0, 2.6)
        f.view(0, 14, mix(8.6, 9.3, k))
        u = .16 + .84 * cl((t - q[1][0]) / 3.4)
        carriage(f, t, sign=u)
        with f.world() as p:
            bigrider(p, -24, -30, 72, t, 1, ss((t - late + .3) / .5), look=mix(10, -8, ss((t - late + .3) / .5)), price='$250')
        f.bloom(.4, 220)
        express(f, 1, 'WRONG WAY', 300, 200, ink=RED, delay=.15, end=late - .05)
        express(f, 1, 'BUT IT COST A LOT', 300, 160, delay=late - q[1][0])
    elif i == 2:
        k = ss((t - late + .3) / .7)
        f.view(mix(-8, -13, k), mix(33, 33, k), mix(12, 15.5, k))
        land(f, t)
        smoke(f, 35, 74, t)
        locomotive(f, t)
        f.bloom(.6, 200)
        express(f, 2, 'THE FUEL', 310, 200, ink=RED, delay=.15, end=late - .05)
        express(f, 2, 'GONE MONEY', 310, 190, delay=late - q[2][0])
    elif i in (3, 4, 5):
        z = f.track([(3, (8.0, 30)), (4, (8.6, 32)), ((4, 1.6), (9.0, 32)), (5, (9.6, 32))], .8)
        f.view(0, z[1], z[0])
        f.sky([(f.cy - 1000 / f.z, '#c23a10'), (-20, '#ff8a10'), (20, '#ffc51f'), (120, '#ffb800')])
        with f.world() as p:
            for n in range(26):
                a = 2 * math.pi * n / 26 + t * .04
                p.poly([(0, 34), (170 * math.cos(a), 34 + 170 * math.sin(a)), (170 * math.cos(a + .12), 34 + 170 * math.sin(a + .12))], SUN, .45)
            platform(p, -12)
            if i == 3:
                a = eo(cl(f.since(3, -.12) / .45))
                b = eo(cl(f.since(3, .12) / .45))
            else:
                a = b = 1
            slam = cl((t - q[5][0] - .05) / .22) if i == 5 else 0
            fun = ss((t - late + .1) / .3) if i == 4 else 0
            for x, on, top, price, turn, tone, ink in ((-27, a, 'MICHIGAN', '$100', 4, CREAM, RED), (27, b, 'WISCONSIN', '$50', -4, CREAM, '#1c5a8a')):
                y = 40 + 90 * (1 - on)
                hop = 5 * abs(math.sin(t * 8)) * fun if x > 0 else -2 * fun
                skis(p, x, y + 26 + hop, 15, 8 * math.sin(t * (9 if x > 0 and fun else 2)), ink)
                ticket(p, x, y + hop, 49, top, price, turn + (5 * math.sin(t * 8) * fun if x > 0 else 0), tone, ink, band=ink)
                if x > 0 and fun > 0:
                    for n in range(14):
                        v = (t * .8 + n / 14) % 1
                        u = 2 * math.pi * n / 14
                        p.box(x + 34 * v * math.cos(u) - 1.2, y + 8 + 34 * v * math.sin(u) - 1.2, x + 34 * v * math.cos(u) + 1.2, y + 8 + 34 * v * math.sin(u) + 1.2, (RED, CREAM, '#1c5a8a')[n % 3], fun * (1 - v))
            rider(p, 0, -12, 40, '#2f3856', 1 if math.sin(t * 2.5) > 0 else -1, ((-.24, .62), (.26, .64)))
            if i == 3:
                k = ss((t - late - .1) / .3)
                if k > 0:
                    with p.at(0, 7, -5, k):
                        p.box(-30, -9, 32, 7, BLACK, .4)
                        p.box(-31, -7, 31, 9, RED)
                        word(p, 'SAT + SUN', 0, -4.4, 12, CREAM, fit=54)
            if slam > 0:                                                                             # the shutter comes down
                y = mix(120, 4, slam ** 2)
                p.box(-64, y, 64, y + 130, BLACK)
                for n in range(20):
                    p.box(-64, y + n * 6, 64, y + n * 6 + 5.6, p.shade(0, y + n * 6 + 6, 0, y + n * 6, [(0, '#aab4d6'), (.4, STEELB), (1, BLACK)]))
                p.box(-64, y - 4, 64, y + .6, RED)
                word(p, 'NO REFUNDS', 0, y + 22, 24, CREAM, fit=100)
        if i == 5:
            f.shake(9 * max(0, 1 - abs(t - q[5][0] - .32) / .22))
        f.bloom(.4, 222)
        if i == 3:
            express(f, 3, 'TWO TICKETS', 300, 190, delay=.15, end=late - .05)
            express(f, 3, 'ONE WEEKEND', 300, 190, ink=RED, delay=late - q[3][0])
        elif i == 4:
            express(f, 4, '$100 OR $50', 300, 190, delay=.1, end=late - .05)
            express(f, 4, 'MORE FUN', 300, 200, ink='#1c5a8a', delay=late - q[4][0])
        else:
            express(f, 5, 'PICK ONE', 300, 210, ink=RED, delay=late - q[5][0])
    elif i == 6:
        k = cl((t - q[6][0] - .1) / 2.3)
        f.view(0, 24, mix(7.9, 8.5, ss(f.since(6) / 3)))
        f.sky([(f.cy - 1000 / f.z, '#5a1012'), (-30, '#ff8a10'), (20, '#ffc51f'), (120, '#ffb800')])
        with f.world() as p:
            p.lamp(0, 60, 90, (1, .95, .7), .7)
            for s, tone, n, name, yy in ((-1, RED, 33, '$100', 54), (1, '#1c5a8a', 28, '$50', 54)):
                x0 = s * 32
                p.box(x0 - 29, -22, x0 + 29, 66, BLACK, .16, r=2)
                p.poly([(x0 - 26, 66), (x0 - 26, 86), (x0 + 26, 86), (x0 + 26, 66)], tone)                 # end of a carriage, door open
                p.poly([(u, 86 + 6 * (1 - ((u - x0) / 27) ** 2)) for u in np.linspace(x0 - 27, x0 + 27, 16)], mix_hex(tone, BLACK, .4))
                word(p, name + ' TRIP', x0, 69.6, 13, CREAM)
                m = 0
                for c in range(n):
                    row, cc = divmod(c, 7)
                    on = cl(k * 1.9 - .9 * c / 33)
                    if on <= 0:
                        continue
                    m += 1
                    gx, gy = x0 + (cc - 3) * 7.8 + (row % 2) * 1.2, 32 - row * 12.8
                    x, y = mix(0, gx, eo(on)), mix(-60, gy, eo(on))
                    rider(p, x, y, 15.5, (RED, '#2f3856', '#d9541c', '#7a3a10', '#1c5a8a')[(c * 3 + (s > 0)) % 5], -s, step=.8 * math.sin(t * 14 + c) * (on < 1), hair=(BLACK, '#7a3a10', '#4a5476')[c % 3])
                word(p, str(m), x0, 50.4, 14, tone, 1)
        f.bloom(.4, 222)
        express(f, 6, '33 OF 61', 290, 200, ink=RED, delay=.2, end=late - .05)
        express(f, 6, 'LESS FUN', 290, 200, ink=RED, delay=late - q[6][0])
    elif i == 7:
        burn = cl((t - q[7][0] - .1) / 2.3)
        f.view(0, 30, mix(8.8, 9.6, burn))
        f.sky([(f.cy - 1000 / f.z, '#1a0a0c'), (0, '#7a1610'), (60, '#e3281c'), (130, '#ff8a10')])
        with f.world() as p:
            for x, top, price, ink, turn in ((-27, 'MICHIGAN', '$100', RED, 4), (27, 'WISCONSIN', '$50', '#1c5a8a', -4)):
                edge = mix(-2, 78, burn)
                with p.clip([(x - 32, edge)] + [(x - 32 + 64 * k / 14, edge + 2.4 * math.sin(k * 2.3 + t * 8 + x)) for k in range(15)] + [(x + 32, 130), (x - 32, 130)]):
                    skis(p, x, 60, 15, 4 * math.sin(t * 3), ink)
                    ticket(p, x, 34, 49, top, price, turn, CREAM, ink, band=ink)
                pts = [(x - 24 + 48 * k / 14, edge + 2.4 * math.sin((k * 48 / 64 + 1.75) * 2.3 + t * 8 + x)) for k in range(15)]
                if burn < .98:
                    p.line(pts, BLACK, 2.4)
                    p.line([(a, b + .9) for a, b in pts], '#ffb020', 1.0)
        with f.world() as p:                                                                                      # two heaps of ash
            for x in (-27, 27):
                p.poly([(x - 25, -8)] + [(x - 25 + 50 * k / 16, -8 + (2 + 11 * burn) * math.sin(math.pi * k / 16) * (.8 + .2 * math.sin(k * 2.7))) for k in range(17)] + [(x + 25, -8)], '#2c1216')
                for k in range(9):
                    v = (t * .5 + k / 9) % 1
                    slip(p, x + 20 * math.sin(k * 2.4) + 3 * math.sin(t * 3 + k), mix(0, 80, v), 6, 300 * v + 40 * k, (1 - v) * cl(burn * 4), char=.9)
        for x in (-27, 27):
            f.fire(x, mix(-6, 64, burn), 30, 28, 46, 7.5, 1, seed=int(x + 40), rate=1.4)
            f.fire(x, -4, 20, 24, 40, 6, .9, seed=int(x + 50), rate=1.2)
        f.rain(50, 14, .5, '#ffb020', 110, -20, -60, 60, .8, seed=9, slant=-.3)
        f.bloom(.7, 190)
        express(f, 7, 'GONE', 310, 230, ink=RED, delay=.1, end=late - .05)
        express(f, 7, 'BOTH WAYS', 310, 200, ink=RED, delay=late - q[7][0])
    elif i == 8:
        k = ss((t - late + .1) / .5)
        f.view(mix(0, 4, k), mix(16, 20, k), mix(8.8, 10.0, k))
        carriage(f, t)
        with f.world() as p:
            bigrider(p, -22, -34, 76, t, 1, 0, look=mix(0, 9, k))
            y = 30 + 3 * math.sin(t * 2.4)
            g = .55 + .25 * math.sin(t * 5)
            p.lamp(24, y, 44, (1, .95, .7), g * .8)
            with p.at(24, y, 5 * math.sin(t * 1.7)):                                                       # the ghost of the ticket
                p.poly([(-17, 13), (17, 13)] + [(17 - 34 * n / 8, -14 - (6 if n % 2 else 0) + 2 * math.sin(t * 6 + n)) for n in range(9)], CREAM, .90)
                p.box(-14, 5, 14, 10.4, RED, .85)
                word(p, 'SPENT', 0, 5.8, 4.6, CREAM)
                p.disc(-5.4, -1, 1.9, BLACK)
                p.disc(5.4, -1, 1.9, BLACK)
                p.disc(0, -6.8, 1.6 + .8 * abs(math.sin(t * 9)) * k, BLACK, squash=1.3)
            if k > 0:
                with p.at(13, 53, -4, .4 + .6 * k):
                    p.poly([(4, -4), (9, -13), (13, -4)], CREAM)
                    p.box(-26, -5, 26, 10, CREAM, r=5)
                    word(p, "DON'T WASTE ME", 0, -1.4, 8.6, RED, fit=45)
        f.bloom(.5, 212)
        express(f, 8, 'BUYS NOTHING', 275, 180, delay=.1, end=late - .05)
        express(f, 8, 'STILL TALKS', 275, 190, ink=RED, delay=late - q[8][0])
    elif i == 9:
        n = 98 * cl((t - q[9][0] - .1) / 1.9)
        f.view(0, 34, mix(8.6, 8.0, ss(f.since(9) / 2.6)))
        f.sky([(f.cy - 1000 / f.z, '#a82a12'), (-20, '#e06a14'), (40, '#ffc51f'), (120, '#ffb800')])
        with f.world() as p:                                                                                 # ninety-eight wagons on one switchback track
            path = []
            for row in range(8):
                y, d = 86 - row * 13.4, 1 if row % 2 == 0 else -1
                path += [(x * d, y) for x in np.linspace(-54, 54, 30)]
                if row < 7:
                    path += [(d * (54 + 6.7 * math.cos(u)), y - 6.7 + 6.7 * math.sin(u)) for u in np.linspace(math.pi / 2, -math.pi / 2, 12)[1:-1]]
            path = np.array(path)
            p.line([tuple(a) for a in path], '#7a1610', 4.2)
            p.line([tuple(a) for a in path], '#ffe27a', 1.0, dash=[1.4, 1.4])
            run = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(path, axis=0).T))])
            head = mix(0, run[-1] * .99, cl((t - q[9][0] - .1) / 1.9))
            step = run[-1] / 99.5
            for k in range(98):
                s = head - k * step
                if s < 0:
                    break
                x, y = np.interp(s, run, path[:, 0]), np.interp(s, run, path[:, 1])
                x2, y2 = np.interp(s + 1, run, path[:, 0]), np.interp(s + 1, run, path[:, 1])
                a = math.degrees(math.atan2(y2 - y, x2 - x))
                with p.at(x, y, a):
                    p.box(-3.9, -2.9, 3.9, 2.9, BLACK if k else RED, r=.8)
                    p.box(-3.1, -2.1, 3.1, 2.1, ('#fffdf2', '#ffd98a', '#ffb45a')[k % 3] if k else YEL, r=.5)
                    p.line([(-1.8, .7), (1.8, .7)], BLACK, .5, .6)
                    p.line([(-1.8, -.7), (.8, -.7)], BLACK, .5, .6)
        f.bloom(.3, 230)
        express(f, 9, f'{int(round(n))} RESULTS', 270, 190, ink=RED, delay=.1, end=late + .55)
        express(f, 9, 'SAME PULL', 270, 200, delay=late - q[9][0] + .57)
    elif i == 10:
        s = f.since(10)
        go = cl(s / max(.6, q[10][1] - q[10][0] - .15))
        f.view(0, 26, 8.4)
        land(f, t, 2.6, low=-10)
        with f.world() as p:
            platform(p, -16)
            pos = go * 4.0
            for n in reversed(range(5)):                                                                       # five signs, each closer and bigger
                d = n - pos
                if d < -.55:
                    continue
                w = 1 / (1 + max(-.4, d) * .85)
                x, y = 30 * (1 - w) * (1 if n % 2 else -1) * 1.5, 26 + 8 * w
                h = 32 * w
                p.box(x - 1.6 * w, -20, x + 1.6 * w, y, BLACK, cl((d + .55) * 5))
                p.box(x - h * 1.0, y - h * .5, x + h * 1.0, y + h * .62, BLACK, cl((d + .55) * 5), r=h * .1)
                p.box(x - h * .95, y - h * .45, x + h * .95, y + h * .57, RED if n == 4 else CREAM, cl((d + .55) * 5), r=h * .08)
                word(p, f'YEAR {n + 1}', x, y - h * .28, h * .66, CREAM if n == 4 else BLACK, cl((d + .55) * 5), fit=h * 1.7)
                if n == int(pos + .5) or n == 4:
                    pass
        f.bloom(.4, 222)
        express(f, 10, 'ONE MORE YEAR', 285, 175, delay=.1, end=late - .05)
        express(f, 10, 'AND ANOTHER', 285, 180, ink=RED, delay=late - q[10][0])
    elif i == 11:
        k = ss((t - late + .15) / .6)
        f.view(mix(0, 3, k), mix(12, 24, k), mix(9.0, 10.6, k))
        carriage(f, t, calm=.6 * k)
        with f.world() as p:
            bigrider(p, -24, mix(-30, -26, k), 72, t, 1, 1 - ss(f.since(11, .3) / .6), look=mix(-14, 12, k))
            if k > 0:                                                                                              # outside: birds, a road home
                for n in range(6):
                    x, y = 40 - ((t * 9 + n * 13) % 70), 44 + 7 * math.sin(n * 2.4)
                    w = 2.6 * math.sin(t * 9 + n)
                    p.line([(x - 3.4, y + w), (x, y), (x + 3.4, y + w)], BLACK, .8, k * cl((x + 14) / 8))
        f.bloom(.45, 215)
        express(f, 11, 'PUT IT AWAY', 285, 190, delay=.15, end=late - .05)
        express(f, 11, 'LOOK OUT THERE', 285, 170, ink=RED, delay=late - q[11][0])
    elif i in (12, 13):
        leave = ss(f.since(13, .55) / 1.3) if i == 13 else 0
        z = f.track([(12, (0, 8.6)), ((12, 1.6), (4, 9.3)), (13, (-8, 9.6))], 1.0)
        f.view(z[0], 26, z[1])
        land(f, t, .05, low=-14, glow=(-18, 60))
        with f.world() as p:
            roll = 150 * leave ** 2
            x0 = 16 + roll
            tone = '#b8240f'                                                                                         # the waiting carriage
            p.box(x0 - 30, -14, x0 + 90, 62, p.shade(0, 62, 0, -14, [(0, '#ff7a5a'), (.16, RED), (.7, tone), (1, '#5a1012')]), r=5)
            p.poly(curve([(x0 - 32, 60), (x0 + 20, 70), (x0 + 92, 60)], 8), '#3a0d10')
            p.box(x0 - 30, 16, x0 + 90, 19, '#ffe9a0')
            p.box(x0 - 22, -14, x0 + 6, 50, '#fff3c0')
            p.lamp(x0 - 8, 18, 40, (1, .95, .7), .6)
            p.box(x0 - 26, -14, x0 - 22, 50, '#7a1610')
            for n in range(3):
                p.box(x0 + 14 + n * 26, 24, x0 + 34 + n * 26, 48, BLACK, r=2)
                p.box(x0 + 15.4 + n * 26, 25.4, x0 + 32.6 + n * 26, 46.6, '#ffd24a', r=1.4)
            platform(p, -14)
            p.box(-58, -14, -54, 74, BLACK)                                                                            # a signal
            p.disc(-56, 66, 9, BLACK)
            p.disc(-56, 66, 6.4, '#3fae5a' if i == 12 else RED)
            p.lamp(-56, 66, 22, (.4, 1, .5) if i == 12 else (1, .3, .2), .6)
            if i == 12:
                rider(p, -24, -14, 56, '#1c5a8a', 1, ((-.12, .40), (.22, .56 + .02 * math.sin(t * 3))), bag=True, hat='#262c44')
                k = ss((t - late) / .3)
                for n in range(3):
                    word(p, '?', -26 + (n - 1) * 13, 48 + 3 * math.sin(t * 4 + n) + (4 if n == 1 else 0), 15 * k, (RED, BLACK, RED)[n], k)
            else:
                walk = ss(f.since(13, .05) / .75)
                rider(p, mix(9, -30, walk), -14, 58, '#1c5a8a', -1, ((-.14, .40), (.20, .40)), bag=True, hat='#262c44', step=math.sin(t * 11) * (walk < 1))
        if leave > 0:
            f.puffs(20 + 150 * leave ** 2, 0, 16, 26, 60, 10, CREAM, .6, .7, -30, seed=5)
        f.bloom(.45, 215)
        if i == 12:
            express(f, 12, 'WOULD YOU?', 290, 200, delay=late - q[12][0] - .2)
        else:
            express(f, 13, 'GET OFF HERE', 290, 185, ink=RED, delay=late - q[13][0] - .3)


def cover(f):
    f.t = .62
    f.view(-3, 27, 7.5, 1180)
    land(f, .62)
    smoke(f, 35, 74, .62)
    locomotive(f, .24)
    with f.world() as p:
        ticket(p, -48, 74, 34, 'MOVIE', '$14', -12, CREAM, RED)
    f.bloom(.5, 215)
    express(f, 0, 'STILL ON', 375, 210, still=True)
    express(f, 0, 'THE WRONG ONE', 575, 175, ink=RED, still=True)


def sound(m):
    q, at = m.q, m.at
    m.score('machine', energy=.95)

    def chug(t0, t1, gap=.18, g=.4):
        for k in range(int((t1 - t0) / gap)):
            m.fx(m.rush(.13, 300, 2600), t0 + gap * k, g * (1.2 if k % 4 == 0 else .7), (-1) ** k * .15)
            if k % 4 == 0:
                m.fx(m.knock(70), t0 + gap * k, g * .8)

    def whistle(t, d=.9, g=.4):
        for h in (587, 740, 880):
            m.fx(np.sin(2 * np.pi * h * np.arange(int(d * 48000)) / 48000) * np.hanning(int(d * 48000)) ** .4 * .3, t, g)
    chug(0, q[0][1] + .1)
    whistle(.05, 1.0, .55)
    m.fx(m.boom(1.8, 40), 0, .6)
    chug(at(1), at(2), .16, .25)
    m.fx(m.whoosh(1.4, 200, 2600), at(1) + .5, .5)
    m.fx(m.ping(76, 1.), cue(q, 1), .4)
    m.fx(m.flames(q[2][1] - at(2) + .3), at(2), 1.2)
    m.fx(m.clank(190), at(2) + .35, .7)
    m.fx(m.boom(1.8, 42), cue(q, 2), .8)
    for k in (.1, .45):
        m.fx(m.whoosh(.4, 300, 3000), at(3) + k - .1, .5)
        m.fx(m.knock(160), at(3) + k + .2, .8, k - .3)
    m.fx(m.knock(100), cue(q, 3) + .15, .9)
    late = cue(q, 4)
    m.fx(m.boom(1., 50), at(4) + .3, .5, -.4)
    for k in range(7):
        m.fx(m.ping((72, 76, 79, 84)[k % 4], .6), late + .12 * k, .3, .4)
    m.fx(m.rush(.4, 400, 3000), at(5), .7)
    m.fx(m.clank(120), at(5) + .27, 1.)
    m.fx(m.boom(1.6, 40), at(5) + .27, .9)
    for k in range(33):
        m.fx(m.knock(240 + 30 * (k % 5)), at(6) + .15 + .068 * k, .22, -.5)
        if k < 28:
            m.fx(m.knock(300 + 30 * (k % 4)), at(6) + .18 + .078 * k, .18, .5)
    m.fx(m.bell(1.6, 523), cue(q, 6) + .1, .4)
    m.fx(m.flames(q[7][1] - at(7) + .4), at(7), 1.4)
    m.fx(m.whoosh(1.2, 200, 2000), at(7), .6)
    late = cue(q, 8)
    chug(at(8), at(9), .16, .16)
    for k in range(6):
        m.fx(m.rush(.18, 2500, 8000), late + .16 * k, .35, .4)
    for k in range(20):
        m.fx(m.tick(900 + 40 * k), at(9) + .1 + .095 * k, .35, (k % 5 - 2) * .2)
    chug(at(9), at(10), .14, .2)
    m.fx(m.bell(1.5, 659), cue(q, 9) + .5, .4)
    d = (q[10][1] - at(10)) / 5
    for k in range(5):
        m.fx(m.whoosh(.4, 300, 4000 + 400 * k), at(10) + d * k, .6, (-1) ** k * .4)
        m.fx(m.knock(130 - 12 * k), at(10) + d * k + .2, .8)
    m.fx(m.rush(.4, 1500, 7000), at(11) + .3, .5)
    for k in range(4):
        m.fx(m.ping((67, 71, 74, 79)[k], 1.6), cue(q, 11) + .12 * k, .3)
    m.fx(m.rush(1.8, 200, 900), at(12), .5)
    m.fx(m.ping(74, 1.2), cue(q, 12), .45)
    m.fx(m.bell(1.8, 440), at(13) + .05, .5)
    for k in range(4):
        m.fx(m.knock(200), at(13) + .1 + .17 * k, .5)
    whistle(at(13) + .7, .8, .4)
    chug(at(13) + .7, at(14), .2, .4)
    chug(at(14), m.seconds - .02, .18, .4)
