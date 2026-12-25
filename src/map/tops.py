"""How high the street sections stand, for the flying hero and the giants: data/tops.json.

    python3 src/map/tops.py       after any change to a street section (data/lm_hz*.json, lm_vm*.json ...)

The single landmarks work this out while the game runs; the long street models are too big for that on a phone.
Cells of 1.5 m: hi = top, lo = lowest part above head height (0: solid from the ground, a house). Palms, lamps and wires are left out.
"""
import base64, json, math, os, sys
import numpy as np
from scipy import ndimage as nd
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data')
IDS = 'hza hzb hzc hzd vma vmb vmc vmd lokb burl vsm husg cba cbb cbc cbd cbe cbf'.split()
S = 1.5; out = {}
for k in IDS:
    j = json.load(open(f'{D}/lm_{k}.json')); b = lambda s, t: np.frombuffer(base64.b64decode(s), t)
    p = b(j['p'], '<i2').reshape(-1, 3) / j['q']; I = b(j['i'], '<u4' if j['n'] > 65535 else '<u2').reshape(-1, 3); h = j['h']; c, s = math.cos(h), math.sin(h)
    V = np.stack([p[:, 0] * c + p[:, 2] * s + j['x'], p[:, 1], -p[:, 0] * s + p[:, 2] * c + j['z']], 1); T = V[I]
    a, z0 = V[:, 0].min(), V[:, 2].min(); w, hh = int((V[:, 0].max() - a) / S) + 2, int((V[:, 2].max() - z0) / S) + 2
    hi = np.zeros(w * hh); lo = np.full(w * hh, 99.); lg = np.zeros(w * hh, bool)
    L = np.max([np.abs(T[:, x] - T[:, y])[:, [0, 2]].max(1) for x, y in ((0, 1), (1, 2), (0, 2))], 0); Lv = np.max([np.abs(T[:, x, 1] - T[:, y, 1]) for x, y in ((0, 1), (1, 2), (0, 2))], 0); q = np.clip(np.ceil(np.maximum(L / S * 1.6, Lv / 1.2)), 1, 60).astype(int)
    for n in np.unique(q):
        t = T[q == n]; u, v = np.meshgrid(np.arange(n + 1), np.arange(n + 1)); m = u + v <= n; u, v = u[m] / n, v[m] / n
        for part in np.array_split(t, max(1, len(t) * len(u) // 4000000 + 1)):
            P = (part[:, None, 0] * (1 - u - v)[None, :, None] + part[:, None, 1] * u[None, :, None] + part[:, None, 2] * v[None, :, None]).reshape(-1, 3)
            i = ((P[:, 2] - z0) / S).astype(int) * w + ((P[:, 0] - a) / S).astype(int); y = P[:, 1]
            np.maximum.at(hi, i, y); m = y > 3.6; np.minimum.at(lo, i[m], y[m]); lg[i[(y > 1) & (y <= 3.6)]] = True
    hi, lo, lg = hi.reshape(hh, w), lo.reshape(hh, w), lg.reshape(hh, w)
    # where one can walk: everything joined to the outside or the road at head height
    free = ~lg; lab, n = nd.label(free); sz = nd.sum(free, lab, range(1, n + 1)); big = np.isin(lab, 1 + np.flatnonzero(sz > 420)); roof = hi > 3.6
    solid = roof & (~big | lg); solid = nd.binary_opening(solid, np.ones((3, 3))) ; solid = nd.binary_dilation(solid, np.ones((3, 3))) & roof & (~big | lg)
    over = roof & big & ~solid; l2, n2 = nd.label(over); sz = nd.sum(over, l2, range(1, n2 + 1)); over &= np.isin(l2, 1 + np.flatnonzero(sz > 160)); over = nd.binary_opening(over, np.ones((4, 4)))
    H = np.where(solid | over, hi, 0); Lo = np.where(over, lo, 0); f = lambda A: base64.b64encode(np.clip(np.ceil(A / .15), 0, 255).astype('u1').tobytes()).decode()
    out[k] = dict(a=round(float(a), 2), b=round(float(z0), 2), w=w, h=hh, hi=f(H), lo=f(Lo)); print(k, w, hh, 'solid', int(solid.sum()), 'over', int(over.sum()), round(float(H.max()), 1))
    if len(sys.argv) > 1:
        import cv2; cv2.imwrite(f'{sys.argv[1]}/top_{k}.png', cv2.resize(np.dstack([np.clip(Lo * 12, 0, 255), np.clip(hi * 8, 0, 255) * .4, np.clip(H * 8, 0, 255)]).astype('u1'), None, fx=4, fy=4, interpolation=0))
json.dump(out, open(f'{D}/tops.json', 'w'), separators=(',', ':')); print(os.path.getsize(f'{D}/tops.json'))
