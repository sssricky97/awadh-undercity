"""Christmas at the cathedral: the yard with gate, stalls, crib, grotto and bike stand (data/lm_xyard.json)
and the hall inside with its light already painted in (data/lm_xhall.json). Used by christmas/Church/church.js.

    python3 src/landmarks/churchyard.py       same origin and heading as cathedral.py
"""
import cathedral as ca
from cathedral import *
STONE = 18
RED, GRN, GOLD, CREAM, WOOD = 0xc8232a, 0x1f7a3d, 0xe9b83c, 0xf3ead6, 0x7a4a2a
R = random.Random(9); BOX = []         # what stands: x, z, turn, half width, half depth, low, high
lit = .95


def block(x, z, w, d, hi, lo=0, turn=0): BOX.append([round(v, 2) for v in (x, z, turn, w / 2, d / 2, lo, hi)])


def ball(m, x, y, z, r, c, gl=.4, n=8, k=5, sy=1):
    with m.at(x, y, z): m.lathe([(r * math.sin(math.pi * i / k), -r * sy * math.cos(math.pi * i / k)) for i in range(k + 1)], n, PLAIN, c, gl)


def cone(m, x, y, z, r, h, c, n=8, gl=0):
    with m.at(x, y, z): m.lathe([(r, 0), (0, h)], n, PLAIN, c, gl)


def cyl(m, x, y, z, r, h, c, n=8, gl=0, r1=None):
    with m.at(x, y, z): m.lathe([(r, 0), (r1 or r, h), (0, h + .001)], n, PLAIN, c, gl)


def star(m, x, y, z, r, c, gl=lit, n=5, t=.12, k=.42):
    p = [(math.sin(TAU * i / (2 * n)) * (r if i % 2 == 0 else r * k), math.cos(TAU * i / (2 * n)) * (r if i % 2 == 0 else r * k)) for i in range(2 * n)]
    for i in range(2 * n):
        a, b = p[i], p[(i + 1) % (2 * n)]
        m.face([(x, y, z + t), (x + b[0], y + b[1], z), (x + a[0], y + a[1], z)], PLAIN, c if i % 2 else shade(c, .82), gl); m.face([(x, y, z - t), (x + a[0], y + a[1], z), (x + b[0], y + b[1], z)], PLAIN, c if i % 2 else shade(c, .82), gl)


def ring(m, x, y, z, R0, r, c, n=14, k=5, gl=.1, c2=None):      # wreath facing +z
    for i in range(n):
        a, b = TAU * i / n, TAU * (i + 1) / n
        for j in range(k):
            u, v = TAU * j / k, TAU * (j + 1) / k; P = lambda A, U: (x + math.sin(A) * (R0 + math.cos(U) * r), y + math.cos(A) * (R0 + math.cos(U) * r), z + math.sin(U) * r)
            m.face([P(a, u), P(a, v), P(b, v), P(b, u)][::-1], PLAIN, c2 if c2 and i % 4 == 0 else shade(c, 1 + .18 * ((i * 7 + j) % 3 - 1)), gl)


def bow(m, x, y, z, s, c=RED):
    for k in (-1, 1):
        m.face([(x, y, z + .05 * s), (x + k * s, y + .5 * s, z), (x + k * s, y - .35 * s, z)][::k], PLAIN, c, .3); m.face([(x, y, z + .03 * s), (x + k * .25 * s, y - 1.2 * s, z), (x + k * .6 * s, y - 1.05 * s, z)][::-k], PLAIN, shade(c, .8), .3)
    ball(m, x, y, z + .05 * s, .16 * s, shade(c, 1.1), n=6, k=4)


def awning(m, w, d, y, z, cs, drop=.65, n=12):       # striped cloth roof with a scalloped edge, front at z + d
    for i in range(n):
        a, b = -w / 2 + w * i / n, -w / 2 + w * (i + 1) / n; c = cs[i % len(cs)]
        q = [(a, y, z), (a, y - drop, z + d), (b, y - drop, z + d), (b, y, z)]; m.face(q, PLAIN, c, .05); m.face([(p[0], p[1] - .02, p[2]) for p in q[::-1]], PLAIN, shade(c, .6), .05)
        e = [(a, y - drop, z + d), (a + (b - a) * .12, y - drop - .22, z + d), ((a + b) / 2, y - drop - .32, z + d), (b - (b - a) * .12, y - drop - .22, z + d), (b, y - drop, z + d)]; m.face(e, PLAIN, shade(c, 1.05), .1); m.face([(p[0], p[1], p[2] - .02) for p in e[::-1]], PLAIN, shade(c, .7))


def santa_cap(m, x, y, z, s=1):
    cyl(m, x, y, z, .15 * s, .07 * s, 0xf7f5f0, 8); cone(m, x, y + .07 * s, z, .135 * s, .26 * s, RED, 8); ball(m, x + .02 * s, y + .35 * s, z, .045 * s, 0xf7f5f0, n=6, k=4)


def gift(m, x, y, z, s, c, c2):
    m.box(x, z, s, s, y, y + s * .8, PLAIN, c, .35); m.box(x, z, s * 1.02, s * .16, y, y + s * .82, PLAIN, c2, .5); m.box(x, z, s * .16, s * 1.02, y, y + s * .82, PLAIN, c2, .5); bow(m, x, y + s * .95, z, s * .28, c2)


def goods(m, kind, w):
    """what is sold: on the counter (y .95, z .9), on shelves (z -.9) and hanging (y 2.2)"""
    xs = lambda n: [-w / 2 + w * (i + .5) / n for i in range(n)]
    P = [RED, GRN, GOLD, 0x2f6fc4, 0xd94f9a, 0xf4f1ea]
    if kind == 'topi':
        for i, x in enumerate(xs(9)): santa_cap(m, x, .97, .75 + .3 * (i % 2)); santa_cap(m, x, 1.42, -.85); santa_cap(m, x, 1.95, -.85)
        for x in xs(5): m.box(x, .95, .3, .05, 1.95, 2.35, PLAIN, 0xf7f5f0); santa_cap(m, x, 2.0, .98, 1.2)
    elif kind == 'sitare':
        for i, x in enumerate(xs(6)): star(m, x, 2.02 - .16 * (i % 2), .9, .34, [0xffd257, 0xff5a4a, 0xf7f0ff, 0x6fd0ff][i % 4], lit, 5 + i % 3)
        for i, x in enumerate(xs(5)): star(m, x, 1.65, -.86, .30, [0xff7a4a, 0xffe08a, 0xff6fb0][i % 3], lit, 6); star(m, x, 1.08, .92, .16, P[i % 5], .5)
    elif kind == 'ped':
        for i, x in enumerate(xs(7)):
            h = .5 + .25 * (i % 3)
            for k in range(3): cone(m, x, .97 + h * .25 * k, .85, h * (.34 - .08 * k), h * .5, shade(0x1d6a35, 1 + .15 * k), 9)
            for k in range(6): a = k * 1.05; ball(m, x + math.sin(a) * h * .22, .97 + h * (.12 + .09 * k), .85 + math.cos(a) * h * .22, .035, P[k % 5], .9, 5, 3)
            star(m, x, .97 + h * 1.05, .85, .07, 0xffe07a, lit)
        for i, x in enumerate(xs(10)): ball(m, x, 1.5, -.85, .1, P[i % 5], .8); ball(m, x, 1.98, -.85, .1, P[(i + 2) % 5], .8)
    elif kind == 'cake':
        for i, x in enumerate(xs(7)):
            cyl(m, x, .97, .85, .2, .16, [0x5b2f1b, 0xf6efe2, 0x7b3a20][i % 3], 14); cyl(m, x, 1.13, .85, .13, .1, 0xfaf6ee, 12); ball(m, x, 1.27, .85, .035, RED, .5, 5, 3)
            cyl(m, x, 1.42, -.85, .19, .2, [0x6a3a20, 0x8a4a24][i % 2], 12); m.box(x, -.85, .36, .34, 1.95, 2.18, PLAIN, P[i % 6], .2)
    elif kind == 'mombatti':
        for i, x in enumerate(xs(12)):
            for zz in (.7, 1.0): h = .16 + .1 * ((i * 3 + (zz > .8)) % 4); cyl(m, x, .97, zz, .035, h, [0xfaf4e4, 0xd8313a, 0x2f8a4a, 0xf0c04a][i % 4], 6); cone(m, x, .97 + h, zz, .018, .07, 0xffc65a, 5, lit)
            cyl(m, x, 1.42, -.85, .05, .3, P[i % 6], 6); cyl(m, x, 1.95, -.85, .05, .24, P[(i + 3) % 6], 6)
    elif kind == 'chai':
        cyl(m, -1.5, .97, .85, .3, .36, 0xb9bdc2, 14, .7); cyl(m, -1.5, 1.33, .85, .32, .03, 0xd5d9dd, 14, .7); cyl(m, -.7, .97, .85, .22, .3, 0xc27a3a, 12, .6)
        for k in range(3): cyl(m, .4, .97 + k * .17, .85, .34, .15, 0xc9cdd2, 16, .7)
        for i in range(10): cyl(m, 1.05 + .13 * (i % 5), .97, .75 + .18 * (i // 5), .04, .1, 0xb5663a, 6)
        for i, x in enumerate(xs(8)): cyl(m, x, 1.42, -.85, .1, .26, [0xd84a2a, 0xe8b53a, 0x8a5a34][i % 3], 9, .3); cyl(m, x, 1.95, -.85, .1, .24, [0x3a7a4a, 0xd8d2c4][i % 2], 9, .3)
    elif kind == 'tohfe':
        for i, x in enumerate(xs(8)): gift(m, x, .97, .8 + .15 * (i % 2), .26 + .08 * (i % 3), P[i % 5], P[(i + 2) % 6]); gift(m, x, 1.42, -.85, .3, P[(i + 1) % 5], P[(i + 3) % 6]); gift(m, x, 1.95, -.85, .26, P[(i + 3) % 5], P[i % 6])
    else:       # toys and balloons
        for i, x in enumerate(xs(7)):
            c = [0xa8713f, 0xe8d2b0, 0xd98a9a][i % 3]; ball(m, x, 1.09, .85, .12, c, .05); ball(m, x, 1.28, .85, .085, c, .05)
            for s in (-1, 1): ball(m, x + s * .06, 1.36, .85, .03, c, .05, 5, 3)
            m.box(x, -.85, .34, .3, 1.42, 1.7, PLAIN, P[i % 6], .3); m.box(x, -.85, .3, .3, 1.95, 2.2, PLAIN, P[(i + 2) % 6], .3)
        for i in range(16):
            a = i * 2.4; ball(m, w / 2 + .45 + math.sin(a) * .5, 2.7 + .12 * i, .9 + math.cos(a) * .42, .2, P[i % 5], .75, 9, 6, 1.2)
        cyl(m, w / 2 + .45, 0, .9, .015, 2.7, 0xdddddd, 4)


def fence(m, a, b, gap=None):
    """wrought iron grille between stone posts; gap = (from, to) in metres left open"""
    L = math.dist(a, b); t = math.degrees(math.atan2(-(b[1] - a[1]), b[0] - a[0])); IR, n = 0x20352b, max(1, round(L / 3.1))
    with m.at((a[0] + b[0]) / 2, .04, (a[1] + b[1]) / 2, turn=t):
        for i in range(n + 1):
            x = -L / 2 + L * i / n
            if gap and gap[0] + .3 < x + L / 2 < gap[1] - .3: continue
            m.box(x, 0, .42, .42, 0, 2.05, STONE, 0xb9a08c, roof=False); m.box(x, 0, .56, .56, 2.05, 2.17, STONE, 0xe0d2c0); ball(m, x, 2.3, 0, .15, 0xfff0cc, lit, 7, 5) if i % 2 == 0 else cone(m, x, 2.17, 0, .2, .3, 0xb9a08c, 4)
            if i == n or (gap and x + L / 2 + L / n > gap[0] + .1 and x + L / 2 < gap[1] - .1): continue
            w = L / n; m.box(x + w / 2, 0, w - .4, .3, 0, .38, STONE, 0xb9a08c); k = 11
            for y in (.52, 1.02, 1.78): m.box(x + w / 2, 0, w - .4, .05, y, y + .045, PLAIN, IR, .3)
            for j in range(k):
                X = x + .3 + (w - .6) * j / (k - 1)
                for f in (0, 180):
                    with m.at(X, 0, 0, turn=f): m.face([(-.017, .38, .012), (.017, .38, .012), (.017, 1.92, .012), (-.017, 1.92, .012)], PLAIN, IR, .3); m.face([(-.05, 1.9, .012), (.05, 1.9, .012), (0, 2.12, .012)], PLAIN, 0xd8b04a, .5)
            for j in range(5):                      # lattice of diamonds between the lower bars
                X = x + .2 + (w - .4) * (j + .5) / 5; r = (w - .4) / 10
                for f in (0, 180):
                    with m.at(X, .795, 0, turn=f):
                        for u, v in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
                            q = [(u * r, -.014, .014), (u * r, .014, .014), (0, v * .22 + .014, .014), (0, v * .22 - .014, .014)]; m.face(q if u * v < 0 or True else q, PLAIN, IR, .3); m.face(q[::-1], PLAIN, IR, .3)
    if gap: return
    block((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, L, .5, 2.2, turn=t)


def candles(m, x, z, turn, k):
    """small candle table with three steps under a striped umbrella"""
    with m.at(x, .04, z, turn=turn):
        for i in range(3): m.box(0, .32 - .32 * i, 2.1, .32, 0, .72 + .2 * i, PLAIN, [RED, 0x8e1a24, 0x24539a, GRN][(k + i) % 4]); m.box(0, .32 - .32 * i, 2.16, .34, .72 + .2 * i, .75 + .2 * i, PLAIN, 0xf4ead2)
        for i in range(3):
            for j in range(11):
                X = -.95 + j * .19; h = .09 + .13 * ((j * 5 + i * 3 + k) % 4) / 3; y = .75 + .2 * i; zz = .32 - .32 * i; cyl(m, X, y, zz, .035, h, [0xfaf4e4, 0xd8313a, 0xf0c04a, 0x2f8a4a, 0xfaf4e4][(j + i + k) % 5], 6, .3)
                if (j + i) % 2 == 0: cone(m, X, y + h, zz, .018, .08, 0xffb43a, 4, lit); c, s = math.cos(math.radians(turn)), math.sin(math.radians(turn)); CANDLE.append((x + X * c + zz * s, y + h + .1, z - X * s + zz * c))
        cyl(m, 0, 0, -.62, .03, 2.5, 0xdddddd, 5)
        with m.at(0, 2.15, -.25):
            for i in range(10): a, b = TAU * i / 10, TAU * (i + 1) / 10; q = [(math.sin(a) * 1.5, 0, math.cos(a) * 1.5), (math.sin(b) * 1.5, 0, math.cos(b) * 1.5), (0, .5, 0)]; c = [[RED, 0xfaf6ee], [GRN, 0xfaf6ee], [0x24539a, 0xffe9a8]][k % 3][i % 2]; m.face(q, PLAIN, c); m.face(q[::-1], PLAIN, shade(c, .8), .6)
        m.box(0, .5, 1.7, .04, .2, .6, PLAIN, 0xfff2cc, .4); hindi(m, 'मोमबत्ती ₹10', 0, .4, .53, .3, RED, .5)
    block(x, z, 2.3, 1.5, 1.2, turn=turn)


def dressing(m):
    """wreaths, garlands, bells and flowers on the church itself"""
    F, Y = ca.F, ca.Y0
    for s in (-1, 1):
        ring(m, s * 8.6, Y + 6.6, F + .42, 1.55, .36, GRN, 26, 7, .25, RED); bow(m, s * 8.6, Y + 5.0, F + .85, .95); star(m, s * 8.6, Y + 6.6, F + .3, .8, 0xffe07a, lit, 6)
        for i in range(14): a = TAU * i / 14; ball(m, s * 8.6 + math.sin(a) * 1.55, Y + 6.6 + math.cos(a) * 1.55, F + .8, .15, [RED, GOLD, 0xf4f1ea][i % 3], .7, 7, 5)
        for x in (4.6, 12.6): cone(m, s * x, Y + 3.7, F + .5, .62, 1.0, GOLD, 12, .6); ball(m, s * x, Y + 3.65, F + .5, .17, 0xb8862a, .6, 7, 5); bow(m, s * x, Y + 4.9, F + .55, .5)
        for i in range(3):                          # podium: wreath over each window, garland along the terrace edge
            x = s * (5.3 + (17.9 - 5.3) / 7 * (1.5 + 2 * i)); ring(m, x, 4.35, 14.32, .34, .12, GRN, 12, 5, .3, RED); bow(m, x, 4.0, 14.45, .22)
        for i in range(9):
            a, b = 5.5 + 1.55 * i, 5.5 + 1.55 * (i + 1)
            for j in range(6):
                u0, u1 = j / 6, (j + 1) / 6; f = lambda u: (s * (a + (b - a) * u), Y - .12 - .55 * 4 * u * (1 - u), 16.32); p, q = f(u0), f(u1); bar(m, p, q, .17, .17, shade(0x1f6a34, 1 + .2 * (j % 2)), PLAIN, .2)
            ball(m, s * a, Y - .15, 16.42, .17, [RED, GOLD][i % 2], .7, 7, 5)
        for i in range(9):                          # red flowers up the stairs
            t = (i + .5) / 9; x = s * (5.0 + 3.2 * t - .75); z = 16.2 + 16.1 * t; y = Y * (1 - t) + .02; cyl(m, x, y, z, .17, .3, GOLD, 8, .4, .22); ball(m, x, y + .42, z, .26, 0x1f6a34, 0, 7, 5, .7); star(m, x, y + .58, z + .12, .24, 0xe0202a, .5, 7, .08, .5); star(m, x + .1, y + .5, z - .1, .18, 0xe0202a, .5, 7, .08, .5)
        cyl(m, s * 5.9, Y, F + 2.2, .3, .5, GOLD, 10, .4)
        for k in range(4): cone(m, s * 5.9, Y + .4 + .45 * k, F + 2.2, .62 - .13 * k, .75, shade(0x1d6a35, 1 + .1 * k), 10)
        star(m, s * 5.9, Y + 2.75, F + 2.2, .26, 0xfff0b0, lit)
    # garland round the canopy, wreath over the banner
    for i in range(12):
        a, b = -6.6 + 1.1 * i, -6.6 + 1.1 * (i + 1)
        for j in range(5): u0, u1 = j / 5, (j + 1) / 5; f = lambda u: (a + (b - a) * u, Y + 3.18 - .4 * 4 * u * (1 - u), F + 3.12); bar(m, f(u0), f(u1), .14, .14, shade(0x1f6a34, 1 + .2 * (j % 2)), PLAIN, .2)
        ball(m, a, Y + 3.15, F + 3.2, .14, [RED, GOLD][i % 2], .7, 7, 5)


SHOPS = [('topi', 'सांता टोपी भंडार', [RED, 0xfaf6ee]), ('sitare', 'सितारा घर', [0x24539a, 0xfaf6ee]), ('cake', 'नवाबी केक', [0xd8567a, 0xfaf0e4]), ('mombatti', 'कैंडल घर', [0xe07a1f, 0xfaf0dc]), ('tohfe', 'तोहफ़ा गली', [0x7a2f8a, 0xf6e6c4]),
         ('ped', 'क्रिसमस पेड़', [GRN, 0xfaf6ee]), ('mombatti', 'मोमबत्ती वाले', [0xc23a2a, 0xf4cf6a]), ('khilona', 'खिलौना मेला', [0x1f8aa8, 0xffe9a8]),
         ('sitare', 'रोशनी महल', [0xc8232a, 0xffe9a8]), ('cake', 'गरम केक', [0x2f7a5a, 0xfaf0e4]), ('topi', 'ऊनी टोपी', [0x24539a, 0xf6e6c4])]


def shop(m, x, z, turn, kind, name, cs):
    w, d = 5.0, 2.6
    with m.at(x, .04, z, turn=turn):
        m.box(0, 0, w + .3, d + .5, 0, .1, PLAIN, 0x8a6b4a)
        for sx in (-1, 1):
            for sz in (-1, 1): m.box(sx * w / 2, sz * d / 2, .1, .1, .1, 3.0 if sz < 0 else 2.75, PLAIN, WOOD, roof=False)
            m.face([(sx * w / 2, .1, sx * d / 2), (sx * w / 2, .1, -sx * d / 2), (sx * w / 2, 2.7, -sx * d / 2), (sx * w / 2, 2.7, sx * d / 2)], PLAIN, shade(cs[0], .8)); m.face([(sx * (w / 2 - .03), .1, -sx * d / 2), (sx * (w / 2 - .03), .1, sx * d / 2), (sx * (w / 2 - .03), 2.7, sx * d / 2), (sx * (w / 2 - .03), 2.7, -sx * d / 2)], PLAIN, 0xe9d8b4, .5)
        m.box(0, -d / 2, w, .06, .1, 2.95, PLAIN, 0xf0ddb4, .55)
        for y in (1.38, 1.91): m.box(0, -.88, w - .1, .46, y - .04, y + .02, PLAIN, 0xa87446)
        # counter with a cloth and a garland
        m.box(0, .85, w, .8, .1, .95, PLAIN, shade(cs[0], .9)); m.box(0, .86, w + .1, .9, .93, .97, PLAIN, 0xf4ead2)
        for i in range(10):
            a = -w / 2 + w * i / 10; q = [(a, .93, 1.32), (a + w / 40, .72, 1.33), (a + w / 20, .62, 1.33), (a + w * 3 / 40, .72, 1.33), (a + w / 10, .93, 1.32)]; m.face(q, PLAIN, [0xfaf6ee, GOLD][i % 2], .2)
        goods(m, kind, w - .5)
        awning(m, w + .7, 2.3, 3.35, -d / 2 - .1, cs); m.face([(-w / 2 - .3, 2.72, 1.05), (w / 2 + .3, 2.72, 1.05), (w / 2 + .3, 3.3, -1.2), (-w / 2 - .3, 3.3, -1.2)][::-1], PLAIN, 0xf7e6c0, .8)
        for s in (-1, 1): m.box(s * 1.2, .2, .5, .08, 2.78, 2.84, PLAIN, 0xfff4d6, lit); m.face([(s * 1.2 - .25, 2.775, .1), (s * 1.2 + .25, 2.775, .1), (s * 1.2 + .25, 2.775, .3), (s * 1.2 - .25, 2.775, .3)], PLAIN, 0xfff4d6, lit)
        m.box(0, .62, w * .86, .1, 3.12, 3.86, PLAIN, shade(cs[0], .75), .3); m.box(0, .68, w * .86 - .12, .06, 3.18, 3.80, PLAIN, shade(cs[0], .95), .35); hindi(m, name, 0, 3.49, .725, .56, 0xffe9a0)
        for s in (-1, 1): star(m, s * w * .47, 3.75, .7, .3, 0xffdf7a)
    a = math.radians(turn); block(x, z, 5.4, 3.0, 3.2, turn=turn)


def gate(m):
    """red Christmas gate on the axis of the church, square to the road"""
    t = 10.6
    with m.at(0, .1, 80.2, turn=-t):
        for s in (-1, 1):
            x = s * 5.9; m.box(x, 0, 1.7, 1.5, 0, 6.6, PLAIN, 0xc93a22); m.box(x, 0, 2.0, 1.8, 0, .7, PLAIN, 0x8e2417); m.box(x, 0, 1.95, 1.75, 6.5, 6.8, PLAIN, GOLD, .5)
            for f in (1, -1):
                Z = f * .78
                with m.at(x, 0, 0, turn=0 if f > 0 else 180):
                    m.box(0, .77, 1.35, .05, .9, 6.3, PLAIN, 0xd8492c); ring(m, 0, 5.2, .86, .42, .13, GRN, gl=.3, c2=RED); bow(m, 0, 4.72, .98, .3)
                    for i in range(9): ball(m, -.42 + .42 * (i % 3) + .1 * math.sin(i), 1.2 + .42 * (i // 3) + .3 * (i % 2), .95, .26, [RED, GOLD, 0x2f6fc4, 0xf4f1ea, GRN][i % 5], .7, 9, 6, 1.15)
                    for k in (-1, 1): cone(m, k * .28, 3.15, .92, .24, .42, GOLD, 9, .7); ball(m, k * .28, 3.12, .92, .07, 0xb8862a, .7, 6, 4)
                    bow(m, 0, 3.7, .95, .34); star(m, 0, 6.05, .84, .26, 0xffe07a)
        # beam: slightly arched box with the words
        n = 14
        for i in range(n):
            a, b = -6.9 + 13.8 * i / n, -6.9 + 13.8 * (i + 1) / n; ya, yb = .7 * (1 - (a / 6.9) ** 2), .7 * (1 - (b / 6.9) ** 2)
            for f in (1, -1):
                q = [(a, 6.0, .62 * f), (b, 6.0, .62 * f), (b, 7.9 + yb, .62 * f), (a, 7.9 + ya, .62 * f)]; m.face(q[::f], PLAIN, 0xd2452a, .25)
                for lo, hi in ((6.0, 6.14), (7.76, 7.9)):
                    q = [(a, lo + ya * (lo > 7), .68 * f), (b, lo + yb * (lo > 7), .68 * f), (b, hi + yb * (lo > 7), .68 * f), (a, hi + ya * (lo > 7), .68 * f)]; m.face(q[::f], PLAIN, GOLD, .6)
            m.face([(a, 7.9 + ya, .68), (b, 7.9 + yb, .68), (b, 7.9 + yb, -.68), (a, 7.9 + ya, -.68)], PLAIN, GOLD); m.face([(a, 6.0, -.62), (b, 6.0, -.62), (b, 6.0, .62), (a, 6.0, .62)], PLAIN, 0x8e2417)
        for f in (0, 180):
            with m.at(0, 0, 0, turn=f):
                m.text('MERRY CHRISTMAS', 0, .66, 6.75, .64, 0xfff0c4, .14, gloss=lit)
                for s in (-1, 1): ring(m, s * 5.9, 7.15, .74, .5, .15, GRN, gl=.3, c2=RED); star(m, s * 5.9, 7.15, .8, .3, 0xffe07a)
        star(m, 0, 9.3, 0, .85, 0xfff0b0, lit, 6)
        cyl(m, 0, 8.5, 0, .05, .5, GOLD, 5)
    c, s = math.cos(math.radians(t)), math.sin(math.radians(t))
    for k in (-1, 1): block(k * 5.9 * c, 80.2 + k * 5.9 * s * 1, 2.4, 2.2, 6.8, turn=-t)
    block(0, 80.2, 11, 2.0, 8.6, lo=5.9, turn=-t)


def grotto(m, X, Z):
    """rock grotto with Mary under neon arches, candles in front"""
    ico = []
    ph = (1 + 5 ** .5) / 2; V = np.array([(-1, ph, 0), (1, ph, 0), (-1, -ph, 0), (1, -ph, 0), (0, -1, ph), (0, 1, ph), (0, -1, -ph), (0, 1, -ph), (ph, 0, -1), (ph, 0, 1), (-ph, 0, -1), (-ph, 0, 1)]) / math.sqrt(1 + ph * ph)
    T = [(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6), (7, 1, 8), (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1)]
    with m.at(X, .04, Z):
        def rock(x, y, z, r):
            c = shade(0x8d8b86, R.uniform(.7, 1.15)); k = np.array([R.uniform(.75, 1.25) for _ in range(12)])[:, None]; W = V * k * r * np.array([1.15, .85, .9]) + np.array([x, y, z])
            for t in T: m.face([tuple(W[i]) for i in t], STONE, c)
        for i in range(120):
            a = R.uniform(-1, 1); x = a * 4.2; h = 5.4 * math.sqrt(max(0, 1 - a * a * .93)); y = R.uniform(.1, h); z = -.6 + 1.1 * (1 - y / 6.5)
            if abs(x) < 1.15 and y < 4.25: continue
            rock(x, y, z, R.uniform(.42, .72))
        for i in range(16): rock(-4.6 + i * .61, .2, .85 + .2 * (i % 2), .36) if abs(-4.6 + i * .61) > 1.2 else None
        m.face([(-1.3, 0, -.75), (1.3, 0, -.75), (1.3, 4.4, -.75), (-1.3, 4.4, -.75)], PLAIN, 0x4a78c8, .92); m.box(0, .0, 1.9, 1.5, 0, 1.15, STONE, 0xa7a49c)
        for r, c in ((1.42, 0xff5fc4), (1.27, 0x5ab4ff), (1.12, 0xfff6e8)):         # neon
            A = [(-r, 1.2)] + [(-r * math.cos(math.pi * i / 14), 3.0 + r * math.sin(math.pi * i / 14)) for i in range(15)] + [(r, 1.2)]
            for (a, b), (e, f) in zip(A, A[1:]): bar(m, (a, b, .55), (e, f, .55), .075, .075, c, PLAIN, lit) if abs(e - a) > 1e-3 else m.box(a, .55, .075, .075, min(b, f), max(b, f), PLAIN, c, lit)
        ribs = lambda P: np.clip((.7 - P[:, 1]) / .3, 0, 1) * (.009 * np.sin(np.arctan2(P[:, 0], P[:, 2] + .02) * 12)) + np.clip((P[:, 1] - .5) / .3, 0, 1) * .003 * np.sin(np.arctan2(P[:, 0], P[:, 2]) * 18)
        S = [C((0, .05, 0), (0, .5, 0), .15, .105, .03), C((0, .5, 0), (0, .76, 0), .105, .09, .05), C((-.075, .77, 0), (.075, .77, 0), .05, .05, .05), E((0, .915, .02), (.047, .062, .053), .012), C((0, .94, -.02), (0, .80, -.05), .072, .085, .03), C((0, .80, -.05), (0, .12, -.07), .11, .15, .05),
             C((-.1, .76, .01), (-.13, .60, .06), .045, .04, .03), C((-.13, .60, .06), (-.015, .665, .13), .038, .024, .02), C((.1, .76, .01), (.13, .60, .06), .045, .04, .03), C((.13, .60, .06), (.015, .665, .13), .038, .024, .02), C((0, .66, .135), (0, .75, .125), .022, .012, .01), E((0, .915, .075), (.008, .016, .010), .006)]
        v, t, g = sculpt(S, ribs, [-.26, -.12, -.26], [.26, 1.05, .22], .0065, 3400)
        with m.at(0, 1.2, .05, s=2.5):
            for q in t:
                p = v[q].mean(0); veil = p[2] < .02 + .0 * p[1] or (p[1] > .955); face_ = p[1] > .865 and p[2] > .045 and p[1] < .965; hand = p[2] > .115 and .63 < p[1] < .77
                m.face([tuple(v[i]) for i in q], PLAIN, 0xf0cdb0 if face_ or hand else 0x6fa8e8 if veil else 0xf6f4f0, .55, n=[tuple(g[i]) for i in q])
        n = 18
        for i in range(n): a = TAU * i / n; star(m, math.sin(a) * .42, 3.55 + math.cos(a) * .42, -.1, .05, 0xffe9a0, lit) if i % 2 else None
        # rail and candle table
        for x in [-4.4 + i * .55 for i in range(17)]: cyl(m, x, 0, 2.0, .025, 1.05, 0x23262a, 5); star(m, x, .62, 2.0, .09, 0xe8e6e0, .3, 4, .03)
        for y in (.3, 1.05): m.box(0, 2.0, 8.9, .05, y, y + .05, PLAIN, 0x23262a)
        m.box(0, 2.75, 6.4, .5, .72, .8, PLAIN, 0x3a3d42, .3); [m.box(x, 2.75, .06, .4, 0, .72, PLAIN, 0x3a3d42) for x in (-3, 0, 3)]
        for i in range(44): x, z, h = -3.05 + i * .142, 2.62 + .13 * (i * 7 % 3), .1 + .14 * R.random(); cyl(m, x, .8, z, .022, h, [0xfaf4e4, 0xfaf4e4, 0xe8484a][i % 3], 5, .5); cone(m, x, .8 + h, z, .016, .075, 0xffb43a, 4, lit); CANDLE.append((X + x, .9 + h, Z + z))
        m.box(-3.6, 3.1, .7, .5, 0, 1.15, PLAIN, 0x9aa0a4); hindi(m, 'दान पेटी', -3.6, .8, 3.36, .22, 0xc8302a, .3)
    block(X, Z, 9.4, 3.0, 4.6); block(X, Z + 2.4, 9, 1.4, 1.3)


CANDLE = []


def person(m, x, y, z, s, robe, veil, skin=0xd9a87e, turn=0, kneel=False):
    with m.at(x, y, z, turn=turn, s=s):
        h = .55 if kneel else 1
        m.lathe([(.30, 0), (.26, .5 * h), (.17, 1.05 * h), (.19, 1.28 * h), (.07, 1.4 * h)], 10, PLAIN, robe); ball(m, 0, 1.52 * h + (.05 if kneel else 0), .02, .115, skin, 0, 9, 6, 1.2); y0 = 1.5 * h + (.05 if kneel else 0)
        m.lathe([(.23, y0 - .5), (.19, y0 - .2), (.15, y0 + .05), (.09, y0 + .16), (0, y0 + .19)], 9, PLAIN, veil, a0=.9, a1=TAU - .9)
        for k in (-1, 1): bar(m, (k * .2, y0 - .32, .02), (k * .05, y0 - .5, .28), .09, .09, robe)


def crib(m, X, Z, turn):
    """pandal with the nativity"""
    W, D = 9.0, 5.0
    with m.at(X, .04, Z, turn=turn):
        m.box(0, 0, W, D, 0, .35, PLAIN, 0x9a2f24); m.box(0, 0, W - .1, D - .1, .35, .37, PLAIN, 0x3f7a34)
        for x in (-W / 2, -W / 6, W / 6, W / 2):
            for z in (-D / 2, D / 2): cyl(m, x, 0, z, .06, 4.0, GOLD, 6, .4) if z < 0 or abs(x) > W / 3 else None
        # night picture at the back: sky from violet to blue, hills, stars, one big star with its ray
        n = 8; zb = -D / 2 + .1
        for i in range(n):
            y0, y1 = .35 + 3.5 * i / n, .35 + 3.5 * (i + 1) / n; c = [0xe8903a, 0xc8506a, 0x7a3f9a, 0x4a3fae, 0x3040a0, 0x26348a, 0x1c2874, 0x161f60][i]; m.face([(-W / 2, y0, zb), (W / 2, y0, zb), (W / 2, y1, zb), (-W / 2, y1, zb)], PLAIN, c, .9)
        for i in range(9):
            a, b = -W / 2 + W * i / 9, -W / 2 + W * (i + 1) / 9; h0, h1 = .9 + .5 * math.sin(i * 1.9), .9 + .5 * math.sin((i + 1) * 1.9); m.face([(a, .35, zb + .03), (b, .35, zb + .03), (b, .5 + h1, zb + .03), (a, .5 + h0, zb + .03)], PLAIN, 0x243a5a, .8)
        for i in range(34): star(m, R.uniform(-W / 2 + .3, W / 2 - .3), R.uniform(1.9, 3.7), zb + .04, R.uniform(.03, .07), 0xfff4d0, lit, 4, .01, .3)
        star(m, 1.6, 3.2, zb + .12, .42, 0xfff0b0, lit, 8, .08, .35); m.face([(1.45, 3.0, zb + .05), (.1, 1.7, zb + .05), (.35, 1.6, zb + .05), (1.7, 3.0, zb + .05)], PLAIN, 0xffe9a8, .9)
        for s in (-1, 1): q = [(s * W / 2, .35, s * D / 2), (s * W / 2, .35, -s * D / 2), (s * W / 2, 3.85, -s * D / 2), (s * W / 2, 3.85, s * D / 2)]; m.face(q, PLAIN, RED, .1); m.face([(p[0] - s * .04, p[1], p[2]) for p in q[::-1]], PLAIN, 0x31409a, .85)
        # tent roof, red and white, with a frill
        k = 18
        for i in range(k):
            a, b = -W / 2 - .3 + (W + .6) * i / k, -W / 2 - .3 + (W + .6) * (i + 1) / k; c = [RED, 0xfaf6ee][i % 2]; pk = lambda x: 5.2 - .25 * abs(x) / (W / 2) * 2
            m.face([(a, 3.9, D / 2 + .3), (b, 3.9, D / 2 + .3), (b, pk(b), 0), (a, pk(a), 0)], PLAIN, c); m.face([(b, 3.9, -D / 2 - .3), (a, 3.9, -D / 2 - .3), (a, pk(a), 0), (b, pk(b), 0)], PLAIN, c); m.face([(a, 3.88, D / 2 + .3), (a, 4.8, 0), (b, 4.8, 0), (b, 3.88, D / 2 + .3)], PLAIN, 0xf3e2c0, .8)
            m.face([(a, 3.9, D / 2 + .3), ((a + b) / 2, 3.45, D / 2 + .3), (b, 3.9, D / 2 + .3)], PLAIN, [GOLD, GRN][i % 2], .4)
        m.box(0, D / 2 + .34, 5.6, .08, 3.95, 4.65, PLAIN, 0x24348a, .3); hindi(m, 'प्रभु यीशु का जन्म', 0, 4.3, D / 2 + .385, .5, 0xffe9a0)
        # hut
        for s in (-1, 1):
            for z in (-1.4, .1): m.box(-1.0 + s * 1.3, z, .12, .12, .37, 2.0, PLAIN, WOOD)
            q = [(-1.0, 2.75, .4), (-1.0, 2.75, -1.6), (-1.0 + s * 1.75, 1.85, -1.6), (-1.0 + s * 1.75, 1.85, .4)]; m.face(q[::s], PLAIN, 0xb98a44); m.face([(p[0], p[1] - .06, p[2]) for p in q[::-s]], PLAIN, 0xe8c078, .6)
        m.box(-1.0, -1.45, 2.6, .06, .37, 2.0, PLAIN, 0x8a5a30, .5); star(m, -1.0, 2.95, .42, .28, 0xfff0b0)
        m.box(-1.0, -.35, .8, .45, .37, .62, PLAIN, 0x8a5a30); m.box(-1.0, -.35, .76, .41, .62, .68, PLAIN, 0xe8c45a, .5); ball(m, -1.2, .8, -.35, .1, 0xe8b894, .3); ball(m, -.92, .76, -.35, .16, 0xfaf6ee, .4, 8, 5, .7)
        person(m, -1.85, .37, -.45, .95, 0xf2f0ea, 0x3f7fd0, turn=60, kneel=True); person(m, -.15, .37, -.6, 1.0, 0x8a5a34, 0x6a4426, turn=-50)
        for i, (x, c, v) in enumerate(((1.35, 0xa8303a, GOLD), (2.2, 0x2f5a9a, 0xe8e2d4), (3.05, 0x3a7a4a, 0xd88a2a))): person(m, x, .37, -.2 + .35 * i, 1.0, c, v, [0xd9a87e, 0x8a5a3a, 0xc08a5a][i], turn=-65); m.box(x - .35, .05 + .35 * i, .16, .16, 1.2, 1.36, PLAIN, GOLD, .7)
        for i, (x, z) in enumerate(((-3.2, .9), (-2.5, 1.5), (-3.7, 1.7), (.6, 1.5), (-3.4, -.6))):        # sheep
            ball(m, x, .72, z, .26, 0xf0ece2, 0, 9, 6, .8); ball(m, x + .3, .86, z + .05, .11, 0x3a322c, 0, 7, 5, 1.2)
            for a in (-.13, .13):
                for b in (-.09, .09): cyl(m, x + a, .37, z + b, .025, .22, 0x3a322c, 4)
        person(m, -3.0, .37, .1, .95, 0x7a6a4a, 0xd8c8a0, turn=70)
        # a big Santa doll at the corner
        with m.at(3.6, .37, 1.4, turn=-15):
            for s in (-1, 1): cyl(m, s * .17, 0, 0, .13, .5, 0x8e1a1e, 8); m.box(s * .17, .06, .26, .4, 0, .16, PLAIN, 0x1c1a1a, .4)
            ball(m, 0, .95, 0, .46, RED, .1, 14, 9, 1.05); m.box(0, 0, .96, .94, .78, .9, PLAIN, 0x1c1a1a); m.box(0, .47, .2, .05, .76, .92, PLAIN, GOLD, .7); ball(m, 0, 1.58, .05, .24, 0xe8b894, 0, 10, 7); ball(m, 0, 1.44, .14, .24, 0xfaf8f4, 0, 10, 6, 1.1); ball(m, 0, 1.6, .29, .05, 0xd8806a, 0, 6, 4)
            cyl(m, 0, 1.68, .03, .27, .1, 0xfaf8f4, 12)
            with m.at(0, 1.78, .03): m.lathe([(.23, 0), (.17, .22), (.07, .42), (0, .5)], 10, PLAIN, RED)
            ball(m, .02, 2.3, .03, .07, 0xfaf8f4)
            for s in (-1, 1): bar(m, (s * .38, 1.1, .05), (s * .62, .85 if s < 0 else 1.45, .3), .2, .2, RED); ball(m, s * .66, .9 if s < 0 else 1.6, .33, .12, 0xf4f0e8, 0, 7, 5)
    block(X, Z, W + .4, D + .4, 5, turn=turn)


BIKES = []; BAYS = []
BW, BD, BN = 6.3, 4.3, 7               # one roof of the stand: width, depth, bikes in a row
SLOPE = .165; TURN = -math.atan(SLOPE); KERB = lambda x: 81.2 + SLOPE * x      # the kerb of the road in front of the church
STAND = [(x, round(KERB(x) + .5 + BD / 2, 2)) for x in (13.4, 20.0, 26.6, -13.4, -20.0, -26.6, -33.2)]      # on the road along the kerb, both sides of the gate, never in the yard


def pipe(m, a, b, r, c, n=8):                       # round steel tube
    a, b = np.array(a, float), np.array(b, float); d = (b - a) / np.linalg.norm(b - a); u = np.cross(d, (0, 1, 0) if abs(d[1]) < .9 else (1, 0, 0)); u /= np.linalg.norm(u); v = np.cross(d, u)
    P = lambda p, t: tuple(p + (u * math.cos(t) + v * math.sin(t)) * r)
    for i in range(n): t, w = TAU * i / n, TAU * (i + 1) / n; m.face([P(a, t), P(b, t), P(b, w), P(a, w)][::-1], PLAIN, shade(c, .85 + .3 * (i % 2)), .45)


def bay():
    """one roof of the bike stand, on its own feet: the giants throw it away as one piece (christmas/Church/stand.js)"""
    m = Model(); W, D = BW, BD; BL, YE = 0x2f6fa8, 0xe0c83c; H = lambda z: 3.35 + .5 * (z + D / 2) / D
    for x in (-W / 2 + .15, W / 2 - .15):
        for z in (-D / 2 + .3, D / 2 - .3): pipe(m, (x, 0, z), (x, H(z), z), .075, BL); cyl(m, x, 0, z, .17, .1, 0x6d7278, 8, .4); pipe(m, (x, H(z) - .65, z), (x * .72, H(z) - .02, z), .035, BL, 6)
        pipe(m, (x, H(-D / 2 - .3) - .02, -D / 2 - .3), (x, H(D / 2 + .3) - .02, D / 2 + .3), .07, BL)
    for z in (-D / 2 + .3, -D / 4, 0, D / 4, D / 2 - .3): pipe(m, (-W / 2, H(z) + .06, z), (W / 2, H(z) + .06, z), .045, BL, 6)
    k, z0, z1 = 32, -D / 2 - .45, D / 2 + .45       # corrugated tin with real thickness, snow on it
    wave = lambda i: .05 * math.cos(math.pi * i); X = lambda i: -W / 2 - .1 + (W + .2) * i / k
    for i in range(k):
        a, b, ya, yb = X(i), X(i + 1), wave(i) + .14, wave(i + 1) + .14; q = [(a, H(z1) + ya, z1), (b, H(z1) + yb, z1), (b, H(z0) + yb, z0), (a, H(z0) + ya, z0)]
        m.face(q, PLAIN, shade(0xaab4ba, .9 + .14 * (i % 2)), .3); m.face([(p[0], p[1] - .04, p[2]) for p in q[::-1]], PLAIN, 0x77848c, .5)
        for z, f in ((z1, 1), (z0, -1)): e = [(a, H(z) + ya - .04, z), (b, H(z) + yb - .04, z), (b, H(z) + yb, z), (a, H(z) + ya, z)]; m.face(e[::f], PLAIN, 0x8a969d, .4)
    for z in (-D / 4, D / 4): y = H(z) - .1; m.box(0, z, 1.5, .14, y - .06, y + .05, PLAIN, 0xd8dde0); pipe(m, (-.7, y - .09, z), (.7, y - .09, z), .045, 0xf6fbff, 8); m.box(0, z, 1.36, .09, y - .14, y - .07, PLAIN, 0xf6fbff, lit)
    for z in (-D / 2 + .55,):                       # wheel stop, on the side of the kerb
        pipe(m, (-W / 2 + .3, .42, z), (W / 2 - .3, .42, z), .05, YE)
        for i in range(BN + 1): x = -W / 2 + .35 + (W - .7) * i / BN; pipe(m, (x, 0, z), (x, .42, z), .035, YE, 6)
    return m


def standsign():
    """the board over the way in, facing the road"""
    m = Model(); W = 9.6
    for x in (-W / 2 + .3, W / 2 - .3):
        m.box(x, 0, .75, .75, 0, .8, STONE, 0xb9a08c); m.box(x, 0, .9, .9, .8, .92, STONE, 0xe0d2c0); cyl(m, x, .9, 0, .16, 4.6, 0x2f6fa8, 12, .4); ball(m, x, 5.68, 0, .26, 0xfff0cc, lit, 10, 7); ring(m, x, 2.6, .2, .42, .12, GRN, 14, 6, .25, RED); bow(m, x, 2.2, .35, .3)
    m.box(0, 0, W - 1.2, .22, 3.7, 5.35, PLAIN, 0x1d4f8a, .35); m.box(0, 0, W - .9, .34, 3.58, 3.74, PLAIN, 0xe9b83c, .6); m.box(0, 0, W - .9, .34, 5.31, 5.47, PLAIN, 0xe9b83c, .6)
    for f in (0, 180):
        with m.at(0, 0, 0, turn=f):
            m.box(0, .13, W - 1.5, .06, 3.86, 5.2, PLAIN, 0x2462a6, .35); hindi(m, 'मोटरसाइकिल स्टैंड', 0, 4.68, .18, .7, 0xfff0a8); hindi(m, 'दो पहिया ₹20    हेलमेट मुफ़्त', 0, 4.1, .18, .36, 0xffffff)
            for s in (-1, 1): star(m, s * 3.95, 4.6, .24, .3, 0xffdf7a)
            for i in range(17): ball(m, -4.2 + 8.4 * i / 16, 5.56, .05, .07, [RED, 0xffe08a, 0x38c060][i % 3], lit, 6, 4)
    return m


def ticket():
    """ticket table under an umbrella"""
    m = Model(); m.box(0, 0, 1.3, .7, .72, .8, PLAIN, 0x9a6a3a); [m.box(a, b, .07, .07, 0, .72, PLAIN, 0x6a4626) for a in (-.58, .58) for b in (-.28, .28)]
    m.box(.3, 0, .34, .26, .8, .98, PLAIN, 0x2f6b45, .3); m.box(-.25, .05, .3, .2, .8, .84, PLAIN, 0xf6f0d8); pipe(m, (-.95, 0, 0), (-.95, 2.7, 0), .035, 0xdddddd)
    with m.at(-.95, 2.1, 0):
        for i in range(12): a, b = TAU * i / 12, TAU * (i + 1) / 12; q = [(math.sin(a) * 1.5, 0, math.cos(a) * 1.5), (math.sin(b) * 1.5, 0, math.cos(b) * 1.5), (0, .55, 0)]; m.face(q, PLAIN, [RED, 0xfaf6ee][i % 2]); m.face([(p[0], p[1] - .02, p[2]) for p in q[::-1]], PLAIN, 0xc8a090)
    m.box(0, .36, 1.2, .04, .3, .66, PLAIN, 0xf4ead0); hindi(m, 'पर्ची यहाँ लें', 0, .48, .39, .2, 0xb02020, .5)
    return m


def bikestand():
    """outside the gate, along the road: where the roofs and the bikes stand; the bikes are the game's own models"""
    for X, Z in STAND:
        BAYS.append((X, Z)); block(X, Z, BW + .2, BD + .9, 4.0, lo=3.2, turn=math.degrees(TURN)); c, s = math.cos(TURN), math.sin(TURN)
        for i in range(BN):
            u, v = -BW / 2 + .6 + i * (BW - 1.2) / (BN - 1) + R.uniform(-.04, .04), -.25 + R.uniform(-.1, .1)
            if R.random() > .05: BIKES.append((round(X + u * c + v * s, 2), round(Z - u * s + v * c, 2), round(math.pi + TURN + R.uniform(-.08, .08), 3), R.randrange(4), R.randrange(8)))
    for k in range(9):                              # a few more in the open, after the last roof on the left
        x = -37.6 - k * .85; BIKES.append((round(x, 2), round(KERB(x) + 2.2 + R.uniform(-.08, .08), 2), round(math.pi + TURN + R.uniform(-.1, .1), 3), R.randrange(4), R.randrange(8)))
    R.shuffle(BIKES)                                # phones show the first part of the list: spread over the whole place


def parish(m):
    """white two storey house along the left side of the yard, with lanterns"""
    x0, x1, z0, z1, H = -50.0, -40.5, 2.0, 62.0, 8.6; c = 0xf2ece0
    with m.at((x0 + x1) / 2, 0, (z0 + z1) / 2):
        W, L = x1 - x0, z1 - z0; m.box(0, 0, W, L, 0, H, PLASTER, c, top=(CONCRETE, 0xcfc6b8)); m.box(0, 0, W + .5, L + .5, H - .35, H, PLASTER, 0xffffff); m.box(0, 0, W + .3, L + .3, 4.15, 4.45, PLASTER, 0xffffff)
        for s in (-1, 1): m.box(s * (W / 2 - .1), 0, .2, L, H, H + .8, PLASTER, c)
    n = 12
    for i in range(n):
        z = z0 + (z1 - z0) * (i + .5) / n
        with m.at(x1, 0, z, turn=90):
            m.box(-2.5, .08, .4, .16, 0, H - .35, PLASTER, 0xffffff, roof=False)
            for y, h in ((1.0, 2.3), (5.0, 2.3)):
                if y < 2 and i % 4 == 1: m.box(0, .05, 1.7, .1, 0, 3.1, PLAIN, 0x7a4a2a); m.box(0, .1, .06, .06, .05, 3.0, PLAIN, 0x3a2414); continue
                m.box(0, .06, 2.7, .12, y - .1, y + h + .1, PLAIN, 0xffffff); g = [0xffdf9a, 0xffe9b8, 0xcfe0f0][(i * 5 + int(y)) % 3]
                m.face([(-1.25, y, .125), (1.25, y, .125), (1.25, y + h, .125), (-1.25, y + h, .125)], PLAIN, g, .9 if (i + int(y)) % 5 else .5)
                for k in (-.42, .42): m.box(k, .14, .06, .05, y, y + h, PLAIN, 0xffffff)
                m.box(0, .14, 2.5, .05, y + h * .62, y + h * .62 + .06, PLAIN, 0xffffff); m.box(0, .4, 3.0, .8, y + h + .12, y + h + .24, PLASTER, 0xffffff)
            for k in (-1, 1):                       # paper lanterns under the roof edge
                X_ = k * 1.25; col = [0xff5a9a, 0xfff2d0, 0xff6a4a, 0xffd86a][(2 * i + (k > 0)) % 4]; cyl(m, X_, 7.35, .75, .01, .9, 0xdddddd, 3); ball(m, X_, 7.1, .75, .3, col, lit, 8, 6, 1.15)
    block((x0 + x1) / 2, (z0 + z1) / 2, x1 - x0, z1 - z0, H)


def yard():
    m = Model(); S = 4.0
    for i in range(-10, 11):                        # red paving with pale lines
        for j in range(3, 20):
            x, z = i * S, j * S + 2; edge = 41 if z < 50 or x < 0 else 21
            if abs(x) > edge or z > 78 + x * .19 + 1 or (abs(x) < 8.5 and z < 32): continue
            m.face([(x - 1.9, .035, z + 1.9), (x + 1.9, .035, z + 1.9), (x + 1.9, .035, z - 1.9), (x - 1.9, .035, z - 1.9)], PAVING, var(0xd2a088, .05))
            m.face([(x - 2, .03, z + 2), (x + 2, .03, z + 2), (x + 2, .03, z - 2), (x - 2, .03, z - 2)], PLAIN, 0xc9bfae)
    gate(m); parish(m); grotto(m, -29, 12); crib(m, 28, 17, -38); bikestand()
    for k, s in enumerate(SHOPS): shop(m, *((-34.5, 24.5 + k * 7.6, 90) if k < 5 else (35.5, 31 + (k - 5) * 7.0, -90) if k < 8 else (19.4, 56.5 + (k - 8) * 7.0, -90)), *s)
    for x, z, h in ((-13, 21, 7.5), (13, 21, 7.5), (-9, 72, 5), (5.9, 71, 5)):      # light trees: dark cones, the bulbs come from church.js
        with m.at(x, .04, z):
            for k in range(5): r0, y0 = h * .21 * (1 - k / 5.2), h * k / 5.6; m.lathe([(r0, y0 + .3), (r0 * .45, y0 + h * .3)], 14, PLAIN, shade(0x14552c, 1 + .1 * k)); m.lathe([(0, y0 + .5), (r0, y0 + .3)], 14, PLAIN, 0x0c3a1e)
            cyl(m, 0, 0, 0, .12, .5, WOOD, 6); star(m, 0, h * 1.03 + .25, 0, .5, 0xf4fbff, lit, 6)
        block(x, z, 2, 2, h)
    for k, (x, z, t) in enumerate(((-21, 21.5, 25), (-18.5, 28, 40), (-17.5, 36, 90), (-17.5, 43, 90), (-17.5, 50, 90))): candles(m, x, z, t, k)
    # the grille all round the yard; the old park wall closes the road side, the grille stands on its inner edge
    for a, b in (((-40.4, 2), (-20.2, 2)), ((20.2, 2), (41, 2)), ((41, 2), (41, 51)), ((41, 51), (22, 51)), ((22, 51), (22, 80.6)), ((22, 80.6), (7.4, 80.2)), ((-7.3, 78.0), (-45, 71)), ((-45, 71), (-45, 62.2))): fence(m, a, b)
    for z in (53, 61.6, 70.2): pipe(m, (21.9, 2.1, z), (21.9, 5.2, z), .06, 0x2a2f36); ball(m, 21.9, 5.3, z, .14, 0xffe9b0, lit, 8, 5)    # poles for the coloured wires
    dressing(m)
    star(m, -10.3, 1.75, 35, 1.7, 0xf2f8ff, lit, 5, .3); m.box(-10.3, 35, 2.4, .8, 0, .3, PLAIN, 0x3a3d42)
    here = os.path.join(HERE, '..', '..'); n = m.save(here + '/data/lm_xyard.json', 1262, 300, math.atan2(-.515, .857)); print('yard', m.tris(), n, len(BIKES), 'bikes')
    for k, f in (('xbay', bay), ('xsign', standsign), ('xtick', ticket)): q = f(); q.save(here + '/data/lm_%s.json' % k, 0, 0, 0); print(k, q.tris())
    with open(here + '/christmas/Church/places.js', 'w') as f:
        f.write('/* made by src/landmarks/churchyard.py: x, z are metres in front of the cathedral (right, towards the road) */\n')
        f.write('export const BOX = ' + json.dumps(BOX) + ';\nexport const BAYS = ' + json.dumps(BAYS) + ';\nexport const BIKES = ' + json.dumps(BIKES) + ';\nexport const CANDLES = ' + json.dumps([[round(v, 2) for v in c] for c in CANDLE]) + ';\nexport const HALL = ' + json.dumps(HALL) + ';\n')


HALL = {'lamps': [], 'candles': [], 'people': []}


def hall():
    """the inside, seen only in the film: light is worked out here and painted into the colours"""
    m = Model(); y = Y0 + .02; cream, wood = 0xe9dcc6, 0x6a3c20
    P = [(-13.0, 7.6), (-13.9, -6), (-12.0, -19.6), (-7.2, -30.3), (-3.2, -34.6), (3.2, -34.6), (7.2, -30.3), (12.0, -19.6), (13.9, -6), (13.0, 7.6)]; top_ = Y0 + 7.4; rid = Y0 + 10.2
    m.face([(p[0], y, p[1]) for p in P[::-1]], PLAIN, 0xcdb79a) if area(P) > 0 else m.face([(p[0], y, p[1]) for p in P], PLAIN, 0xcdb79a)
    m.box(0, -7.5, 2.4, 30, y, y + .03, PLAIN, 0xa01a22)
    for i in range(14):
        for j in range(20):
            if (i + j) % 2: x, z = -13 + i * 2 + 0, 6.5 - j * 2; (abs(x) < 12.4 and z > -19) and m.face([(x - 1, y + .006, z + 1), (x + 1, y + .006, z + 1), (x + 1, y + .006, z - 1), (x - 1, y + .006, z - 1)], PLAIN, 0xb59a7a)
    W_ = []
    for a, b in zip(P, P[1:]):                      # walls look inwards
        L = math.dist(a, b); n = max(1, round(L / 2.4)); 
        for i in range(n):
            p, q = [(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t) for t in (i / n, (i + 1) / n)]; t = math.degrees(math.atan2(-(q[1] - p[1]), q[0] - p[0])) + 180
            with m.at((p[0] + q[0]) / 2, 0, (p[1] + q[1]) / 2, turn=t):
                w = L / n; m.face([(-w / 2, y, 0), (w / 2, y, 0), (w / 2, top_, 0), (-w / 2, top_, 0)], PLAIN, cream); m.box(0, .03, w, .06, y, y + 1.3, PLAIN, wood); m.box(0, .06, w, .12, y + 1.3, y + 1.4, PLAIN, shade(wood, 1.3)); m.box(-w / 2, .14, .4, .28, y, top_, PLAIN, 0xd8c6a8)
                if L > 6:
                    for k in range(9):
                        q0 = y + 1.75 + 4.6 * k / 9
                        for e in (-1, 0, 1): m.face([(e * .36 - .17, q0, .02), (e * .36 + .17, q0, .02), (e * .36 + .17, q0 + .47, .02), (e * .36 - .17, q0 + .47, .02)], PLAIN, [0x2f66ff, 0xff3a34, 0xffc03a, 0x2fba5a, 0x9b4fe0, 0x3ac0e8][(k * 2 + e * 3 + i) % 6], .8)
                    m.box(0, .05, 1.35, .1, y + 1.6, y + 1.72, PLAIN, 0xc8a24a)
                m.box(0, .3, w * .9, .16, top_ - .55, top_ - .4, PLAIN, 0x1f6a34); [ball(m, -w * .4 + w * .2 * k, top_ - .6 - .12 * (k % 2), .36, .1, [RED, GOLD][k % 2], .3, 6, 4) for k in range(5)]
    # ceiling: two slopes with beams
    for k in range(10):
        z0, z1 = 7.6 - 4.22 * k, 7.6 - 4.22 * (k + 1); wd = lambda z: float(np.interp(-z, [-7.6, 6, 19.6, 30.3, 34.6], [13, 13.9, 12, 7.2, 3.2])); a, b = wd(z0), wd(z1)
        for s in (-1, 1): q = [(0, rid, z0), (0, rid, z1), (s * b, top_, z1), (s * a, top_, z0)]; m.face(q[::s], PLAIN, 0x9a6a3e); bar(m, (s * a, top_ - .35, z0), (0, rid - .35, z0), .3, .3, 0x5a3218)
        bar(m, (0, rid - .3, z0), (0, rid - .3, z1), .4, .25, 0x5a3218)
    for r_ in range(13):                            # benches, people stand between them
        z = 3.6 - r_ * 1.75; w = min(10.2, float(np.interp(-z, [-7.6, 6, 19.6], [11.6, 12.4, 10.4])) - 1.8)
        for s in (-1, 1):
            x = s * (1.7 + w / 2); m.box(x, z, w, .42, y + .42, y + .47, PLAIN, 0x8a4f2a, .1); m.box(x, z + .24, w, .06, y + .3, y + .98, PLAIN, 0x7a4424, .1); [m.box(x + e * w / 2, z + .03, .07, .6, y, y + 1.02, PLAIN, 0x5a3018) for e in (-1, 0, 1)]
            bow(m, s * 1.66, y + .92, z + .32, .16); ball(m, s * 1.66, y + 1.02, z + .3, .1, 0x1f6a34, 0, 6, 4)
            for i in range(int(w / .72)):
                if R.random() < .82: HALL['people'].append([round(s * (2.15 + i * .72) + R.uniform(-.08, .08), 2), round(z - .62 + R.uniform(-.06, .06), 2)])
    # chancel: three steps, altar, a tall gold cross before a lit arch, trees, flowers, candles
    for k in range(3): m.box(0, -28.5 + k * .3 * 0 - k * .35, 17 - k * 1.6, 11 - k * .7, y, y + .18 * (k + 1), PLAIN, 0xd8c8ae)
    yy = y + .54; m.box(0, -28.4, 3.6, 1.1, yy, yy + 1.0, PLAIN, 0xf4eee2, .1); m.box(0, -28.4, 3.8, 1.3, yy + 1.0, yy + 1.08, PLAIN, 0xffffff, .1); m.box(0, -27.83, 1.6, .03, yy + .15, yy + .9, PLAIN, GOLD, .15); star(m, 0, yy + .52, -27.8, .3, RED, .1, 6, .04)
    for r, c in ((3.0, 0xd8b04a), (2.75, 0x26406a)):
        n = 20; A = [(-r, yy)] + [(-r * math.cos(math.pi * i / n), yy + 3.6 + r * math.sin(math.pi * i / n)) for i in range(n + 1)] + [(r, yy)]; z = -34.45 + (.1 if r < 2.9 else 0); m.face([(a, b, z) for a, b in A[::-1]], PLAIN, c, .12 if r > 2.9 else .3)
    for i in range(40): star(m, R.uniform(-2.3, 2.3), yy + R.uniform(.6, 5.6), -34.3, R.uniform(.03, .08), 0xffe9b0, .7, 4, .01, .3)
    for i in range(24): a = TAU * i / 24; m.face([(0, yy + 3.5, -34.28), (math.sin(a - .05) * 2.5, yy + 3.5 + math.cos(a - .05) * 2.5, -34.28), (math.sin(a + .05) * 2.5, yy + 3.5 + math.cos(a + .05) * 2.5, -34.28)][::-1], PLAIN, 0xffcf6a, .4)
    m.box(0, -34.0, .34, .2, yy + 1.0, yy + 5.5, PLAIN, 0xffd87a, .55); m.box(0, -34.0, 2.3, .2, yy + 3.75, yy + 4.09, PLAIN, 0xffd87a, .55)
    for s in (-1, 1):
        for k in range(5): r0, y0 = .95 * (1 - k / 5.2), 3.6 * k / 5.6; X_ = s * 5.6
        with m.at(s * 5.6, yy, -29.5):
            for k in range(5): r0, y0 = .95 * (1 - k / 5.2), 3.6 * k / 5.6; m.lathe([(r0, y0 + .2), (r0 * .4, y0 + 1.1)], 12, PLAIN, 0x1a5a30)
            for i in range(30): a = i * 2.4; h = 3.5 * i / 30; ball(m, math.sin(a) * .95 * (1 - h / 3.9), h + .25, math.cos(a) * .95 * (1 - h / 3.9), .07, [RED, GOLD, 0xfff2c0, 0x4aa0ff][i % 4], .6 if i % 4 > 1 else .2, 6, 4)
            star(m, 0, 4.1, 0, .3, 0xfff0b0, .9, 6)
        for i in range(8): x = s * (2.2 + .3 * i); ball(m, x, yy + .28, -27.3, .16, 0x1f6a34, 0, 6, 4); star(m, x, yy + .42, -27.2, .15, RED, .15, 6, .05)
        for i in range(7): x = s * (.45 + i * .2) if i < 6 else s * 1.6; h = .3 + .07 * (i % 3); cyl(m, x, yy + 1.08, -28.4, .03, h, 0xfaf4e4, 6, .3); HALL['candles'].append([round(x, 2), round(yy + 1.12 + h, 2), -28.4])
        for i in range(5): x, z = s * (3.0 + .5 * i), -25.2 + .1 * i; cyl(m, x, yy - .1, z, .04, 1.0 + .2 * (i % 2), 0xc8a24a, 6, .3); cyl(m, x, yy + .9 + .2 * (i % 2), z, .035, .25, 0xfaf4e4, 6, .3); HALL['candles'].append([round(x, 2), round(yy + 1.2 + .2 * (i % 2), 2), round(z, 2)])
    for z in (3.0, -5.0, -13.0, -20.5):             # ring lamps
        cyl(m, 0, Y0 + 6.3, z, .02, 3.6, 0x3a2a18, 4)
        for k in range(16):
            a, b = TAU * k / 16, TAU * (k + 1) / 16; bar(m, (math.sin(a) * 1.5, Y0 + 6.1, z + math.cos(a) * 1.5), (math.sin(b) * 1.5, Y0 + 6.1, z + math.cos(b) * 1.5), .09, .14, 0xb88a34, PLAIN, .1)
            if k % 2 == 0: ball(m, math.sin(a) * 1.5, Y0 + 6.38, z + math.cos(a) * 1.5, .11, 0xffe2a0, .95, 6, 4); HALL['lamps'].append([round(math.sin(a) * 1.5, 2), round(Y0 + 6.38, 2), round(z + math.cos(a) * 1.5, 2)])
        for k in range(4): a = TAU * k / 4; bar(m, (math.sin(a) * 1.5, Y0 + 6.2, z + math.cos(a) * 1.5), (0, Y0 + 7.6, z), .03, .03, 0x8a6a2a)
    # split big faces, then light every corner
    P_, N_, K, G, I_ = np.array(m.P), np.array(m.N), np.array(m.C, float), None, np.array(m.I).reshape(-1, 3)
    T = [(P_[t], N_[t], K[t[0]]) for t in I_]; out = []
    while T:
        p, n, c = T.pop(); l = [np.linalg.norm(p[i] - p[(i + 1) % 3]) for i in range(3)]; i = int(np.argmax(l))
        if l[i] > 1.3: q = (p[i] + p[(i + 1) % 3]) / 2; nn = n[i] + n[(i + 1) % 3]; nn = nn / np.linalg.norm(nn); j, k = (i + 1) % 3, (i + 2) % 3; T += [(np.array([p[i], q, p[k]]), np.array([n[i], nn, n[k]]), c), (np.array([q, p[j], p[k]]), np.array([nn, n[j], n[k]]), c)]
        else: out.append((p, n, c))
    P_ = np.concatenate([o[0] for o in out]); N_ = np.concatenate([o[1] for o in out]); K = np.repeat(np.array([o[2] for o in out]), 3, 0); alb = (K[:, :3] / 255) ** 2.2; em = K[:, 3] / 255
    Lt = [((0, Y0 + 5.6, z), (1, .66, .34), 9.5) for z in (3, -5, -13, -20.5)] + [((s * 4.2, yy + 1.9, -25.0), (1, .52, .2), 3.2) for s in (-1, 1)] + [((0, yy + 2.2, -27.2), (1, .60, .26), 5), ((0, yy + 5.5, -31.5), (1, .78, .45), 9)]
    for i in range(4):
        for s in (-1, 1): Lt.append(((s * 11.3, Y0 + 4, 3 - 6 * i), [(.25, .4, 1), (1, .3, .3), (.4, .9, .5), (.8, .45, 1)][(i * 2 + (s > 0)) % 4], 1.5))
    E_ = np.full((len(P_), 3), .035) * np.array([1.0, .72, .55]); 
    for p, c, w in Lt:
        d = np.array(p) - P_; r2 = (d ** 2).sum(1) + .5; nl = np.clip((d * N_).sum(1) / np.sqrt(r2) * .8 + .2, 0, 1); E_ += (w * nl / r2)[:, None] * np.array(c)
    seat = np.clip((P_[:, 1] - y) / 1.1, 0, 1) * .55 + .45; inp = (np.abs(P_[:, 0]) > 1.6) & (P_[:, 2] < 5) & (P_[:, 2] > -18.5); E_ *= np.where(inp, seat, 1)[:, None]
    col = alb * E_ * 1.25 + alb * (em ** 2)[:, None] * 3.2; col = np.sqrt(np.clip(col / 4, 0, 1)) * 255
    key = np.concatenate([np.round(P_ * 100), np.round(col / 3)], 1).astype(int); _, f, inv = np.unique(key, axis=0, return_index=True, return_inverse=True); inv = inv.reshape(-1); b = lambda a, t: base64.b64encode(np.asarray(a).astype(t).tobytes()).decode()
    e = dict(n=len(f), q=400, p=b(np.round(P_[f] * 400), '<i2'), c=b(np.round(col[f]), 'u1'), i=b(inv, '<u4')); here = os.path.join(HERE, '..', '..'); json.dump(e, open(here + '/data/xhall.json', 'w'), separators=(',', ':')); print('hall', len(out), 'triangles', len(f), 'points', len(HALL['people']), 'people')


if __name__ == '__main__':
    os.makedirs(os.path.join(HERE, '..', '..', 'christmas', 'Church'), exist_ok=True); hall(); yard()
