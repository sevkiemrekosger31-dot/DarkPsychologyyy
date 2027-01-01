"""The auction house with a river for a floor: hall, water, boat, bidders, paddles and everything that goes under the hammer. Units are feet, y = 0 is the water."""
import functools
import math

import numpy as np

from studio.cut import C, Art, cl, col, eo, mix, ss
from studio.mind import curve, mix_hex, rgb

# Ivory and emerald outside, brass light, coral against ultramarine in the boat.
IVORY, CREAM, EMERALD, BRASS, INK, NIGHT = '#f0e4c8', '#fff8e6', '#0f6f62', '#e0a93e', '#14201f', '#0b1733'
DEEP, MID, LIGHT, FOAM = '#04282b', '#0d6a66', '#35c9b0', '#eafff7'
YOU, SHE, WOOD, DARKWOOD, MONEY, ALERT = '#ff6b4f', '#4763e6', '#8a4a2c', '#3c1c14', '#8fcf98', '#ff3d4a'
SKIN, SKIN2 = '#f0c6a4', '#b9825e'


def shade_of(c, k):
    return mix_hex(c, '#ffffff', min(1, k - 1)) if k > 1 else tuple(v * k for v in rgb(c))


def ink(p, text, x, y, h, colour=INK, a=1., font='Anton', align='c', turn=0., fit=None, edge=None, ew=.1):
    """Letters painted on things in the world: y is the base line, h the size in feet."""
    if a <= 0:
        return
    c = p.c
    c.save()
    c.translate(x, y)
    c.rotate(math.radians(turn))
    c.scale(1, -1)
    c.select_font_face(font)
    c.set_font_size(h)
    w = c.text_extents(text)[4]
    if fit and w > fit:
        c.scale(fit / w, fit / w)
    c.new_path()
    c.move_to({'c': -w / 2, 'l': 0, 'r': -w}[align], 0)
    if edge:
        c.text_path(text)
        c.set_line_join(C.LINE_JOIN_ROUND)
        c.set_source_rgba(*col(edge, a))
        c.set_line_width(h * ew * 2)
        c.stroke_preserve()
        c.set_source_rgba(*col(colour, a))
        c.fill()
    else:
        c.set_source_rgba(*col(colour, a))
        c.show_text(text)
    c.restore()


# --- water -----------------------------------------------------------------------------------
def wave(x, t, speed=2., amp=.2):
    return amp * (math.sin(x * .55 - t * speed * .8) + .5 * math.sin(x * 1.37 - t * speed * 1.5 + 1.3) + .25 * math.sin(x * 2.9 - t * speed * 2.2))


def water(p, t, x0, x1, level=0., bottom=-14., speed=2., amp=.2, deep=DEEP, mid=MID, light=LIGHT, streaks=46, a=1., seed=5, foam=.5, n=90):
    """A cut through a river: bright skin, dark belly, threads of current. level may be a function of x."""
    top = level if callable(level) else (lambda x: level)
    xs = np.linspace(x0, x1, n)
    skin = [(x, top(x) + wave(x, t, speed, amp)) for x in xs]
    hi, lo = max(q[1] for q in skin), min(q[1] for q in skin)
    p.poly(skin + [(x1, bottom), (x0, bottom)], p.shade(0, hi, 0, max(bottom, lo - 13), [(0, light), (.10, mix_hex(light, mid, .7)), (.38, mid), (1, deep)]), a)
    r, span = np.random.default_rng(seed), x1 - x0
    for u, d, e in r.random((streaks, 3)):
        x = x0 + (u * span + t * speed * (1.1 + 1.3 * e)) % span
        y = top(x) - .5 - (min(hi - bottom, 12) - 1) * d ** 1.6
        q = (.8 + 2.6 * e) * (1 + speed * .06)
        x2 = min(x1, x + q)
        edge = cl((x - x0) / 3) * cl((x1 - x2) / 3)
        p.line([(v, top(v) - top(x) + y + .5 * wave(v, t, speed, amp) * (1 - d)) for v in np.linspace(x, x2, 6)], FOAM, .05 + .07 * (1 - d), (.34 - .24 * d) * edge * a)
    p.line([(x, y - .22) for x, y in skin], light, .20, .55 * a)
    p.line(skin, FOAM, .13, .9 * a)
    for u, e in r.random((int(span * foam), 2)):
        x = x0 + (u * span + t * speed * 1.6) % span
        p.disc(x, top(x) + wave(x, t, speed, amp) + .05, .07 + .15 * e, FOAM, .8 * a * cl((x - x0) / 2) * cl((x1 - x) / 2), squash=.7)


def falls(p, t, x, y, depth, out=7., thick=2.4, seed=3, a=1., speed=26.):
    """Water that leaves the edge at (x, y) and drops, seen from the side."""
    def arc(u, s):
        return x - .4 + (out * (.55 + .45 * s)) * (1 - math.exp(-2.4 * u)) + .2 * math.sin(u * 20 - t * 9 + s * 4) * u, y - thick * (1 - s) * (1 - u) ** 3 - depth * u ** 1.6
    us = np.linspace(0, 1, 34)
    front, back = [arc(u, 1) for u in us], [arc(u, 0) for u in us]
    p.poly(front + back[::-1], p.shade(0, y, 0, y - depth, [(0, LIGHT, .98), (.25, '#56d9c6', .92), (.7, '#9ff0e2', .7), (1, FOAM, .1)]), a)
    r = np.random.default_rng(seed)
    for s, b, e in r.random((54, 3)):
        u0 = (b + t * speed / depth * (.5 + .4 * e)) % 1.15
        u1 = min(1, u0 + .05 + .10 * e)
        if u0 < 1:
            p.line([arc(u, s) for u in np.linspace(u0, u1, 5)], FOAM, .10 + .22 * e, (.75 * (1 - u0) + .12) * a)
    p.line(front, FOAM, .24, .7 * a)


def ripple(p, x, y, r, t, a=.8, tone=FOAM):
    for k in range(2):
        u = (t * .5 + k * .5) % 1
        p.disc(x, y, r * (.7 + .9 * u), None, a * (1 - u), edge=tone, ew=.06 + .03 * r, squash=.24)


def splash(p, x, y, t, r=1., seed=1, n=9):
    """Drops around a paddle that hits the water."""
    for u, d, e in np.random.default_rng(seed).random((n, 3)):
        k = (t * 1.7 + u) % 1
        p.disc(x + (d - .5) * 2.6 * r * (.4 + k), y + r * (1.6 * k - 2.1 * k * k) * (1 + e), .05 * r + .10 * r * e * (1 - k), FOAM, 1 - k)


# --- people ------------------------------------------------------------------------------------
def reach(ax, ay, tx, ty, l1, l2, bend):
    dx, dy = tx - ax, ty - ay
    d = math.hypot(dx, dy) or 1e-6
    r = min(d, (l1 + l2) * .995)
    u, v = dx / d, dy / d
    k = (l1 * l1 - l2 * l2 + r * r) / (2 * r)
    s = math.sqrt(max(0, l1 * l1 - k * k)) * bend
    return (ax + u * k - v * s, ay + v * k + u * s), (ax + u * r, ay + v * r)


def guest(p, x, y, h=5.8, top=YOU, legs='#26324a', skin=SKIN, hair='#33211c', face=1, step=0., lean=0., sit=False, near=None, far=None, bend=(-1, -1), style='short',
          dress=False, tie=None, coat=False, apron=None, a=1., grey=0., cap=None):
    """A faceless bidder. near and far are world points for the hands (None: hanging). sit puts the hips at y + .28 h and leaves the legs to the seat."""
    if h <= 0 or a <= 0:
        return
    if grey:
        top, legs, skin, hair = (mix_hex(c, '#3c5a5c', grey) for c in (top, legs, skin, hair))
    turn, up = math.radians(-lean * face), -.19 if sit else 0.

    def local(q):
        dx, dy = q[0] - x, q[1] - y
        return (dx * math.cos(turn) + dy * math.sin(turn)) / (h * face), (-dx * math.sin(turn) + dy * math.cos(turn)) / h
    dim, lit, edge = shade_of(top, .70), shade_of(top, 1.16), shade_of(top, .46)
    with p.at(x, y, -lean * face, h, sx=h * face):
        sy = .772 + up

        def arm(target, tone, b, off):
            e, w = reach(off, sy, *(target or (off + .045, sy - .31)), .17, .16, b)
            p.line([(off, sy), e, w], edge, .092, a)
            p.line([(off, sy), e, w], tone, .076, a)
            an = math.atan2(w[1] - e[1], w[0] - e[0])
            p.line([(w[0] - .012 * math.cos(an), w[1] - .012 * math.sin(an)), w], CREAM, .070, a)
            p.disc(w[0] + .022 * math.cos(an), w[1] + .022 * math.sin(an), .036, skin, a)
        arm(local(far) if far else None, dim, bend[1], -.045)
        for s_ in (-1, 1):
            tone = shade_of(legs if not dress else skin, .72 if s_ < 0 else 1.)
            if sit:
                p.line([(0, .29), (.22, .30)], tone, .11, a)
                p.line([(.22, .29), (.235, .05)], tone, .078, a)
                p.line([(.235, .024), (.315, .024)], '#10141c', .046, a)
            else:
                k = s_ * (.042 + .17 * step)
                knee, foot = (k * .55 + .03 * abs(step), .255), (k, .05 + .06 * max(0, -s_ * step))
                w0 = .104 if not dress else .056
                p.line([(s_ * .024, .47), knee], tone, w0, a)
                p.line([knee, foot], tone, w0 * .76, a)
                p.line([(foot[0] - .01, foot[1] - .024), (foot[0] + .07, foot[1] - .024)], '#10141c', .046, a)
        hem, flare = (.27 + up * .5, .165) if dress else (.36 + up * .7, .125) if coat else (.43 + up, .100)
        body = curve([(-.066, .828 + up), (.060, .828 + up), (.112, .775 + up), (.116, .66 + up), (.090, .55 + up), (flare, hem), (-flare, hem), (-.092, .55 + up), (-.118, .66 + up), (-.114, .775 + up)], 6)
        p.poly(body, p.shade(-.13, 0, .13, 0, [(0, edge), (.30, dim), (.62, top), (1, lit)]), a, edge=edge, ew=.008)
        if tie or coat:
            p.poly([(.004, .830 + up), (.066, .824 + up), (.060, .63 + up)], CREAM, a)
            if tie:
                p.poly([(.036, .815 + up), (.058, .815 + up), (.066, .70 + up), (.054, .665 + up), (.042, .70 + up)], tie, a)
            p.line([(-.002, .830 + up), (.058, .625 + up)], edge, .013, a)
        else:
            p.line([(-.022, .828 + up), (.036, .785 + up), (.064, .824 + up)], CREAM, .022, a)
        if apron:
            p.poly([(-.03, .74 + up), (.112, .74 + up), (.125, hem), (-.05, hem)], apron, a)
        p.line([(.010, .815 + up), (.014, .868 + up)], shade_of(skin, .76), .060, a)
        hx, hy = .024, .918 + up
        p.disc(hx, hy, .066, p.shade(hx - .06, 0, hx + .06, 0, [(0, shade_of(skin, .74)), (.45, shade_of(skin, .94)), (1, shade_of(skin, 1.14))]), a, squash=1.14)
        cut = {'short': [(-.050, -.018), (-.064, .040), (-.030, .082), (.036, .086), (.070, .052), (.050, .036), (-.004, .038), (-.026, .006)],
               'long': [(-.050, .030), (-.040, .074), (.022, .090), (.070, .052), (.050, .038), (-.004, .042), (-.026, .000), (-.036, -.090), (-.096, -.088), (-.084, -.02)],
               'bun': [(-.050, -.010), (-.062, .040), (-.028, .080), (.036, .084), (.070, .050), (.050, .036), (-.004, .040), (-.024, .006)],
               'bald': [(-.060, .002), (-.054, .030), (-.038, .018), (-.034, -.020), (-.050, -.030)]}[style]
        p.poly(curve([(hx + u, hy + v) for u, v in cut], 7), hair, a)
        if style == 'bun':
            p.disc(hx - .066, hy + .056, .032, hair, a)
        if cap:
            p.poly(curve([(hx - .070, hy + .034), (hx - .060, hy + .088), (hx + .014, hy + .104), (hx + .066, hy + .070), (hx + .070, hy + .036)], 6), cap, a)
            p.line([(hx + .04, hy + .040), (hx + .118, hy + .030)], shade_of(cap, .7), .020, a)
        p.disc(hx - .014, hy - .006, .013, shade_of(skin, .78), a)
        arm(local(near) if near else None, top, bend[0], .018)


LOOKS = [('#c9564a', SKIN, '#2b1a16', 'short'), ('#3f8f86', SKIN2, '#17100e', 'long'), ('#d79a3c', SKIN, '#7a4a24', 'bun'), ('#7a5aa8', '#8a5a40', '#120c0c', 'short'), ('#5b86b8', SKIN, '#b9b0a4', 'bald'),
         ('#a8475e', SKIN2, '#3a2018', 'bun'), ('#4f7a4a', SKIN, '#d8b46a', 'long'), ('#36456a', SKIN, '#54301e', 'short'), ('#b87a5a', '#8a5a40', '#1a1010', 'long'), ('#8a9aa0', SKIN, '#e4ddd0', 'short')]


def someone(p, n, x, y, h=5.6, **k):
    top, skin, hair, style = LOOKS[n % len(LOOKS)]
    guest(p, x, y, h, **{**dict(top=top, skin=skin, hair=hair, style=style, dress=style in ('long', 'bun') and n % 3 != 0, tie=None if style in ('long', 'bun') else ('#c94a3a', '#e0a93e', '#2f8f7a')[n % 3]), **k})


# --- paddles, boat ---------------------------------------------------------------------------------
def disc_paddle(p, x, y, r, number, tone, turn=0., a=1.):
    """The round number of a bidder."""
    p.disc(x, y, r, shade_of(tone, .55), a)
    p.disc(x, y, r * .93, tone, a)
    p.disc(x, y, r * .76, CREAM, a)
    ink(p, str(number), x + r * .46 * math.sin(math.radians(turn)), y - r * .46 * math.cos(math.radians(turn)), r * 1.16, INK, a, turn=turn, fit=r * 1.3)


def paddle(p, grip, blade, number, tone, r=.95, a=1.):
    """A shaft from the hand to the round blade."""
    an = math.atan2(blade[1] - grip[1], blade[0] - grip[0])
    p.line([grip, blade], DARKWOOD, .30, a)
    p.line([grip, blade], '#c98a4e', .19, a)
    p.line([(grip[0] - .28 * math.sin(an), grip[1] + .28 * math.cos(an)), (grip[0] + .28 * math.sin(an), grip[1] - .28 * math.cos(an))], DARKWOOD, .22, a)
    disc_paddle(p, *blade, r, number, tone, 0, a)


def held(p, x, y, h, number, tone, up=1., face=1, r=.85, a=1., **k):
    """A standing or sitting bidder who holds the number up. up 0..1."""
    hand = (x + face * mix(.26, .17, up) * h, y + h * mix(.52, 1.10, up) - (.19 * h if k.get('sit') else 0))
    top = (hand[0] + face * .10 * h * (1 - up), hand[1] + h * .17 * mix(-.2, 1, up) + r * mix(-.5, 1, up))
    p.line([hand, top], '#c98a4e', .17 * h / 5.6, a)
    guest(p, x, y, h, top=tone, near=hand, bend=(-1 if up > .5 else 1, -1), face=face, a=a, **k)
    disc_paddle(p, top[0], top[1], r, number, tone, 0, a)


HULL = [(-7.6, 1.55), (-6.9, .25), (-5.0, -.75), (0, -1.05), (5.0, -.75), (7.2, .35), (8.3, 1.9), (6.6, 1.45), (0, 1.02), (-6.0, 1.25)]


def boat(p, x, y, turn, t, pace=1., you=True, she=True, a=1., stroke=True, number=(7, 12), s=1., grab=None, still=None, looks=None):
    """One boat, two bidders, two numbers. The blades go through the water at the given pace; still freezes the stroke at one phase."""
    with p.at(x, y, turn, s):
        rows = []
        for who, sx, tone, n, off in ((she, -3.4, SHE, number[1], math.pi), (you, 2.2, YOU, number[0], 0.)):
            if not who:
                continue
            ph = (t * 4.6 * pace if still is None else still) + off
            kw = dict(top=tone, hair='#33211c' if tone == YOU else '#141018', style='short' if tone == YOU else 'bun', skin=SKIN if tone == YOU else SKIN2)
            if looks:                                                                  # other people than the two of the story
                tone, kw['skin'], kw['hair'], kw['style'] = LOOKS[looks[tone == YOU] % len(LOOKS)]
                kw['top'] = tone
            if tone == YOU and grab:
                guest(p, sx + 1.2, -.35, 5.9, sit=True, lean=22, near=grab, far=(sx + 2.8, 1.5), a=a, **kw)
                continue
            if not stroke:
                guest(p, sx, -.35, 5.9, sit=True, lean=3, near=(sx + 1.3, 2.3), far=(sx + 1.5, 2.2), a=a, **kw)
                continue
            blade = (sx + 2.5 + 1.8 * math.cos(ph), -1.1 + .85 * math.sin(ph))
            grip = (sx + 1.25 + .45 * math.cos(ph), 3.05 + .15 * math.sin(ph))
            hold = (mix(grip[0], blade[0], .36), mix(grip[1], blade[1], .36))
            guest(p, sx, -.35, 5.9, sit=True, lean=9 + 7 * math.cos(ph), near=hold, far=grip, a=a, **kw)
            rows.append((grip, hold, blade, n, tone, kw['skin']))
        hull = curve(HULL[:7], 8, False) + curve(HULL[6:], 8, False)
        p.poly(hull, p.shade(0, 1.6, 0, -1.1, [(0, '#b8683a'), (.5, WOOD), (1, DARKWOOD)]), a, edge=DARKWOOD, ew=.09)
        for d in (.34, .68):
            p.line([(-6.5 + d, .9 - d * 1.05), (-4.6, .15 - d * .95), (0, -.06 - d * .9), (4.6, .15 - d * .95), (6.7 - d * .4, 1.0 - d)], DARKWOOD, .05, .7 * a)
        p.line(curve(HULL[6:] + [HULL[0]], 8, False), BRASS, .17, a)
        for q in (-5.2, 5.6):
            p.disc(q, .62, .15, BRASS, a)
        for grip, hold, blade, n, tone, skin in rows:                               # shaft and blade pass in front of the planks
            paddle(p, grip, blade, n, tone, 1.02, a)
            for q in (grip, hold):
                p.disc(*q, .22, skin, a, edge=shade_of(skin, .6), ew=.04)


def drift(p, t, x0, x1, top, bottom, speed=1.5, n=12, seed=2, fish=True, a=1.):
    """What the river carries: coins, notes, a few fish."""
    r, span = np.random.default_rng(seed), x1 - x0
    for k, (u, d, e) in enumerate(r.random((n, 3))):
        x, y = x0 + (u * span + t * speed * (.5 + .6 * e)) % span, mix(top - 1.4, bottom + .6, d) + .3 * math.sin(t * 1.3 + k)
        q = a * cl((x - x0) / 2) * cl((x1 - x) / 2)
        if fish and k % 3 == 0:
            with p.at(x, y, 4 * math.sin(t * 2 + k), .7 + .5 * e):
                w = .28 * math.sin(t * 9 + k)
                p.poly([(-1.2, 0), (-1.95, .5 + w), (-1.75, 0), (-1.95, -.5 + w)], '#2aa08e', .75 * q)
                p.poly(curve([(-1.3, 0), (-.3, .45), (.8, .32), (1.25, 0), (.8, -.34), (-.3, -.45)], 6), '#3fc0aa', .75 * q)
                p.disc(.8, .08, .08, DEEP, q)
        elif k % 3 == 1:
            sq = abs(math.cos(t * 2.2 + k))
            p.disc(x, y, .42, BRASS, .85 * q, edge='#8a6420', ew=.08, squash=.25 + .75 * sq)
        else:
            bill(p, x, y, .34, 25 * math.sin(t * .9 + k), a=.7 * q, value='1')


def bill(p, x, y, s=1., turn=0., value='20', a=1., wet=0., tone=MONEY):
    """A bank note of no country in particular."""
    with p.at(x, y, turn, s):
        dark = '#23583c'
        p.box(-2.6, -1.1, 2.6, 1.1, p.shade(-2.6, 1.1, 2.6, -1.1, [(0, shade_of(tone, 1.3)), (.5, tone), (1, shade_of(tone, .84))]), a, edge=dark, ew=.09, r=.07)
        p.box(-2.38, -.90, 2.38, .90, None, a, edge=dark, ew=.05)
        p.disc(0, 0, .70, shade_of(tone, 1.45), a, edge=dark, ew=.06, squash=1.08)
        for k in range(5):
            p.disc(0, 0, .62 - .1 * k, None, .30 * a, edge=dark, ew=.03, squash=1.08)
        ink(p, value, 0, -.36, .98, dark, a)
        for q, v in ((-1.92, .40), (1.92, .40), (-1.92, -.72), (1.92, -.72)):
            ink(p, value, q, v, .46, dark, a)
        for q in (-1.25, 1.25):
            for v in (-.18, 0, .18):
                p.line([(q - .34, v), (q + .34, v)], dark, .05, .8 * a)


# --- the hall -----------------------------------------------------------------------------------------
@functools.lru_cache(None)
def hall_wall(torn=True):
    """Ivory panels, emerald silk, tall windows with the night behind them. From x = -66 to 14, from the water up to 30."""
    def paint(p):
        edge = [(14, -3), (12.6, 2), (14.2, 6), (11.8, 10), (13.4, 14), (10.6, 18), (12.2, 22), (9.4, 26), (11, 31)] if torn else [(66, -3), (66, 31)]
        with p.clip([(-66, -3)] + edge + [(-66, 31)]):
            p.box(-66, -3, 66, 31, p.shade(0, 31, 0, 0, [(0, '#c9b68e'), (.55, '#efe2c4'), (1, '#d9c8a2')]))
            p.box(-66, 7.2, 66, 23.6, p.shade(0, 24, 0, 7, [(0, '#0b4a44'), (.6, '#15796b'), (1, '#0d5a52')]))
            for x in np.arange(-65, 66, 1.3):                                     # silk with a small woven leaf
                for y in np.arange(8.2, 23, 1.5):
                    p.disc(x + (.65 if int(y * 2) % 2 else 0), y, .13, '#2ba08c', .45, squash=1.9)
            for y0, y1, tone in ((23.6, 24.6, BRASS), (24.6, 26.6, '#f7ecd2'), (26.6, 27.0, '#b89a5a'), (6.6, 7.2, BRASS), (5.9, 6.6, '#f7ecd2')):
                p.box(-66, y0, 66, y1, tone)
            for x in np.arange(-65.5, 66, 1.1):
                p.box(x, 24.8, x + .55, 26.2, '#d8c698')
            for k in range(-5, 6):
                x = k * 13
                p.box(x - 1.05, -3, x + 1.05, 24.6, p.shade(x - 1.05, 0, x + 1.05, 0, [(0, '#c2ae82'), (.3, '#fff6e0'), (.7, '#eadcb8'), (1, '#a8936a')]))
                for d in (-.5, 0, .5):
                    p.line([(x + d, .5), (x + d, 21.8)], '#b7a478', .09)
                p.box(x - 1.5, 21.8, x + 1.5, 23.6, BRASS, edge='#8a6420', ew=.1)
                p.box(x - 1.5, -3, x + 1.5, .6, '#dcca9f', edge='#a8936a', ew=.08)
                cx = x + 6.5                                                        # a window between two pillars
                arch = [(cx - 2.6, 8.4), (cx - 2.6, 17.6)] + [(cx - 2.6 * math.cos(q), 17.6 + 3.0 * math.sin(q)) for q in np.linspace(0, math.pi, 14)] + [(cx + 2.6, 8.4)]
                p.poly(arch, '#fbf1d8', edge='#a8936a', ew=.5)
                with p.clip(arch):
                    p.box(cx - 3, 8, cx + 3, 21, p.shade(0, 21, 0, 8, [(0, '#0c1a44'), (1, '#3a5a9a')]))
                    r = np.random.default_rng(k + 40)
                    for u, v in r.random((16, 2)):
                        p.disc(cx - 2.5 + 5 * u, 12 + 8 * v, .05, '#ffffff', .8)
                    for q in range(4):
                        hh = 1.2 + 2.6 * r.random()
                        p.box(cx - 2.6 + 1.35 * q, 8, cx - 1.5 + 1.35 * q, 8.6 + hh, '#101c3c')
                        p.disc(cx - 2.1 + 1.35 * q, 8.3 + hh * .6, .12, '#ffd98a')
                for q in (-.9, .9):
                    p.line([(cx + q, 8.4), (cx + q, 20)], '#fbf1d8', .18)
                for v in (11.4, 14.5, 17.5):
                    p.line([(cx - 2.6, v), (cx + 2.6, v)], '#fbf1d8', .18)
                for q in (-3.9, 3.9):                                                    # wall lamps
                    p.box(cx + q - .14, 11.6, cx + q + .14, 13.0, BRASS)
                    p.poly([(cx + q - .55, 13.0), (cx + q + .55, 13.0), (cx + q + .36, 14.1), (cx + q - .36, 14.1)], '#fff0c0', edge=BRASS, ew=.08)
                p.box(cx - 4.6, 1.4, cx + 4.6, 5.2, None, edge='#b89a5a', ew=.16)
        if torn:                                                                      # broken bricks along the edge
            r = np.random.default_rng(8)
            for (x0, y0), (x1, y1) in zip(edge, edge[1:]):
                for u in np.linspace(0, 1, 7):
                    x, y = mix(x0, x1, u), mix(y0, y1, u)
                    p.box(x - 1.0 - r.random() * .7, y - .3, x + .3 * r.random(), y + .27, ('#b5623f', '#944a30', '#c87850')[r.integers(3)], edge='#4a2418', ew=.07)
    return Art(-66, -3, 66 if not torn else 15, 31, 30, paint, grain=.025)


def chandelier(p, x, y, t, s=1., lit=1., hands=0, a=1.):
    """Brass and crystal. hands: that many bidders hide inside it."""
    sway = 1.3 * math.sin(t * .9 + x)
    with p.at(x, y, sway, s):
        p.line([(0, 0), (0, 14)], '#8a6420', .16, a)
        p.lamp(0, -1.6, 8.5, (1, .86, .55), .42 * lit * a)
        for row, (w, yy, n) in enumerate(((4.4, -2.6, 9), (3.0, -1.0, 7), (1.6, .5, 5))):
            p.line(curve([(-w, yy + .3), (-w * .5, yy - .5), (0, yy - .15), (w * .5, yy - .5), (w, yy + .3)], 8, False), BRASS, .26, a)
            for k in range(n):
                q = -w + 2 * w * k / (n - 1)
                v = yy + .3 - .62 * math.sin(math.pi * k / (n - 1))
                p.box(q - .13, v, q + .13, v + .72, CREAM, a)
                p.disc(q, v + 1.0 + .05 * math.sin(t * 11 + k * 3 + row), .17, '#ffe9a0', a * (.35 + .65 * lit), squash=1.7)
                for m in range(3 - row % 2):
                    p.poly([(q - .13, v - .35 - .55 * m), (q, v - .12 - .55 * m), (q + .13, v - .35 - .55 * m), (q, v - .68 - .55 * m)], '#dff6ff', .85 * a, edge='#8fc4d8', ew=.03)
        p.disc(0, -3.9, .5, '#eafaff', .9 * a, edge=BRASS, ew=.12)
        p.disc(0, 1.6, .55, BRASS, a)


def rostrum(p, x, y, t, hit=0., face=1, price=None, a=1., s=1.):
    """The auctioneer behind the desk; hit 0..1 brings the hammer down."""
    with p.at(x, y, 0, s, sx=s * face):
        up = 1 - hit
        hand = (2.1, 5.0 + 1.7 * up + .1 * math.sin(t * 3))
        guest(p, -.2, 1.4, 6.0, top='#232a38', legs='#171c26', hair='#d9d2c4', tie='#c94a3a', coat=True, near=hand, far=(1.9, 4.5), bend=(-1, 1), a=a)
        with p.at(hand[0] + .1, hand[1] + .1, mix(-8, 42, up)):
            p.line([(0, 0), (1.5, 0)], '#c98a4e', .17, a)
            p.box(1.25, -.62, 1.95, .62, WOOD, a, edge=DARKWOOD, ew=.07, r=.1)
            p.box(1.20, -.10, 2.0, .10, BRASS, a)
        p.poly([(.6, 0), (4.2, 0), (4.5, 4.5), (.2, 4.5)], p.shade(0, 0, 4.4, 0, [(0, DARKWOOD), (.5, WOOD), (1, '#5a2c1c')]), a, edge=DARKWOOD, ew=.1)
        p.box(-.05, 4.4, 4.75, 4.8, '#b8683a', a, edge=DARKWOOD, ew=.08)
        p.poly([(1.1, .7), (3.7, .7), (3.9, 3.8), (.85, 3.8)], EMERALD, a, edge=BRASS, ew=.1)
        if price is None:
            p.disc(2.4, 2.3, .7, None, a, edge=BRASS, ew=.14)
            p.box(1.95, 2.15, 2.85, 2.55, BRASS, a)
            p.line([(2.4, 2.2), (2.4, 1.75)], BRASS, .14, a)
        else:
            c = p.c
            c.save()
            c.translate(2.4, 1.85)
            c.scale(face, 1)
            ink(p, price, 0, 0, 1.25, '#ffe08a', a, fit=2.5)
            c.restore()


def chair(p, x, y, s=1., face=1, a=1., tone='#c8454a'):
    with p.at(x, y, 0, s, sx=s * face):
        for q in (-.7, .7):
            p.line([(q, 0), (q * .9, 1.6)], BRASS, .15, a)
        p.box(-.95, 1.5, .95, 1.95, tone, a, edge='#7a5418', ew=.08, r=.15)
        p.poly(curve([(-.95, 1.8), (-1.25, 4.1), (-.95, 4.35), (-.70, 4.1), (-.62, 1.8)], 6), tone, a, edge=BRASS, ew=.12)


def planks(p, x0, x1, y, lift, t, a=1.):
    """The floor of the hall. lift 0..1 turns the boards up, one after the other."""
    for k, x in enumerate(np.arange(x0, x1, 2.)):
        u = cl(lift * 2.6 - 1.6 * k * 2 / (x1 - x0))
        with p.at(x, y, 104 * eo(u)):
            p.box(0, -.45, 1.94, 0, p.shade(0, 0, 0, -.45, [(0, '#c98a4e'), (1, '#8a5228')]), a, edge=DARKWOOD, ew=.06)
            p.disc(.2, -.2, .06, DARKWOOD, a)


def card(p, x, y, w, h, tone=CREAM, edge='#c9b68e', turn=0., a=1., r=.15):
    with p.at(x, y, turn):
        p.box(-w / 2 + .18, -h / 2 - .2, w / 2 + .18, h / 2 - .2, '#000000', .28 * a, r=r)
        p.box(-w / 2, -h / 2, w / 2, h / 2, tone, a, edge=edge, ew=.08, r=r)


def say(p, x, y, text, k=1., h=1., tone=CREAM, colour=INK, tail=(0, -1), pad=.55):
    """A speech bubble in the world."""
    if k <= 0:
        return
    k = eo(k)
    p.c.save()
    p.c.select_font_face('Anton')
    p.c.set_font_size(h)
    w = p.c.text_extents(text)[4] / 2 + pad
    p.c.restore()
    with p.at(x, y, 0, .6 + .4 * k):
        p.poly([(tail[0] * .2 - .35, -h * .5), (tail[0] * .2 + .35, -h * .5), (tail[0] * 1.5, -h * .5 - 1.3)], tone, k)
        p.box(-w, -h * .75, w, h * .85, tone, k, r=.4)
        ink(p, text, 0, -h * .32, h, colour, k)


def rays(p, x, y, r, t, tone='#ffd98a', a=.1, n=18):
    for q in range(n):
        an = q * 2 * math.pi / n + t * .12
        p.poly([(x, y), (x + r * math.cos(an), y + r * math.sin(an)), (x + r * math.cos(an + math.pi / n), y + r * math.sin(an + math.pi / n))], tone, a)


def face_clock(p, x, y, r, k, tone=ALERT, a=1.):
    """A clock on which k (1..0) of the time is left."""
    p.disc(x, y, r * 1.12, '#22343a', a)
    p.disc(x, y, r, CREAM, a)
    if k > 0:
        pts = [(x, y)] + [(x + r * .86 * math.sin(q), y + r * .86 * math.cos(q)) for q in np.linspace(0, 2 * math.pi * k, 40)]
        p.poly(pts, tone, .85 * a)
    for q in range(12):
        an = q * math.pi / 6
        p.line([(x + r * .80 * math.sin(an), y + r * .80 * math.cos(an)), (x + r * .92 * math.sin(an), y + r * .92 * math.cos(an))], INK, r * .05, a)
    an = 2 * math.pi * k
    p.line([(x, y), (x + r * .74 * math.sin(an), y + r * .74 * math.cos(an))], INK, r * .09, a)
    p.disc(x, y, r * .09, INK, a)
