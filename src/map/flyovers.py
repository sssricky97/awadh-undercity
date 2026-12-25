# /// script
# requires-python = ">=3.10"
# dependencies = ["shapely>=2"]
# ///
"""Flyovers: height along every raised road outside the core -> data/flyovers.json (used by tiles.py and the game).

    uv run src/map/flyovers.py        (after roads.py and streets.py, before tiles.py)

A flyover is a connected run of raised pieces in data/roads.json (flag 2) of at least MIN metres. It leaves the ground where it
meets an ordinary road, climbs for RAMP metres to HIGH and stays there. Where two of them cross in the air, one goes over the other.
Bridges over the Gomti and short culverts stay flat, as before.
{"e": {roads.json edge: [step, [height every step metres...], [pillar positions along the edge...], [open sides...]]}}
open sides: pieces of the parapet left out because another raised road joins there, as [side, from, to].
"""
import heapq, json, math, os
from collections import defaultdict

from shapely.geometry import LineString, Point, Polygon
from shapely.ops import unary_union
from shapely.strtree import STRtree

HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.join(HERE, '..', '..', 'data')
HIGH, RAMP, MIN, STEP, OVER, CLEAR = 5.6, 120.0, 280.0, 8.0, 5.4, 9.0


def main():
    R = json.load(open(os.path.join(DATA, 'roads.json'))); water = json.load(open(os.path.join(DATA, 'water.json')))
    streets = json.load(open(os.path.join(HERE, 'cache', 'streets_out.json')))
    river = unary_union([Polygon(list(zip(p[0][0::2], p[0][1::2]))).buffer(0) for p in water['river']])
    line = [LineString(list(zip(e[6][0::2], e[6][1::2]))) for e in R['edges']]
    up = {i for i, e in enumerate(R['edges']) if e[7] & 2 and not e[7] & 4}
    par = {}
    def find(x):
        par.setdefault(x, x)
        while par[x] != x:
            par[x] = par[par[x]]; x = par[x]
        return x
    for i in up:
        par[find(R['edges'][i][4])] = find(R['edges'][i][5])
    comp = defaultdict(list)
    for i in up:
        comp[find(R['edges'][i][4])].append(i)
    fly = set()
    for L in comp.values():
        tot = sum(line[i].length for i in L); wet = sum(line[i].intersection(river).length for i in L)
        if tot >= MIN and wet < tot * .3:
            fly |= set(L)
    ground = {n for i, e in enumerate(R['edges']) if i not in fly for n in (e[4], e[5])} | {j[0] for j in R['joins']}
    deg = defaultdict(int)
    for i in fly:
        for n in R['edges'][i][4:6]:
            deg[n] += 1
    ground |= {n for n, k in deg.items() if k == 1}
    # what lies on the ground below
    low = [(line[i], R['edges'][i][2]) for i in range(len(line)) if i not in fly] + [(LineString(list(zip(e[6][0::2], e[6][1::2]))), e[2]) for e in streets['edges']]
    LT = STRtree([l for l, _ in low]); order = sorted(fly)
    smooth = lambda t: (lambda q: q * q * (3 - 2 * q))(max(0.0, min(1.0, t)))
    adj = defaultdict(list)
    for i in fly:
        a, b = R['edges'][i][4:6]; adj[a].append((b, line[i].length)); adj[b].append((a, line[i].length))
    G, D = defaultdict(list), {}        # G: places along a piece that must stay on the ground, because a road crosses there

    def reach():
        """metres from every joint to the nearest place where the flyover is on the ground"""
        D.clear(); D.update({n: 0.0 for n in ground if n in deg})
        for i, L in G.items():
            for g in L:
                for n, d in ((R['edges'][i][4], g - CLEAR), (R['edges'][i][5], line[i].length - g - CLEAR)):
                    D[n] = min(D.get(n, 1e18), max(0.0, d))
        H = [(d, n) for n, d in D.items()]; heapq.heapify(H)
        while H:
            d, n = heapq.heappop(H)
            if d > D[n]:
                continue
            for m, l in adj[n]:
                if d + l < D.get(m, 1e18):
                    D[m] = d + l; heapq.heappush(H, (d + l, m))
    away = lambda i, s: max(0.0, min([D.get(R['edges'][i][4], 1e9) + s, D.get(R['edges'][i][5], 1e9) + line[i].length - s] + [abs(s - g) - CLEAR for g in G.get(i, ())]))
    base = lambda i, s: HIGH * smooth(away(i, s) / RAMP)
    for turn in range(12):
        reach(); new = 0
        for i in order:
            for k in LT.query(line[i], 'crosses'):
                g = line[i].intersection(low[k][0])
                for p in (g.geoms if hasattr(g, 'geoms') else [g]):
                    if p.geom_type == 'Point' and .02 < base(i, line[i].project(p)) < 4.3:
                        G[i].append(line[i].project(p)); new += 1
        if not new:
            break
    # crossings in the air: the one with more room to climb goes over
    T = STRtree([line[i] for i in order]); bump = defaultdict(list); crossings = 0
    for a in order:
        for k in T.query(line[a], 'crosses'):
            b = order[int(k)]
            if b <= a or set(R['edges'][a][4:6]) & set(R['edges'][b][4:6]):
                continue
            g = line[a].intersection(line[b])
            for p in (g.geoms if hasattr(g, 'geoms') else [g]):
                if p.geom_type != 'Point':
                    continue
                sa, sb = line[a].project(p), line[b].project(p)
                if base(a, sa) < 2 or base(b, sb) < 2:
                    continue
                ra, rb = away(a, sa), away(b, sb)
                i, s = (a, sa) if ra > rb else (b, sb); bump[i].append(s); crossings += 1
    # the climb over the other one runs on into the next pieces
    extra = defaultdict(list)
    for i, L in bump.items():
        for s in L:
            seen = {}; q = [(s, R['edges'][i][4]), (line[i].length - s, R['edges'][i][5])]; extra[i].append(('at', s))
            while q:
                q.sort(); d, n = q.pop(0)
                if n in seen or d > 170:
                    continue
                seen[n] = d
                for j in fly:
                    if j != i and n in R['edges'][j][4:6]:
                        extra[j].append(('node', n, d)); o = R['edges'][j][5] if R['edges'][j][4] == n else R['edges'][j][4]; q.append((d + line[j].length, o))
    def height(i, s):
        h = base(i, s); m = 0.0; L = line[i].length
        for x in extra.get(i, ()):
            d = abs(s - x[1]) if x[0] == 'at' else x[2] + (s if R['edges'][i][4] == x[1] else L - s)
            m = max(m, OVER * smooth((165 - d) / 120))
        return h + m * min(1, h / HIGH)
    FT = STRtree([line[i] for i in order])
    free = lambda p: all(low[k][0].distance(p) > low[k][1] / 2 + 1.5 for k in LT.query(p.buffer(12)))
    out, pil, skipped = {}, 0, 0
    for i in order:
        L = line[i].length; n = max(1, math.ceil(L / STEP)); st = L / n; hs = [round(height(i, k * st), 2) for k in range(n + 1)]; w = R['edges'][i][2]
        at = lambda s: hs[min(n, int(round(s / st)))]
        P = []; s = 14.0 if D.get(R['edges'][i][4], 0) else 20.0
        while s < L - 6:
            if at(s) > 3.4:
                for o in (0, 5, -5, 9, -9, 12):
                    q = line[i].interpolate(s + o)
                    if 2 < s + o < L - 2 and free(q) and not any(order[int(k)] != i and height(order[int(k)], line[order[int(k)]].project(q)) < at(s) - 2.5 and line[order[int(k)]].distance(q) < R['edges'][order[int(k)]][2] / 2 + 1.5 for k in FT.query(q.buffer(10))):
                        P.append(round(s + o, 1)); pil += 1; break
                else:
                    skipped += 1
            s += 27
        # parapets open where another raised road joins at the same height
        O = []
        for side in (-1, 1):
            run = None
            for k in range(n):
                a, b = line[i].interpolate(k * st), line[i].interpolate((k + 1) * st); l = a.distance(b) or 1; nx, nz = -(b.y - a.y) / l, (b.x - a.x) / l
                op = False
                for f in (.15, .5, .85):
                    q = Point(a.x + (b.x - a.x) * f + nx * side * w / 2, a.y + (b.y - a.y) * f + nz * side * w / 2)
                    for j in FT.query(q.buffer(9)):
                        j = order[int(j)]
                        if j != i and line[j].distance(q) < R['edges'][j][2] / 2 + .25 and abs(height(j, line[j].project(q)) - (hs[k] + hs[k + 1]) / 2) < 1.2:
                            op = True
                if op:
                    run = [side, round(k * st, 1), round((k + 1) * st, 1)] if run is None else [side, run[1], round((k + 1) * st, 1)]
                elif run:
                    O.append(run); run = None
            if run:
                O.append(run)
        out[i] = [round(st, 4), hs, P, O]
    json.dump(dict(v=1, about='Flyover heights, see src/map/flyovers.py. Map data (c) OpenStreetMap contributors, ODbL.', e=out), open(os.path.join(DATA, 'flyovers.json'), 'w'), separators=(',', ':'))
    km = sum(line[i].length for i in fly) / 1000
    print(f'{len(fly)} raised pieces, {km:.0f} km, highest {max(max(v[1]) for v in out.values())} m; {crossings} crossings in the air; {pil} pillars, {skipped} left out over roads; {sum(len(v[3]) for v in out.values())} open parapets; {os.path.getsize(os.path.join(DATA, "flyovers.json")) / 1e3:.0f} kB')
    # is there room below, wherever an ordinary road passes under?
    tight = 0; under = 0
    for i in order:
        for k in LT.query(line[i], 'crosses'):
            g = line[i].intersection(low[k][0])
            for p in (g.geoms if hasattr(g, 'geoms') else [g]):
                if p.geom_type == 'Point':
                    h = height(i, line[i].project(p)); under += 1
                    if .5 < h < 4.2:
                        tight += 1; print('  low:', R['names'][R['edges'][i][3]] or i, 'at', round(p.x), round(p.y), f'{h:.1f} m, below a', 'main road' if k < len(line) - len(fly) else 'lane', low[k][1], 'm wide')
    print(f'{under} ordinary roads cross a flyover, {tight} of them where it is too low to pass')


if __name__ == '__main__':
    main()
