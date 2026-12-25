"""Vibhuti Khand's main road from Shaheed Path to the Lohia crossing, as someone rides it westwards: food kiosk, grey shopping block
with a patterned tower, unfinished high-rises behind a painted wall, the beige office with patterned strips across the crossing, the
fenced park of the conference centre, the stone wall of the campus, temple, bus stop, sub-station and the lane sign over the road.
Modelled from photos of the road; every name on a board is made up. Heading 0: x = east, y = up, z = south, metres from the origin."""
import math, random

from kit import BRICK, CONCRETE, GLASS, PLAIN, PLASTER, STONE, Model, limb, shade
from vibhuti import board, rect, shops

MALL, SITE, BEIGE, PARK, WALL, CORNER = (8212.0, -1606.0, 0.0), (8125.0, -1630.0, 0.0), (8135.0, -1704.0, 0.0), (7890.0, -1700.0, 0.0), (7755.0, -1660.0, 0.0), (7600.0, -1651.0, 0.0)
LEAF = (0x7fa552, 0x8fb560, 0x9cc26c, 0x74984c)          # for hedges
FROND = (0x4f7a34, 0x5c8a3c, 0x456c30, 0x6a9444)
FLOWER = (0x2f6fa8, 0xd9622b, 0xe2b23a, 0x3f8a5a, 0xb8322a)
DARK, PALE = 0x26282c, 0xe9e6dd


def south(x): return (-1658.4 + (x - 8085.2) * .0524 if x > 8085.2 else -1681.6 + (x - 7657.5) * .0542) + 3.6      # edge of the carriageway going west
def north(x): return (-1671.2 + (x - 8085.3) * .0531 if x > 8085.3 else -1695.4 + (x - 7659.3) * .0568) - 3.6      # edge of the one going east


def tree(m, x, z, h=7.0, k=0, w=1.0): m.tree(x, z, min(1.15, h / 8.5))


def palm(m, x, z, h=6.0, k=0):
    limb(m, (x, 0, z), (x, h, z), .2, .13, 0x8a8172, 5)
    for i in range(8):
        a = i * math.tau / 8 + k; c, s = math.cos(a), math.sin(a); p = lambda r, y, w: (x + c * r - s * w, h + y, z + s * r + c * w)
        for q in ([p(0, 0, -.1), p(1.4, .75, -.35), p(1.4, .75, .35), p(0, 0, .1)], [p(1.4, .75, -.35), p(2.8, -.4, -.12), p(2.8, -.4, .12), p(1.4, .75, .35)]): m.face(q, PLAIN, FROND[(i + 1) % 4]); m.face(q[::-1], PLAIN, FROND[i % 4])


def jali(m, x, z, w, y0, y1, tint=0xe8e4da, dot=0x8f8a80, d=.5):
    """Pale strip with a lattice, facing +z."""
    m.box(x, z, w, d, y0, y1, PLASTER, tint); n = max(1, round(w / 1.3)); s = w / n; f = z + d / 2 + .02; y = y0 + .8; r = s * .32
    while y < y1 - .7:
        for i in range(n): c = x - w / 2 + s * (i + .5); m.face([(c, y - r, f), (c + r, y, f), (c, y + r, f), (c - r, y, f)], PLAIN, dot)
        y += s


def bays(m, x0, x1, z, y0, fl, n, h, frame, ads=(), glass=0x4f6a72, deep=.7, pier=.7, band=.9, seed=1):
    """Deep square frames with glass behind, some panes carry a printed panel; faces +z."""
    r = random.Random(seed); y1 = y0 + fl * h; m.face([(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], GLASS, glass, .7); w = (x1 - x0) / n
    for i in range(n + 1): m.box(min(max(x0 + w * i, x0 + pier / 2), x1 - pier / 2), z + deep / 2, pier, deep, y0, y1, PLASTER, frame, roof=False)
    for f in range(fl + 1): m.box((x0 + x1) / 2, z + deep / 2 - .02, x1 - x0, deep, max(y0, y0 + f * h - band / 2), min(y1, y0 + f * h + band / 2), PLASTER, frame)
    if ads:
        for f in range(fl):
            for i in range(n):
                if r.random() < .55: c = x0 + w * (i + .5); g = r.choice(ads); y = y0 + f * h + band / 2 + .15; m.face([(c - w / 2 + pier, y, z + .06), (c + w / 2 - pier, y, z + .06), (c + w / 2 - pier, y + h * .5, z + .06), (c - w / 2 + pier, y + h * .5, z + .06)], PLAIN, g, .8)


def painted(m, x0, x1, zf, h=1.5, base=0xe6ebe6, seed=1, step=3.2, tall=None):
    """Roadside wall with painted leaves and flowers (towards the road, zf(x) its line, side -1: road to the north)."""
    r = random.Random(seed); side = -1 if zf(0) > -0 else 1; x = x0
    while x < x1 - .5:
        e = min(x + step, x1); za, zb = zf(x), zf(e); t = math.degrees(math.atan2(-(zb - za), e - x)) + (180 if painted.north else 0); L = math.dist((x, za), (e, zb)); hh = h + (.35 if int(x / step) % 2 else 0)
        with m.at((x + e) / 2, 0, (za + zb) / 2, turn=t):
            m.box(0, 0, L + .02, .3, 0, hh, PLASTER, base)
            for _ in range(3):
                a, y, g = (r.random() - .5) * (L - .6), .35 + r.random() * (hh - .8), r.choice(FLOWER); q = .16 + r.random() * .16
                if r.random() < .5: m.face([(a, y - q, .17), (a + q, y, .17), (a, y + q, .17), (a - q, y, .17)], PLAIN, g)
                else: m.face([(a, 0.1, .17), (a + .35, y, .17), (a, y + .45, .17), (a - .35, y, .17)], PLAIN, r.choice((0x2f6f5a, 0x24566a, 0x7a3a26)))
            if tall: m.box(0, -.12, L + .02, .2, hh, tall[0], tall[1], tall[2])
        x = e
painted.north = True


def line(m, zf, x0, x1, off=.25, step=20):
    """One solid along a wall, in pieces."""
    x = x0
    while x < x1 - .5: e = min(x + step, x1); m.solid([(x, zf(x) - off), (e, zf(e) - off), (e, zf(e) + off), (x, zf(x) + off)]); x = e


def mall():
    m = Model(); F = 0x6f6660; ADS = (0xb8a03a, 0x8a3a5a, 0x3a5a8a, 0xc9c2b4, 0x4f8a5a, 0xa8482f); X, Z = MALL[:2]
    with m.at(0, 0, 0, turn=173):          # stands inside its own ring lane, front to the road; here x runs west
        m.box(-9.2, 5, 24.2, 37, 0, 32.4, PLASTER, shade(F, .8), top=(CONCRETE, 0xa8a49a)); m.box(11, 3, 14.4, 33, 0, 29.4, PLASTER, 0xcfc8bc, top=(CONCRETE, 0xa8a49a))
        bays(m, -21.3, 3, 23.55, 9.2, 6, 4, 3.8, F, ADS, seed=3)
        with m.at(-21.3, 0, 5, turn=-90): bays(m, -18.5, 18.5, .02, 5, 7, 7, 3.8, 0xd9d6ce, ADS, seed=5)
        with m.at(18.2, 0, 3, turn=90): bays(m, -16.5, 16.5, .02, 5, 6, 6, 3.8, 0xd9d6ce, ADS, seed=9)
        with m.at(-9.2, 0, -13.5, turn=180): bays(m, -12, 12, .02, 5, 7, 5, 3.8, 0xd9d6ce, seed=4)
        jali(m, 5.6, 22.2, 4.8, 0, 35, 0xb8b2a8, 0x7f786e, 5); bays(m, 8.2, 18.2, 19.6, 6, 6, 2, 3.8, 0xd9d2c6, ADS, seed=11)
        # turquoise band and tall shop fronts
        m.box(-9.2, 23.9, 24.6, 1.4, 6.2, 9.2, PLAIN, 0x2f9a98, .4); m.text('CHOWK CENTRAL', -9.2, 24.65, 7.0, 1.35, 0xffffff, .12, gloss=.95); shops(m, -21, 3, 23.7, ['BIJLI GHAR', 'PATANG', 'MITHAAS'], 6); shops(m, 8.4, 18, 19.9, ['RESHAM', 'KITAAB'], 5.6)
        for a in (4.2, 7): m.box(a, 22.2, .3, .3, 35, 37.2, PLAIN, 0x4a4f52)
        m.box(5.6, 22.2, 4.6, .3, 36, 38.4, PLAIN, 0x2f4a4a, .3); m.text('CC', 5.6, 22.4, 36.5, 1.3, 0x9fe0d0, .1, gloss=.96); m.box(-9, 22, 22, 2, 32.4, 33.3, 25, 0x8fb560)
        rect(m, -21.5, 3.2, -13.6, 24.4); rect(m, 3.2, 18.3, -13.5, 24.4)
    # low wall and palms towards the road
    z = lambda x: south(x + X) - Z + 4.2; w = lambda x: z(x)
    for a, b in ((-8.5, 8), (12, 31)):
        for i in range(4): p, q = a + (b - a) * i / 4, a + (b - a) * (i + 1) / 4; m.box((p + q) / 2, w((p + q) / 2), q - p + .05, .5, 0, 1.25, PLASTER, 0xd6cbb6); m.box((p + q) / 2, w((p + q) / 2) + 1, q - p, 1.1, 0, 1.55, 25, 0x8fb560)
        line(m, w, a, b)
    for i, x in enumerate((-6, -1, 4, 14, 19, 24, 29)): palm(m, x, w(x) + 1.6, 5.4 + i % 3 * .7, i)
    # yellow and black food kiosk at the corner of Shaheed Path
    with m.at(47, 0, -33.6, turn=176):
        m.box(0, 0, 6.4, 5, 0, 3.4, PLASTER, 0x33363c); m.box(0, .3, 7.6, 6, 3.4, 4.9, PLAIN, 0xf0b81e, .5); m.text('MOMO MAMA', 0, 3.32, 3.75, .78, 0x1c1c1e, .06, gloss=.4); m.box(-.4, 2.55, 3.8, .1, 1.3, 2.9, PLAIN, 0xc8322a, .85); m.text('GARMA GARAM', -.4, 2.62, 1.9, .36, 0xffe9b0, .04, gloss=.95)
        with m.at(3.2, 0, 0, turn=90): m.box(0, .05, 3.4, .1, 1.1, 2.9, PLAIN, 0xf2dcae, .94)
        rect(m, -3.2, 3.2, -2.5, 2.6)
    return m


def frame(m, w, d, fl, h, nx, nz, tint=0xa8a298):
    """Bare concrete skeleton."""
    for f in range(1, fl + 1): m.box(0, 0, w, d, f * h - .35, f * h, CONCRETE, tint); m.face([(-w / 2, f * h - .35, d / 2), (-w / 2, f * h - .35, -d / 2), (w / 2, f * h - .35, -d / 2), (w / 2, f * h - .35, d / 2)], CONCRETE, shade(tint, .55))
    for i in range(nx + 1):
        for j in range(nz + 1): m.box(-w / 2 + .3 + (w - .6) * i / nx, -d / 2 + .3 + (d - .6) * j / nz, .6, .6, 0, fl * h + (1.1 if (i + j) % 3 == 0 else 0), CONCRETE, tint, roof=False)


def shell(m, w, d, fl, h, n, k, wall, hole=DARK, layer=BRICK, slab=0xa09a90):
    """Unfinished high-rise: infill walls with open windows, concrete edges at every floor, open bays in the middle."""
    T = fl * h; m.box(0, 0, w, d, 0, T, layer, wall, top=(CONCRETE, slab))
    for s, (W, D, q) in enumerate(((w, d, n), (d, w, k), (w, d, n), (d, w, k))):
        with m.at(turn=90 * s):
            b = W / q
            for i in range(q + 1): m.box(min(max(-W / 2 + b * i, -W / 2 + .3), W / 2 - .3), D / 2 + .12, .6, .3, 0, T, CONCRETE, slab, roof=False)
            for f in range(fl):
                y = f * h; m.box(0, D / 2 + .08, W, .2, y + h - .3, y + h, CONCRETE, slab)
                for i in range(q):
                    c = -W / 2 + b * (i + .5); mid = i == q // 2; a = b / 2 - .35 if mid else b * .26
                    m.face([(c - a, y + (.1 if mid else 1), D / 2 + .03), (c + a, y + (.1 if mid else 1), D / 2 + .03), (c + a, y + h - .55, D / 2 + .03), (c - a, y + h - .55, D / 2 + .03)], PLAIN, hole)


def site():
    m = Model(); X, Z = SITE[:2]; z = lambda x: south(x + X) - Z + 5
    with m.at(31, 0, 21, turn=-3): frame(m, 24, 18, 7, 3.7, 5, 3); rect(m, -12, 12, -9, 9); m.box(0, -9.3, 6, .1, 14, 16.6, PLAIN, 0xd9c23a, .3)
    with m.at(3, 0, 13, turn=-3): shell(m, 25, 19, 14, 3.25, 5, 4, 0xd99474); rect(m, -12.6, 12.6, -9.6, 9.6); m.box(7, 0, 5, 6, 45.5, 49.5, CONCRETE, 0xa09a90)
    with m.at(-31, 0, 15, turn=-3): shell(m, 21, 19, 15, 3.25, 4, 4, 0xb4b1a8, 0x34363a, CONCRETE, 0xc2bfb6); m.box(6.5, -5, 7, 7, 48.7, 54, CONCRETE, 0xb4b1a8); m.box(-7, 2, 5, 6, 48.7, 51.5, CONCRETE, 0xb4b1a8); rect(m, -10.6, 10.6, -9.6, 9.6)
    painted(m, -52, 14, z, 1.5, seed=4); painted(m, 14, 26, z, 1.0, 0xd9ddd6, 6, 3, (3.0, PLAIN, 0x2f7aa8)); painted(m, 26, 43, z, 1.6, 0xcfd6d2, 8, 3, (2.9, BRICK, 0xa85a40)); line(m, z, -52, 43)
    for i in range(14): x = -50 + i * 6.7; m.box(x, z(x) + .9, 6, 1.5, 1.2, 2.6 + i % 3 * .5, 25, LEAF[i % 4])
    for i in range(7): x = -47 + i * 13.5; tree(m, x, z(x) + 5.5, 6.2 + i % 3, i)
    # small glass shops by the lane, boards above
    with m.at(48, 0, z(48) + 3, turn=177):
        m.box(0, 0, 11, 4, 0, 3, PLAIN, 0x3a3f42, top=(CONCRETE, 0xc9c4b8)); m.face([(-5.3, .2, 2.03), (5.3, .2, 2.03), (5.3, 2.5, 2.03), (-5.3, 2.5, 2.03)], PLAIN, 0xf2e6c4, .94); m.box(0, 2.1, 11.2, .3, 2.5, 3.3, PLAIN, 0xc23a6a, .6); m.text('FLORA GIFTS', 0, 2.27, 2.65, .42, 0xffffff, .04, gloss=.95)
        for i in range(7): m.box(-5.2 + i * 1.74, 2.06, .08, .08, .2, 2.5, PLAIN, 0x2a2a2c, roof=False)
        rect(m, -5.5, 5.5, -2, 2.1)
    with m.at(-75.3, 0, z(-75) - .6, turn=177):
        m.box(0, 0, 10.4, 1.2, 0, 3.4, PLAIN, 0x1f2124, .3); m.text('AWADH HEIGHTS', 0, .62, 1.5, .8, 0xffffff, .08, gloss=.95); m.box(0, -.4, 11, .5, 4.2, 9.6, PLAIN, 0xeef0f2, .85); m.text('GOMTI GAS', 0, -.13, 6.8, 1.15, 0x2f7a4a, .05, gloss=.95); m.text('GHAR GHAR KI AANCH', 0, -.13, 5.1, .5, 0xb8322a, .05, gloss=.95)
        for q in (-4.8, 0, 4.8): m.box(q, -.5, .2, .2, 3.4, 4.2, PLAIN, 0x4a4f52)
        rect(m, -5.2, 5.2, -.6, .6)
    for x, w, h, y, c, L, t in ((46, 6, 2, 5.4, 0x1f4f9a, [('KHEL MAIDAN', .7, 0xffffff, .6)], 177), (-16, 13, 6.4, 7.5, 0xe6e9ee, [('RAFTAAR 5G', 1.4, 0x3a4a8a, 3.4), ('AB LUCKNOW MEIN', .7, 0xb8322a, 1.4)], 95), (-37, 10, 6.4, 7, 0x6a2430, [('NOOR JEWELS', .95, 0xffe0a0, 3.4), ('SHAADI KA MAUSAM', .5, 0xffffff, 1.7)], 95), (-50, 11, 6, 5.5, 0x3a2a6a, [('DEEPOTSAV', 1.2, 0xffd070, 3), ('GOMTI KINARE', .7, 0xffffff, 1.2)], 95)):
        with m.at(x, 0, z(x) + 3.4, turn=t): board(m, 0, 0, w, h, y, c, L)
        rect(m, x - .5, x + .5, z(x) + 2.9, z(x) + 3.9)
    return m


def beige():
    m = Model(); B = 0xd8c9a8; X, Z = BEIGE[:2]; T = 27.2
    with m.at(0, 0, 0, turn=-3):
        m.box(0, 0, 71, 24, 0, T, PLASTER, B, top=(CONCRETE, 0xb8b0a2))
        for f, t, w in ((12.02, 0, 71), (12.02, 180, 71), (35.52, 90, 24), (35.52, -90, 24)):
            with m.at(turn=t):
                n = 7 if w > 50 else 2; b = w / n
                for i in range(n):
                    c = -w / 2 + b * (i + .5)
                    for k in range(6): y = 5 + k * 3.6; m.box(c, f, b - 3.6, .1, y + .3, y + 3.2, GLASS, 0x47525a if (i + k) % 5 else 0x7f93a0, .75, roof=False)
                    for q in (-1, 0, 1): m.box(c + q * (b - 3.6) / 3, f + .06, .14, .14, 5, 26.4, PLAIN, 0xb8924a, roof=False)
                for i in range(n + (t == 0)):
                    c = -w / 2 + b * i
                    if abs(c) < w / 2 - 1: jali(m, c, f + .1, 2.4, 4.8, T, 0xece7da, 0x9a9484)
        m.box(0, 11.8, 71.6, 1, T, T + .9, PLASTER, 0xe6dcc4); m.box(0, 11.6, 70, .06, T + 1.7, T + 1.8, PLAIN, 0x6f8f9a)
        for i in range(24): m.box(-34.5 + i * 3, 11.6, .07, .07, T + .9, T + 1.75, PLAIN, 0x6f8f9a, roof=False)
        shops(m, -35, 35, 12.3, ['DONUT ADDA', 'AWADH PIZZA', 'KEBAB CO', 'TASVEER', 'CHASHMA GHAR', 'ANGAN', 'SILAI', 'BASANT'], 4.6)
        with m.at(35.2, 0, 11, turn=30): m.text('ANUBHAV', -7, 0, T + 2.2, 2.0, 0x8a6a3a, .3, gloss=.6)
        rect(m, -35.6, 35.6, -12.2, 12.9)
        m.box(31, 19, 1.7, .7, 0, 8.6, PLAIN, 0x1f4f9a, .7); [m.box(31, 19.4, 1.3, .06, 2 + i * .8, 2.4 + i * .8, PLAIN, 0xdfe8f2, .9) for i in range(7)]; rect(m, 30.1, 31.9, 18.6, 19.4)
    z = lambda x: north(x + X) - Z - 3.4
    for i in range(6): a, b = -34 + i * 10.4, -34 + i * 10.4 + 10.4; c = (a + b) / 2; m.box(c, z(c), 10.4, .5, 0, 1.15, PLASTER, 0xcbb894); m.box(c, z(c) - 1, 10.4, 1.2, 0, 1.6, 25, (0xb06a52, 0x9cc26c)[i % 2]); palm(m, c, z(c) - 1.4, 4.4 + i % 2, i)
    line(m, z, -34, 28)
    # painted wall, shrubs and a hoarding on the corner towards Shaheed Path
    painted.north = False; painted(m, 72, 126, lambda x: z(x) - 1.6, 1.3, 0xe2e6e2, 12); painted.north = True; line(m, lambda x: z(x) - 1.6, 72, 126)
    for i in range(9): x = 74 + i * 6; m.box(x, z(x) - 3.2, 5.6, 1.8, 0, 2.4 + i % 3 * .5, 25, LEAF[i % 4]); (i % 2 or tree(m, x, z(x) - 5.6, 7 + i % 3, i))
    with m.at(88, 0, z(88) - 4, turn=65): board(m, 0, 0, 13, 6.2, 7.4, 0x5a2a2a, [('SHAH-E-ZEVAR', 1.15, 0xffe0a0, 3.3), ('DULHAN KA KHAZANA', .56, 0xffffff, 1.5)])
    rect(m, 87.5, 88.5, z(88) - 4.5, z(88) - 3.5)
    return m


def park():
    """Conference centre grounds: yellow railing on a red and white wall, dense trees, sandstone gate, phone mast and tall light."""
    m = Model(); X, Z = PARK[:2]; z = lambda x: north(x + X) - Z - 5.5; k = 0
    for a, b in ((-221, -24), (8, 172)):
        n = round((b - a) / 12); w = (b - a) / n
        for i in range(n):
            x = a + w * i; e = x + w; za, zb = z(x), z(e); c = (x + e) / 2
            with m.at(c, 0, (za + zb) / 2, turn=math.degrees(math.atan2(-(zb - za), w))):
                m.box(0, 0, w, .35, 0, .75, PLASTER, 0xe4ddd0); m.box(0, 0, w, .4, .75, .9, PLASTER, 0xa8362c); m.box(0, 0, w, .08, 1.15, 1.23, PLAIN, 0xc9a552, roof=False); m.box(0, 0, w, .08, 2.15, 2.23, PLAIN, 0xc9a552)
                for j in range(round(w / .55)): q = -w / 2 + .3 + j * .55; m.box(q, 0, .09, .05, .9, 2.4, PLAIN, 0xc9a552, roof=False)
                m.box(-w / 2, 0, .8, .8, 0, 2.5, PLASTER, 0xeae4d8); m.box(-w / 2, 0, 1.1, 1.1, 2.5, 2.8, PLASTER, 0xa8362c)
        line(m, z, a, b, .3, 24); x = a + 5
        while x < b - 3: tree(m, x, z(x) - 3.6 - (k % 2) * 1.6, 8 + k % 3 * 1.1, k, 1.25); k += 1; x += 7.6
    for s in (-21.5, 5.5): m.box(s, z(s) - 1, 4.6, 4, 0, 3.6, STONE, 0xd9a88a); m.box(s, z(s) - 1, 6, 5.4, 3.6, 4.1, STONE, 0xc48f72); m.box(s, z(s) + 1.03, 1.6, .06, 1.2, 2.6, PLAIN, 0xf2dcae, .93); rect(m, s - 2.3, s + 2.3, z(s) - 3, z(s) + 1)
    x = 166; m.lathe([(.7, 0), (.62, 5), (.6, 5)], 8, PLAIN, 0x9aa0a2) if 0 else None
    with m.at(x, 0, z(x) - 2.5):
        m.lathe([(.55, 0), (.52, 3.4)], 8, PLAIN, 0x2f5fb0, .2); m.lathe([(.52, 3.4), (.3, 26)], 8, PLAIN, 0xaeb4b4, .3); [m.box(math.cos(a) * .9, math.sin(a) * .9, .35, .35, y, y + 2.2, PLAIN, 0xe6e8e8) for y in (21, 24) for a in (0, 2.1, 4.2)]; rect(m, -.6, .6, -.6, .6)
    with m.at(22, 0, z(22) - 2):
        m.lathe([(.3, 0), (.16, 20)], 8, PLAIN, 0xaeb4b4, .3)
        for i in range(8): a = i * math.tau / 8; limb(m, (0, 19.8, 0), (math.cos(a) * 1.5, 20.3, math.sin(a) * 1.5), .05, .05, 0x8a9092, 4); m.box(math.cos(a) * 1.6, math.sin(a) * 1.6, .5, .5, 20.1, 20.35, PLAIN, 0xfff4d8, .97)
        rect(m, -.4, .4, -.4, .4)
    return m


def wall():
    """South side from the campus to the crossing."""
    m = Model(); X, Z = WALL[:2]; z = lambda x: south(x + X) - Z + 4.6; P = 0xc9a890
    for i in range(10):
        a = 0 + i * 8.2; c = a + 4.1
        if i == 6: continue
        with m.at(c, 0, z(c), turn=-3.1):
            m.box(0, 0, 8.2, .5, 0, 1.1, STONE, P); m.box(-4.1, 0, 1, .9, 0, 2.7, STONE, P); m.box(-4.1, 0, 1.2, 1.1, 2.7, 2.9, STONE, shade(P, .85))
            for y in (1.5, 1.9, 2.3): m.box(0, 0, 7.2, .05, y, y + .05, PLAIN, 0x6a7072)
        tree(m, c, z(c) + 4, 7.5 + i % 3, i, 1.2)
    line(m, z, 0, 48.6); line(m, z, 57.6, 82)
    c = 53.3
    for i in range(4): m.box(c, z(c) + .6 + i * .5, 8, .5, 0, .18 * (i + 1), STONE, 0xd9c2ac)
    m.box(c, z(c) + 3.4, 9, .6, 0, 3.6, STONE, P); m.box(c, z(c) + 3.05, 6, .1, 1.4, 2.7, PLAIN, 0x2a2c30, .4)
    # bus stop board
    with m.at(44, 0, south(44 + X) - Z + 1.7, turn=87): m.box(0, 0, .14, .14, 0, 2.6, PLAIN, 0x6a7072, roof=False); m.box(0, 0, 1.5, .16, 2.4, 4.4, PLAIN, 0x1f7a4a, .5); m.text('BUS STOP', 0, .1, 2.9, .22, 0xffffff, .03, gloss=.95); m.box(0, .1, 1.1, .03, 3.4, 4.0, PLAIN, 0xf2f2ee, .8)
    # roadside temple with its iron gate, tea stall next to it
    with m.at(-10, 0, z(-10) + 4.5, turn=177):
        O = 0xe08a68; m.box(0, -2, 6, 5, 0, 3.4, PLASTER, O); m.lathe([(2.6, 3.4), (2.2, 5), (1.3, 7.2), (.5, 8.6), (0, 9.2)], 8, PLASTER, 0xe89a78); m.finial(9, 1.1); m.face([(-1, .1, .53), (1, .1, .53), (1, 2.5, .53), (-1, 2.5, .53)], PLAIN, 0xffd890, .95)
        for s in (-2.4, 2.4): m.box(s, 3.6, .5, .5, 0, 3.6, PLAIN, 0x3a3230)
        m.box(0, 3.6, 5.6, .3, 3.2, 4.1, PLAIN, 0xe0683a, .4); m.text('शिव मंदिर', 0, 3.77, 3.42, .42, 0xffffff, .04, font='Arial Unicode MS', gloss=.95); rect(m, -3, 3, -4.5, .6)
    with m.at(-2.8, 0, z(-3) + 3, turn=177): m.box(0, 0, 4.6, 3, 0, 2.9, PLASTER, 0xd98a3a); m.box(0, 1.3, 5.2, 1.4, 2.6, 2.75, PLAIN, 0xd9ddd6); m.box(0, 1.55, 5, .2, 2.9, 3.8, PLAIN, 0xc8241e, .6); m.text('DOODH BOOTH', 0, 1.67, 3.15, .42, 0xffffff, .04, gloss=.95); m.face([(-1.8, 1, 1.53), (1.8, 1, 1.53), (1.8, 2.5, 1.53), (-1.8, 2.5, 1.53)], PLAIN, 0xf2dcae, .94); rect(m, -2.3, 2.3, -1.5, 1.6)
    # electric sub-station behind a striped wall
    a, b = -82, -16; n = 16; w = (b - a) / n; S = (0xa8402c, 0xe0a82e, 0x3a7a4a, 0xd98f7a, 0xf0ece2)
    for i in range(n):
        x = a + w * (i + .5)
        with m.at(x, 0, z(x), turn=177):
            m.box(0, 0, w, .3, 0, 1.4, PLASTER, 0xe6e0d4); [m.face([(-w / 2 + .3, .1 + q * .42, .17), (w / 2 - .3, .1 + (q * .42 + (.3 if i % 2 else 0)), .17), (w / 2 - .3, .5 + (q * .42 + (.3 if i % 2 else 0)) * .9, .17), (-w / 2 + .3, .5 + q * .42, .17)], PLAIN, S[(i + q) % 5]) for q in range(2)]
            for j in range(7): m.box(-w / 2 + w * j / 7, 0, .06, .05, 1.4, 2.6, PLAIN, 0x2a2c30, roof=False)
            m.box(0, 0, w, .06, 2.4, 2.46, PLAIN, 0x2a2c30)
    line(m, z, a, b)
    for i in range(5):
        x = -76 + i * 13
        for s in (-1.4, 1.4): m.box(x + s, z(x) + 9, .25, .25, 0, 9, PLAIN, 0x9a4a3a, roof=False)
        for y in (6, 8.4): m.box(x, z(x) + 9, 5, .16, y, y + .2, PLAIN, 0x9a4a3a)
        if i % 2: m.box(x, z(x) + 13, 4, 3, .3, 3.2, PLAIN, 0x8f9a9c, .2); [m.lathe([(.18, 3.2), (.18, 4.4)], 6, PLAIN, 0x7a4a32) for _ in (0,)]
        rect(m, x - 1.6, x + 1.6, z(x) + 8.7, z(x) + 9.3)
    # green lane sign over the road
    x = -38; za = south(x + X) - Z + 1.0; zb = north(x + X) - Z + 3.6 + 4.6 + 3.4; G = 0x14704a
    with m.at(x, 0, (za + zb) / 2, turn=87):
        L = za - zb
        for s in (-1, 1): m.box(s * L / 2, 0, .7, .4, 0, 7, PLAIN, G, .3); [m.box(s * L / 2, .22, .45, .04, 1.6 + i, 2.1 + i, PLAIN, 0xf0a83a if i % 2 else 0xf2f2ee, .8) for i in range(4)]; m.solid([(s * L / 2 - .4, -.3), (s * L / 2 + .4, -.3), (s * L / 2 + .4, .3), (s * L / 2 - .4, .3)])
        m.box(0, 0, L + .7, .5, 6, 7.3, PLAIN, G, .4)
        for i, (t, u) in enumerate((('LANE 3', 'LEFT'), ('LANE 2', 'STRAIGHT'), ('LANE 1', 'RIGHT'))): q = (i - 1) * L / 3; m.text(t, q, .27, 6.75, .32, 0xffffff, .03, gloss=.96); m.text(u, q, .27, 6.2, .32, 0xffffff, .03, gloss=.96)
        for s in (-1, 1): m.box(s * L / 6, .27, .07, .03, 6.1, 7.2, PLAIN, 0xffffff, .8)
    return m


def corner():
    """Grey-blue office at the crossing, frame with a lattice on its roof."""
    m = Model(); G = 0x5f6a74
    with m.at(0, 0, 0, turn=87):
        m.box(0, 0, 20, 22, 0, 31, PLASTER, G, top=(CONCRETE, 0xa8a49a))
        for t, w, d in ((0, 20, 11), (90, 22, 10), (180, 20, 11), (-90, 22, 10)):
            with m.at(turn=t):
                m.face([(-w / 2 + 6, 5, d + .03), (w / 2 - 2, 5, d + .03), (w / 2 - 2, 29, d + .03), (-w / 2 + 6, 29, d + .03)], GLASS, 0x4f7f9f, .75)
                for f in range(8): m.box(2, d + .06, w - 8, .14, 5 + f * 3.4, 5.5 + f * 3.4, PLAIN, G, roof=False); m.box(-w / 2 + 3, d + .04, 3, .1, 6 + f * 3.1, 7.7 + f * 3.1, GLASS, 0x3a4a56, .6, roof=False)
        shops(m, -9.5, 9.5, 11.1, ['DAFTAR', 'GOMTI BANK'], 4.4)
        for i in range(6): limb(m, (-4 + i * 1.6, 31, 8), (-4 + i * 1.6, 37 if 0 < i < 5 else 35, 8), .06, .06, 0x8a9092, 4)
        for y in (33, 35): limb(m, (-4, y, 8), (4, y, 8), .06, .06, 0x8a9092, 4)
        m.text('NADIYA', 0, 10.9, 31.6, 1.5, 0x2f8a5a, .2, gloss=.9); rect(m, -10, 10, -11, 11.4)
    return m
