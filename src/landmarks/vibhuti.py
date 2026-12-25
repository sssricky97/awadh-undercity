"""Vibhuti Khand, both sides of the main road from Shaheed Path to the flyover: glass offices with lit shops, sandstone tower, white
hotel, pink and teal corner building, curved campus, hospital, towers, the round white apartments behind, and the wide median with
planters and tricolour lamp posts. Modelled from photos and a ride along the road; every shop name is made up. x = right, y = up, z = front, metres."""
import json, math, os, random

from kit import CONCRETE, GLASS, PAVING, PLAIN, PLASTER, STONE, Model, limb, shade

HERE = os.path.dirname(os.path.abspath(__file__))
# The main road runs from Shaheed Path in the east to the painted flyover in the west; the south side looks north over it.
# Plots, gates and lanes are from OpenStreetMap, the order of the buildings from a ride along the road.
NORTH = 3.085                                  # heading of the south side; its x runs west
OFFICE = (7945.0, -1650.0, NORTH)              # glass offices, Gate 3, sandstone tower
HOTEL = (7890.0, -1650.0, NORTH)               # white hotel between its two lanes, pink and teal corner building
CAMPUS = (7776.0, -1562.0, math.pi)            # curved campus with two round towers behind the garden
FLUTED = (7621.0, -1767.0, 0.0)                # north side at the crossing: white flutes, round blue corner
HOSPITAL = (7133.0, -1768.0, 0.0)
TOWER = (6889.0, -1749.0, 0.0)                 # tall white and blue tower beside the flyover, curved glass next to it
GREY = (8233.0, -1692.0, 0.0)                  # corner of Shaheed Path
FLATS = (7890.0, -1470.0, 0.0)
SAND, TEAL = 0xd9c9ae, 0x5f8f93


def windows(m, x0, x1, z, y0, floors, n, h=3.4, w=1.9, lit=(), tint=TEAL):
    """Square windows with a pale frame, set in a tiled stone wall facing +z."""
    for f in range(floors):
        for i in range(n):
            x = x0 + (x1 - x0) * (i + .5) / n; y = y0 + f * h + 1; on = (i * 7 + f * 5) % 9 in lit
            m.box(x, z + .03, w + .3, .1, y - .15, y + 1.95, PLAIN, 0xefe6d4, roof=False); m.face([(x - w / 2, y, z + .1), (x + w / 2, y, z + .1), (x + w / 2, y + 1.8, z + .1), (x - w / 2, y + 1.8, z + .1)], PLAIN, 0xcfe0c8 if on else tint, .93 if on else .7)


def tiled(m, x, z, w, d, y0, y1, tint=SAND):
    """Block with joints of big stone tiles."""
    m.box(x, z, w, d, y0, y1, PLASTER, tint, top=(CONCRETE, 0xb8ae9c))
    for y in range(int(y0) + 3, int(y1), 3): m.around(w + .02, d + .02, lambda a, b: [m.face([(x + p[0], p[1], z + p[2]) for p in ((-a / 2, y, b + .01), (a / 2, y, b + .01), (a / 2, y + .05, b + .01), (-a / 2, y + .05, b + .01))], PLAIN, shade(tint, .8))] if a == w + .02 else None)


def curtain(m, x0, x1, z, y0, y1, floors, n, tint=0x7fb0b0):
    """Glass front: panes with thin frames and dark floor bands."""
    m.face([(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], GLASS, tint, .7)
    for i in range(n + 1): m.box(x0 + (x1 - x0) * i / n, z + .06, .1, .14, y0, y1, PLAIN, 0x3d5256, roof=False)
    for f in range(floors + 1): y = y0 + (y1 - y0) * f / floors; m.box((x0 + x1) / 2, z + .05, x1 - x0, .16, y - .12, y + .12, PLAIN, 0x4a6165)


def shops(m, x0, x1, z, names, h=4.2):
    """Lit shop fronts under glowing boards."""
    n = len(names); w = (x1 - x0) / n; C = (0xe8842a, 0x1c1c22, 0x7a2430, 0x23543c, 0x20304e)
    for i, s in enumerate(names):
        c = x0 + w * (i + .5); m.face([(c - w / 2 + .3, .1, z + .05), (c + w / 2 - .3, .1, z + .05), (c + w / 2 - .3, h - 1.3, z + .05), (c - w / 2 + .3, h - 1.3, z + .05)], PLAIN, 0xf2dcae, .94)
        for q in (.33, .66): m.box(c - w / 2 + w * q, z + .08, .08, .1, .1, h - 1.3, PLAIN, 0x2a2a2c, roof=False)
        m.box(c, z + .3, w - .2, .5, h - 1.25, h - .1, PLAIN, C[i % 5], .3); m.text(s, c, z + .56, h - .95, min(.6, (w - 1) / (len(s) * .82)), 0xffe9b0 if i % 2 else 0xffffff, .05, gloss=.95)


def glassy(m, x0, x1, z, d, y1, fl, n, names=(), tint=0x7fb0b0, rail=True):
    """Glass office block, front at z, lit shops at its foot."""
    c = (x0 + x1) / 2; y0 = 4.3 if names else 0; m.box(c, z - d / 2 - .05, x1 - x0, d, 0, y1, PLASTER, 0x9fb0ae, top=(CONCRETE, 0xb8b0a2)); curtain(m, x0, x1, z, y0, y1, fl, n, tint)
    if names: shops(m, x0, x1, z, names)
    for s in (1, -1):
        with m.at(x1 if s > 0 else x0, 0, z - d / 2, turn=90 * s): curtain(m, -d / 2, d / 2, .02, y0, y1, fl, max(3, n // 2), tint)
    if rail:
        m.box(c, z - .1, x1 - x0 + .3, .3, y1, y1 + .5, PLAIN, 0x3d4a4e); m.box(c, z - .15, x1 - x0, .06, y1 + 1.45, y1 + 1.52, PLAIN, 0x2b3033)
        for i in range(n + 1): m.box(x0 + (x1 - x0) * i / n, z - .15, .06, .06, y1 + .5, y1 + 1.5, PLAIN, 0x2b3033, roof=False)


def board(m, x, z, w, h, y, tint, lines):
    """Hoarding on one post: lines = (text, height, colour)."""
    with m.at(x, 0, z):
        m.lathe([(.4, 0), (.4, y + .2)], 8, PLAIN, 0x9aa0a2, .3); m.box(0, 0, w, .7, y, y + h, PLAIN, 0x26282c); m.box(0, .37, w - .6, .06, y + .3, y + h - .3, PLAIN, tint, .9)
        for t, k, c, yy in lines:
            k = min(k, (w - 1.2) / (len(t) * .86)); m.text(t, 0, .45, y + yy, k, c, .05, gloss=.96)


def rect(m, a, b, c, d):
    m.solid([(a, c), (b, c), (b, d), (a, d)])


def office():
    m = Model()
    # glass offices behind their own front lane, stepped towards the top
    glassy(m, -74, -19, -8.5, 28, 27, 7, 20, ['NAWABI BITES', 'KOHINOOR', 'RAAT CLUB', 'AWADH MOTORS', 'ZAUQ CAFE'])
    for a, b, y0, y1, f in ((-66, -19, 27, 31, 1), (-54, -19, 31, 35, 1), (-40, -19, 35, 39, 1)): glassy(m, a, b, -10.5, 24, y1, 1, 10, rail=False); m.box((a + b) / 2, -10.4, b - a, .3, y0, y0 + .3, PLAIN, 0x3d4a4e)
    m.box(-46, -8.2, 24, .5, 22.6, 24.4, PLAIN, 0x20282c, .3); m.text('AWADH HEIGHTS', -46, -7.9, 22.9, 1.25, 0xffffff, .1, gloss=.95)
    # wall, gate posts and hoardings along the road
    x = -84
    while x < -18:
        m.box(x + 1.7, 8.6, 3.4, .3, 0, .9, STONE, 0x3c3e42); m.box(x + 1.7, 8.6, 3.4, .06, 1.3, 1.38, PLAIN, 0x2b3033); m.box(x, 8.6, .9, .5, 0, 1.7, PLAIN, 0xe9e6dd if int(x) % 2 else 0x26282c); x += 3.4
    for q, s, c in ((-84, 'SHAAM CAFE', 0x1c1c22), (-61, 'RANG STUDIO', 0xb8322a), (-44, 'LEHAR SPA', 0x5a2f8e), (-29, 'CHHAT CAFE', 0x1a1a1c)): board(m, q, 7.4, 5.4, 3.2, 3.4, c, [(s, .5, 0xffffff, 1.35)])
    board(m, -70, 6.2, 13, 6.4, 8.6, 0x2f6f9a, [('GOMTI MELA', 1.25, 0xffe9b0, 3.4), ('HAR SHAAM, NADI KINARE', .56, 0xffffff, 1.5)])
    # Gate 3: the lane to the round towers
    for x in (3.4, 12.6): m.box(x, 10.4, .9, .9, 0, 3.0, STONE, 0x4a4a4c); m.box(x, 10.4, 1.1, 1.1, 3.0, 3.2, STONE, 0x6a6a6c)
    m.box(1.2, 10.4, 2.6, .5, .5, 2.9, STONE, 0x55524e); m.text('GATE 3', 1.2, 10.7, 1.4, .5, 0xffe9b0, .05, gloss=.95)
    # sandstone tower between the two lanes, turned with them
    with m.at(27.3, 0, -24, turn=-15):
        T = 42; tiled(m, 0, 0, 16.5, 22, 0, T); windows(m, -8, 8, 11, 6, 10, 3, lit=(0, 4))
        for s in (1, -1):
            with m.at(8.25 * s, 0, 0, turn=90 * s): windows(m, -10, 10, 0, 6, 10, 4, lit=(2, 5, 7))
        for x in (-7.7, 0, 7.7): m.box(x, 10.4, 1, 1, T, T + 3.2, PLASTER, SAND)
        m.box(0, 10.4, 16.5, 1.2, T + 3.2, T + 4.2, PLASTER, SAND); m.text('AWADH', 0, 11.1, T - 2.6, 1.5, 0x4a4a4c, .25, gloss=.3); m.text('ONE', 0, 11.1, T - 4.8, 1.5, 0x4a4a4c, .25, gloss=.3)
        rect(m, -8, 8, -10.6, 11)
    # hotel board beside its gate, hedge
    m.box(20, 5.2, 11, .9, 0, 8.6, PLAIN, 0xf0ede4); m.text('SHAAN-E-AWADH', 20, 5.7, 5.0, .92, 0x2f6f6a, .12, gloss=.93); m.text('HOTEL', 20, 5.7, 3.1, .95, 0xc0392b, .12, gloss=.95)
    for a, b in ((16.4, 20), (20, 23.6)): limb(m, (a, 6.7 if a < 20 else 7.9, 5.8), (b, 7.9 if a < 20 else 6.7, 5.8), .13, .13, 0x2f6f6a, 4)
    m.box(20, 7.6, 11, 1.4, 0, .8, 25, 0x6f9a4e)
    rect(m, -74, -19, -36.5, -8.4); rect(m, -84, -18, 8.4, 8.8); rect(m, 14.5, 25.5, 4.7, 5.7)
    return m


def hotel():
    m = Model()
    # the white hotel: a tall slab with rows of plain windows, stone base, glass porch
    with m.at(4.9, 0, -16.8, turn=-20):
        T = 46; m.box(0, 0, 32, 17, 0, T, PLASTER, 0xe9e4d8, top=(CONCRETE, 0xb8b4aa)); m.box(-14.6, 8.6, 2.8, .4, 0, T + 1.4, PLASTER, 0xe2c79a); m.box(0, 0, 32.4, 17.4, T, T + 1.2, PLASTER, 0xd9d3c4, roof=False)
        windows(m, -13, 15.5, 8.5, 7, 12, 9, 3.2, 1.7, (0, 5), 0x49545c)
        for s in (1, -1):
            with m.at(16 * s, 0, 0, turn=90 * s): windows(m, -8, 8, 0, 7, 12, 4, 3.2, 1.5, (3,), 0x49545c)
        with m.at(0, 0, -8.5, turn=180): windows(m, -15, 15, 0, 7, 12, 8, 3.2, 1.6, (1, 6), 0x49545c)
        m.box(0, 9.6, 26, 2.2, 0, 5.4, STONE, 0x55524e); m.face([(-11, .2, 10.75), (11, .2, 10.75), (11, 4.2, 10.75), (-11, 4.2, 10.75)], PLAIN, 0xf2dcae, .94); m.box(0, 11.6, 12, 4, 4.6, 5.2, CONCRETE, 0xf2eee4)
        m.text('SHAAN-E-AWADH', 2, 8.7, T - 2.6, 1.5, 0x4a6a78, .15, gloss=.93); rect(m, -16.2, 16.2, -8.7, 10.8)
    # brick and green tower with a crown, behind
    with m.at(22.5, 0, -42):
        m.box(0, 0, 13, 13, 0, 47, PLASTER, 0xb87a5a, top=(CONCRETE, 0xa89c8c)); m.box(0, 0, 14.4, 14.4, 47, 48.4, PLASTER, 0x9a5f44); m.box(0, 0, 10, 10, 48.4, 51.5, GLASS, 0x7fb09a, .6)
        m.around(13, 13, lambda w, z: [m.box(0, z + .03, 6.4, .1, 6 + f * 3.4, 8.4 + f * 3.4, GLASS, 0x6fae96, .6, roof=False) for f in range(12)]); rect(m, -6.6, 6.6, -6.6, 6.6)
    # pink stone and teal glass, corner shop under a tree
    P = 0xe0b8a4; m.box(65, -21, 50, 26, 0, 12, STONE, P, top=(CONCRETE, 0xb8b0a2)); m.box(65, -21, 47, 24, 12, 33, STONE, P, top=(CONCRETE, 0xb8b0a2))
    for f in range(8):
        y = 4.6 + f * 3.5; w, zz = (50, -7.97) if y < 12 else (47, -8.97)
        for a, b in ((65 - w / 2 + 3, 60), (63, 65 + w / 2 - 3)): m.box((a + b) / 2, zz, b - a, .14, y, y + 2.3, GLASS, 0x5fa8b0, .7, roof=False)
    with m.at(39.5, 0, -11):
        for f in range(8): m.lathe([(5, f * 4.1 + .1), (5, f * 4.1 + 1.3)], 12, STONE, P); m.lathe([(4.9, f * 4.1 + 1.3), (4.9, f * 4.1 + 4.2)], 12, GLASS, 0x5fa8b0, .7)
        m.lathe([(5, 32.9), (5.5, 33.2), (5.5, 34), (0, 34)], 12, STONE, P); m.solid([(math.cos(a * math.tau / 8) * 5, math.sin(a * math.tau / 8) * 5) for a in range(8)])
    shops(m, 74, 89, -7.6, ['RAFTAAR', 'NAWAB SHOES'], 4.4); m.box(46, -5.6, 9, 4, 0, 5.2, STONE, P); m.box(46, -3.5, 6, .2, .2, 3.6, PLAIN, 0x2a2c30, .4); m.text('GOMTI ONE', 46, -3.5, 4.1, .7, 0x5a3a30, .1, gloss=.4)
    m.box(63, 4.5, 46, 1.6, 0, .9, 25, 0x6f9a4e); rect(m, 40.2, 90, -34, -7.8); rect(m, 41.5, 50.5, -7.8, -3.6)
    return m


def campus():
    """Crescent of blue glass between two round towers, open to a lawn."""
    m = Model(); A0, A1, N = -66, 66, 16; H = 23; zc = 16
    p = lambda r, a: (math.sin(math.radians(a)) * r, zc - math.cos(math.radians(a)) * r)
    for i in range(N):
        a, b = A0 + (A1 - A0) * i / N, A0 + (A1 - A0) * (i + 1) / N; (x0, z0), (x1, z1), (u0, w0), (u1, w1) = p(24, a), p(24, b), p(37, a), p(37, b)
        for f in range(6):
            y = f * 3.8; m.face([(x0, y, z0), (x1, y, z1), (x1, y + 1.2, z1), (x0, y + 1.2, z0)], PLASTER, 0xe8dcc6); m.face([(x0, y + 1.2, z0), (x1, y + 1.2, z1), (x1, y + 3.8, z1), (x0, y + 3.8, z0)], GLASS, 0x6fa0c0, .7)
            m.face([(u1, y, w1), (u0, y, w0), (u0, y + 1.2, w0), (u1, y + 1.2, w1)], PLASTER, 0xe8dcc6); m.face([(u1, y + 1.2, w1), (u0, y + 1.2, w0), (u0, y + 3.8, w0), (u1, y + 3.8, w1)], GLASS, 0x6fa0c0, .7)
        m.face([(x0, H, z0), (x1, H, z1), (u1, H, w1), (u0, H, w0)], CONCRETE, 0xb8b0a2)
        if i % 2 == 0: q = [p(24, a), p(24, A0 + (A1 - A0) * (i + 2) / N), p(37, A0 + (A1 - A0) * (i + 2) / N), p(37, a)]; m.solid(q)
    for a in (A0, A1):
        x, z = p(30.5, a)
        with m.at(x, 0, z):
            for f in range(8): m.lathe([(7.4, f * 3.7), (7.4, f * 3.7 + 1.1)], 14, PLASTER, 0xe8dcc6); m.lathe([(7.2, f * 3.7 + 1.1), (7.2, f * 3.7 + 3.8)], 14, GLASS, 0x6fa0c0, .7)
            m.lathe([(7.4, 29.5), (9.2, 30.6), (9.2, 31.4), (6, 31.6), (6, 33.6), (0, 34)], 14, PLASTER, 0xe8dcc6); m.solid([(math.cos(t * math.tau / 8) * 7.4, math.sin(t * math.tau / 8) * 7.4) for t in range(8)])
    m.box(0, -7.4, 8, 2, 0, 4.6, PLASTER, 0xf2ead8); m.face([(-3, .1, -6.36), (3, .1, -6.36), (3, 3.6, -6.36), (-3, 3.6, -6.36)], PLAIN, 0xf2dcae, .94)
    return m


def fluted():
    """White building with deep upright flutes, round blue glass corner with a crown, big screens."""
    m = Model(); W = 0xeceae4; m.box(-6, 0, 46, 22, 0, 33, PLASTER, 0x3f5a6c, top=(CONCRETE, 0xb8b0a2))
    for f in range(9): m.box(-6, 11.02, 46, .1, 4.6 + f * 3.2, 6.6 + f * 3.2, GLASS, 0x4f7f9a, .7, roof=False)
    for i in range(16):
        x = -28 + i * 2.95; m.face([(x - .75, 4, 11.1), (x, 4, 12.3), (x, 33, 12.3), (x - .75, 33, 11.1)], PLAIN, W); m.face([(x, 4, 12.3), (x + .75, 4, 11.1), (x + .75, 33, 11.1), (x, 33, 12.3)], PLAIN, shade(W, .86))
    m.box(-6, 11.6, 47, 1.6, 33, 34.6, PLAIN, W); m.box(-29.2, 0, .6, 22, 0, 33, PLAIN, W)
    with m.at(20, 0, 3):
        for f in range(12): r0, r1 = (8.6 + max(0, f + q - 8) ** 1.5 * .38 for q in (0, 1)); m.lathe([(r0 + .1, f * 3.5), (r0 + .1, f * 3.5 + .5)], 16, PLAIN, 0x3f6a66); m.lathe([(r0, f * 3.5 + .5), (r1, f * 3.5 + 3.5)], 16, GLASS, 0x5fa89c, .75)
        m.lathe([(11.6, 42), (11.8, 42.8), (10.8, 42.8), (0, 41)], 16, PLAIN, 0x9fc4bc); m.solid([(math.cos(t * math.tau / 8) * 9, math.sin(t * math.tau / 8) * 9) for t in range(8)])
    shops(m, -28, 10, 11.4, ['DASTARKHWAN', 'MEHFIL', 'AWADH EYES'], 4.4); m.box(2, 12.6, 8, .4, 13, 22, PLAIN, 0xc8323a, .9); m.text('DHOOM', 2, 12.85, 17, 1.2, 0xffffff, .05, gloss=.96); m.box(-8, 12.6, 7, .4, 11, 18, PLAIN, 0x14301c, .9); m.text('A', -8, 12.85, 12.6, 3.4, 0x5fe08a, .05, gloss=.96)
    rect(m, -29.5, 17, -11, 12)
    return m


def hospital():
    m = Model(); C, R = 0xefe3cc, 0xa8452f
    for x, z, w, d, fl in ((-18, 0, 38, 18, 6), (22, 2, 30, 16, 5)):
        h = 1.2 + fl * 3.5; m.box(x, z, w, d, 0, h, PLASTER, C, top=(CONCRETE, 0xb8b0a2))
        for f in range(fl): m.box(x, z, w + .24, d + .24, 1.0 + f * 3.5, 1.7 + f * 3.5, PLASTER, R, roof=True)
        windows(m, x - w / 2 + 1, x + w / 2 - 1, z + d / 2, 1.4, fl, round(w / 3.8), 3.5, 2.0, (0, 2, 5), 0x5f7f8c)
    m.box(4, 11, 15, 7, 4.2, 4.9, CONCRETE, 0xf2eee4)
    for x in (-2.5, 10.5): m.box(x, 13.8, .6, .6, 0, 4.2, CONCRETE, 0xe8e2d4)
    m.box(4, 14.6, 17, .5, 4.9, 7.6, PLAIN, 0x1f5fa8, .5); m.text('डॉ. राम मनोहर लोहिया अस्पताल', 4, 14.9, 6.2, .78, 0xffffff, .05, font='Arial Unicode MS', gloss=.95); m.text('LOHIA HOSPITAL', 4, 14.9, 5.2, .6, 0xffffff, .05, gloss=.95)
    m.face([(4.9 + 3.2, .1, 11.1), (-.1, .1, 11.1), (-.1, 3.8, 11.1), (8.1, 3.8, 11.1)][::-1], PLAIN, 0xf2dcae, .94)
    for a, b in ((.7, .22), (.22, .7)): m.box(-33, 9.3, a * 3.4, .3, 17.3 - b * 1.7, 17.3 + b * 1.7, PLAIN, 0xd8262c, .95)
    rect(m, -37, 1, -9, 9.1); rect(m, 7, 37, -6, 10); [rect(m, x - .4, x + .4, 13.4, 14.2) for x in (-2.5, 10.5)]
    return m


def tower():
    """White and blue banded tower with a higher corner, a curved glass block beside it."""
    m = Model(); W, B = 0xe9ecee, 0x3f5f7c
    for x, z, w, d, fl in ((-2, 0, 22, 19, 14), (11, 2, 5, 17, 16)):
        for f in range(fl): m.box(x, z, w, d, f * 3.5, f * 3.5 + 1.5, PLAIN, W, roof=False); m.box(x, z, w - .5, d - .5, f * 3.5 + 1.5, f * 3.5 + 3.5, GLASS, B, .7, roof=False)
        m.box(x, z, w, d, fl * 3.5, fl * 3.5 + 1.2, PLAIN, W, top=(CONCRETE, 0xb8b0a2))
    m.box(11, 2, 4, 4, 57, 61, PLAIN, B); m.text('GOMTI TOWER', -2, 9.7, 49.3, 1.2, 0x2f5f9a, .3, gloss=.9); m.box(0, 11, 24, 3, 0, 5.2, STONE, 0x3a3d42); m.face([(-10, .2, 12.55), (10, .2, 12.55), (10, 4, 12.55), (-10, 4, 12.55)], PLAIN, 0xf2dcae, .94)
    N, R, c = 10, 34, (-40, -20); q = lambda r, a: (c[0] + math.sin(math.radians(a)) * r, c[1] + math.cos(math.radians(a)) * r)
    for i in range(N):
        a, b = -26 + 52 * i / N, -26 + 52 * (i + 1) / N; (x0, z0), (x1, z1), (u0, w0), (u1, w1) = q(R, a), q(R, b), q(R - 11, a), q(R - 11, b)
        for f in range(8): y = f * 3.6; m.face([(x0, y, z0), (x1, y, z1), (x1, y + 3.1, z1), (x0, y + 3.1, z0)], GLASS, 0x5fa0a8 if i % 3 else 0x3f7a88, .7); m.face([(x0, y + 3.1, z0), (x1, y + 3.1, z1), (x1, y + 3.6, z1), (x0, y + 3.6, z0)], PLAIN, W)
        m.face([(x0, 28.8, z0), (x1, 28.8, z1), (u1, 28.8, w1), (u0, 28.8, w0)], CONCRETE, 0xb8b0a2); m.face([(u1, 0, w1), (u0, 0, w0), (u0, 28.8, w0), (u1, 28.8, w1)], PLASTER, 0xc9ccd0)
    for a in (-26, 26):
        (x0, z0), (x1, z1) = q(R, a), q(R - 11, a); e = [(x0, 0, z0), (x1, 0, z1), (x1, 28.8, z1), (x0, 28.8, z0)]; m.face(e if a > 0 else e[::-1], PLASTER, 0xc9ccd0)
    m.solid([q(R, -26), q(R, 0), q(R, 26), q(R - 11, 26), q(R - 11, -26)]); rect(m, -13, 13.5, -9.5, 12.5)
    return m


def grey():
    """Long grey office with patterned strips, shops lit at its foot, at the corner of Shaheed Path."""
    m = Model(); G = 0x8f9298; m.box(0, 0, 54, 20, 0, 27, PLASTER, G, top=(CONCRETE, 0xa8a49a))
    for f in range(6): m.box(0, 10.03, 53, .1, 5.4 + f * 3.5, 7.8 + f * 3.5, GLASS, 0x4a5a6c, .7, roof=False)
    for i in range(10): x = -25 + i * 5.55; m.box(x, 10.2, 1.5, .5, 4.6, 27, PLASTER, 0xbfc0c0); [m.box(x, 10.5, .9, .1, 6 + k * 2, 7.2 + k * 2, PLAIN, 0x7f8288, roof=False) for k in range(10)]
    shops(m, -26, 26, 10.3, ['CHAI ADDA', 'NASHTA GHAR', 'RAFTAAR', 'SHAMA MART', 'BURGER BABU'], 4.4); m.box(28, 11, 1.6, .5, 0, 9, PLAIN, 0x1f5fa8, .6); m.box(0, 9.6, 54.6, 1.4, 27, 28.4, PLASTER, 0xb8babc); rect(m, -27, 27, -10, 10.9)
    return m


def flats():
    """Round white towers with balcony rings, joined by cross-shaped blocks, exactly where the map has them."""
    D = json.load(open(os.path.join(HERE, 'vibhuti.json'))); m = Model(); X, Z = FLATS[:2]; F, S = 11, 3.15; W, G = 0xeef0ee, 0xb9c0c2
    for k, P in enumerate(D['cross']):
        ring = [(x - X, z - Z) for x, z in P]; top = F * S + (3 if k % 3 else 6); m.prism(ring, 0, top, PLAIN, W, 0, top=(CONCRETE, 0xb8b4aa)); m.solid(ring)
        cx, cz = (sum(p[i] for p in ring) / len(ring) for i in (0, 1)); q = ring + ring[:1]
        for (a, b), (c, d) in zip(q, q[1:]):
            l = math.dist((a, b), (c, d))
            if l < 4: continue
            nx, nz = (b - d) / l, (c - a) / l; mx, mz = (a + c) / 2, (b + d) / 2
            if (mx - cx) * nx + (mz - cz) * nz < 0: nx, nz = -nx, -nz
            with m.at(mx + nx * .04, 0, mz + nz * .04, turn=math.degrees(math.atan2(nx, nz))):
                for f in range(F):
                    on = (k * 5 + f * 3 + round(l)) % 7 == 0; m.face([(-.9, f * S + 1, 0), (.9, f * S + 1, 0), (.9, f * S + 2.4, 0), (-.9, f * S + 2.4, 0)], PLAIN, 0xf2dcae if on else 0x4f5f68, .94 if on else .5)
    for k, (x, z, r) in enumerate(D['round']):
        with m.at(x - X, 0, z - Z):
            top = F * S; prof = []; n = 10
            for f in range(F):
                y = f * S; m.lathe([(r, y - .1), (r, y + 1.05)], n, PLAIN, W if f % 2 else 0xe2e6e6); m.lathe([(r - .5, y + 1.05), (r - .5, y + S - .1)], n, PLAIN, 0x56666f if (k + f) % 4 else 0x8a7c5c, .5 if (k + f) % 4 else .93)
            m.lathe([(r, top - .1), (r + .7, top + .1), (r + .7, top + .8), (0, top + .8)], n, PLAIN, W)
            if k % 2 == 0: m.lathe([(r * .62, top + .8), (r * .62, top + 3.6), (r * .8, top + 3.7), (r * .8, top + 4.2), (0, top + 4.2)], n, PLAIN, G)
            m.solid([(math.cos(a * math.tau / 8) * r, math.sin(a * math.tau / 8) * r) for a in range(8)])
    return m


# middle between the carriageways: ends, tubs and lamps close together or not, crossings (metres from the first end)
LONG = [((8076.0, -1665.2), (7672.0, -1688.2), 1, (201,)), ((7638.0, -1689.0), (7383.0, -1692.9), 0, (65, 121, 171)), ((7373.0, -1693.3), (6930.0, -1705.0), 0, (44, 148, 214, 329)), ((8268.0, -1655.2), (8094.0, -1664.3), 1, (80, 91))]


def _median(k):
    """Median with a tall black and white kerb: tubs with shrubs, trees, lamp posts wound in tricolour lights, black solar lamps."""
    (ax, az), (bx, bz), rich, cross = LONG[k]; L = math.dist((ax, az), (bx, bz)); m = Model(); W = (4.8, 2.4, 3.4, 4.4)[k]; rnd = random.Random(7 + k); H = .62
    gaps = [(-1e9, -L / 2)] + [(-L / 2 + q - 5, -L / 2 + q + 5) for q in cross] + [(L / 2, 1e9)]
    for (_, a), (b, _) in zip(gaps, gaps[1:]):
        if b - a < 8: continue
        m.box((a + b) / 2, 0, b - a, W, H, H + .04, PLASTER if rich else 25, 0xd98f86 if rich else 0x7f9f5a); n = round((b - a) / 1.5); w = (b - a) / n
        for s in (1, -1):
            with m.at(turn=0 if s > 0 else 180):
                for i in range(n): x = (a if s > 0 else -b) + (i + .5) * w; m.face([(x - w / 2, 0, W / 2), (x + w / 2, 0, W / 2), (x + w / 2, H + .02, W / 2), (x - w / 2, H + .02, W / 2)], CONCRETE, 0x26262a if i % 2 else 0xf2f0ea)
        for x, t in ((a, -90), (b, 90)):
            with m.at(x, 0, 0, turn=t):
                for i in range(4): m.face([((i - 2) * W / 4, 0, .01), ((i - 1) * W / 4, 0, .01), ((i - 1) * W / 4, H + .02, .01), ((i - 2) * W / 4, H + .02, .01)], CONCRETE, 0x26262a if i % 2 else 0xf2f0ea)
        x = a + 4; j = 0; step = 8 if rich else 15
        while x < b - 2:
            big = rich and j % 9 == 4 and (k == 3 or x < -20)
            with m.at(x, H + .04, 0, s=.68 if j % 3 != 2 and not big else 1):
                if big: m.tree(0, 0, .72)
                elif rich and j % 3 == 2 and k == 0 and x > -80 and j % 2:          # black solar lamp post
                    m.box(0, 0, .7, .55, 0, 1.6, PLAIN, 0x2c3036); m.box(0, 0, .34, .3, 1.6, 8.6, PLAIN, 0x23262b); limb(m, (0, 8.5, 0), (0, 9.2, 2), .07, .06, 0x23262b, 4); m.box(0, 2.1, .4, 1.1, 9.1, 9.25, PLAIN, 0xfff4d8, .97); [m.box(0, 0, .37, .33, 2.4 + i * 1.5, 2.46 + i * 1.5, PLAIN, 0x8a9096, roof=False) for i in range(4)]
                elif j % 3 == 2:
                    m.box(0, 0, .5, .5, 0, .5, CONCRETE, 0xcfc8ba); m.lathe([(.11, .5), (.07, 9.2)], 6, PLAIN, 0x6a7072, .3)
                    for i in range(15): m.box(0, 0, .27, .27, 1.2 + i * .42, 1.42 + i * .42, PLAIN, 0x2f9a4a if i < 5 else 0xf6f4ee if i < 10 else 0xf08a24, .97, roof=False)
                    for s in (-1, 1): limb(m, (0, 9.1, 0), (0, 9.5, s * 1.9), .05, .04, 0x6a7072, 4); m.box(0, s * 2.1, .28, .75, 9.42, 9.54, PLAIN, 0xfff4d8, .97)
                else:
                    c = (0xb8322a, 0x2f7a3c, 0xd9a12a, 0xb8322a, 0x2f7a3c)[j % 5] if rich else 0x2f7a3c; m.lathe([(.6, 0), (.82, 1.45), (.9, 1.45), (.9, 1.62), (.76, 1.62), (0, 1.5)], 9, PLAIN, c, .3)
                    if rich:
                        for t in (90, -90):
                            with m.at(turn=t): m.face([(math.cos(i * math.tau / 6) * .3, .85 + math.sin(i * math.tau / 6) * .3, .78) for i in range(6)], PLAIN, 0xf0e4c8)
                    for i in range(4):
                        t = i * 1.57 + j; q = .45 + rnd.random() * .4; px, py, pz = math.cos(t) * q, 2.6 + rnd.random(), math.sin(t) * q; limb(m, (0, 1.4, 0), (px, py, pz), .045, .025, 0x5a4632, 3)
                        with m.at(px, py - .35, pz): u = .5 + rnd.random() * .2; m.lathe([(0, 0), (u, .4), (u * .85, .8), (0, 1.1)], 6, 25, (0x8fb560, 0xf08aa8 if rich and j % 2 else 0x9cc26c, 0x7fa552)[i % 3])
            x += step; j += 1
        m.solid([(a, -W / 2), (b, -W / 2), (b, W / 2), (a, W / 2)])
    return m


def _at(k):
    (ax, az), (bx, bz) = LONG[k][:2]; return ((ax + bx) / 2, (az + bz) / 2, math.atan2(az - bz, bx - ax))


EAST, WEST, WEST2 = _at(0), _at(1), _at(2)
median_east = lambda: _median(0)
median_west = lambda: _median(1)
median_west2 = lambda: _median(2)
START = _at(3)
median_start = lambda: _median(3)
