# /// script
# requires-python = ">=3.10"
# dependencies = ["shapely>=2"]
# ///
"""Build data/road_state.json: which roads have potholes and which are kept smooth.

    uv run src/map/road_state.py        (after roads.py, streets.py)

Everything not listed gets no potholes, only the odd crack and tar patch. Edit BAD and SMOOTH by hand; every entry says where it comes from.
path: the road between two points (shortest way along real roads). spot: all streets of at least class c round a point. name: a whole road.
Output: {"bad": [[metres to the side, least class, [x, z, x, z ...]], ...], "names": [...], "smooth": [...]}   class 3, 4 = lanes only
"""
import heapq, json, math, os
from collections import defaultdict

from shapely.geometry import LineString

HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.join(HERE, '..', '..', 'data')
BAD = [
    dict(what="Vibhuti Khand, lanes behind the offices and at the hotel by the railway", spot=(7980, -1550), r=190, c=3, src='Knocksense, 12 Sep 2025'),
    dict(what='Vibhuti Khand, lanes near the railway', spot=(7746, -1241), r=230, c=3, src='Knocksense, 12 Sep 2025'),
    dict(what='Vibhuti Khand, by the railway crossing', spot=(7390, -1085), r=95, c=2, src='Hindustan Times, 12 Oct 2026'),
    dict(what='Gomti Nagar Extension, from the police headquarters towards the sectors, about 1 km', path=((7944, 4359), (7255, 3963)), src='Hindustan Times, 12 Oct 2026; end point estimated'),
    dict(what='Gomti Nagar Extension, Sector 4 lanes', spot=(7545, 2520), r=170, c=3, src='Hindustan Times, 12 Oct 2026'),
    dict(what='G20 Road to the LDA office', path=((4060, 2060), (4250, 60)), src='Hindustan Times, 12 Oct 2026'),
    dict(what='Chinhat to Malhaur', path=((10466, -2330), (10912, -290)), src='Bhaskar Digital, 2026'),
    dict(what='Sarojini Nagar industrial area', spot=(-6050, 9300), r=520, c=2, src='Amar Ujala, 25 Oct 2026'),
    dict(what='Latouche Road (now Gautam Buddh Marg)', name='Gautam Buddh Marg', src='Knocksense, 6 Jul 2022'),
]
SMOOTH = ['Shaheed Path', 'Shaheed Path Flyover', 'Lohia Path', 'Lohia Path Flyover', 'Mandi Parishad Road', 'G20 Road', 'Mahatma Gandhi Marg', 'Gomti Riverfront', 'Marine Drive', 'Packka pul bandha road']


def main():
    E = []
    for D in (json.load(open(os.path.join(DATA, 'roads.json'))), json.load(open(os.path.join(HERE, 'cache', 'streets_out.json')))): E += [(e[0], [tuple(e[6][i:i + 2]) for i in range(0, len(e[6]), 2)]) for e in D['edges']]
    # small grid cells along every road near the listed places are stops; touching cells are joined, so a lane meets the road it ends at
    G = defaultdict(list); K = lambda p: (round(p[0] / 4), round(p[1] / 4)); at = {}; box = [q for b in BAD if 'path' in b for q in b['path']]
    close = lambda p: any(abs(p[0] - x) < 1700 and abs(p[1] - z) < 1700 for x, z in box)
    for c, p in E:
        if not any(map(close, p)): continue
        for a, b in zip(p, p[1:]):
            n = max(1, math.ceil(math.dist(a, b) / 3)); L = [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for i in range(n + 1)]
            for u, v in zip(L, L[1:]):
                if K(u) != K(v): d = math.dist(u, v) * (1 + .25 * max(0, c - 2)); G[K(u)].append((K(v), d, 0)); G[K(v)].append((K(u), d, 0))
                at.setdefault(K(u), u); at.setdefault(K(v), v)
    for k in list(at):
        for i in (-1, 0, 1):
            for j in (-1, 0, 1):
                m = (k[0] + i, k[1] + j)
                if m != k and m in at: G[k].append((m, math.dist(at[k], at[m]) * 1.6, 0))
    near = lambda x, z: min(at, key=lambda k: math.dist(at[k], (x, z)))
    out, names = [], []
    for b in BAD:
        if 'name' in b: names.append(b['name']); print('name ', b['what']); continue
        if 'spot' in b: out.append([b['r'], b['c'], [round(v) for v in b['spot']] * 2]); print('spot ', b['what']); continue
        s, t = near(*b['path'][0]), near(*b['path'][1]); D, prev, H = {s: 0}, {}, [(0, s)]
        while H:
            d, n = heapq.heappop(H)
            if n == t: break
            if d > D[n]: continue
            for m, w, _ in G[n]:
                if d + w < D.get(m, 1e9): D[m] = d + w; prev[m] = n; heapq.heappush(H, (d + w, m))
        if t not in D: raise SystemExit('no way: ' + b['what'])
        P = [t]
        while P[-1] != s: P.append(prev[P[-1]])
        l = LineString([at[k] for k in reversed(P)]); q = l.simplify(4); out.append([9, 0, [round(v) for p in q.coords for v in p]]); print(f'path  {b["what"]}: {l.length:.0f} m, straight line {math.dist(*b["path"]):.0f} m')
    json.dump(dict(v=1, about='Roads with reported potholes and roads kept smooth (src/map/road_state.py). Map data (c) OpenStreetMap contributors, ODbL.', bad=out, names=names, smooth=SMOOTH), open(os.path.join(DATA, 'road_state.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
    print(os.path.getsize(os.path.join(DATA, 'road_state.json')), 'bytes')


if __name__ == '__main__': main()
