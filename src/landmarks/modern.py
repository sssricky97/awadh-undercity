"""Modern places everyone in Lucknow knows on sight. Private ones carry the game's own names, no logos;
outlines are the real footprints from OSM (outlines.json, game metres)."""
import json, math, os

from kit import *

OUT = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'outlines.json')))
WHITE, CREAM, STONEC, GLASSC, DARK = 0xffffff, 0xf3ead8, 0xe6d5b4, 0xd8ecff, 0x2b3138


def local(key, x, z, h):
    """The real outline in the building's own axes (centre x, z; front looks along heading h)."""
    c, s = math.cos(h), math.sin(h)
    return [((a - x) * c - (b - z) * s, (a - x) * s + (b - z) * c) for a, b in OUT[key]]


def glazed(m, x0, x1, z, y0, y1, n, frame=0xe8eef2, tint=GLASSC, floors=1, fin=.35):
    """Glass front between x0 and x1 facing +z, with n bays of slim frames."""
    m.face([(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], GLASS, tint, .85)
    for i in range(n + 1): m.box(x0 + (x1 - x0) * i / n, z + fin / 2, .28, fin, y0, y1, PLAIN, frame, roof=False)
    for j in range(floors + 1): m.box((x0 + x1) / 2, z + fin / 2, x1 - x0, fin, y0 + (y1 - y0) * j / floors - .12, y0 + (y1 - y0) * j / floors + .12, PLAIN, frame)


def bent(m, pts, y0, y1, fn):
    """Walk a curved front (points left to right as seen from outside) and call fn(length) for each straight piece."""
    for (a, b), (c, d) in zip(pts, pts[1:]):
        l = math.hypot(c - a, d - b)
        with m.at((a + c) / 2, 0, (b + d) / 2, turn=math.degrees(math.atan2(-(d - b), c - a))): fn(l)


def cars(m, x0, x1, z, n, seed=3):
    """A row of parked cars."""
    col = [0xf4f4f4, 0x9aa2a8, 0xb3262a, 0x20242a, 0x2d5f9e, 0xe8e2d2, 0x6d7378]
    for i in range(n):
        k = (i * 7 + seed) % 10
        if k in (2, 6): continue
        with m.at(x0 + (x1 - x0) * (i + .5) / n, 0, z):
            t = col[(i * 5 + seed) % 7]; m.box(0, 0, 1.75, 4.1, .35, .95, PLAIN, t, .6); m.box(0, -.2, 1.5, 2.2, .95, 1.5, PLAIN, 0x1c2630, .8, top=(PLAIN, t)); m.box(0, 0, 1.6, 3.4, .05, .35, PLAIN, 0x15171a, roof=False)


def palace():
    """Nawab Palace Mall: a European palace front, cream stone, giant arches, columns, mansard towers with low domes."""
    m = Model(); T, C, R = 0xf4e7cc, 0xfffaf0, 0x59687a; W, D, H = 330, 78, 23
    m.box(0, 13, W + 20, D + 26, 0, .12, PAVING, 0xf2ece2)
    m.box(0, 0, W, D, 0, H, PLAIN, T, top=(CONCRETE, 0xc6c2b8), solid=True)
    def wing(x0, x1, n):
        w = (x1 - x0) / n
        m.arcade(x0, x1, D / 2, .1, 11.4, n, PLAIN, T, 'round', .62, .84, .8, back=(GLASS, 0xcfe4f7), rim=C)
        m.arcade(x0, x1, D / 2, 12.4, 21.4, n, PLAIN, T, 'round', .5, .78, .6, back=(GLASS, 0xcfe4f7), rim=C)
        for i in range(n + 1):
            for s in ((-.7, .7) if 0 < i < n else (0,)): m.column(x0 + w * i + s, D / 2 + 1.1, .1, 11.4, .46, PLAIN, C, 8); m.box(x0 + w * i + s, D / 2 + .75, .7, .5, 12.4, 21.4, PLAIN, C, roof=False)
        m.box((x0 + x1) / 2, D / 2 + .8, x1 - x0, 2.2, 11.4, 12.4, PLAIN, C); m.box((x0 + x1) / 2, D / 2 + .9, x1 - x0, 2.4, 21.4, 22.8, PLAIN, C)
        m.arcade(x0, x1, D / 2 + 1.7, 22.8, 24.4, round((x1 - x0) / 2.2), PLAIN, C, 'round', .6, .7, .3, back=None)
    wing(-148, -34, 11); wing(34, 148, 11)
    # back and sides, plain with pilasters
    for t, w, d in ((180, W, D), (90, D, W), (270, D, W)):
        with m.at(turn=t):
            for i in range(round(w / 11) + 1): m.box(-w / 2 + w * i / round(w / 11), d / 2 + .2, 1.2, .5, 0, H, PLAIN, C, roof=False)
            m.box(0, d / 2 + .4, w, .9, H - 1.4, H + .6, PLAIN, C)
    # middle: three-storey arch of glass under a pediment and a dome
    with m.at(0, 0, D / 2):
        m.box(0, 0, 68, 14, 0, 31, PLAIN, T, solid=True)
        m.arcade(-14, 14, 7.05, .1, 30.4, 1, PLAIN, T, 'round', .84, .86, 1.2, back=(GLASS, 0xd6ecff), rim=0xd9b25a); glazed(m, -9, 9, 7.2, .2, 5, 6, 0xd9b25a)
        for s in (-1, 1):
            m.arcade(s * 24 - 9, s * 24 + 9, 7.05, .1, 12, 2, PLAIN, T, 'round', .6, .82, .8, back=(GLASS, 0xcfe4f7), rim=C); m.arcade(s * 24 - 9, s * 24 + 9, 7.05, 13, 29, 2, PLAIN, T, 'round', .52, .82, .8, back=(GLASS, 0xcfe4f7), rim=C)
            for x in (15.6, 18, 30.6, 33): m.column(s * x, 8.6, .1, 29.4, .95, PLAIN, C, 12)
        m.box(0, 1.5, 70, 18, 29.4, 32, PLAIN, C)
        for z in (10.4,): m.face([(-20, 32, z), (20, 32, z), (0, 40, z)], PLAIN, T); [m.face([(s * 21, 32, z + .7), (0, 41, z + .7), (0, 39.6, z + .7), (s * 19, 32, z + .7)], PLAIN, C) for s in (-1, 1)]; [m.face([(s * 21, 32, z + .7), (0, 41, z + .7), (0, 41, -6), (s * 21, 32, -6)], PLAIN, R) for s in (-1, 1)]
        with m.at(0, 32, -14): m.lathe([(12, 0), (12, 7), (12.8, 7.3), (12.8, 8.2), (11.6, 8.4)], 32, PLAIN, C); [m.box(math.sin(TAU * i / 16) * 12.1, math.cos(TAU * i / 16) * 12.1, 1.5, 1.5, .8, 6.4, PLAIN, 0x6f8396) for i in range(16)]; m.dome(11.4, 8.2, 'round', R, PLAIN, 36, 16, .05, .35, 0xd9b25a, .35)
        m.text('NAWAB PALACE', 0, 9.95, 33.4, 2.6, 0xd9a53a, .4)
    # end pavilions with mansard roofs
    for s in (-1, 1):
        with m.at(s * 157, 0, D / 2 - 9):
            m.box(0, 0, 24, 24, 0, 27, PLAIN, T, solid=True); m.arcade(-11.4, 11.4, 12.05, .1, 26, 1, PLAIN, T, 'round', .66, .84, 1, back=(GLASS, 0xcfe4f7), rim=C); m.cornice(24, 24, 26, 1.3, 1.2, PLAIN, C)
            for x in (-10.6, 10.6): m.column(x, 13.2, .1, 26, .8, PLAIN, C, 10)
            m.lathe([(17, 27.2), (15.4, 32), (12.4, 35.6), (8, 37), (0, 37.2)], 4, PLAIN, R, .3, a0=math.pi / 4, a1=TAU + math.pi / 4); m.finial(37, 5)
    # forecourt: fountain, palms' planters, parked cars
    with m.at(0, 0, 56.5, s=.62): m.lathe([(9, 0), (9, .9), (8.2, .9), (8.2, .5), (0, .5)], 28, STONE, 0xf0e6d2); m.lathe([(1, .5), (.7, 2.4), (3, 3), (3, 3.3), (.5, 3.4), (.4, 4.6), (1.4, 4.9), (0, 5)], 16, STONE, 0xf0e6d2); m.solid(circle(9, 10))
    cars(m, -150, -30, 58, 44); cars(m, 30, 150, 58, 44, 5)
    return m


def lala():
    """Awadh Lala Mall: a very long, clean white block with a flowing glass entrance and a big wavy canopy."""
    X, Z, H_ = LALA; ring = local('lala', X, Z, H_); m = Model(); H = 24; W_, G = 0xffffff, 0x2c9c8f
    zf = max(b for _, b in ring); x0, x1 = min(a for a, _ in ring), max(a for a, _ in ring)
    m.prism([(a * 1.0, b) for a, b in ring], 0, H, PLAIN, W_, top=(CONCRETE, 0xd0d2d2), solid=True)
    m.box((x0 + x1) / 2, zf + 26, x1 - x0, 52, 0, .1, 22, 0xd6d6d2)
    # shadow lines and light strips along the front
    for y in (5.6, 10.8, 16): m.box((x0 + x1) / 2, zf + .15, x1 - x0, .3, y, y + .5, PLAIN, 0xb9c4c8)
    m.box((x0 + x1) / 2, zf + .4, x1 - x0, 1.0, H - 1, H + 1.2, PLAIN, 0xf7f9fa)
    # shop windows and vertical fins on both wings
    for a, b in ((x0 + 14, -46), (46, x1 - 14)):
        glazed(m, a, b, zf + .1, .4, 5.2, round((b - a) / 6), 0xdfe6ea)
        n = round((b - a) / 15)
        for i in range(n):
            c = a + (b - a) * (i + .5) / n
            m.face([(c - 4.6, 7, zf + .2), (c + 4.6, 7, zf + .2), (c + 4.6, 20, zf + .2), (c - 4.6, 20, zf + .2)], PLAIN, [0xf3c14b, 0xd9486a, 0x3aa6c9, 0x6cb04a, 0x8a63b8][i % 5] if i % 2 else 0xe9eef1, .1)
        for i in range(n * 3 + 1): m.box(a + (b - a) * i / (n * 3), zf + .9, .5, 1.5, 5.8, H - 1.2, PLAIN, W_, roof=False)
    # entrance: a bulging glass drum
    P = [(math.sin(t) * 44, zf - 14 + math.cos(t) * 27) for t in [(-1.15 + 2.3 * i / 18) for i in range(19)]]
    m.prism(P + [(40, zf - 6), (-40, zf - 6)], 0, 29, GLASS, 0xe6f4ff, .9, top=(PLAIN, W_), solid=True)
    def piece(l):
        for y in (0, 5.6, 11, 16.4, 21.8, 28.4): m.box(0, .15, l + .1, .5, y, y + .45, PLAIN, 0xf4f8fa)
        m.box(l / 2, .15, .35, .5, 0, 29, PLAIN, 0xf4f8fa, roof=False)
    bent(m, P, 0, 29, piece)
    # wavy roof ribbon running over the entrance and out along the wings
    n = 48; R = lambda i: ((-1 + 2 * i / n) * 92, zf + 5 + 17 * math.exp(-((-1 + 2 * i / n) * 2.1) ** 2), 25.5 + 6.5 * math.exp(-((-1 + 2 * i / n) * 1.7) ** 2) + 1.2 * math.sin(i / n * 14))
    for i in range(n):
        (a, b, y), (c, d, v) = R(i), R(i + 1); bk = zf - 12
        m.face([(a, y, b), (c, v, d), (c, v + 1.5, d), (a, y + 1.5, b)], PLAIN, W_, .2); m.face([(a, y + 1.5, b), (c, v + 1.5, d), (c, v + 1.5, bk), (a, y + 1.5, bk)], PLAIN, W_); m.face([(a, y, b), (c, v, d), (c, v, bk), (a, y, bk)], PLAIN, 0xd9e2e6)
    m.box(0, zf + 15, 40, 9, 5.2, 5.9, PLAIN, W_); [m.box(x, zf + 18.6, .5, .5, 0, 5.2, PLAIN, 0xc8d2d6) for x in (-18, -6, 6, 18)]
    m.text('AWADH LALA', -122, zf + 1.75, 11.6, 5.2, G, .5); m.text('अवध लाला', 122, zf + 1.75, 11.2, 5.2, G, .5, font=HINDI, bold=False)
    for k in range(3): cars(m, x0 + 20, -60, zf + 32 + k * 7.5, 38, k); cars(m, 60, x1 - 20, zf + 32 + k * 7.5, 36, k + 4)
    for x in range(-180, 181, 40):
        if abs(x) > 50: m.box(x, zf + 44, .22, .22, 0, 10, PLAIN, 0x8f989c); m.box(x, zf + 43, .5, 2.4, 10, 10.2, PLAIN, 0xf6f6f0)
    return m


def ganjmall():
    """Ganj Mall: the tall glass mall near Shahnajaf Road, curved glass corner and sandstone shoulders."""
    X, Z, H_ = GANJ; ring = local('ganjmall', X, Z, H_); m = Model(); T, C = 0xd9ccb6, 0xefe9de; H = 27
    m.prism(ring, 0, H, PLAIN, T, top=(CONCRETE, 0xc9c4b8), solid=True)
    zf = max(b for _, b in ring); xs = [a for a, b in ring if b > zf - 22]; a, b = min(xs), max(xs); c = (a + b) / 2; w = b - a
    m.box(c, zf + 8, w + 14, 22, 0, .1, PAVING, 0xf0e8dc)
    # stone shoulders with windows
    for s in (-1, 1):
        x = c + s * (w / 2 - 9)
        m.box(x, zf - 3, 18, 14, 0, 31, PLAIN, C, solid=True); m.arcade(x - 7.6, x + 7.6, zf + 4.05, 6.6, 29, 3, PLAIN, C, 'round', .56, .9, .6, back=(GLASS, 0xcfe4f7), rim=T); glazed(m, x - 7.6, x + 7.6, zf + 4.05, .3, 5.4, 4)
        with m.at(x, 0, zf - 3): m.cornice(18, 14, 30.2, .9, .9, PLAIN, C)
    # curved glass front, five floors, under a thin roof disc
    r = (w - 34) / 2; P = [(c + math.sin(t) * r, zf - 6 + math.cos(t) * r * .62) for t in [(-math.pi / 2 + math.pi * i / 16) for i in range(17)]]
    m.prism(P, 0, 33, GLASS, 0xdff0ff, .9, top=(PLAIN, C), solid=True)
    def piece(l):
        for y in (5.4, 11, 16.6, 22.2, 27.8): m.box(0, .1, l + .1, .4, y, y + .7, PLAIN, C)
        m.box(l / 2, .1, .3, .4, 0, 33, PLAIN, 0xe9eef0, roof=False)
    bent(m, P, 0, 33, piece)
    big = [(c + (p - c) * 1.12, zf - 6 + (q - zf + 6) * 1.14) for p, q in P]; m.prism(big, 33, 34, PLAIN, C)
    m.box(c, zf + r * .62 - 2, 14, 7, 5.2, 5.8, PLAIN, C)
    m.text('GANJ MALL', c, zf - 6 + r * .7, 34.1, 3.4, 0xc0392b, .5)
    for i in range(6): x = a + w * (i + .5) / 6; m.box(x, zf + 16, 1.4, 1.4, 0, .9, STONE, C)
    # other sides: ribbon windows
    q = ring + ring[:1]
    for (p0, p1), (r0, r1) in zip(q, q[1:]):
        l = math.hypot(r0 - p0, r1 - p1)
        if l < 14 or max(p1, r1) > zf - 4: continue
        for t in (math.degrees(math.atan2(-(r1 - p1), r0 - p0)), math.degrees(math.atan2(r1 - p1, p0 - r0))):
            with m.at((p0 + r0) / 2, 0, (p1 + r1) / 2, turn=t):
                for y in (7, 13, 19): m.face([(-l / 2 + 2, y, .12), (l / 2 - 2, y, .12), (l / 2 - 2, y + 2.6, .12), (-l / 2 + 2, y + 2.6, .12)], GLASS, 0xbcd4e6, .7)
    return m


def funmall():
    """Fun Mall: bright boxes of colour, a glass tower with a cinema screen and film strip, big FUN letters."""
    X, Z, H_ = FUN; ring = local('funmall', X, Z, H_); m = Model(); C = [0xe8442e, 0xf7b51d, 0x2a9fd6, 0x7a3f98, 0x3bab5a]
    zf = sorted(b for _, b in ring)[-2]; ring = [q for q in ring if q[1] <= zf + .01]      # the tower stands where the real porch is
    m.prism(ring, 0, 20, PLAIN, 0xf2efe8, top=(CONCRETE, 0xc9c6bd), solid=True)
    xs = [a for a, _ in ring]; a, b = min(xs) + 3, max(xs) - 3
    m.box((a + b) / 2, zf + 7, b - a + 8, 16, 0, .1, PAVING, 0xf0e8dc)
    glazed(m, a, b, zf + .3, .3, 5, 22)
    n = 9; w = (b - a) / n
    for i in range(n):
        if i in (4,): continue
        x = a + w * (i + .5); y0, y1 = (6, 18.6) if i % 2 else (6, 22.5)
        m.box(x, zf + .4, w - .8, 2.6 if i % 2 else 3.6, y0, y1, PLAIN, C[i % 5], .15)
        if i % 2 == 0: glazed(m, x - w / 2 + 2, x + w / 2 - 2, zf + 2.3, 8, 13, 3)
    # tower in the middle
    x = a + w * 4.5
    m.box(x, zf - 2, w + 7, 14, 0, 33, PLAIN, 0x23262e, solid=True); glazed(m, x - w / 2 - 2.6, x + w / 2 + 2.6, zf + 5.1, .4, 12, 7, 0xf7b51d, floors=2)
    m.box(x, zf + 5.2, w + 3, .6, 13, 22, PLAIN, 0x101216)
    m.face([(x - w / 2 - .8, 13.6, zf + 5.6), (x + w / 2 + .8, 13.6, zf + 5.6), (x + w / 2 + .8, 21.4, zf + 5.6), (x - w / 2 - .8, 21.4, zf + 5.6)], GLASS, 0x9fd2ff, .3)
    for s in (-1, 1):       # film strip edges
        m.box(x + s * (w / 2 + 2.4), zf + 5.3, 1.9, .5, 12.4, 32, PLAIN, 0x0f0f12); [m.box(x + s * (w / 2 + 2.4), zf + 5.6, 1.0, .2, 13 + k * 1.75, 13.9 + k * 1.75, PLAIN, 0xf5f1e6) for k in range(11)]
    m.text('FUN', x, zf + 5.1, 24, 6.4, 0xf7b51d, .9)
    for y, r in ((35, 3.2),): 
        with m.at(x, 33, zf - 2): m.lathe([(.5, 0), (.4, 2.4)], 8, PLAIN, 0x888888); [m.lathe([(0, 2.4), (r * .7, 2.9), (r, 5.2), (r * .7, 7.4), (0, 8)], 14, PLAIN, 0xf7b51d, .3)]
    cars(m, a, x - 12, zf + 12, 16); cars(m, x + 12, b, zf + 12, 16, 4)
    return m


def ekana():
    """Ekana Stadium: a great white bowl with slanting ribs, a floating roof ring full of lights, blue and orange seats, green field."""
    m = Model(); N = 72; R = 131; W_ = 0xffffff
    ring = lambda r0, y0, r1, y1, lay, t, g=0, n=N: m.lathe([(r0, y0), (r1, y1)], n, lay, t, g)
    ring(R - 9, 0, R - 9, 5, GLASS, 0xd4e8f5, .7); ring(R - 9, 5, R - 3, 5.4, PLAIN, W_)
    ring(R - 11, 5.4, R - 5, 26, GLASS, 0xcfe6f7, .7)
    for y in (5.4, 12, 19, 26): ring(R - 11 + (y - 5.4) * .29 + 1.4, y, R - 11 + (y - 5.4) * .29 + 1.4, y + .9, PLAIN, W_)
    for i in range(N):         # slanting ribs outside
        with m.at(turn=360 * i / N):
            for s in (-1, 1):
                m.face([(-.5, 0, R - 6), (.5, 0, R - 6), (.5 + s * 5.6, 31, R + 2), (-.5 + s * 5.6, 31, R + 2)], PLAIN, W_); m.face([(-.5, 0, R - 6), (-.5, 0, R - 7.6), (-.5 + s * 5.6, 31, R + .4), (-.5 + s * 5.6, 31, R + 2)], PLAIN, 0xd9dfe2)
    # roof ring, higher over the two pavilion ends
    for i in range(N):
        a, b = TAU * i / N, TAU * (i + 1) / N; h = lambda t: 32 + 5 * abs(math.cos(t)) ** 3
        P = lambda t, r, y: (math.sin(t) * r, y, math.cos(t) * r)
        m.face([P(a, R + 5, h(a)), P(b, R + 5, h(b)), P(b, R + 5, h(b) + 2.4), P(a, R + 5, h(a) + 2.4)], PLAIN, W_)
        m.face([P(a, R + 5, h(a) + 2.4), P(b, R + 5, h(b) + 2.4), P(b, 98, h(b) + 5.6), P(a, 98, h(a) + 5.6)], PLAIN, 0xf2f6f8, .15)
        m.face([P(a, R + 5, h(a)), P(b, R + 5, h(b)), P(b, 98, h(b) + 4.6), P(a, 98, h(a) + 4.6)], PLAIN, 0xc9d2d6)
        m.face([P(a, 98, h(a) + 4.4), P(b, 98, h(b) + 4.4), P(b, 98, h(b) + 6), P(a, 98, h(a) + 6)], PLAIN, 0xfffdf0, .2)
    # stands: two tiers of seats, field and pitch
    for r0, y0, r1, y1, n in ((R - 10, 28, 104, 17, 4), (101, 12, 82, 2.4, 4)):
        for i in range(24):
            for k in range(n):
                a, b = TAU * i / 24, TAU * (i + .93) / 24; q = lambda j: (r0 + (r1 - r0) * j / n, y0 + (y1 - y0) * j / n); (ra, ya), (rb, yb) = q(k), q(k + 1)
                P = lambda t, r, y: (math.sin(t) * r, y, math.cos(t) * r); mid = (a + b) / 2
                t = 0xf08a24 if (i + k) % 5 == 0 else 0x2f7fc4 if (i * 3 + k) % 4 else 0xf3f5f6
                m.face([P(a, ra, ya), P(mid, ra, ya), P(mid, rb, yb), P(a, rb, yb)], PLAIN, t); m.face([P(mid, ra, ya), P(b, ra, ya), P(b, rb, yb), P(mid, rb, yb)], PLAIN, t)
        ring(r0, y0, r1, y1 - .4, CONCRETE, 0xb8bcbe)
    ring(104, 17, 101, 12, GLASS, 0xbcd6ea, .5)
    m.prism(circle(82, 48), 0, .3, 25, 0xffffff, top=(25, 0xe8ffd8)); m.box(0, 0, 3.4, 22, .3, .36, PLAIN, 0xd9c08e)
    for s in (-1, 1):        # big screens and names over both ends
        with m.at(turn=90 * (1 - s)): m.box(0, 97, 24, 1.4, 22, 33, PLAIN, 0x101418); m.text('EKANA', 0, R + 5.1, 33.2 + 5, 5.4, 0x1f5fa8, .6); m.box(0, R - 1, 46, 14, 0, 9, GLASS, 0xd8ecfa, .8, top=(PLAIN, W_)); m.box(0, R + 8, 54, 8, 8.4, 9.4, PLAIN, W_); [m.box(x, R + 11, .8, .8, 0, 8.4, PLAIN, W_) for x in (-24, -12, 0, 12, 24)]
    for k in range(4):       # floodlight masts
        with m.at(turn=45 + 90 * k):
            with m.at(0, 0, R + 15): m.lathe([(1.3, 0), (.7, 58)], 8, PLAIN, 0xe4e8ea); m.box(0, -.6, 15, 1.2, 56, 66, PLAIN, 0xdfe4e6); [m.box(-6 + 2.4 * (j % 6), -1.35, 1.7, .4, 57 + (j // 6) * 2.4, 58.7 + (j // 6) * 2.4, PLAIN, 0xfffbe6, .3) for j in range(24)]; m.solid(circle(1.8, 6))
    m.prism(circle(R + 26, 40), 0, .08, PAVING, 0xf0ece4, roof=True)
    m.solid(circle(R - 1, 36))
    return m


def highcourt():
    """Lucknow High Court: sandstone colonnades and a huge pale dome over Gomti Nagar."""
    X, Z, H_ = COURT; ring = local('highcourt', X, Z, H_); m = Model(); T, C = 0xdccfb5, 0xeee7d8; H = 24
    m.prism(ring, 0, H, PLAIN, T, top=(CONCRETE, 0xcfc6b0), solid=True)
    q = ring + ring[:1]
    for (a, b), (c, d) in zip(q, q[1:]):
        l = math.hypot(c - a, d - b)
        if l < 9: continue
        n = max(1, round(l / 9))
        for t in (0, 180):
            with m.at((a + c) / 2, 0, (b + d) / 2, turn=math.degrees(math.atan2(-(d - b), c - a)) + t):
                for i in range(n):
                    x = -l / 2 + l * (i + .5) / n
                    for y0, y1 in ((.6, 6.6), (8, 13.6), (15, 20.6)): m.face([(x - 2.7, y0, .1), (x + 2.7, y0, .1), (x + 2.7, y1, .1), (x - 2.7, y1, .1)], GLASS, 0xb9cbd6, .5)
                    m.box(x - l / n / 2, .5, 1.5, 1.4, 0, 22, PLAIN, C, roof=False)
                m.box(0, .7, l + 1, 2.0, 21.8, 24.6, PLAIN, C)
    zf = max(b for _, b in ring)
    # entrance portico
    with m.at(0, 0, zf - 16):
        m.box(0, 0, 92, 26, 0, 30, PLAIN, T, solid=True); m.arcade(-46, 46, 13.05, .6, 27, 7, PLAIN, T, 'round', .62, .84, 1.2, back=(GLASS, 0xb9cbd6), rim=C); [m.column(-46 + 92 * i / 7, 15, .6, 27, 1.2, PLAIN, C, 12) for i in range(8)]; m.box(0, 2, 98, 32, 27, 30.4, PLAIN, C)
        for i in range(7): m.box(0, 18.5 + (7 - i) * .9, 76, .95, 0, .3 * (i + 1), STONE, 0xf0e2c4)
    with m.at(0, H, zf - 74):
        m.lathe([(36, 0), (36, 9), (37.6, 9.4), (37.6, 11), (33, 11.4), (33, 19), (34.4, 19.4), (34.4, 21), (31, 21.2)], 48, PLAIN, C)
        for i in range(32): a = TAU * i / 32; m.box(math.sin(a) * 33.2, math.cos(a) * 33.2, 2.2, 2.2, 12, 18.4, PLAIN, 0x8fa3ae)
        m.dome(31, 20.6, 'round', 0xf4ead6, PLAIN, 48, 32, .03, .28, 0xd9a53a, .1)
    for s in (-1, 1):
        with m.at(s * 78, H, zf - 60): m.lathe([(13, 0), (13, 6), (13.8, 6.3), (13.8, 7.2)], 28, PLAIN, C); m.dome(12, 7, 'round', 0xf4ead6, PLAIN, 28, 16, .05, .3)
    return m


HINDI = 'Kohinoor Devanagari'
# where each stands: centre and heading (0 = front looks south, pi/2 = east)
LALA = (6124.0, 7607.0, -2.121)
GANJ = (1617.1, -243.3, -1.896)
FUN = (4590.0, -572.0, -1.409)
COURT = (7950.0, -2085.0, -math.pi / 2 - .06)
