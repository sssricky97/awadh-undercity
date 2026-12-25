# /// script
# requires-python = ">=3.10"
# dependencies = ["shapely>=2"]
# ///
"""Build data/roads.json: the main roads of the whole map box as one connected network.

    uv run src/map/roads.py        (after fetch.py)

Roads come from OSM by type, not typed by hand, so lengths and turns are real.
Inside Ricky's detailed core the game keeps its own roads (data/city.json). They reach up
to about 1 km past the core's tile box, so a new road is dropped wherever it runs along a
core road (within ALONG metres) or inside the core box, and each loose end it leaves is
joined to the nearest core road, so the GPS can route from Chowk to Gomti Nagar Extension.

Output (game metres, x east, z south), edges in the same layout as city.json:
{"v": 1, "fetched", "box", "core": [x0, z0, x1, z1],
 "names": [""...], "names_hi": [""...],
 "nodes": [[x, z], ...],
 "edges": [[class, oneway, width, name, a, b, [x, z, x, z ...], flags], ...],
 "joins": [[node, core_edge, s, gap_m], ...]}
A join ties a road end to a core road: core_edge is its index in city.json edges and s
the distance along it in metres (0 = its first point).
class: 0 motorway/trunk/primary, 1 secondary, 2 tertiary (links take their road's class).
flags: 1 bridge, 2 flyover/layer above ground, 4 tunnel/underpass.
"""
import json, math, os, re
from collections import Counter, defaultdict

from shapely.geometry import LineString, Point, box
from shapely.ops import unary_union
from shapely.strtree import STRtree

from proj import CORE, TILE, box_xz, to_game, to_ll

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, 'cache')
DATA = os.path.join(HERE, '..', '..', 'data')
CLASS = {'motorway': 0, 'trunk': 0, 'primary': 0, 'secondary': 1, 'tertiary': 2}
WIDE = {0: 11.0, 1: 9.0, 2: 7.5}      # two-way width by class (matches the core's common widths)
ONE = 7.0                             # one carriageway of a divided road
JOIN = 60.0                           # metres: how far a loose road end may be from a core road
ALONG = 10.0                          # metres: a new road this close to a core road is the same road


def width(tags, c, oneway):
    lanes = tags.get('lanes', '')
    if re.fullmatch(r'\d+', lanes):
        n = int(lanes)
        return round(min(14.0, max(5.5, n * 3.3 + (0.6 if oneway else 1.2))), 1)
    return ONE if oneway else WIDE[c]


def road_name(tags, pts):
    """The name in OSM, or ours where the city's main roads have none there."""
    n = tags.get('name', tags.get('ref', ''))
    if n in ('', 'polytechnic road'):       # Vibhuti Khand's main road from Shaheed Path to the flyover: OSM names only its west end (Mandi Parishad Road)
        g = [to_game(lat, lon) for lon, lat in pts]
        if all(6590 < x < 8300 and -1735 < z < -1640 for x, z in g) and abs(g[-1][0] - g[0][0]) > 4 * abs(g[-1][1] - g[0][1]):
            return 'Mandi Parishad Road'
    return n


def main():
    roads = json.load(open(os.path.join(CACHE, 'roads.json')))
    city = json.load(open(os.path.join(DATA, 'city.json')))
    x0, z0, x1, z1 = box_xz()
    frame = box(x0, z0, x1, z1)
    cx0, cz0 = CORE['x0'], CORE['z0']
    cx1, cz1 = cx0 + CORE['nx'] * TILE, cz0 + CORE['nz'] * TILE
    core = box(cx0, cz0, cx1, cz1)
    clines = [LineString(list(zip(e[6][0::2], e[6][1::2]))) for e in city['edges']]
    corridor = unary_union([l.buffer(ALONG, 4) for l in clines]).union(core)
    ctree = STRtree(clines)
    edge_line = corridor.boundary

    # 1. ways -> polylines in game metres; shared OSM nodes have identical coordinates
    ways, use = [], Counter()
    for f in roads['features']:
        t = f['tags']
        hw = t['highway']
        base = hw.replace('_link', '')
        if base not in CLASS:
            continue
        pts = [tuple(p) for p in f['geom']]
        for p in pts:
            use[p] += 1
        use[pts[0]] += 1   # ends always split
        use[pts[-1]] += 1
        oneway = t.get('oneway') in ('yes', '1', '-1') or base == 'motorway' or t.get('junction') == 'roundabout'
        if t.get('oneway') == '-1':
            pts.reverse()
        fl = (1 if t.get('bridge') not in (None, 'no') else 0) | \
             (2 if t.get('layer', '0').lstrip('-').isdigit() and int(t.get('layer', '0')) > 0 else 0) | \
             (4 if t.get('tunnel') not in (None, 'no') or t.get('layer', '0').startswith('-') else 0)
        ways.append(dict(pts=pts, c=CLASS[base], o=1 if oneway else 0, w=width(t, CLASS[base], oneway),
                         n=road_name(t, pts), hi=t.get('name:hi', ''), fl=fl))

    # airport access roads (service roads to the terminals) from sites.py, as small asphalt roads
    sites_path = os.path.join(CACHE, 'sites.json')
    if os.path.exists(sites_path):
        for r in json.load(open(sites_path)).get('airport', {}).get('roads', []):
            pts = [tuple(to_ll_pt) for to_ll_pt in r['pts']]
            ll = [(lon, lat) for lat, lon in (to_ll(x, z) for x, z in pts)]
            for p in ll:
                use[p] += 1
            use[ll[0]] += 1
            use[ll[-1]] += 1
            ways.append(dict(pts=ll, c=2, o=1 if r['oneway'] else 0, w=6.0 if r['oneway'] else 7.0, n=r['name'], hi='', fl=0, air=1))

    # 2. split ways at junctions, clip to the box, drop what lies inside the core
    names, names_hi, nidx = [''], [''], {'': 0}
    nodes, nid = [], {}
    edges, cut_ends, air_edges = [], [], set()

    def node(p):
        k = (round(p[0], 1), round(p[1], 1))
        if k not in nid:
            nid[k] = len(nodes)
            nodes.append([round(p[0], 1), round(p[1], 1)])
        return nid[k]

    for w in ways:
        if w['n'] not in nidx:
            nidx[w['n']] = len(names)
            names.append(w['n'])
            names_hi.append(w['hi'])
        elif w['hi'] and not names_hi[nidx[w['n']]]:
            names_hi[nidx[w['n']]] = w['hi']
        pieces, cur = [], [w['pts'][0]]
        for p in w['pts'][1:]:
            cur.append(p)
            if use[p] > 1:
                pieces.append(cur)
                cur = [p]
        if len(cur) > 1:
            pieces.append(cur)
        for pc in pieces:
            line = LineString([to_game(lat, lon) for lon, lat in pc])
            keep = line.intersection(frame).difference(corridor)
            for g in (keep.geoms if hasattr(keep, 'geoms') else [keep]):
                if g.is_empty or g.geom_type != 'LineString' or g.length < 1:
                    continue
                g = g.simplify(1.5)
                xs = list(g.coords)
                a, b = node(xs[0]), node(xs[-1])
                for end in (xs[0], xs[-1]):  # ends left on the corridor edge get joined later
                    if edge_line.distance(Point(end)) < 0.5:
                        cut_ends.append(node(end))
                flat = [round(v, 1) for p in xs for v in p]
                edges.append([w['c'], w['o'], w['w'], nidx[w['n']], a, b, flat, w['fl']])
                if w.get('air'):
                    air_edges.add(len(edges) - 1)

    # 3. join loose ends to the nearest core road
    joins = []
    for k in sorted(set(cut_ends)):
        p = Point(nodes[k])
        i = int(ctree.nearest(p))
        d = clines[i].distance(p)
        if d <= JOIN:
            joins.append([k, i, round(clines[i].project(p), 1), round(d, 1)])

    # 4. how connected is it? (union-find; the core counts as one piece through the joins)
    parent = list(range(len(nodes) + 1))
    find = lambda i: i if parent[i] == i else (parent.__setitem__(i, find(parent[i])) or parent[i])
    def unite(a, b):
        parent[find(a)] = find(b)
    for e in edges:
        unite(e[4], e[5])
    CORE_ID = len(nodes)
    for k, *_ in joins:
        unite(k, CORE_ID)
    # airport roads that don't reach the city (airside perimeter and apron roads) are left out
    main_root = find(CORE_ID)
    if air_edges:
        keep = [k for k, e in enumerate(edges) if k not in air_edges or find(e[4]) == main_root]
        dropped = len(edges) - len(keep)
        edges = [edges[k] for k in keep]
        print(f'  airport: {len(air_edges) - dropped} road pieces joined to the city, {dropped} airside pieces left out')
    size = defaultdict(float)
    for e in edges:
        size[find(e[4])] += sum(math.hypot(e[6][i + 2] - e[6][i], e[6][i + 3] - e[6][i + 1])
                                for i in range(0, len(e[6]) - 2, 2))
    total = sum(size.values())
    main_part = size[find(CORE_ID)]

    out = dict(v=1, fetched=roads['fetched'], box=[x0, z0, x1, z1], core=[cx0, cz0, cx1, cz1],
               about='Main roads outside the core (core roads are in city.json). '
                     'Map data (c) OpenStreetMap contributors, ODbL.',
               names=names, names_hi=names_hi, nodes=nodes, edges=edges, joins=joins)
    path = os.path.join(DATA, 'roads.json')
    with open(path, 'w') as f:
        json.dump(out, f, ensure_ascii=False, separators=(',', ':'))
    km = Counter()
    for e in edges:
        km[e[0]] += sum(math.hypot(e[6][i + 2] - e[6][i], e[6][i + 3] - e[6][i + 1])
                        for i in range(0, len(e[6]) - 2, 2)) / 1000
    print(f'{len(edges)} road pieces, {len(nodes)} junctions, {total / 1000:.0f} km outside the core')
    print('  by class:', {k: round(v) for k, v in sorted(km.items())}, 'km')
    print(f'  {len(joins)} joins to the core (of {len(set(cut_ends))} loose ends at the core)')
    print(f'  connected to the core: {main_part / total:.1%} of the length; '
          f'{sum(1 for v in size.values() if v > 0) - 1} separate small pieces')
    print(f'  {sum(1 for n in names if n)} names, {sum(1 for n in names_hi if n)} with Hindi')
    print('wrote', os.path.relpath(path), f'{os.path.getsize(path) / 1e6:.2f} MB')


if __name__ == '__main__':
    main()
