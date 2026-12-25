# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "shapely>=2", "mapbox_earcut", "matplotlib"]
# ///
"""The Lucknow metro: the real line from OSM as one viaduct, its stations and a train car.

    uv run src/map/metro_fetch.py && uv run src/landmarks/metro.py     then pack (tools/lm-pack)

Writes data/metro.json: {"p": [[x, z, rail height, pillar], ...], "st": [station...]} in game metres.
pillar: 0 none, [d] one pillar d metres to the right of the middle, [a, b] a frame standing on both sides of a road.
The game draws the viaduct inside its city tiles; stations and the car are ordinary landmark files.
"""
import heapq, json, math, os

from shapely.geometry import LineString, Point
from shapely.strtree import STRtree

import build as B
from kit import *

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', '..', 'data')
HIGH, STEP = 10.2, 24.0
UNDER = {'Hazratganj', 'Sachivalaya', 'Hussainganj', 'Chaudhary Charan Singh International Airport'}
ENDS = ('Chaudhary Charan Singh International Airport', 'Munshipulia')
NAMES = {'Munshipulia': 'MUNSHI PULIA', 'Vishwavidyalaya': 'VISHWAVIDYALAYA', 'KD Singh Babu Stadium': 'K D SINGH STADIUM', 'Charbagh Railway Station': 'CHARBAGH'}
HINDI = {'Alambagh Bus Station': 'आलमबाग बस अड्डा', 'Alambagh': 'आलमबाग', 'Krishna Nagar': 'कृष्णा नगर', 'Mawaiya': 'मवैया', 'Singar Nagar': 'सिंगार नगर', 'Charbagh Railway Station': 'चारबाग', 'Durgapuri': 'दुर्गापुरी', 'Transport Nagar': 'ट्रांसपोर्ट नगर', 'Amausi': 'अमौसी', 'Lekhraj Market': 'लेखराज मार्केट', 'Munshipulia': 'मुंशी पुलिया', 'Indira Nagar': 'इंदिरा नगर', 'Bhootnath Market': 'भूतनाथ मार्केट', 'Badshah Nagar': 'बादशाह नगर', 'IT College': 'आईटी कॉलेज', 'Vishwavidyalaya': 'विश्वविद्यालय', 'KD Singh Babu Stadium': 'के डी सिंह स्टेडियम'}


def line(d):
    """One track from end to end, moved to the middle between both tracks. -> [(x, z, in tunnel)]"""
    G = {}
    main = [t for t in d['tr'] if not t['sv']]
    for t in main:
        for a, b in zip(t['p'], t['p'][1:]):
            a, b = tuple(a), tuple(b); w = math.dist(a, b)
            G.setdefault(a, []).append((b, w, t['tn'])); G.setdefault(b, []).append((a, w, t['tn']))
    for t in d['tr']:           # crossovers, only where the line itself has a gap
        if t['sv']:
            for a, b in zip(t['p'], t['p'][1:]):
                a, b = tuple(a), tuple(b); w = math.dist(a, b) * 6
                G.setdefault(a, []).append((b, w, t['tn'])); G.setdefault(b, []).append((a, w, t['tn']))
    loose = [k for k, v in G.items() if len(v) == 1]
    for i, a in enumerate(loose):
        for b in loose[i + 1:]:
            if 0 < math.dist(a, b) < 40: w = math.dist(a, b) * 8; G[a].append((b, w, 0)); G[b].append((a, w, 0))
    near = lambda q: min(G, key=lambda k: math.dist(k, q))
    s, e = near(d['st'][ENDS[0]]), near(d['st'][ENDS[1]])
    D, P, H = {s: 0}, {}, [(0, s)]
    while H:
        c, u = heapq.heappop(H)
        if u == e: break
        if c > D[u]: continue
        for v, w, tn in G[u]:
            if c + w < D.get(v, 1e18): D[v] = c + w; P[v] = (u, tn); heapq.heappush(H, (c + w, v))
    if e not in P: seen = sorted(D, key=lambda k: math.dist(k, e))[:1]; raise SystemExit(f'the line is not connected in OSM: from {s} it gets to {seen}, loose ends {[k for k in loose if math.dist(k, seen[0]) < 400][:8]}')
    out = [(e, P[e][1])]
    while out[-1][0] != s: u, tn = P[out[-1][0]]; out.append((u, tn))
    out.reverse()
    L = LineString([p for p, _ in out]); tun = [(L.project(Point(p)), t) for p, t in out]
    tree = [LineString(t['p']) for t in main]; T = STRtree(tree)
    pts, n = [], round(L.length / STEP)
    for i in range(n + 1):
        s0 = L.length * i / n; p = L.interpolate(s0); a, b = L.interpolate(max(0, s0 - 2)), L.interpolate(min(L.length, s0 + 2))
        ux, uz = (b.x - a.x), (b.y - a.y); l = math.hypot(ux, uz); ux, uz = ux / l, uz / l
        cut = LineString([(p.x - uz * -7, p.y + ux * -7), (p.x - uz * 7, p.y + ux * 7)]); o = [0.0]
        for k in T.query(cut):
            g = tree[k].intersection(cut)
            for q in (g.geoms if hasattr(g, 'geoms') else [g]):
                if not q.is_empty and q.geom_type == 'Point': o.append((q.x - p.x) * -uz + (q.y - p.y) * ux)
        m = (min(o) + max(o)) / 2 if max(o) - min(o) > 2.5 else 0
        k = max((j for j, (q, _) in enumerate(tun) if q <= s0 + .01), default=0)
        pts.append([p.x - uz * m, p.y + ux * m, tun[k][1]])
    for _ in range(3): pts = [pts[0]] + [[(a[0] + 2 * b[0] + c[0]) / 4, (a[1] + 2 * b[1] + c[1]) / 4, b[2]] for a, b, c in zip(pts, pts[1:], pts[2:])] + [pts[-1]]
    return pts


def station(name):
    """Elevated station, 132 m long along z: glass and jaali walls, curved roof, name on both long sides."""
    m = Model(); L, W, D = 132, 21, HIGH; T, C, R, BL = 0xeadfc8, 0xfaf6ea, 0xb5472f, 0x2f5f8f
    m.box(0, 0, W, L, D - 4.6, D - 3.9, CONCRETE, 0xcfcabc); m.face([(-W / 2, D - 4.6, L / 2), (W / 2, D - 4.6, L / 2), (W / 2, D - 4.6, -L / 2), (-W / 2, D - 4.6, -L / 2)], CONCRETE, 0x9b978c)
    m.box(0, 0, W - 1, L - 2, D - .4, D, CONCRETE, 0xc4c0b6)
    for s in (1, -1):
        with m.at(turn=90 * s):         # one long side, facing outwards
            z = W / 2
            m.arcade(-L / 2, L / 2, z, D - 3.9, D - .2, 22, PLAIN, T, 'cusp', .66, .84, .5, back=(GLASS, 0xbcd4e6), rim=R)
            m.box(0, z + .1, L + .6, .5, D - .4, D + .5, PLAIN, R)
            n = 22
            for i in range(n):
                x = -L / 2 + L * (i + .5) / n
                if abs(x) > 17: m.face([(x - 2.5, D + .5, z), (x + 2.5, D + .5, z), (x + 2.5, D + 3.4, z), (x - 2.5, D + 3.4, z)], GLASS, 0xcfe4f4, .7)
                m.box(x - L / n / 2, z, .5, .7, D + .5, D + 6.4, PLAIN, C, roof=False)
            m.box(0, z + .5, 36, .5, D + .9, D + 5.4, PLAIN, R); m.box(0, z + .52, 35, .6, D + 1.15, D + 5.15, PLAIN, 0x8f3322)
            t = NAMES.get(name, name.upper()); h = min(1.75, 34 / (len(t) * 1.02)); m.text(t, 0, z + .8, D + 1.45, h, 0xffffff, .16); m.text(HINDI[name], 0, z + .8, D + 3.45, 1.3, 0xffd36b, .16, font='Kohinoor Devanagari', bold=False)
    # curved roof
    n = 10; P = [((-1 + 2 * i / n) * (W / 2 + 1.6), D + 6.2 + 3.6 * math.cos((-1 + 2 * i / n) * math.pi / 2.35)) for i in range(n + 1)]
    for (a, y), (b, v) in zip(P, P[1:]):
        m.face([(a, y, L / 2), (b, v, L / 2), (b, v, -L / 2), (a, y, -L / 2)], 20, 0xdfe8ee, .25); m.face([(a, y - .35, L / 2), (b, v - .35, L / 2), (b, v - .35, -L / 2), (a, y - .35, -L / 2)], PLAIN, 0xc5ccd0)
        for z in (L / 2, -L / 2): m.face([(a, y - .35, z), (b, v - .35, z), (b, v, z), (a, y, z)], PLAIN, BL)
    # stairs down on one side at both ends
    for s in (1, -1):
        for i in range(12): m.box(W / 2 + 2, s * (L / 2 - 12) - s * i * .95, 2.8, 1.0, (D - 4.4) * i / 12, (D - 4.4) * (i + 1) / 12, CONCRETE, 0xc9c4b6)
        m.box(W / 2 + 2, s * (L / 2 - 26), 3.4, 5, D - 4.6, D - 4.2, CONCRETE, 0xc9c4b6); m.box(W / 2 + 3.6, s * (L / 2 - 17.5), .15, 13, D - 1.2, D - .9, PLAIN, BL)
    return m


def car():
    """One metro car, 21 m, along z; stands on the rails (y = 0)."""
    m = Model(); S, G, O = 0xe9ecee, 0x1c2833, 0xe08a1e; W, L = 2.9, 21
    m.box(0, 0, W, L, .75, 3.9, PLAIN, S, .5, top=(PLAIN, 0xc9ced2)); m.box(0, 0, W - .5, L - 3, .2, .75, PLAIN, 0x33383c)
    for s in (90, -90):
        with m.at(turn=s):
            m.face([(-L / 2 + .6, 1.95, W / 2 + .02), (L / 2 - .6, 1.95, W / 2 + .02), (L / 2 - .6, 3.05, W / 2 + .02), (-L / 2 + .6, 3.05, W / 2 + .02)], PLAIN, G, .85)
            m.face([(-L / 2, 1.15, W / 2 + .02), (L / 2, 1.15, W / 2 + .02), (L / 2, 1.5, W / 2 + .02), (-L / 2, 1.5, W / 2 + .02)], PLAIN, O, .3)
            for x in (-7.4, -2.5, 2.5, 7.4): m.box(x, W / 2 + .02, 1.5, .06, .85, 3.3, PLAIN, 0xcfd5d9, .5); m.box(x, W / 2 + .05, .95, .06, 1.95, 3.0, PLAIN, G, .85)
    for z, t in ((L / 2, 0), (-L / 2, 180)):
        with m.at(turn=t): m.face([(-1.15, 1.7, L / 2 + .03), (1.15, 1.7, L / 2 + .03), (1.0, 3.4, L / 2 + .03), (-1.0, 3.4, L / 2 + .03)], PLAIN, G, .85); [m.box(x, L / 2, .3, .1, 1.1, 1.3, PLAIN, 0xfff6d8, .3) for x in (-1, 1)]
    return m


def main():
    d = json.load(open(os.path.join(HERE, '..', 'map', 'cache', 'metro.json')))
    pts = line(d); N = len(pts); R = B.roads(); tree = STRtree([r[0] for r in R])
    gap = lambda x, z: min([R[k][0].distance(Point(x, z)) - R[k][1] / 2 for k in tree.query(Point(x, z).buffer(14))] or [14])
    S = [0.0]
    for a, b in zip(pts, pts[1:]): S.append(S[-1] + math.dist(a[:2], b[:2]))
    # height: full on the viaduct, 0 in the tunnel, ramps between
    dist = [min([abs(S[i] - S[j]) for j in range(N) if pts[j][2]] or [1e9]) for i in range(N)]
    # each tunnel mouth gets the gentlest ramp whose low part no road crosses; if there is none, the viaduct just ends up there
    mouths = [i for i in range(1, N) if pts[i][2] != pts[i - 1][2]]
    y = [0.0 if pts[i][2] else HIGH for i in range(N)]
    for m in mouths:
        step = 1 if pts[m - 1][2] else -1; first = m if step == 1 else m - 1; run = range(first, N if step == 1 else -1, step)
        for grade in (.045, .06, .075, .09, .11, None):
            if grade is None: print('  viaduct ends high at', [round(v) for v in pts[first][:2]]); break
            H_ = {}
            for i in run:
                h = abs(S[i] - S[m]) * grade
                if h >= HIGH or pts[i][2]: break
                H_[i] = h
            if not any(R[k][0].distance(Point(pts[i][:2])) < 6 for i, h in H_.items() if h < 5.4 for k in tree.query(Point(pts[i][:2]).buffer(7))):
                for i, h in H_.items(): y[i] = min(y[i], h)
                break
    out, none, frames, st = [], 0, 0, []
    for i, (x, z, tn) in enumerate(pts):
        a, b = pts[max(0, i - 1)], pts[min(N - 1, i + 1)]; l = math.dist(a[:2], b[:2]); ux, uz = (b[0] - a[0]) / l, (b[1] - a[1]) / l; pil = 0
        if y[i] > 4.4:
            ok = lambda o, c=1.15: gap(x - uz * o, z + ux * o) > c
            for o in (0, .8, -.8, 1.6, -1.6):
                if ok(o): pil = [o]; break
            else:
                l_ = next((o for o in [q * .5 for q in range(6, 40)] if ok(-o)), None); r_ = next((o for o in [q * .5 for q in range(6, 40)] if ok(o)), None)
                if l_ and r_ and l_ + r_ < 34: pil = [-l_, r_]; frames += 1
                else: none += 1
        out.append([round(x, 1), round(z, 1), round(y[i], 2), pil])
    # where the ramp runs low it is a wall: no road may cross there
    low = [i for i in range(N) if .3 < y[i] < 5.2]; cross = {R[k][3] or '?' for i in low for k in tree.query(Point(pts[i][:2]).buffer(4)) if R[k][0].distance(Point(pts[i][:2])) < 4}
    for n, (x, z) in d['st'].items():
        if n in UNDER: continue
        i = min(range(N), key=lambda k: math.dist(pts[k][:2], (x, z)))
        if y[i] < HIGH - .1: print('  not at full height:', n, y[i]); continue
        a, b = pts[max(0, i - 2)], pts[min(N - 1, i + 2)]; h = math.atan2(b[0] - a[0], b[1] - a[1]); id_ = 'metro_' + ''.join(c for c in n.lower() if c.isalnum())[:14]
        m = station(n); m.save(os.path.join(DATA, f'lm_{id_}.json'), pts[i][0], pts[i][1], h); st.append(dict(id=id_, n=n + ' Metro', x=round(pts[i][0], 1), z=round(pts[i][1], 1)))
    c = car(); c.save(os.path.join(DATA, 'lm_metrocar.json'), 0, 0, 0)
    json.dump(dict(v=1, about='Lucknow metro line from OSM: [x, z, rail height, pillars]. Map data (c) OpenStreetMap contributors, ODbL.', p=out, st=st), open(os.path.join(DATA, 'metro.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
    print(f'{S[-1] / 1000:.1f} km, {N} points, {sum(1 for q in out if q[2] > 4.4)} high; frames over roads {frames}, no pillar {none}; {len(st)} stations ({m.tris()} triangles), car {c.tris()}; roads crossed by a low ramp: {sorted(cross) or "none"}')
    for s in (i for i in range(1, N) if (y[i] > 0) != (y[i - 1] > 0)): print('  tunnel mouth at', out[s][:2])


if __name__ == '__main__':
    main()
