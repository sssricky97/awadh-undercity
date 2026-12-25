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


def joints(m, x0, x1, z, y0, y1, dy=1.5, dx=0, tint=0x9aa0a6, t=.07):
    """Thin lines between wall panels, on a wall facing +z."""
    n = max(1, round((y1 - y0) / dy))
    for i in range(1, n):
        y = y0 + (y1 - y0) * i / n; m.face([(x0, y - t, z), (x1, y - t, z), (x1, y + t, z), (x0, y + t, z)], PLAIN, tint)
    n = max(1, round((x1 - x0) / dx)) if dx else 1
    for i in range(1, n):
        x = x0 + (x1 - x0) * i / n; m.face([(x - t, y0, z), (x + t, y0, z), (x + t, y1, z), (x - t, y1, z)], PLAIN, tint)


def panel(m, x0, x1, z, deep, y0, y1, tint, dy=1.5, dx=0, line=0x9aa0a6, gloss=.25):
    """A block of wall panels standing `deep` metres out of a wall at z."""
    m.box((x0 + x1) / 2, z + deep / 2 - .1, x1 - x0, deep + .2, y0, y1, PLAIN, tint, gloss); joints(m, x0, x1, z + deep + .012, y0, y1, dy, dx, line)
    m.face([(x0, y0, z), (x1, y0, z), (x1, y0, z + deep), (x0, y0, z + deep)], PLAIN, shade(tint, .7))


ROAD = 21


def funmall():
    """Fun Mall: silver panels in a dark frame, a long glass band, a wing canopy over the door, slanted slabs along the steps;
    the service road round the back, and the foot over bridge across Lohia Path."""
    X, Z, H_ = FUN; ring = local('funmall', X, Z, H_); m = Model()
    S, D, B, W_ = 0xc8ccd0, 0x3c4248, 0xddcfb4, 0xf0f1f0; F = 67.4; T = 1.5
    m.prism(ring, 0, 26, PLAIN, S, .2, top=(CONCRETE, 0xb9bab6), solid=True)
    # ---- front, to Lohia Path
    m.box(0, F + .3, 60.8, .7, T, 6, PLAIN, 0xcdbb9a)
    glazed(m, -29, -9.4, F + .7, T + .1, 5.5, 5, 0x2a2d30, 0xbfd6e0); glazed(m, 1.4, 27, F + .7, T + .1, 5.5, 6, 0x2a2d30, 0xbfd6e0); glazed(m, -8.4, .4, F + .75, T + .1, 5.0, 4, 0xd9dde0, 0xe8f4fa)
    for x in (-29.6, -19.5, -9, 1, 10, 19, 27.6): m.box(x, F + .8, 1.1, .8, T, 6, PLAIN, B)
    for x, w, c in ((-24.5, 7, 0xb3262a), (-14.5, 7, 0xf2b52a), (5.5, 7, 0x1f6fa8), (14.5, 7, 0xd9486a), (23.2, 6, 0x2f8a57)): m.box(x, F + 1.05, w, .3, 4.7, 5.6, PLAIN, c, .2)
    panel(m, -19, 28, F, 1.0, 6, 7.4, W_, 2, 7)
    glazed(m, -19, 3, F + .12, 7.4, 13.2, 7, 0x39434c, 0x2b3a48, 2); m.box(-8, F + .5, 22, 1.2, 13.2, 14.8, PLAIN, 0xd9dbd8)
    glazed(m, 3, 20, F + 1.0, 7.4, 13, 9, 0x4a5661, 0x26343f, 1); panel(m, 3, 20, F, 1.2, 13, 14.8, W_, 2, 6)
    panel(m, -19, 20, F, .8, 14.8, 16.6, S, 2, 3.2); glazed(m, -19, 20, F + .5, 16.6, 19.3, 13, 0xb9c0c4, 0x7fa6a8)
    panel(m, -19.4, 28.4, F, 1.5, 19.3, 19.9, W_, 2); panel(m, -19, 20, F - .4, .9, 19.9, 27.6, S, 1.28, 3.2)
    panel(m, -30.6, -19, F, 1.9, 6, 20.2, D, 1.4, 0, 0x22272b); panel(m, -30.6, -19, F - .6, 1.4, 20.2, 26, D, 1.4, 0, 0x22272b); panel(m, -27.6, -22, F + 1.9, .15, 7.6, 14.8, 0x343a40, 20)
    panel(m, 20, 28.2, F, 1.9, 6, 28.2, D, 1.4, 0, 0x22272b); panel(m, 28.2, 31, F, 2.1, 6, 28.8, S, 1.6)
    # wing canopy over the door, with two stays
    c = [(-27.5, F + 8.2), (-23, F + 11.4), (-14, F + 12), (-5, F + 9.4), (1.5, F + 5), (3, F + .4), (-19, F + .4)]
    m.prism(c, 11.7, 12.5, PLAIN, W_, .3)
    for t in ears(c): m.face([(x, 11.7, z) for x, z in t][::-1], PLAIN, 0xd5d9da)
    for x, z in ((-19, F + 6.5), (-9, F + 7.4), (-2, F + 4.6)): m.box(x, z, 2.6, 1.2, 11.6, 11.72, PLAIN, 0x3b4147)
    for a, b in (((-6, 15.6, F + .6), (-14, 12.5, F + 10)), ((-2, 15.6, F + .6), (-4, 12.5, F + 7))): limb(m, a, b, .13, .13, 0xe3e6e7, 6)
    m.text('फ़न मॉल', -8, F + .5, 8.2, 2.1, 0xfafafa, .25, font=HINDI)
    m.text('FUN MALL', 8.2, F + .55, 22.2, 2.7, 0xe0392b, .5); m.box(8.2, F + .6, 18, .3, 21.3, 21.6, PLAIN, 0xf2b52a)
    m.box(-24.8, F + 1.1, 9, .5, 21.4, 24.6, PLAIN, 0x16191c); m.text('CINEMA', -24.8, F + 1.35, 22.3, 1.35, 0xffd36b, .12)
    # terrace, dark steps, sloping apron with slanted slabs
    m.box(0, F + 5, 61, 9, 0, T, PLAIN, 0xd8cdb6, top=(PAVING, 0xe6e2da)); m.solid([(-30.5, F), (30.5, F), (30.5, F + 13), (-30.5, F + 13)])
    for k in range(6): m.box(-9, F + 9.5 + .75 * (5 - k) + .37, 13, .75, 0, T * (k + 1) / 6.5, PLAIN, 0x4a5258)
    for a, b in ((-30.5, -15.7), (-2.3, 30.5)):
        m.face([(a, 0, F + 14), (b, 0, F + 14), (b, T, F + 9.5), (a, T, F + 9.5)], PLAIN, 0xd8cdb6); n = round((b - a) / 2.5)
        for s, x in ((-1, a), (1, b)): f = [(x, 0, F + 9.5), (x, 0, F + 14), (x, T, F + 9.5)]; m.face(f if s < 0 else f[::-1], PLAIN, 0xbdb39d)
        for i in range(n):
            x = a + (b - a) * (i + .5) / n; p = [(x - .62, .42, F + 13.4), (x + .62, .42, F + 13.4), (x + .62, T + .42, F + 10), (x - .62, T + .42, F + 10)]
            m.face(p, PLAIN, 0x6f7a80, .2); q = [(u, v - .3, w) for u, v, w in p]
            for i0, i1 in ((0, 1), (1, 2), (3, 0)): m.face([q[i0], q[i1], p[i1], p[i0]], PLAIN, 0x4d565b)
        m.box((a + b) / 2, F + 8.9, b - a - 1, .8, T, T + .35, PLAIN, 0xc9bda4, top=(PLAIN, 0x4c7a35))
    for x in (-15.9, -2.1): limb(m, (x, T + 1, F + 9.4), (x, 1, F + 14), .06, .06, 0xcfd4d6, 5); [m.box(x, F + z, .1, .1, 0, y, PLAIN, 0xcfd4d6) for z, y in ((9.6, 2.4), (13.8, 1))]
    # drive, hedge, lamps
    m.box(-2, F + 19, 79, 9, 0, .06, ROAD, 0xffffff); m.box(-5, F + 26.4, 52, 3.4, 0, .16, PAVING, 0xffffff)
    for a, b in ((-30, -13), (-7, 20)):
        m.box((a + b) / 2, F + 24.4, b - a, 1.5, 0, .55, PLAIN, 0xe9e7df, top=(PLAIN, 0x3f6e2c)); m.box((a + b) / 2, F + 24.4, b - a - .4, 1.1, .55, 1.25, PLAIN, 0x4f8238)
    for x in range(-26, 27, 13): m.box(x, F + 14.8, .22, .22, 0, 3.4, PLAIN, 0xdfe3e4); m.box(x, F + 14.8, .5, .5, 3.4, 3.7, PLAIN, 0xfff3d0, .8)
    cars(m, 4, 30, F + 21.4, 8, 5)
    # ---- west side, to Fun Mall Road
    with m.at(-30.5, 0, 0, turn=-90):
        panel(m, 51, 69.4, 0, 1.2, 6, 28.2, D, 1.4, 0, 0x22272b); panel(m, -67.4, 51, 0, .5, 8, 26, 0xc4b594, 1.8, 6, 0x9d9078, .05)
        glazed(m, 16, 49, .55, 11.4, 14.1, 9, 0x6d7478, 0x6f9296); glazed(m, -62, 14, .55, 17.6, 20.3, 19, 0x6d7478, 0x6f9296)
        glazed(m, 13.4, 66, .1, .3, 5.6, 13, 0x2a2d30, 0xbfd6e0); glazed(m, -66, -10, .1, .3, 5.6, 14, 0x2a2d30, 0xbfd6e0); m.box(0, .5, 134.8, 1.2, 5.7, 7.6, PLAIN, W_)
        for x, t, col in ((22, 'MOMO POINT', 0xb3262a), (36, 'CHAI ADDA', 0x2f8a57), (57, 'BURGER CORNER', 0xd98a1f), (-22, 'KITAB GHAR', 0x1f6fa8), (-38, 'CHIKAN STORE', 0x7a3f98), (-54, 'KHEL KHILONE', 0xd9486a)): m.box(x, 1.2, 12, .3, 5.9, 7.4, PLAIN, col, .2); m.text(t, x, 1.36, 6.3, .78, 0xffffff, .06)
        with m.at(60, 21.5, 1.25):      # round badge
            for r, k, col in ((3.1, 0, 0xf4f4f0), (2.6, .06, 0x23272b), (2.1, .12, 0xf4f4f0)):
                for i in range(24): m.face([(0, 0, k), (math.cos(TAU * i / 24) * r, math.sin(TAU * i / 24) * r, k), (math.cos(TAU * (i + 1) / 24) * r, math.sin(TAU * (i + 1) / 24) * r, k)], PLAIN, col, .1)
            m.text('FUN', 0, .14, -.62, 1.25, 0xe0392b, .05)
        m.text('FUN MALL', 30, .55, 21.8, 2.6, 0xe0392b, .45)
        m.box(1, 5.5, 26, 9.5, 5.6, 6.4, PLAIN, W_, .2); m.text('SWAGAT HAI', 1, 10.3, 5.72, .6, 0xe0392b, .06)     # side door in its bulge
    m.box(-35.8, -30, 10, 74, 0, .07, PAVING, 0xffffff); m.box(-35.8, 44, 10, 62, 0, .07, PAVING, 0xffffff)
    for z in list(range(-60, -12, 9)) + list(range(20, 70, 9)): m.box(-38.6, z, 1.3, 1.3, 0, .6, PLAIN, 0xc9bda4); m.box(-38.6, z, 1.0, 1.0, .6, 1.5, PLAIN, 0x4f8238)
    # ---- east side and back
    with m.at(30.5, 0, 0, turn=90):
        joints(m, -66, 66, .05, 1, 26, 1.8, 6.5); glazed(m, -60, 20, .1, 16.6, 19.2, 18, 0xb9c0c4, 0x7fa6a8); m.box(0, .5, 134, 1, 5.6, 6.6, PLAIN, W_)
        for x in (-50, -20, 40): m.box(x, .2, 7, .3, 0, 4.6, PLAIN, 0x5a6268); joints(m, x - 3.4, x + 3.4, .37, .2, 4.6, .5, 0, 0x3f464b)
    with m.at(0, 0, -67.3, turn=180):
        joints(m, -30, 30, .05, 1, 26, 1.8, 6.5)
        for x in (-20, 0, 20): m.box(x, .2, 7, .3, 0, 5, PLAIN, 0x5a6268)
    for x, z, w, d, h in ((-14, 30, 14, 10, 3.4), (10, 12, 18, 9, 2.6), (-6, -30, 12, 20, 3), (16, -44, 9, 9, 4)): m.box(x, z, w, d, 26, 26 + h, PLAIN, 0xaeb3b4)
    # ---- service road: from Fun Mall Road round the back, down the east side to the drive in front
    m.box(-1.5, -90, 85, 7, 0, .05, ROAD, 0xffffff); m.box(37.4, -.5, 7, 172, 0, .055, ROAD, 0xffffff); m.box(32.2, 0, 3.3, 160, 0, .16, PAVING, 0xffffff); m.box(-1, -76.6, 63, 18, 0, .04, CONCRETE, 0xc9c6bd)
    for z in range(-84, 84, 9): m.face([(37.32, .07, z + 3), (37.48, .07, z + 3), (37.48, .07, z), (37.32, .07, z)], PLAIN, 0xf2f2ea)
    for x in range(-38, 32, 9): m.face([(x, .07, -89.92), (x + 3, .07, -89.92), (x + 3, .07, -90.08), (x, .07, -90.08)], PLAIN, 0xf2f2ea)
    for z in range(-90, 90, 6): m.box(41.05, z, .3, 5.98, 0, .2, PLAIN, 0xf2c51d if (z // 6) % 2 else 0x22262a)
    for z in range(-75, 80, 30): m.box(41.9, z, .16, .16, 0, 7, PLAIN, 0x59636a); m.box(41, z, 2, .2, 6.9, 7.05, PLAIN, 0x59636a); m.box(40.2, z, .8, .35, 6.75, 6.9, PLAIN, 0xfff3d0, .8)
    with m.at(42.3, 0, 119.7, turn=-1.9): fob(m)
    # ---- Lohia Path in front: a third lane on both inner sides and a planted divider with lamps
    with m.at(14, 0, 122.95, turn=-1.7): divider(m, 100, 2.4, 2.75); m.solid([(-50, -1.2), (50, -1.2), (50, 1.2), (-50, 1.2)])
    with m.at(-49.7, 0, 0, turn=90.3): divider(m, 168, 1.7, 0)
    return m


def divider(m, L, w, lane):
    """Road divider along x: yellow and black kerb, grass, hedge, double lamps; lane = width of an extra lane on each side."""
    for s in (-1, 1):
        if lane:
            z = s * (w / 2 + lane / 2); m.box(0, z, L, lane, 0, .165, ROAD, 0xffffff, sides=False)
            for i in range(int(L / 8)): x = -L / 2 + 8 * i + 2; e = s * (w / 2 + lane - .1); m.face([(x, .18, e + .08), (x + 3, .18, e + .08), (x + 3, .18, e - .08), (x, .18, e - .08)], PLAIN, 0xf2f2ea)
        for i in range(int(L / 4)): m.box(-L / 2 + 4 * i + 2, s * (w / 2 - .12), 4, .26, 0, .24, PLAIN, 0xf2c51d if i % 2 else 0x22262a)
    m.box(0, 0, L, w - .3, .1, .2, PLAIN, 0x55803a, sides=False)
    for i in range(int(L / 12)): m.box(-L / 2 + 12 * i + 6, 0, 8.5, min(1.1, w * .5), .2, 1.0, PLAIN, 0x47762f)
    for i in range(int(L / 24)):
        x = -L / 2 + 24 * i + 12; m.box(x, 0, .2, .2, .2, 8.4, PLAIN, 0x4d565c); m.box(x, 0, .14, 4.4, 8.3, 8.45, PLAIN, 0x4d565c)
        for s in (-1, 1): m.box(x, s * 2.2, .34, .9, 8.15, 8.3, PLAIN, 0xfff3d0, .8)


def fob(m, L=42.6, y=6.0):
    """Foot over bridge along z: steel truss, curved roof, lit boards to both sides, stairs left and right at each end."""
    ST, BL, W = 0x5f6d78, 0x2d6fa3, 3.6
    m.box(0, 0, W, L + 3, y - .45, y, PLAIN, 0x8b9399, top=(PAVING, 0xd8d8d4)); m.face([(-W / 2, y - .45, -L / 2 - 1.5), (W / 2, y - .45, -L / 2 - 1.5), (W / 2, y - .45, L / 2 + 1.5), (-W / 2, y - .45, L / 2 + 1.5)], PLAIN, 0x6a7278)
    n = 12
    for s in (-1, 1):
        x = s * W / 2
        for q, h in ((y + .1, .3), (y + 1.2, .1), (y + 3.0, .25)): m.box(x, 0, .22, L - .4, q - h / 2, q + h / 2, PLAIN, BL, .3)
        for i in range(n + 1):
            z = -L / 2 + 1.6 + (L - 3.2) * i / n; m.box(x, z, .18, .18, y, y + 3, PLAIN, BL, .3, roof=False)
            if i < n: e = z + (L - 3.2) / n; limb(m, (x, y + .2, z if i % 2 else e), (x, y + 2.9, e if i % 2 else z), .07, .07, BL, 4)
        m.box(x + s * .3, -2, .3, 15, y + .5, y + 3.7, PLAIN, 0x14181c)       # lit board
        with m.at(x + s * .46, 0, -2, turn=90 * s): m.face([(-7.2, y + .75, 0), (7.2, y + .75, 0), (7.2, y + 3.45, 0), (-7.2, y + 3.45, 0)], PLAIN, 0x0f3f7a, .7); m.text('लोहिया पथ', -3.9, .03, y + 1.65, .95, 0xffe08a, .05, font=HINDI); m.text('LOHIA PATH', 3.3, .03, y + 1.75, .68, 0xffffff, .05)
    A = [(math.sin(t) * 2.5, y + 2.2 + math.cos(t) * 1.75) for t in [-1.05 + 2.1 * i / 8 for i in range(9)]]
    for (a, b), (c, d) in zip(A, A[1:]):
        f = [(a, b, L / 2), (c, d, L / 2), (c, d, -L / 2), (a, b, -L / 2)]; m.face(f, PLAIN, 0xcfd9e0, .4); m.face([(p, q - .05, r) for p, q, r in f[::-1]], PLAIN, 0x8fa0ab)
    for z, xs in ((-L / 2, (-1.5, 1.5)), (L / 2, (-1.5, 1.5)), (4, (0,))):
        for x in xs: m.box(x, z, .7, .7, 0, y - .45, PLAIN, ST, .2, solid=True)
        m.box(0, z, W + .3, .8, y - 1.0, y - .45, PLAIN, ST, .2)
    for z in (-L / 2, L / 2):
        for s in (-1, 1):
            k = 18; R = 17.5; x0 = W / 2
            for i in range(k):
                h = y * (1 - (i + .5) / k); m.box(s * (x0 + R * (i + .5) / k), z, R / k + .05, 2.4, h - .34, h, PLAIN, 0x9aa1a5, top=(CONCRETE, 0xe0e0dc))
            for t in (-1.2, 1.2):
                limb(m, (s * x0, y + 1.1, z + t), (s * (x0 + R), 1.1, z + t), .06, .06, BL, 5); limb(m, (s * x0, y - .3, z + t), (s * (x0 + R), -.1, z + t), .16, .16, ST, 4)
                for j in range(1, 7): m.box(s * (x0 + R * j / 6), z + t, .09, .09, y * (1 - j / 6), y * (1 - j / 6) + 1.1, PLAIN, BL, roof=False)
            m.box(s * (x0 + R * .5), z, .5, 1.6, 0, y * .5 - .3, PLAIN, ST); m.solid([(s * (x0 + 1), z - 1.3), (s * (x0 + R), z - 1.3), (s * (x0 + R), z + 1.3), (s * (x0 + 1), z + 1.3)])


def funplaza():
    """The long low shopping plaza across Fun Mall Road: arcade of shops below, offices with ribbon windows above."""
    m = Model(); W, D, H = 77, 29, 13.5; C, R = 0xeadcc0, 0xa8553a
    m.box(0, 0, W, D, 0, H, PLAIN, C, top=(CONCRETE, 0xc3c0b6), solid=True); m.box(0, D / 2 + 3.4, W, 6.6, 0, .15, PAVING, 0xffffff)
    n = 11; w = W / n; N = ['MITHAI', 'CHASHMA', 'KITABEIN', 'TAILOR', 'DAWAI', 'CHAI', 'MOBILE', 'JOOTE', 'CHAAT', 'PRINT', 'BAKERY']; K = [0xb3262a, 0x1f6fa8, 0x2f8a57, 0x7a3f98, 0xd98a1f]
    glazed(m, -W / 2 + .5, W / 2 - .5, D / 2 + .1, .2, 3.6, n * 2, 0x3a3f43, 0xbfd6e0)
    for i in range(n):
        x = -W / 2 + w * (i + .5); m.box(x, D / 2 + .5, w - .8, .5, 3.7, 4.8, PLAIN, K[i % 5], .2); m.text(N[i], x, D / 2 + .76, 3.98, .58, 0xffffff, .05)
    for i in range(n + 1): m.box(-W / 2 + w * i, D / 2 + .7, .7, 1.2, 0, H, PLAIN, R)
    for y in (6, 10): glazed(m, -W / 2 + .5, W / 2 - .5, D / 2 + .1, y, y + 2.3, n * 2, 0xc9c4b6, 0x7c9aa6)
    m.box(0, D / 2 + .7, W + 1.4, 1.6, H - .5, H + 1, PLAIN, R); m.box(0, D / 2, 26, 1.6, H + 1, H + 4, PLAIN, C); m.text('SHEHAR PLAZA', 0, D / 2 + .85, H + 1.7, 1.6, R, .2)
    cars(m, -34, 34, D / 2 + 9, 22, 2); return m


def paryatan():
    """Paryatan Bhawan, the tourism office across Lohia Path: five floors, cream and red sandstone, a tall middle bay with a chhatri roof."""
    m = Model(); W, D, H = 74, 30, 19; C, R = 0xf0e4c8, 0xb0573c
    m.box(0, 0, W, D, 0, H, PLAIN, C, top=(CONCRETE, 0xc3c0b6), solid=True); m.box(0, D / 2 + 8, W, 16, 0, .1, PAVING, 0xffffff)
    for t, w, d in ((0, W, D), (90, D, W), (180, W, D), (270, D, W)):
        with m.at(turn=t):
            n = round(w / 6.2); k = w / n
            for f in range(5): glazed(m, -w / 2 + .4, w / 2 - .4, d / 2 + .08, 1.1 + f * 3.7, 3.2 + f * 3.7, n * 2, 0xd9cfb8, 0x7c9aa6)
            for f in range(1, 6): m.box(0, d / 2 + .35, w + .6, .8, f * 3.7 - .25, f * 3.7 + .3, PLAIN, R)
            for i in range(n + 1): m.box(-w / 2 + k * i, d / 2 + .3, .8, .7, 0, H, PLAIN, R if i in (0, n) else C, roof=False)
    with m.at(0, 0, D / 2 + 1.6):
        m.box(0, 0, 17, 4, 0, H + 3, STONE, R, solid=True); m.arcade(-7.6, 7.6, 2.05, 0, H + 1, 1, STONE, R, 'cusp', .62, .82, .8, back=(GLASS, 0xcfe4f7), rim=C)
        m.text('पर्यटन भवन', 0, 2.55, H + .2, 1.5, 0xfff3cf, .15, font=HINDI); m.box(0, 5.5, 14, 7, 4.6, 5.2, PLAIN, C); m.text('PARYATAN BHAWAN', 0, 9.05, 4.66, .42, R, .06); [m.box(x, 8.4, .6, .6, 0, 4.6, STONE, R) for x in (-6, 6)]
        for x in (-6.6, 0, 6.6): m.chhatri(x, 0, H + 3, 1.7 if x == 0 else 1.2, 8, C, 'round')
    for x in (-30, -15, 15, 30): m.box(x, D / 2 + 13, 11, 2, 0, .5, PLAIN, 0xd8cdb6, top=(PLAIN, 0x4f8238))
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
FUN = (4590.7, -571.9, .1618)          # front to Lohia Path
PLAZA = (4505.8, -525.4, 1.7326)       # front to Fun Mall Road
PARYATAN = (4638.0, -376.0, 3.3146)    # front to Lohia Path
COURT = (7950.0, -2085.0, -math.pi / 2 - .06)
