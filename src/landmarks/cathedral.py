"""Noor Cathedral of the game, Hazratganj, from photos and its OpenStreetMap outline.

    python3 src/landmarks/cathedral.py      then pack: cd tools/lm-pack && node pack.mjs

Local metres: x right, y up, z to the front (towards Mahatma Gandhi Marg), origin at (1262, 300).
"""
import math, os, random, sys
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from kit import *
R = random.Random(5)
F, Y0, HW, DIP, COR = 10.9, 5.8, 14.6, 10.3, 15.6       # wall plane, terrace floor, half width of the wall, its height in the middle and at the corners
TB, FA, GR, WHT, DARK = 0xb79a86, 0xa88c79, 0xc9c9b8, 0xf4f1e8, 0x2b2420
STONE_, STONE = STONE, CONCRETE      # washed aggregate slabs: plain grain, no brick lines
top = lambda x: Y0 + DIP + (COR - DIP) * (.72 * (abs(x) / HW) ** 2 + .28 * (abs(x) / HW) ** 4.5)
var = lambda c, a=.07: shade(c, 1 + R.uniform(-a, a))


def slab(m, x0, x1, y0, y1, z, d, c, yb=None, layer=STONE, e=.035):
    """a raised wall panel with a bevelled edge; yb = heights of the two upper corners if it is cut by the curve"""
    a, b = yb or (y1, y1)
    if min(a, b) - y0 < .05: a, b = max(a, y0 + .05), max(b, y0 + .05)
    o = [(x0, y0), (x1, y0), (x1, b), (x0, a)]; i = [(x0 + e, y0 + e), (x1 - e, y0 + e), (x1 - e, b - e), (x0 + e, a - e)]
    m.face([(p, q, z + d) for p, q in i], layer, c)
    for k in range(4):
        p, q = o[k], o[(k + 1) % 4]; r, s = i[(k + 1) % 4], i[k]
        m.face([(*p, z), (*q, z), (*r, z + d), (*s, z + d)], layer, shade(c, .8 if k in (0, 1) else 1.04))


def bar(m, a, b, w, h, c, layer=PLAIN, gloss=0):
    """a straight beam from a to b (middle of its lower face), w wide, h high; keeps its sides upright"""
    a, b = np.array(a, float), np.array(b, float); d = b - a; s = np.array([d[2], 0, -d[0]]); s = s / (np.linalg.norm(s) or 1) * w / 2; u = np.array([0, h, 0])
    A, B, C, D = a - s, a + s, b + s, b - s
    for f in ([A + u, D + u, C + u, B + u], [A, B, C, D], [B, B + u, C + u, C], [A, D, D + u, A + u], [A, A + u, B + u, B], [D, C, C + u, D + u]):
        m.face([tuple(p) for p in f][::-1], layer, c, gloss)


def hindi(m, s, x, y, z, h, c, gloss=.95):
    from PIL import Image, ImageDraw, ImageFont
    import mapbox_earcut as ec
    f = ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf', 150, layout_engine=ImageFont.Layout.RAQM); b = f.getbbox(s); w, hh = b[2] - b[0] + 20, b[3] - b[1] + 20
    im = Image.new('L', (w, hh)); ImageDraw.Draw(im).text((10 - b[0], 10 - b[1]), s, fill=255, font=f)
    cs, hi = cv2.findContours((np.array(im) > 127).astype(np.uint8), cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE); k = h / hh
    for i, q in enumerate(cs):
        if hi[0][i][3] >= 0: continue
        L = [cv2.approxPolyDP(q, 2.2, True)[:, 0]]; j = hi[0][i][2]
        while j >= 0:
            L.append(cv2.approxPolyDP(cs[j], 2.2, True)[:, 0]); j = hi[0][j][0]
        L = [l for l in L if len(l) > 2]
        if not L: continue
        V = np.concatenate(L).astype(np.float64)
        for t in ec.triangulate_float64(V, np.cumsum([len(l) for l in L]).astype(np.uint32)).reshape(-1, 3):
            p = [(x + (V[n][0] - w / 2) * k, y + (hh / 2 - V[n][1]) * k) for n in t]
            if (p[1][0] - p[0][0]) * (p[2][1] - p[0][1]) - (p[1][1] - p[0][1]) * (p[2][0] - p[0][0]) < 0: p.reverse()
            m.face([(*q_, z) for q_ in p], PLAIN, c, gloss)
    return w * k


def wall(m):
    n = 26; w = 2 * HW / n; D = 1.7
    for i in range(n):
        x0 = -HW + i * w; x1 = x0 + w; xm = (x0 + x1) / 2; y = Y0; st = [.0, 1.25, .55, 1.75, .9][(i * 3) % 5]; y1 = Y0 + st + 1.1
        door = abs(xm) < 5.6; yb = Y0 + 3.45 if door else Y0
        m.face([(x0, yb, F), (x1, yb, F), (x1, top(x1) - .02, F), (x0, top(x0) - .02, F)], PLAIN, 0x5d4a3c)
        if door: y = yb; y1 = max(y1, yb + .9)
        while y < max(top(x0), top(x1)) - .02:
            e = min(y1, max(top(x0), top(x1)))
            cut = (min(e, top(x0)), min(e, top(x1)))
            if min(cut) > y + .04:
                slab(m, x0 + .012, x1 - .012, y + .012, e - .012, F, .07, var(TB, .085), (cut[0] - .012, cut[1] - .012))
            y = y1; y1 += 2.5
        # back, coping
        m.face([(x1, yb, F - D), (x0, yb, F - D), (x0, top(x0), F - D), (x1, top(x1), F - D)], STONE, shade(TB, .92))
        a, b = top(x0), top(x1)
        m.face([(x0, a, F + .1), (x1, b, F + .1), (x1, b, F - D), (x0, a, F - D)], STONE, shade(TB, 1.08)); m.face([(x0, a - .1, F + .1), (x1, b - .1, F + .1), (x1, b, F + .1), (x0, a, F + .1)], STONE, shade(TB, 1.08))
    for s in (-1, 1):
        q = [(s * HW, Y0, F), (s * HW, Y0, F - D), (s * HW, top(HW), F - D), (s * HW, top(HW), F)]; m.face(q if s > 0 else q[::-1], STONE, shade(TB, .86))
        bar(m, (s * (HW - .1), top(HW), F - .8), (s * (HW - .1), top(HW) + .01, F - .8), .1, 1.5, 0x55585c)


def porch(m):
    z = F - 2.2; c = shade(TB, .74)
    for x0, x1 in ((-5.5, -2.75), (2.75, 5.5)): m.face([(x0, Y0, z), (x1, Y0, z), (x1, Y0 + 3.3, z), (x0, Y0 + 3.3, z)], STONE, c)
    m.face([(-2.75, Y0 + 2.75, z), (2.75, Y0 + 2.75, z), (2.75, Y0 + 3.3, z), (-2.75, Y0 + 3.3, z)], STONE, c)
    m.face([(-.95, Y0, z - .5), (.95, Y0, z - .5), (.95, Y0 + 2.7, z - .5), (-.95, Y0 + 2.7, z - .5)], PLAIN, 0xffb45e, .93)      # light of the hall, seen from outside only
    for s in (-1, 1): m.box(s * 5.45, F - 1.1, .3, 2.4, Y0, Y0 + 3.3, STONE, shade(TB, .8), roof=False)
    m.face([(-5.4, Y0 + 3.2, z), (5.4, Y0 + 3.2, z), (5.4, Y0 + 3.2, F + .1), (-5.4, Y0 + 3.2, F + .1)], PLAIN, 0xe9dfcf)
    # doors: six dark red leaves with raised panels, in a frame
    for s in (-1, 1): m.box(s * 2.68, z + .1, .16, .3, Y0, Y0 + 2.75, PLAIN, 0x2a0d0e)
    m.box(0, z + .1, 5.5, .3, Y0 + 2.66, Y0 + 2.78, PLAIN, 0x2a0d0e)
    for i in (0, 1, 4, 5):
        x = -2.2 + i * .88; m.box(x, z + .16, .84, .1, Y0 + .04, Y0 + 2.62, PLAIN, 0x6d1a1e, .35)
        for y, h in ((.16, .62), (.92, .74), (1.8, .7)): m.box(x, z + .24, .6, .07, Y0 + y, Y0 + y + h, PLAIN, 0x842329, .4)
        m.box(x + (.3 if i % 2 == 0 else -.3), z + .3, .05, .08, Y0 + 1.0, Y0 + 1.35, PLAIN, 0xd8b45a, .7)
    for s in (-1, 1):      # the two open leaves, folded outwards
        m.box(s * .98, z + .55, .1, .84, Y0 + .04, Y0 + 2.62, PLAIN, 0x6d1a1e, .35)
        for y, h in ((.16, .62), (.92, .74), (1.8, .7)): m.box(s * .9, z + .55, .07, .6, Y0 + y, Y0 + y + h, PLAIN, 0x842329, .4)
    for x, w, col in ((-4.55, 1.15, 0xe7e0c8), (-3.3, .95, 0xdfe8ee), (3.35, 1.0, 0xdfe8ee), (4.6, 1.15, 0xe7e0c8)):
        m.box(x, z + .1, w + .12, .1, Y0 + .85, Y0 + 2.0, PLAIN, 0x5b4636); m.box(x, z + .16, w, .1, Y0 + .92, Y0 + 1.93, PLAIN, col, .3)
        for k in range(5): m.box(x, z + .22, w * .72, .02, Y0 + 1.04 + k * .16, Y0 + 1.09 + k * .16, PLAIN, 0x7d7a72)
    # canopy with the banner
    Z = F + 2.9; W = 13.2; y = Y0 + 3.2
    m.box(0, (Z + F) / 2, W, Z - F, y, y + .34, STONE, shade(TB, 1.02)); m.face([(-W / 2, y, F), (W / 2, y, F), (W / 2, y, Z), (-W / 2, y, Z)], PLAIN, 0xb99f86)
    for x in (-4.4, -1.5, 1.5, 4.4): m.box(x, F + 1.3, .34, .34, y - .06, y - .01, PLAIN, 0xfff2cf, .95); m.face([(x - .17, y - .065, F + 1.13), (x + .17, y - .065, F + 1.13), (x + .17, y - .065, F + 1.47), (x - .17, y - .065, F + 1.47)], PLAIN, 0xfff2cf, .95)
    m.box(0, Z + .07, W + .1, .1, y + .02, y + .68, PLAIN, 0x1f6fb5, .3); m.box(0, Z + .13, W - .1, .04, y + .08, y + .62, PLAIN, 0x1a86c9, .35)
    for s in (-1, 1): m.box(s * (W / 2 - .62), Z + .17, 1.1, .04, y + .08, y + .62, PLAIN, 0xe06a1c if s > 0 else 0xe9d9b0, .3)
    hindi(m, '“धन्य हैं वे, जिनका हृदय निर्मल है! वे ईश्वर के दर्शन करेंगे।”', 0, y + .35, Z + .165, .50, 0xffe45a)
    # the name, standing on the canopy: gold letters on a dark board in a gold frame
    b = y + .68
    m.box(0, Z - .16, 9.3, .16, b + .1, b + 1.16, PLAIN, 0x14264a, .35)
    for lo, hi in ((b + .04, b + .14), (b + 1.12, b + 1.22)): m.box(0, Z - .14, 9.5, .26, lo, hi, PLAIN, 0xe0b040, .7)
    for s in (-1, 1): m.box(s * 4.7, Z - .14, .12, .26, b + .04, b + 1.22, PLAIN, 0xe0b040, .7); m.box(s * 3, Z - .5, .1, .7, y + .3, b + .5, PLAIN, 0x3a3f4a, .3)
    m.text('NOOR CATHEDRAL', 0, Z - .07, b + .33, .62, 0xffdc7a, .12, gloss=.95)


def podium(m):
    zf, zt, W, WT = 14.1, 16.2, 17.9, 19.6; sw = 5.3
    for s in (-1, 1):
        # lower storey with three tall windows
        xs = [sw + .3] + [s_ for s_ in (7.6, 11.0, 14.4)] + [W]
        n = 7; w = (W - sw) / n
        for i in range(n):
            x0 = sw + i * w; x1 = x0 + w; a, b = (x0, x1) if s > 0 else (-x1, -x0)
            m.face([(a, 0, zf), (b, 0, zf), (b, 5, zf), (a, 5, zf)], PLAIN, 0x5d4a3c)
            if i in (1, 3, 5):
                slab(m, a + .01, b - .01, .02, 1.05, zf, .08, var(FA)); slab(m, a + .01, b - .01, 3.85, 4.98, zf, .08, var(FA)); c = (a + b) / 2
                m.box(c, zf + .06, 1.24, .14, 1.1, 3.8, PLAIN, WHT, .2); m.box(c, zf + .1, .98, .1, 1.24, 3.66, GLASS, 0xffe2a8, .9)
                for q in (-.5, 0, .5): m.box(c + q * .98, zf + .16, .06, .06, 1.24, 3.66, PLAIN, WHT)
                for q in (1.24, 2.0, 2.85, 3.62): m.box(c, zf + .165, 1.0, .06, q, q + .06, PLAIN, WHT)
                m.box(c, zf + .16, 1.5, .3, 1.02, 1.12, STONE, shade(FA, 1.15))
                for e_, f_ in ((a, c - .66), (c + .66, b)): slab(m, e_ + .01, f_ - .01, 1.07, 3.83, zf, .08, var(FA))
            else:
                for y0, y1 in ((.02, 1.65), (1.67, 3.3), (3.32, 4.98)): slab(m, a + .01, b - .01, y0, y1, zf, .08, var(FA))
        q = [(s * W, 0, zf), (s * W, 0, F - 14), (s * W, 5, F - 14), (s * W, 5, zf)]; m.face(q if s > 0 else q[::-1], STONE, shade(FA, .86))
        m.box(s * (sw - .02 + .3), (zf + zt) / 2, .5, zt - zf, 0, 5, STONE, shade(FA, .9), roof=False)
        # terrace: thick floor edge of slabs, a slot of shadow, the parapet band on short posts
        c0, c1 = sw, WT; mid = s * (c0 + c1) / 2; wd = c1 - c0
        m.face([(min(s * c0, s * c1), 4.75, F - 14), (max(s * c0, s * c1), 4.75, F - 14), (max(s * c0, s * c1), 4.75, zt), (min(s * c0, s * c1), 4.75, zt)], PLAIN, 0x8d7864)
        n = 8; w = wd / n
        for i in range(n):
            a = c0 + i * w; b = a + w; a, b = (a, b) if s > 0 else (-b, -a)
            m.face([(a, 4.75, zt - .05), (b, 4.75, zt - .05), (b, Y0, zt - .05), (a, Y0, zt - .05)], PLAIN, 0x5d4a3c); slab(m, a + .012, b - .012, 4.75, Y0 + .02, zt - .05, .1, var(TB))
            slab(m, a, b, Y0 + .3, Y0 + 1.0, zt - .05, .1, var(shade(TB, 1.05), .04)); m.box((a + b) / 2, zt - .16, w, .2, Y0 + .3, Y0 + 1.0, STONE, TB)
            for x in (a + .12, b - .12): m.box(x, zt - .16, .16, .2, Y0, Y0 + .3, STONE, shade(TB, .7), roof=False)
        L = zt - (F - 14)
        for x, k in ((s * (WT - .1), 1),):
            m.box(x, zt - L / 2, .2, L, Y0 + .3, Y0 + 1.0, STONE, shade(TB, .95)); m.box(x, zt - L / 2, .2, L, 4.75, Y0, STONE, shade(TB, .9))
            for i in range(12): m.box(x, zt - 1 - i * 2, .18, .16, Y0, Y0 + .3, STONE, shade(TB, .7), roof=False)
        # planters
        for i in range(6):
            x = s * (7 + i * 1.95)
            with m.at(x, 0, zf + 1.0):
                m.lathe([(.2, 0), (.3, .42), (.34, .46), (.26, .47)], 8, PLAIN, 0xa8573a)
                for k in range(3):
                    a = k * 2.1 + i; g = [0x3f6b2c, 0x4f7d35, 0x5c8a3c][k]
                    with m.at(math.cos(a) * .13, .45, math.sin(a) * .13): m.lathe([(.05, 0), (.24, .14), (.29, .32), (.2, .52 + .08 * k), (0, .7 + .1 * k)], 8, PLAIN, g)
    m.box(0, (zt + F) / 2, 2 * WT - .3, zt - F - .1, Y0 - .1, Y0, PAVING, 0xd8c9b6, sides=False)
    m.face([(-WT, Y0, F - 14), (-WT, Y0, F), (WT, Y0, F), (WT, Y0, F - 14)], CONCRETE, 0xcbbba6)


def stairs(m):
    n = 36; z0, z1 = 16.2, 32.3; w0, w1 = 5.0, 8.2; W = lambda t: w0 + (w1 - w0) * t; r = (z1 - z0) / n
    for i in range(n):          # i = 0 at the top
        a, b = i / n, (i + 1) / n; y = Y0 * (1 - a); y_ = Y0 * (1 - b); za, zb = z0 + a * (z1 - z0), z0 + b * (z1 - z0); c = var(GR, .05); wa, wb = W(a), W(b)
        if i: m.face([(-wa, y_, zb), (wa, y_, zb), (wa, y_, za), (-wa, y_, za)], STONE, c) if 0 else None
        m.face([(-wb, y, zb + .03), (wb, y, zb + .03), (wa, y, za), (-wa, y, za)], STONE, c)
        m.face([(-wb, y - .045, zb + .03), (wb, y - .045, zb + .03), (wb, y, zb + .03), (-wb, y, zb + .03)], STONE, shade(c, 1.1))
        m.face([(-wb, y_, zb), (wb, y_, zb), (wb, y - .045, zb), (-wb, y - .045, zb)], STONE, shade(c, .7))
    for s in (-1, 1):
        A, B = (s * W(0), z0), (s * W(1), z1); o = s * .55
        # wall under the stairs, pale kerb, then the granite rail in three lengths on dark fins
        P = [(A[0] + o, 0, A[1]), (B[0] + o, 0, B[1]), (B[0] + o, .3, B[1]), (A[0] + o, Y0 + .3, A[1])]; m.face(P[::-1] if s > 0 else P, STONE, shade(FA, .95))
        Q = [(A[0], Y0 + .3, A[1]), (B[0], .3, B[1]), (B[0] + o, .3, B[1]), (A[0] + o, Y0 + .3, A[1])]; m.face(Q if s > 0 else Q[::-1], STONE, 0xe6e0d0)
        Q = [(A[0], Y0 - .2, A[1]), (B[0], -.2, B[1]), (B[0], .3, B[1]), (A[0], Y0 + .3, A[1])]; m.face(Q if s < 0 else Q[::-1], STONE, 0xd8d2c0)
        m.face([(min(B[0], B[0] + o), 0, B[1]), (max(B[0], B[0] + o), 0, B[1]), (max(B[0], B[0] + o), .3, B[1]), (min(B[0], B[0] + o), .3, B[1])], STONE, 0xd8d2c0)
        at = lambda t, h: (A[0] + (B[0] - A[0]) * t + o / 2, Y0 * (1 - t) + .3 + h, A[1] + (B[1] - A[1]) * t)
        T = [0, .335, .665, 1]
        for k in range(3):
            t0, t1 = T[k], T[k + 1]; f = .055; p0 = at(t0, 0); lift = .95
            a = (at(t0, 0)[0], at(t0 + f, lift)[1], at(t0, 0)[2]); b = at(t0 + f, lift); c = at(t1, lift)
            bar(m, a, b, .62, .2, 0xd9d3c6, STONE); bar(m, b, c, .62, .2, 0xe1dbcd, STONE)
            for j in range(5):
                t = t0 + (t1 - t0) * (j + .5) / 5; q = at(t, 0); h = lift + (0 if t > t0 + f else -(t0 + f - t) * Y0)
                m.box(q[0], q[2], .42, .22, q[1] - .1, q[1] + h + .06, STONE, 0x6b6257, roof=False)
        m.solid([(A[0], A[1]), (B[0], B[1]), (B[0] + o * 1.6, B[1]), (A[0] + o * 1.6, A[1])])
    for i in range(5):      # chain on steel posts at the foot
        x = -8 + i * 4
        with m.at(x, 0, z1 + 1.1): m.lathe([(.12, 0), (.055, .05), (.05, .92), (.08, .95), (.085, 1.02), (0, 1.1)], 8, PLAIN, 0xc9ccd0, .8)
        if i < 4:
            q = [(x + j * .8, .88 - .28 * (1 - ((j - 2.5) / 2.5) ** 2), z1 + 1.1) for j in range(6)]
            for a, b in zip(q, q[1:]): bar(m, a, b, .035, .035, 0x8a8e93, PLAIN, .6)


def tower(m):
    zc = F - 9.5; yb, yt = Y0 + 7.5, Y0 + 23.0; N = 14
    w = lambda t: 1.32 + 3.9 * (1 - t) ** 3.2; d = lambda t: 1.1 + 4.6 * (1 - t) ** 3.0
    for i in range(N):
        a, b = (i / N) ** 1.25, ((i + 1) / N) ** 1.25; y0, y1 = yb + (yt - yb) * a, yb + (yt - yb) * b; w0, w1, d0, d1 = w(a), w(b), d(a), d(b); c = var(TB, .05)
        for s in (-1, 1):
            # front and back in two halves with a raised rib down each edge
            q = [(-w0, y0, zc + s * d0), (w0, y0, zc + s * d0), (w1, y1, zc + s * d1), (-w1, y1, zc + s * d1)]; m.face(q if s > 0 else q[::-1], STONE, c)
            q = [(s * w0, y0, zc + d0), (s * w0, y0, zc - d0), (s * w1, y1, zc - d1), (s * w1, y1, zc + d1)]; m.face(q if s > 0 else q[::-1], STONE, shade(c, .86))
            for e in (-1, 1):
                E = .2; x0, x1 = e * w0, e * w1; X0, X1 = x0 - e * E, x1 - e * E; Z0, Z1 = zc + s * (d0 + .08), zc + s * (d1 + .08); l0, l1, r0, r1 = min(x0, X0), min(x1, X1), max(x0, X0), max(x1, X1)
                q = [(l0, y0, Z0), (r0, y0, Z0), (r1, y1, Z1), (l1, y1, Z1)]; m.face(q if s > 0 else q[::-1], STONE, shade(c, 1.06))
                q = [(X0, y0, Z0 - s * .08), (X0, y0, Z0), (X1, y1, Z1), (X1, y1, Z1 - s * .08)]; m.face(q if (e < 0) == (s > 0) else q[::-1], STONE, shade(c, .75))
        m.box(0, zc + d0 + .03, 2 * w0 - .5, .1, y0, y0 + .05, PLAIN, 0x6b5545, roof=False)
        if i > 3:       # two rows of cast motifs
            for r in range(2):
                y = y0 + (y1 - y0) * (.25 + .5 * r); u = (y - y0) / (y1 - y0); ww, dd = w0 + (w1 - w0) * u, d0 + (d1 - d0) * u
                for s in (-1, 1):
                    x = s * ww * .48; z = zc + dd
                    for a_, b_ in ((.34, .1), (.1, .34)): m.box(x, z + .05, a_, .12, y - b_ / 2, y + b_ / 2, STONE, shade(TB, .72))
    m.box(0, zc, 2.9, 2.5, yt, yt + .22, STONE, shade(TB, 1.1))
    y = yt + .22; s = 0xe9edf0
    m.box(0, zc, .7, .7, y, y + .25, STONE, TB); m.box(0, zc, .26, .26, y + .25, y + 4.1, PLAIN, s, .7); m.box(0, zc, 2.3, .26, y + 2.55, y + 2.81, PLAIN, s, .7); m.box(0, zc, .3, .06, y + 2.5, y + 2.86, PLAIN, 0xffffff, .7)
    return zc, yt, y + 4.1


def nave(m, zc):
    """behind the wall: side walls narrowing to the altar end, tall coloured glass, and a tent roof that sweeps up into the tower"""
    H = [(-13.6, F - 1.7), (-14.6, -6), (-12.6, -20), (-7.5, -31), (-3, -36), (3, -36), (7.5, -31), (12.6, -20), (14.6, -6), (13.6, F - 1.7)]
    hy = lambda z: Y0 + 8.2 + (z - F) * .045
    for (x0, z0), (x1, z1) in zip(H, H[1:]):
        L = math.dist((x0, z0), (x1, z1)); n = max(1, round(L / 2.4))
        for i in range(n):
            a = (x0 + (x1 - x0) * i / n, z0 + (z1 - z0) * i / n); b = (x0 + (x1 - x0) * (i + 1) / n, z0 + (z1 - z0) * (i + 1) / n)
            m.face([(a[0], 0, a[1]), (b[0], 0, b[1]), (b[0], hy(b[1]), b[1]), (a[0], hy(a[1]), a[1])], STONE, var(FA, .05))
            t = math.degrees(math.atan2(-(b[1] - a[1]), b[0] - a[0]))
            with m.at((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2, turn=t):
                w = L / n; y1 = hy(b[1]) - .9
                m.box(-w / 2, .12, .34, .5, 0, y1 + .9, STONE, shade(FA, 1.08), roof=False)
                if L > 6:
                    for k in range(7):
                        q0, q1 = Y0 + 1.28 + (y1 - Y0 - 1.4) * k / 7, Y0 + 1.28 + (y1 - Y0 - 1.4) * (k + 1) / 7
                        for e in (-1, 1): m.face([(e * .24 - .24, q0, .1), (e * .24 + .24, q0, .1), (e * .24 + .24, q1, .1), (e * .24 - .24, q1, .1)], PLAIN, [0x2f66c4, 0xd2342f, 0xf0b63a, 0x2f9a5a, 0x7b3fb0][(k + (e > 0) * 2 + i) % 5], .95)
                    for e in (-.54, .54): m.box(e, .1, .12, .3, Y0 + 1.1, y1, STONE, shade(FA, 1.12))
                    m.box(0, .12, 1.3, .34, Y0 + 1.1, Y0 + 1.25, STONE, shade(FA, 1.15)); m.box(0, .12, 1.3, .34, y1 - .1, y1 + .06, STONE, shade(FA, 1.15))
                    for y in (1.2, 3.1):
                        m.box(0, .04, 1.3, .16, y, y + 1.3, PLAIN, WHT); m.face([(-.56, y + .1, .125), (.56, y + .1, .125), (.56, y + 1.2, .125), (-.56, y + 1.2, .125)], PLAIN, 0xffdc9a, .9)
                        m.box(0, .13, .06, .06, y + .1, y + 1.2, PLAIN, WHT); m.box(0, .13, 1.12, .06, y + .62, y + .68, PLAIN, WHT)
    T = [(-5.2, zc + 5.7), (-5.6, zc + 2), (-5.4, zc - 1), (-5.2, zc - 3.5), (-3, zc - 5.7), (3, zc - 5.7), (5.2, zc - 3.5), (5.4, zc - 1), (5.6, zc + 2), (5.2, zc + 5.7)]
    yT = Y0 + 9.0; K = 5
    ring = lambda k: [(h[0] + (t[0] - h[0]) * k / K, hy(h[1]) - .1 + (yT - hy(h[1]) + .1) * (k / K) ** 1.8, h[1] + (t[1] - h[1]) * k / K) for h, t in zip(H, T)]
    for k in range(K):
        A, B = ring(k), ring(k + 1)
        for i in range(len(H) - 1): m.face([A[i], A[i + 1], B[i + 1], B[i]], CONCRETE, var(0xb7a48f, .05))
        m.face([(A[-1]), (A[0]), (B[0]), (B[-1])], CONCRETE, 0xb7a48f)
    m.solid([(-14.6, 14.1), (14.6, 14.1), (14.6, -6), (12.6, -20), (3, -36), (-3, -36), (-12.6, -20), (-14.6, -6)])
    for s in (-1, 1): m.solid([(s * 5.3, 14.2), (s * 17.9, 14.2), (s * 17.9, F - 14), (s * 5.3, F - 14)])


def sculpt(Sh, folds, lo, hi, st=.0062, tris=9000):
    """shapes -> thinned mesh with smooth normals"""
    import importlib.util as iu
    sp = iu.spec_from_file_location('sculpt', os.path.join(HERE, '..', 'assets', 'christmas', 'kit.py')); sc = iu.module_from_spec(sp); sp.loader.exec_module(sc)
    from skimage.measure import marching_cubes; import fast_simplification
    Sh = np.array([list(s)[:20] + [0] * (20 - len(s)) for s in Sh], float); f = lambda P: sc._sdf(P, Sh) - folds(P)
    lo, hi = np.array(lo), np.array(hi); G = [np.arange(l, h, st) for l, h in zip(lo, hi)]; X = np.stack(np.meshgrid(*G, indexing='ij'), -1); D = f(X.reshape(-1, 3).astype(np.float64)).reshape(X.shape[:3])
    v, t, _, _ = marching_cubes(D, 0, spacing=(st,) * 3); v = v + lo; v, t = fast_simplification.simplify(v.astype(np.float32), t.astype(np.int64), target_count=tris); v = v.astype(np.float64)
    e = 1e-3; g = np.stack([f(v + e * np.eye(3)[k]) - f(v - e * np.eye(3)[k]) for k in range(3)], 1); g /= np.linalg.norm(g, axis=1, keepdims=True) + 1e-9
    fl = np.einsum('ij,ij->i', np.cross(v[t[:, 1]] - v[t[:, 0]], v[t[:, 2]] - v[t[:, 0]]), g[t].sum(1)) < 0; t[fl] = t[fl][:, ::-1]
    return v, t, g


C = lambda a, b, r0, r1, k=.03: [0, 0, k, *a, *b, r0, r1] + [0] * 9
E = lambda c, r, k=.02, op=0: [1, op, k, *c, *r, 1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0]


def statue(m, x, y, z, S):
    """Christ with open arms on the blue globe"""
    # figure 1.0 high: feet at 0, crown of the head at 1.0
    Sh = [C((0, .06, 0), (0, .50, .0), .135, .098, .02), C((0, .50, 0), (0, .76, .0), .100, .112, .05), C((-.10, .775, 0), (.10, .775, 0), .052, .052, .05),
          C((0, .80, 0), (0, .87, .01), .040, .036, .02), E((0, .925, .015), (.050, .066, .056), .012), E((0, .945, -.012), (.060, .064, .060), .015),
          C((-.050, .93, -.02), (-.062, .82, -.012), .026, .020, .02), C((.050, .93, -.02), (.062, .82, -.012), .026, .020, .02), C((0, .93, -.045), (0, .81, -.045), .045, .035, .02),
          C((0, .885, .050), (0, .855, .046), .022, .010, .012), E((0, .925, .072), (.009, .018, .012), .006), E((0, .943, .060), (.036, .007, .012), .008),
          E((-.020, .933, .070), (.011, .007, .010), .006, 1), E((.020, .933, .070), (.011, .007, .010), .006, 1), E((0, .899, .066), (.014, .005, .010), .005, 1),
          C((-.12, .775, .0), (-.235, .735, .05), .050, .044, .03), C((-.235, .735, .05), (-.36, .80, .09), .046, .052, .02), C((.12, .775, 0), (.235, .735, .05), .050, .044, .03), C((.235, .735, .05), (.36, .80, .09), .046, .052, .02),
          C((-.36, .80, .09), (-.405, .835, .10), .020, .018, .008), C((.36, .80, .09), (.405, .835, .10), .020, .018, .008), E((-.425, .862, .102), (.020, .034, .012), .008), E((.425, .862, .102), (.020, .034, .012), .008),
          C((-.408, .85, .108), (-.398, .882, .112), .008, .006, .004), C((.408, .85, .108), (.398, .882, .112), .008, .006, .004),
          C((-.30, .74, .07), (-.29, .64, .055), .042, .018, .03), C((.28, .74, .06), (.30, .52, .05), .046, .026, .03), C((.30, .52, .05), (.27, .33, .03), .034, .012, .03), C((.22, .72, .05), (.13, .45, .06), .045, .05, .05), C((-.09, .80, .06), (.13, .47, .085), .032, .04, .03),
          C((-.045, .035, .075), (-.045, .025, .125), .030, .022, .015), C((.045, .035, .075), (.045, .025, .125), .030, .022, .015)]
    def folds(P):
        d = 0; a = np.arctan2(P[:, 0], P[:, 2] + .02); yy = P[:, 1]
        low = np.clip((.62 - yy) / .35, 0, 1) * np.clip((yy - .03) / .05, 0, 1)
        d = d + low * (.010 * np.sin(a * 11 + yy * 5) + .006 * np.sin(a * 23 - yy * 9 + 1)) * (np.abs(P[:, 0]) < .2)
        ch = np.clip((yy - .55) / .08, 0, 1) * np.clip((.80 - yy) / .04, 0, 1)
        d = d + ch * .004 * np.sin((yy * 1.5 + np.abs(P[:, 0])) * 95)
        hr = np.clip((yy - .82) / .03, 0, 1) * np.clip((.02 - P[:, 2]) / .02, 0, 1)
        return d + hr * .0025 * np.sin(a * 34 + yy * 30)
    v, t, g = sculpt(Sh, folds, [-.48, -.03, -.17], [.48, 1.04, .19])
    with m.at(x, y, z, s=S):
        for q in t:
            sh_ = float(np.mean(g[q][:, 1])); m.face([tuple(v[i]) for i in q], PLAIN, 0xf6f4ee if sh_ > -.35 else 0xdcd9d2, .12, n=[tuple(g[i]) for i in q])
        # halo: ring and rays
        n = 28
        for i in range(n):
            a, b = TAU * i / n, TAU * (i + 1) / n
            for r0, r1 in ((.122, .134),):
                q = [(math.sin(a) * r0, .945 + math.cos(a) * r0, -.03), (math.sin(a) * r1, .945 + math.cos(a) * r1, -.03), (math.sin(b) * r1, .945 + math.cos(b) * r1, -.03), (math.sin(b) * r0, .945 + math.cos(b) * r0, -.03)]
                m.face(q[::-1], PLAIN, 0xf2efe6, .3); m.face(q, PLAIN, 0xf2efe6, .3)
            if i % 2 == 0:
                w = .05; q = [(math.sin(a - w) * .075, .945 + math.cos(a - w) * .075, -.028), (math.sin(a) * .122, .945 + math.cos(a) * .122, -.028), (math.sin(a + w) * .075, .945 + math.cos(a + w) * .075, -.028)]; m.face(q[::-1], PLAIN, 0xf2efe6, .3); m.face(q, PLAIN, 0xf2efe6, .3)
    # the globe: blue sea with raised pale waves and land
    r = .185 * S
    with m.at(x, y - r * .92, z + .02 * S):
        A, B = 36, 22
        def pt(i, j):
            a, b = TAU * i / A, math.pi * j / B; w = math.sin(3 * a + 5 * b) + math.sin(5 * a - 3 * b + 1.3); k = r * (1 + (.035 if w > .75 else 0)); return (math.sin(a) * math.sin(b) * k, -math.cos(b) * k, math.cos(a) * math.sin(b) * k), w
        for i in range(A):
            for j in range(B):
                P = [pt(i, j), pt(i + 1, j), pt(i + 1, j + 1), pt(i, j + 1)]; w = sum(p[1] for p in P) / 4; c = 0xe4f1f7 if w > .75 else 0x2a86c6 if w > -.3 else 0x4aa7dc; Q = [p[0] for p in P]; nn = [tuple(u / r for u in q) for q in Q]
                Q_ = Q if 0 < j < B - 1 else [Q[0], Q[2], Q[3]] if j == 0 else [Q[0], Q[1], Q[2]]; N_ = nn if 0 < j < B - 1 else [nn[0], nn[2], nn[3]] if j == 0 else [nn[0], nn[1], nn[2]]
                m.face(Q_, PLAIN, c, .25, n=N_)
    m.box(x, (z + F) / 2 - .2, .5, abs(z - F) + .3, y - r * 1.2, y - r * .7, PLAIN, 0x77604c)


def build(path=None):
    m = Model(); wall(m); porch(m); podium(m); stairs(m); zc, yt, yc = tower(m); nave(m, zc); t = m.tris(); statue(m, 0, Y0 + 5.55, F + .95, 4.55)
    n = m.save(path or os.path.join(HERE, '..', '..', 'data', 'lm_cathedral.json'), 1262, 300, math.atan2(-.515, .857)); print('tris', t, m.tris(), 'points', n, 'tower', zc, yt, yc)
    return m


if __name__ == '__main__':
    build()
