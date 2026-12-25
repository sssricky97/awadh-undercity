# /// script
# requires-python = ">=3.10"
# dependencies = ["shapely>=2"]
# ///
"""Smaller streets and galis outside the old city: cache/streets_out.json (used by buildings.py and tiles.py).

    uv run src/map/streets.py        (after fetch.py, roads.py, relocate.py)

OSM residential, living, unclassified and service roads, split where they meet. They are not part of
data/roads.json: tiles.py writes them into the region files (o_*.json, key "_s"), so the game loads the
streets of a neighbourhood together with its tiles and start-up stays small.

{"nodes": {id: [x, z]},
 "edges": [[class, oneway, width, name, a, b, [x, z, ...], look], ...],
 "joins": [[node, roads.json edge or -1 for a core road, s], ...]}
class 3 street, 4 narrow lane. look: 0 old or unplanned (concrete, tight), 1 planned colony (asphalt, yards), 2 open edge of town.
"""
import json, math, os
from collections import Counter, defaultdict

from shapely import affinity
from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import unary_union
from shapely.strtree import STRtree

from proj import CORE, TILE, box_xz, to_game

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, 'cache')
DATA = os.path.join(HERE, '..', '..', 'data')
PLANNED = {'Gomti Nagar', 'Gomti Nagar Extension', 'Indira Nagar', 'Aliganj', 'Mahanagar', 'Nirala Nagar', 'Vikas Nagar', 'Jankipuram',
           'Jankipuram Extension', 'Ashiyana', 'Vrindavan Colony', 'Sushant Golf City', 'Rajajipuram', 'Cantonment (Sadar)', 'Basant Kunj',
           'IIM Lucknow (Prabandh Nagar)', 'Krishna Nagar', 'Dilkusha'}
EDGE = {'Malhaur', 'Matiyari', 'Dubagga', 'Amausi', 'Telibagh', 'Kalyanpur', 'Transport Nagar', 'Chinhat'}
WIDTH = {'unclassified': 6.4, 'residential': 5.2, 'living_street': 4.4, 'pedestrian': 4.4, 'service': 4.2}


def plots():
    """Ground where a landmark, an attraction or the airport stands: no street through it."""
    out = []
    for l in json.load(open(os.path.join(DATA, 'places3d.json')))['L']:
        for x, z, c, s, hw, hd in l['clear']:
            out.append(Polygon([(x + c * u - s * v, z + s * u + c * v) for u, v in ((-hw, -hd), (hw, -hd), (hw, hd), (-hw, hd))]).buffer(1))
    city = json.load(open(os.path.join(DATA, 'city.json')))
    reloc = json.load(open(os.path.join(DATA, 'relocate.json')))
    V = city['venue']
    for k, g in reloc['groups'].items():
        if k in ('fun', 'mega'):
            continue
        cx, cz, hu, hv = V['r'][g['rect']]
        (ux, uz), (vx, vz) = V['u'], V['v']
        p = Polygon([(cx + ux * a * hu + vx * b * hv, cz + uz * a * hu + vz * b * hv) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
        p = affinity.rotate(p, g['rot'], origin=tuple(g['from']), use_radians=True)
        out.append(affinity.translate(p, g['to'][0] - g['from'][0], g['to'][1] - g['from'][1]).buffer(4))
    x0, x1, zc = reloc['airport']['runway']
    tx, tz = reloc['airport']['term']['to']
    out += [box(x0 - 150, zc - 260, x1 + 150, zc + 260), box(tx - 450, tz - 260, tx + 450, tz + 120)]
    return out


def main():
    src = json.load(open(os.path.join(CACHE, 'streets.json')))['features']
    major = json.load(open(os.path.join(CACHE, 'roads.json')))['features']
    roads = json.load(open(os.path.join(DATA, 'roads.json')))
    city = json.load(open(os.path.join(DATA, 'city.json')))
    areas = [a for a in json.load(open(os.path.join(DATA, 'areas.json')))['areas'] if a['lv'] == 1]
    water = json.load(open(os.path.join(DATA, 'water.json')))
    apoly = [unary_union([Polygon(list(zip(r[0::2], r[1::2]))).buffer(0) for part in a['parts'] for r in (part if isinstance(part[0], list) else [part])[:1]]) for a in areas]

    def area(x, z):
        p = Point(x, z)
        hit = [a['n'] for a, g in zip(areas, apoly) if g.contains(p)]
        return hit[0] if hit else min(areas, key=lambda a: math.dist(a['c'], (x, z)))['n']

    x0, z0, x1, z1 = box_xz()
    frame = box(x0 + 40, z0 + 40, x1 - 40, z1 - 40)
    core = box(CORE['x0'], CORE['z0'], CORE['x0'] + CORE['nx'] * TILE, CORE['z0'] + CORE['nz'] * TILE)
    clines = [LineString(list(zip(e[6][0::2], e[6][1::2]))) for e in city['edges']]
    river = unary_union([Polygon(list(zip(p[0][0::2], p[0][1::2]))).buffer(0) for p in water['river']])
    lakes = unary_union([Polygon(list(zip(p[0][0::2], p[0][1::2]))).buffer(0) for l in water['lakes'] for p in l['parts']])
    dead = unary_union([core, *[l.buffer(9, 4) for l in clines if not core.contains(l)], river.buffer(3), lakes, *plots()])
    main_l = [LineString(list(zip(e[6][0::2], e[6][1::2]))) for e in roads['edges']]
    mtree, ctree = STRtree(main_l), STRtree(clines)
    ground = [i for i, e in enumerate(roads['edges']) if not (e[7] & 6)]       # streets don't meet a flyover
    gset = set(ground)

    use, on_main = Counter(), set()
    for f in major:
        for p in f['geom']:
            on_main.add(tuple(p))
    keep = []
    for f in src:
        t = f['tags']
        if t.get('tunnel', 'no') != 'no' or t.get('layer', '0').startswith('-'):
            continue
        if t['highway'] == 'service' and (t.get('service') in ('parking_aisle', 'driveway') or t.get('access') in ('no', 'military')):
            continue
        pts = [tuple(p) for p in f['geom']]
        if len(pts) < 2:
            continue
        keep.append((t, pts))
        for p in pts:
            use[p] += 1
        use[pts[0]] += 1
        use[pts[-1]] += 1

    nid, nodes, edges, open_ends = {}, [], [], []
    main_nodes = {}

    def node(p):
        k = (round(p[0], 1), round(p[1], 1))
        if k not in nid:
            nid[k] = len(nodes)
            nodes.append([k[0], k[1]])
        return nid[k]

    for t, pts in keep:
        cls = 3 if t['highway'] in ('residential', 'unclassified') else 4
        one = t.get('oneway') in ('yes', '1')
        pieces, cur = [], [pts[0]]
        for p in pts[1:]:
            cur.append(p)
            if use[p] > 1 or p in on_main:
                pieces.append(cur)
                cur = [p]
        if len(cur) > 1:
            pieces.append(cur)
        for pc in pieces:
            g = [to_game(lat, lon) for lon, lat in pc]
            for i in (0, -1):
                if pc[i] in on_main:
                    main_nodes[(round(g[i][0], 1), round(g[i][1], 1))] = 1
            line = LineString(g)
            if line.length < 1:
                continue
            rest = line.intersection(frame).difference(dead) if not frame.contains(line) or dead.intersects(line) else line
            for q in (rest.geoms if hasattr(rest, 'geoms') else [rest]):
                if q.is_empty or q.geom_type != 'LineString' or q.length < 2:
                    continue
                q = q.simplify(.8)
                xs = list(q.coords)
                a, b = node(xs[0]), node(xs[-1])
                if a == b and q.length < 30:
                    continue
                for e_, n in ((xs[0], a), (xs[-1], b)):
                    if core.distance(Point(e_)) < 12 or min(clines[i].distance(Point(e_)) for i in ctree.query_nearest(Point(e_))[:1]) < 12:
                        open_ends.append(n)
                m = q.interpolate(.5, normalized=True)
                an = area(m.x, m.y)
                look = 1 if an in PLANNED else 2 if an in EDGE else 0
                w = WIDTH[t['highway']] + (.8 if look == 1 and cls == 3 else 0)
                try:
                    if 'width' in t:
                        w = min(9, max(3.6, float(t['width'])))
                except ValueError:
                    pass
                edges.append([cls, 1 if one else 0, round(w, 1), t.get('name', '') if t.get('name') != 'No Name' else '', a, b, [round(v, 1) for p in xs for v in p], look])

    # short dead ends of service lanes say nothing: out
    for _ in range(2):
        deg = Counter(n for e in edges for n in (e[4], e[5]))
        joined = set(open_ends) | {nid[k] for k in main_nodes if k in nid}
        L = lambda e: sum(math.dist(e[6][i:i + 2], e[6][i + 2:i + 4]) for i in range(0, len(e[6]) - 2, 2))
        edges = [e for e in edges if not (e[0] == 4 and L(e) < 22 and any(deg[n] == 1 and n not in joined for n in (e[4], e[5])))]

    # joins: where a street meets a main road (a shared OSM point), or the edge of the old city
    joins, live = [], {n for e in edges for n in (e[4], e[5])}
    for k in main_nodes:
        n = nid.get(k)
        if n is None or n not in live:
            continue
        p = Point(k)
        best = min((i for i in mtree.query(p.buffer(6)) if int(i) in gset), key=lambda i: main_l[i].distance(p), default=None)
        if best is not None:
            joins.append([n, int(best), round(main_l[best].project(p), 1)])
    for n in sorted(set(open_ends) & live):
        p = Point(nodes[n])
        if min(clines[i].distance(p) for i in ctree.query_nearest(p)[:1]) < 25:
            joins.append([n, -1, 0])

    # what cannot be reached from a main road is only worth keeping when it is a real neighbourhood
    par = {n: n for n in live}
    def find(n):
        while par[n] != n:
            par[n] = par[par[n]]
            n = par[n]
        return n
    for e in edges:
        par[find(e[4])] = find(e[5])
    ok = {find(j[0]) for j in joins}
    before = sum(map(L, edges))
    edges = [e for e in edges if find(e[4]) in ok]
    live = {n for e in edges for n in (e[4], e[5])}
    joins = [j for j in joins if j[0] in live]
    with open(os.path.join(CACHE, 'streets_out.json'), 'w') as f:
        json.dump(dict(nodes={n: nodes[n] for n in sorted(live)}, edges=edges, joins=joins), f, ensure_ascii=False, separators=(',', ':'))
    km = Counter()
    for e in edges:
        km[(e[0], ('old', 'planned', 'edge')[e[7]])] += L(e) / 1000
    print(f'{len(edges)} pieces, {len(live)} junctions, {len(joins)} joins, {sum(km.values()):.0f} km (left out as unreachable: {(before - sum(map(L, edges))) / 1000:.0f} km)')
    print({k: round(v) for k, v in km.items()}, '| named', sum(1 for e in edges if e[3]))


if __name__ == '__main__':
    main()
