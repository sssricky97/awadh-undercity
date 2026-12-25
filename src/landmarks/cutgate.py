"""Opens the park wall of Hazratganj (data/lm_hzc.json) where the gate of the cathedral stands: takes away wall, palms and rails
in front of it. Run once after src/blender/hz.py, then pack hzc and run src/map/tops.py."""
import base64, json, math, os
import numpy as np
f = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data', 'lm_hzc.json'); j = json.load(open(f)); n = j['n']
b = lambda s, t: np.frombuffer(base64.b64decode(s), t); p = b(j['p'], '<i2').reshape(-1, 3); I = b(j['i'], '<u4' if n > 65535 else '<u2').reshape(-1, 3).astype(np.int64)
h = math.atan2(-.515, .857); S, C = math.sin(h), math.cos(h); X = p[:, 0] / j['q'] + j['x'] - 1262; Z = p[:, 2] / j['q'] + j['z'] - 300; x, z, y = X * C - Z * S, X * S + Z * C, p[:, 1] / j['q']
_, g = np.unique(p, axis=0, return_inverse=True); g = g.reshape(-1); T = g[I]
from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
m = g.max() + 1; lab = connected_components(coo_matrix((np.ones(len(T) * 2), (np.r_[T[:, 0], T[:, 1]], np.r_[T[:, 1], T[:, 2]])), (m, m)), directed=False)[1]; L = lab[T[:, 0]]
c = lambda a: a[I].mean(1); cx, cz, cy = c(x), c(z), c(y); top = np.zeros(lab.max() + 1); np.maximum.at(top, L, cy); mx = np.bincount(L, cx, len(top)) / np.maximum(np.bincount(L, minlength=len(top)), 1); mz = np.bincount(L, cz, len(top)) / np.maximum(np.bincount(L, minlength=len(top)), 1)
size = np.bincount(L, minlength=len(top)); box = (np.abs(cx) < 7.2) & (cz > 76) & (cz < 83.2) & (cy > .28)
small = size < 1500; palm = small & (np.abs(mx) < 26) & (mz > 60) & (mz < 79.2) & (top > .5); front = small & (np.abs(mx) < 6) & (mz >= 74) & (mz < 93) & (top > .4)
rail = (mx > 7) & (mx < 26.8) & (mz > 79) & (mz < 87) & (top > .28) & (top < 1.7)      # and the rails along the road, where the bike stand opens
gone = box | rail[L] | palm[L] | front[L]; print('triangles taken away', int(gone.sum()), 'of', len(T))
j['i'] = base64.b64encode(I[~gone].astype('<u4' if n > 65535 else '<u2').tobytes()).decode(); j['t'] = int((~gone).sum())
def out(s):
    q = s[0]; a, d = sum(q[::2]) / (len(q) // 2) - 1262, sum(q[1::2]) / (len(q) // 2) - 300; u, v = a * C - d * S, a * S + d * C; return abs(u) < 7.2 and 76 < v < 93 or 7 < u < 25.6 and 81 < v < 85
k = len(j['sol']); j['sol'] = [s for s in j['sol'] if not out(s)]; print('solids', k, '->', len(j['sol'])); json.dump(j, open(f, 'w'), separators=(',', ':'))
