"""Hazratganj, next to Ricky's street: the gate of Imambara Sibtainabad, the white arch with Gandhi ji's statue at the
crossing, and the mouth of the metro tunnel at the west end. x = right, y = up, z = front, metres."""
import math

from hazratganj import frame
from kit import BRICK, CONCRETE, PLAIN, PLASTER, STONE, Model, limb, shade


def spot(t, side, back=0.):
    """x, z, heading of something in the row of houses: t metres from the crossing, back = metres behind the fronts."""
    o, a, b = frame(t, side)
    return round(float(o[0] + b[0] * back), 2), round(float(o[1] + b[1] * back), 2), math.atan2(-b[0], -b[1])


GATE = spot(621.5, -1, 3.2)
MOUTH, T_LEN = 750, 97          # the tunnel begins here, metres from the crossing; the walls run on to 847
_o, _a, _b = frame(MOUTH + T_LEN / 2, 1)
_c = _o - _b * 18.1
RAMP = (round(float(_c[0]), 2), round(float(_c[1]), 2), math.atan2(_a[1], -_a[0]))        # x of the model points back to the crossing
BAPU = (1577.0, 789.0, math.atan2(1612 - 1577, 698 - 789))


def sibtain():
    """Tall pointed Awadhi arch between two storeys of small arches, fish over the arch, kiosks on the corners."""
    m = Model(); T, C, R = 0xeadfc6, 0xfaf3e2, 0xc98f80; W, D, H, O = 14.6, 6.4, 13.2, 6.2
    for s in (-1, 1):
        x, w = s * (O / 2 + (W - O) / 4), (W - O) / 2
        m.box(x, 0, w, D, 0, H, PLASTER, T, solid=True)
        for y0, y1, n in ((.4, 5.2, 1), (5.8, 9.2, 2), (9.6, 12.6, 2)): m.arcade(x - w / 2, x + w / 2, D / 2 + .04, y0, y1, n, PLASTER, T, 'cusp', .56, .78, .5, rim=C)
        for a in (-w / 2 + .25, w / 2 - .25): m.box(x + a, D / 2 + .55, .5, .3, 0, H, PLASTER, C)
        for y in (5.3, 9.3): m.box(x, D / 2 + .6, w, .4, y, y + .3, PLASTER, R)
    A = m.arch(O, 5.4, 4.4, kind='point', seg=18)
    for z, f in ((D / 2 + .5, 1), (-D / 2, -1)):
        for (a, b), (c, d) in zip(A[1:-1], A[2:-1]): q = [(a, b, z), (c, d, z), (c, H, z), (a, H, z)]; m.face(q if f > 0 else q[::-1], PLASTER, T)
    z = D / 2 + .62
    for k, (r, tint) in enumerate(((1.0, C), (1.14, R), (1.24, C))):
        B = m.arch(O * r, 5.4 * r, 4.4 * r, kind='cusp' if k == 0 else 'point', seg=18); E = m.arch(O * (r + .09), 5.4 * (r + .05), 4.4 * (r + .09), kind='point', seg=len(B) - 3)
        for i in range(min(len(B), len(E)) - 1): m.face([(*B[i], z + k * .02), (*B[i + 1], z + k * .02), (*E[i + 1], z + k * .02), (*E[i], z + k * .02)], PLAIN, tint)
    for (a, b), (c, d) in zip(A, A[1:]): m.face([(a, b, -D / 2), (c, d, -D / 2), (c, d, D / 2 + .5), (a, b, D / 2 + .5)], PLASTER, shade(T, .72))
    m.box(0, 0, O + .2, D, H - .05, H, PLASTER, T); m.fish(-1.9, z, 11.3, .8, 1, R); m.fish(1.9, z, 11.3, .8, -1, R)
    m.cornice(W, D + 1, H, .5, .5, PLASTER, C); m.kangura(-W / 2, W / 2, D / 2 + .5, H + .5, 1.0, 1.0, C)
    for s in (-1, 1): m.chhatri(s * (W / 2 - 1.2), D / 2 - 1.2, H + .5, 1.15, 8, C)
    m.box(0, D / 2 + .55, O * .8, .16, H - 1.15, H - .25, PLAIN, 0x1c1a18, .3); m.text('इमामबाड़ा सिब्तैनाबाद', 0, D / 2 + .65, H - .98, .48, 0xf4f0e4, .05, font='Arial Unicode MS', gloss=.95)
    return m


def bapu():
    """White arch with stepped top, a bronze figure walking with a staff in front of a blue-white glow."""
    m = Model(); W, S = 0xf6f3ec, 0xe7e2d6; O = 4.2
    for i, (w, d) in enumerate(((13, 9), (11.6, 7.6), (10.2, 6.2))): m.box(0, 0, w, d, i * .3, (i + 1) * .3, STONE, S, solid=i == 1)
    for s in (-1, 1):
        x = s * (O / 2 + .95); m.box(x, -.3, 1.9, 2.6, .9, 8.4, PLAIN, W); m.box(x, -.3, 2.3, 3.0, .9, 1.5, PLAIN, S); m.box(x, -.3, 2.2, 2.9, 6.2, 6.5, PLAIN, S)
        m.box(s * (O / 2 + 2.5), -.4, 1.2, 1.8, .9, 6.6, PLAIN, W)
    A = m.arch(O, 4.6, 2.1, kind='round', seg=16)
    for z, f in ((1.0, 1), (-1.6, -1)):
        for (a, b), (c, d) in zip(A[1:-1], A[2:-1]): q = [(a, b + .9, z), (c, d + .9, z), (c, 8.4, z), (a, 8.4, z)]; m.face(q if f > 0 else q[::-1], PLAIN, W)
    for (a, b), (c, d) in zip(A, A[1:]): m.face([(a, b + .9, -1.6), (c, d + .9, -1.6), (c, d + .9, 1), (a, b + .9, 1)], PLAIN, 0xdfe8f4, .93)
    m.box(0, -.3, O + 4.2, 3.0, 8.4, 9.0, PLAIN, S); m.box(0, -.3, O + 1.6, 2.6, 9.0, 9.9, PLAIN, W); m.box(0, -.3, O - .4, 2.2, 9.9, 10.5, PLAIN, W)
    m.box(0, -1.2, O, .12, .9, 7.4, PLAIN, 0xcfdcec, .93)
    m.box(0, -.1, 1.5, 1.5, .9, 2.7, STONE, 0xb9aa94); B = 0x4a3b2c
    with m.at(0, 2.7, -.1):
        limb(m, (-.16, 0, .22), (-.1, 1.0, 0), .1, .15, B); limb(m, (.16, 0, -.2), (.1, 1.0, 0), .1, .15, B)
        m.lathe([(.34, .75), (.36, 1.1), (.3, 1.5), (.36, 1.95), (.3, 2.15), (.1, 2.3)], 12, PLAIN, B, .3); m.lathe([(.05, 2.28), (.17, 2.38), (.2, 2.55), (.16, 2.72), (0, 2.8)], 10, PLAIN, B, .3)
        limb(m, (.34, 2.05, 0), (.5, 1.5, .3), .09, .07, B); limb(m, (.55, -.05, .42), (.5, 1.75, .32), .035, .035, B); limb(m, (-.34, 2.05, 0), (-.42, 1.45, .1), .09, .07, B)
    for s in (-1, 1): m.box(s * 5.6, 2.9, .5, .5, .9, 1.6, PLAIN, 0x2a2c30); m.box(s * 5.6, 2.7, .7, .3, 1.6, 2.0, PLAIN, 0xf0f4ff, .95)
    return m


def ramp():
    """Where the metro goes underground, in the middle of the road: tunnel mouth, both side walls with posts bent inwards and a
    net of bars, a hedge and a black and white kerb at their feet. x along the road (towards the crossing), the track comes from -x."""
    m = Model(); X0, X1, P = -T_LEN / 2, T_LEN / 2, 14; W = 5.15; G = 0xcabfa8
    for s in (1, -1):
        with m.at(turn=0 if s > 0 else 180):
            a, b = (X0, X1 - P) if s > 0 else (-X1 + P, -X0); c, L = (a + b) / 2, b - a
            m.box(c, W, L, .3, 0, 2.7, CONCRETE, 0xd9cdb8); m.box(c, W, L, .5, 2.7, 2.88, PLASTER, 0xcfa294); m.box(c, W + .5, L, .6, .2, .95, 25, 0x7fa85a)
            k = round(L / 1.6)
            for i in range(k): m.box(a + (i + .5) * L / k, W + .95, L / k, .22, 0, .42, PLAIN, 0x1c1c1c if i % 2 else 0xf2f0ea)
            n = round(L / 3.4)
            for i in range(n + 1):
                x = a + i * L / n; m.box(x, W, .3, .3, 2.88, 5.0, CONCRETE, G); limb(m, (x, 4.95, W), (x, 5.9, W - .9), .12, .08, G, 4)
            for y in (3.3, 3.8, 4.3, 4.8): m.box(c, W, L, .03, y, y + .04, PLAIN, 0x4a5148)
            for z, y in ((W - .3, 5.25), (W - .6, 5.58), (W - .9, 5.9)): m.box(c, z, L, .03, y, y + .04, PLAIN, 0x4a5148)
    # the tunnel mouth
    c = X1 - P / 2; m.box(c, 0, P, 2 * W + .9, 0, 5.6, CONCRETE, 0xe3dfd4, top=(25, 0x7fa85a)); m.box(c, 0, P + .4, 2 * W + 1.3, 5.6, 6.3, PLASTER, 0xb5472f, roof=False); m.box(c, 0, P, 2 * W + .9, 6.0, 6.02, 25, 0x6f9a4e)
    with m.at(X1 - P, 0, 0, turn=-90):
        m.face([(-4.3, 0, .06), (4.3, 0, .06), (4.3, 4.7, .06), (-4.3, 4.7, .06)], PLAIN, 0x0c0c0e)
        for s in (-1, 1): m.box(s * 4.6, .1, .7, .5, 0, 5.2, CONCRETE, 0xf2eee2); m.box(s * 3.9, .12, .1, .1, 3.7, 3.9, PLAIN, 0x5fe08a, .95)
        m.box(0, .1, 9.9, .5, 4.7, 5.5, CONCRETE, 0xf2eee2); m.text('LUCKNOW METRO', 0, .38, 5.75, .42, 0xffffff, .05, gloss=.95)
    with m.at(X1, 0, 0, turn=90):
        m.box(0, .1, 8, .12, 2.0, 4.4, PLAIN, 0x8f3322, .3); m.text('हज़रतगंज मेट्रो', 0, .2, 3.3, .7, 0xffffff, .05, font='Arial Unicode MS', gloss=.95); m.text('HAZRATGANJ', 0, .2, 2.35, .55, 0xffd36b, .05, gloss=.95)
        for i in range(8): m.box(-5.2 + i * 1.49, .55, 1.49, .22, 0, .42, PLAIN, 0x1c1c1c if i % 2 else 0xf2f0ea)
    m.solid([(X0, -W - .9), (X1 + .5, -W - .9), (X1 + .5, W + .9), (X0, W + .9)])
    return m
