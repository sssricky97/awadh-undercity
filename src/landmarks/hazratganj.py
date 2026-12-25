# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""Hazratganj in its real order: moves the buildings of Ricky's street models onto their real plots.

    uv run src/landmarks/hazratganj.py [git revision with the first models]      then  cd tools/lm-pack && node pack.mjs hza hzb hzc hzd hzw

Ricky's buildings (src/blender/hz.py) stay as they are drawn; each is cut out of lm_hza..d.json by its plot and set
down again on the plot it has in the city: side and metres from the crossing are from the building outlines, shops
and lanes in OpenStreetMap, the order from a drive through the street. NEW below is the whole plan.
The long arched building goes into its own file (lm_hzw), because the game washes it in coloured light after dark.
t = metres from the flag mast crossing to the north-west, side 1 = north-east, -1 = south-west.
"""
import base64, json, math, os, subprocess, sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..', '..'); DATA = os.path.join(ROOT, 'data')
REV = sys.argv[1] if len(sys.argv) > 1 else 'd5322e5'
LINE = [(1590, 669.5), (1560, 648.2), (1511, 610.2), (1468, 577.5), (1364, 500.5), (1256, 415.9), (1246, 407.5), (1181, 349.7), (1156, 330.2), (1077, 265.2), (1011, 215.5), (913, 146.5)]
S = [0]
for a, b in zip(LINE, LINE[1:]):
    S.append(S[-1] + math.dist(a, b))
R0 = 18.1       # fronts of the houses, metres from the middle of the road
# his order: file, side -> start, (width, name), gaps, '@' = jump to
OLD = {('hza', 1): (14, [(46, 'letters'), 2, (24, 'bal1'), (20, 'pink'), (18, 'win2'), 12, (26, 'high'), (22, 'arch1'), (20, 'adlaxo'), (12, 'icecream')]),
       ('hza', -1): (14, [(26, 'showroom'), 1, (24, 'cinema'), (18, 'black1'), '@99.5', (20, 'adlaxo2'), (20, 'bal2'), (24, 'arch2'), (16, 'black2'), (19, 'win1')]),
       ('hzb', 1): (220, [(44, 'parking'), (12, 'bal3'), '@292', (44, 'kothi'), (18, 'bal4'), (48, 'hotel'), (16, 'arch3')]),
       ('hzb', -1): (202, [(24, 'bal5'), (36, 'clock'), (13, 'golddoor'), (20, 'arch4'), 4, (22, 'cafe'), 10.5, (30, 'office'), (18, 'black3'), (20, 'arch5'), (24, 'win3')]),
       ('hzc', 1): (418, ['@440', (56, 'garden1'), (55, 'garden2'), '@563', (20, 'pink2'), (24, 'bal6'), (22, 'win4'), (24, 'arch6')]),
       ('hzc', -1): (428, [(30, 'metro'), 5, (46, 'goldrow'), (11, 'arch7'), '@530', (30, 'khadi'), (11, 'goldgate'), (24, 'arch8'), (18, 'win5'), (22, 'bal7')]),
       ('hzd', 1): (662, [(26, 'arch9'), (24, 'high2'), (20, 'bal8'), (24, 'arch10'), (40, 'garden3'), (22, 'win6'), (24, 'arch11')]),
       ('hzd', -1): (638, [(24, 'arch12'), (18, 'black4'), (24, 'bal9'), (24, 'arch13'), '@749', (24, 'arch14'), (20, 'win7'), (24, 'garden4'), (24, 'bal10')])}
# the real plan: name, start, width there
NEW = {-1: [('arch2', 9, 24), ('win1', 33.3, 19.4), ('clock', 53, 36.4), ('goldgate', 90, 11), ('goldrow', 101.4, 36), ('black1', 137.6, 18), ('arch7', 155.9, 13.6), ('arch3', 170, 16.4),
            ('arch1', 199, 26), ('hotel', 227, 42), ('kothi', 271, 87), ('garden2', 361, 35), ('black4', 398, 18), ('office', 447, 28), ('bal5', 475.4, 26), ('golddoor', 502, 13),
            ('khadi', 540, 30), ('arch5', 570.3, 20), ('win3', 590.6, 23), ('GATE', 614, 15), ('arch8', 629.3, 24), ('win5', 653.6, 18), ('bal9', 671.9, 24), ('arch13', 696.2, 24), ('arch12', 720.5, 11), ('arch14', 752, 24), ('win7', 776.4, 20), ('bal10', 797, 24)],
       1: [('adlaxo2', 11, 20), ('letters', 33, 46), ('bal1', 80, 26), ('high', 108, 26), ('icecream', 134.4, 14), ('cinema', 161, 24), ('parking', 197, 44), ('bal4', 249, 17), ('bal3', 266.3, 12), ('cafe', 290, 23), ('black2', 313.4, 16),
           ('adlaxo', 329.7, 19), ('pink', 349, 20), ('win2', 369.3, 18), ('showroom', 388, 21), ('metro', 447, 30), ('garden1', 480, 38), ('bal6', 521, 25), ('pink2', 563, 20), ('win4', 583.3, 22), ('arch6', 605.6, 24),
           ('arch9', 662, 26), ('high2', 688.3, 24), ('bal8', 712.6, 20), ('arch10', 744, 24), ('garden3', 769, 40), ('arch11', 819.8, 24)]}


def frame(t, side):
    """Where a front stands: point, and the unit vectors along the street and away from it, seen from the front."""
    k = 0
    while k < len(LINE) - 2 and t > S[k + 1]:
        k += 1
    (ax, az), (bx, bz) = LINE[k], LINE[k + 1]
    L = S[k + 1] - S[k]; dx, dz = (bx - ax) / L, (bz - az) / L; e = t - S[k]; o = side * R0
    return np.array([ax + dx * e - dz * o, az + dz * e + dx * o]), np.array([dx, dz]), np.array([-dz * side, dx * side])


def load(k):
    e = json.loads(subprocess.run(['git', 'show', f'{REV}:data/lm_{k}.json'], cwd=ROOT, capture_output=True, check=True).stdout)
    g = lambda q, t, w: np.frombuffer(base64.b64decode(e[q]), t).reshape(-1, w)
    n = e['n']
    return dict(e=e, P=g('p', '<i2', 3) / e['q'] + np.array([e['x'], 0, e['z']]), N=g('N', 'i1', 3).astype(float), u=g('u', '<i2', 2), c=g('c', 'u1', 4), l=g('l', 'u1', 1), I=g('i', '<u4' if n > 65535 else '<u2', 3).astype(np.int64))


def main():
    D = {k: load(k) for k in ('hza', 'hzb', 'hzc', 'hzd')}
    taken = {k: np.zeros(len(D[k]['I']), bool) for k in D}
    sol_taken = {k: set() for k in D}
    piece = {}
    for (k, side), (t, L) in OLD.items():
        d = D[k]; C = d['P'][d['I']].mean(1); top = d['P'][d['I']][:, :, 1].max(1)
        for e in L:
            if isinstance(e, (int, float)):
                t += e; continue
            if isinstance(e, str):
                t = float(e[1:]); continue
            w, name = e
            o, a, b = frame(t + w / 2, side)
            r = C[:, [0, 2]] - o; x, y = r @ a, r @ b
            deep = 46 if name == 'parking' else 34
            m = (np.abs(x) < w / 2 + .25) & (y > -.55) & (y < deep) & ((top > .26) | (y > .5)) | (np.abs(x) < w / 2 + .25) & (y > -4.4) & (y <= -.55) & (top > 2.35) & (C[:, 1] > 2.0)
            m &= ~taken[k]; taken[k] |= m
            so = []
            for i, (p, h) in enumerate(d['e']['sol']):
                q = np.array(p).reshape(-1, 2).mean(0) - o
                if i not in sol_taken[k] and abs(q @ a) < w / 2 + .5 and -4.5 < q @ b < deep and (q @ b > -.6 or h > 2):
                    so.append((p, h)); sol_taken[k].add(i)
            piece[name] = dict(k=k, T=np.nonzero(m)[0], w=w, o=o, a=a, b=b, sol=so)
            t += w + .3
    # the metro comes down in the middle of the west end (ganj.py): the kerb and lamps there make room
    for k in ('hzd',):
        d = D[k]; C = d['P'][d['I']].mean(1); o, a, b = frame(799, 1); r = C[:, [0, 2]] - (o - b * R0); m = (np.abs(r @ a) < 51) & (np.abs(r @ b) < 1.6) & (d['P'][d['I']][:, :, 1].max(1) > .06); taken[k] |= m
        for i, (p, h) in enumerate(d['e']['sol']):
            q = np.array(p).reshape(-1, 2).mean(0) - (o - b * R0)
            if abs(q @ a) < 51 and abs(q @ b) < 1.6: sol_taken[k].add(i)
    left = {k: int((~taken[k]).sum()) for k in D}
    print('pieces', len(piece), '| triangles that stay on the street', left)

    out = {k: dict(V=[], I=[], n=0, sol=[]) for k in ('hza', 'hzb', 'hzc', 'hzd', 'hzw')}

    def add(dst, d, T, f=None, fn=None):
        if not len(T):
            return
        I = d['I'][T]; ids, inv = np.unique(I, return_inverse=True); inv = inv.reshape(-1, 3)
        P, N = d['P'][ids].copy(), d['N'][ids].copy()
        if f:
            P, N, flip = f(P, N)
            if flip:
                inv = inv[:, ::-1]
        out[dst]['V'].append((P, N, d['u'][ids], d['c'][ids], d['l'][ids])); out[dst]['I'].append(inv + out[dst]['n']); out[dst]['n'] += len(ids)

    for k in D:       # the street itself, with everything that stands on the pavement
        add(k, D[k], np.nonzero(~taken[k])[0]); out[k]['sol'] += [s for i, s in enumerate(D[k]['e']['sol']) if i not in sol_taken[k]]

    def put(p, side, t, w, dst, cut=None, shift=0., wide=None):
        """Set a piece down with its front at t..t+w. cut = only this part of it (metres from its middle)."""
        d = D[p['k']]; o2, a2, b2 = frame(t + w / 2, side); k = (wide or w) / p['w']
        # going round the other way: the street's direction runs left to right on one side and right to left on the other
        old = np.sign(p['a'] @ np.array([-p['b'][1], p['b'][0]])); new = np.sign(a2 @ np.array([-b2[1], b2[0]])); turn = 1 if old == new else -1

        def f(P, N):
            r = P[:, [0, 2]] - p['o']; x, y = (r @ p['a'] - shift) * k * turn, r @ p['b']; q = o2 + np.outer(x, a2) + np.outer(y, b2)
            n = N[:, [0, 2]]; nx, ny = n @ p['a'] * turn, n @ p['b']; m = np.outer(nx, a2) + np.outer(ny, b2)
            return np.stack([q[:, 0], P[:, 1], q[:, 1]], 1), np.stack([m[:, 0], N[:, 1], m[:, 1]], 1), False
        T = p['T']
        if cut:
            x = (d['P'][d['I'][T]].mean(1)[:, [0, 2]] - p['o']) @ p['a']; T = T[(x > cut[0]) & (x < cut[1])]
        add(dst, d, T, f)
        for q, h in p['sol']:
            Q = np.array(q).reshape(-1, 2) - p['o']; x, y = Q @ p['a'], Q @ p['b']
            if cut and not cut[0] - .6 < x.mean() < cut[1] + .6:
                continue
            if cut:
                x = np.clip(x, *cut)
            G = o2 + np.outer((x - shift) * k * turn, a2) + np.outer(y, b2)
            out[dst]['sol'].append([[round(float(v), 2) for g in G for v in g], h])

    used = set()
    for side, L in NEW.items():
        end = -9
        for name, t, w in L:
            assert t >= end - .05, (name, t, end)
            end = t + w
            if name == 'GATE':
                continue
            p = piece[name]; used.add(name); dst = 'hza' if t + w / 2 < 212 else 'hzb' if t + w / 2 < 418 else 'hzc' if t + w / 2 < 622 else 'hzd'
            if name == 'kothi':       # twice as long as drawn: two more wings of three arches at each end
                b = p['w'] / 11; wing = 3 * b; full = p['w'] + 4 * wing; k = w / full; mid = t + w / 2
                put(p, side, mid - p['w'] * k / 2, p['w'] * k, 'hzw')
                for s in (-1, 1):
                    for i in (0, 1):
                        c = (-p['w'] / 2 + .02, -p['w'] / 2 + wing + .02)
                        cm = mid + s * (p['w'] / 2 + wing * (i + .5)) * k
                        put(p, side, cm - wing * k / 2, wing * k, 'hzw', cut=c, shift=(c[0] + c[1]) / 2, wide=p['w'] * k)
                continue
            assert .72 < w / p['w'] < 1.3 or name in ('garden1', 'garden2', 'arch12'), (name, w / p['w'])
            if name in ('garden1', 'garden2', 'arch12'):
                put(p, side, t, w, dst, cut=(-w / 2, w / 2), wide=p['w'])
            else:
                put(p, side, t, w, dst)
    print('left out:', ', '.join(sorted(set(piece) - used)))

    # nothing solid on a road
    city = json.load(open(os.path.join(DATA, 'city.json'))); seg = []
    for e in city['edges']:
        p = e[6]
        for i in range(0, len(p) - 2, 2):
            if 850 < p[i] < 1720 and 40 < p[i + 1] < 860:
                seg.append((p[i], p[i + 1], p[i + 2], p[i + 3], e[2] / 2, e[0]))
    SG = np.array(seg)
    bad = {}
    centre = dict(hza=(1530, 630), hzb=(1365, 500), hzc=(1190, 360), hzd=(1020, 220), hzw=tuple(np.round(frame(314, -1)[0], 0)))
    b64 = lambda a, t: base64.b64encode(np.asarray(a).astype(t).tobytes()).decode()
    for k, o in out.items():
        ox, oz = map(float, centre[k])
        for q, h in o['sol']:
            Q = np.array(q).reshape(-1, 2); E = np.concatenate([Q + (np.roll(Q, -1, 0) - Q) * f for f in np.linspace(0, .9, 10)])
            A, B = SG[:, :2], SG[:, 2:4]; ab = B - A
            for g in E:
                f = np.clip(((g - A) * ab).sum(1) / np.maximum((ab ** 2).sum(1), 1e-9), 0, 1); dist = np.hypot(*(A + ab * f[:, None] - g).T) - SG[:, 4]
                if dist.min() < -.2:
                    bad.setdefault((k, round(float(dist.min()), 1), h), [int(v) for v in Q.mean(0)])
        P, N, u, c, l = (np.concatenate([v[i] for v in o['V']]) for i in range(5)); I = np.concatenate(o['I']); P = P - np.array([ox, 0, oz])
        q = min(50, math.floor(32000 / np.abs(P).max())); ref = D['hza' if k == 'hzw' else k]['e']
        e = dict(q=q, uq=ref['uq'], n=len(P), t=len(I), p=b64(np.round(P * q), '<i2'), N=b64(np.clip(np.round(N), -127, 127), 'i1'), u=b64(u, '<i2'), c=b64(c, 'u1'), l=b64(l, 'u1'),
                 i=b64(I, '<u4' if len(P) > 65535 else '<u2'), x=ox, z=oz, h=0, sol=o['sol'], mat=1)
        json.dump(e, open(os.path.join(DATA, f'lm_{k}.json'), 'w'), separators=(',', ':')); print(k, len(P), 'points', len(I), 'triangles', len(o['sol']), 'solids, centre', ox, oz)
    print('solids on a road:', bad or 'none')


if __name__ == '__main__':
    main()
