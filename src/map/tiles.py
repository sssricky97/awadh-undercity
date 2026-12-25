# /// script
# requires-python = ">=3.10"
# dependencies = ["shapely>=2", "mapbox-earcut>=1.0"]
# ///
"""Build the tiles outside Ricky's core: data/o_<ri>_<rj>.json and data/world.json.

    uv run src/map/tiles.py        (after roads.py, water.py, streets.py, flyovers.py, buildings.py)

The new tiles use the same format as the core tiles (data/r_*.json), so the game streams,
draws and drives on them with the same code. Ricky's r_*.json files are not touched.

Per 200 m tile (keys "i,j" on the core's grid, so i and j can be negative):
  g  ground pieces [layer, y, vertex count, verts, indices]: 24 dusty verge, 21 asphalt (road
     classes 0-2, like the core), 22 concrete galis (classes 3-4), 23 footpath (y 0.14), 31 river
     (y -3.2). Fields beyond the verge come from the green land under the map.
  k  kerbs [0.14, 1, segments] along footpaths
  l  centre dashes [ax, az, bx, bz] (tile-local)
  m  river walls [ax, az, bx, bz, 0] (absolute)
  t  roadside trees [type 0/1, x, z, scale, angle] (absolute)
  b  buildings from buildings.py in Ricky's 13-number format, positions relative to the tile (bl=1)
  o  outline buildings: none
Each region file also has "_s": the smaller streets of streets.py as a network,
  {n: [[id, x, z]...], e: [[class, oneway, width, name, a, b, [x, z...]]...], j: [[node, roads.json edge or -1, s]...]}.
Smaller streets: asphalt in planned colonies, concrete elsewhere, poles with wires in the old localities.
Water is cut out under road decks, so bridges carry you over the Gomti.
"""
import base64, json, math, multiprocessing, os, random, struct
from collections import defaultdict

import mapbox_earcut as earcut
import numpy as np
from shapely.geometry import LineString, MultiPolygon, Point, Polygon, box
from shapely.ops import substring, unary_union
from shapely.strtree import STRtree

from proj import BOX, CORE, TILE

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', '..', 'data')
REGION = 7          # tiles per region file side, as in the core (r_<i//7>_<j//7>.json)
WALK = 2.4          # footpath width on main roads
VERGE = 5.0         # dusty strip beside every road
TREE_GAP = {0: 22, 1: 22, 2: 38}   # metres between roadside trees, by road class
DASH, GAP = 2.6, 8.0


def b64(arr, fmt):
    return base64.b64encode(struct.pack('<%d%s' % (len(arr), fmt), *arr)).decode()


def polys(g):
    if g.is_empty:
        return []
    if g.geom_type == 'Polygon':
        return [g]
    if g.geom_type in ('MultiPolygon', 'GeometryCollection'):
        return [p for p in g.geoms if p.geom_type == 'Polygon']
    return []


def clean(g):
    """Keep only the polygon parts (clipping can leave stray lines and points)."""
    ps = [p for p in polys(g) if p.area > 0]
    return MultiPolygon(ps) if len(ps) > 1 else (ps[0] if ps else Polygon())


def tri(poly, ox, oz):
    """Polygon -> (vertex count, verts b64, indices b64), tile-local, metres*100 as uint16."""
    rings = [poly.exterior] + list(poly.interiors)
    pts, ends = [], []
    for r in rings:
        c = list(r.coords)[:-1]
        pts.extend(c)
        ends.append(len(pts))
    if len(pts) < 3 or len(pts) > 65000:
        return None
    a = np.array(pts, dtype=np.float64)
    idx = earcut.triangulate_float64(a, np.array(ends, dtype=np.uint32))
    if len(idx) == 0:
        return None
    V = []
    for x, z in pts:
        V.append(min(65535, max(0, round((x - ox) * 100))))
        V.append(min(65535, max(0, round((z - oz) * 100))))
    return len(pts), b64(V, 'H'), b64([int(i) for i in idx], 'H')


COLUMN = None


def run_column(i):
    return COLUMN(i)


def main():
    city = json.load(open(os.path.join(DATA, 'city.json')))
    roads = json.load(open(os.path.join(DATA, 'roads.json')))
    water = json.load(open(os.path.join(DATA, 'water.json')))
    T, cx0, cz0 = TILE, CORE['x0'], CORE['z0']
    core_rect = box(cx0, cz0, cx0 + CORE['nx'] * T, cz0 + CORE['nz'] * T)
    i0, j0 = (BOX['x0'] - cx0) // T, (BOX['z0'] - cz0) // T
    ni, nj = BOX['nx'], BOX['nz']

    # road ribbons: new main roads + core roads that run outside the core's tiles
    pieces = []   # (centre line, width, class 0-2 like roads.json, two-way)
    fly = json.load(open(os.path.join(DATA, 'flyovers.json')))['e']
    for i, (c, o, w, n, a, b, p, *rest) in enumerate(roads['edges']):
        ln = LineString(list(zip(p[0::2], p[1::2])))
        if str(i) not in fly:
            pieces.append((ln, w, c, not o, 0)); continue
        st, hs = fly[str(i)][:2]          # flyover: only the part on the ground is road here, below the deck it is dusty ground (look 9)
        k = 0
        while k < len(hs) - 1:
            up = max(hs[k], hs[k + 1]) > .12; e = k
            while e < len(hs) - 1 and (max(hs[e], hs[e + 1]) > .12) == up:
                e += 1
            q = substring(ln, k * st, min(ln.length, e * st))
            if q.geom_type == 'LineString' and q.length > .5:
                pieces.append((q, w, c, not o, 9 if up else 0))
            k = e
    streets = json.load(open(os.path.join(HERE, 'cache', 'streets_out.json')))
    for c, o, w, n, a, b, p, look in streets['edges']:
        pieces.append((LineString(list(zip(p[0::2], p[1::2]))), w, c, False, look + 1))      # last: 0 main road, 1 old, 2 planned, 3 edge of town, 9 under a flyover
    for e in city['edges']:
        c, o, w, n, a, b, p = e[:7]
        x = e[7] if len(e) > 7 else 0
        if x:          # Ricky's extra streets are drawn by the game itself
            continue
        line = LineString(list(zip(p[0::2], p[1::2]))).difference(core_rect)
        for l in (line.geoms if hasattr(line, 'geoms') else [line]):
            if l.geom_type == 'LineString' and l.length > 1:
                pieces.append((l, w, c, not o, 0))
    land_use = json.load(open(os.path.join(HERE, 'cache', 'landuse.json')))
    parks = [Polygon(l['p']).buffer(0) for l in land_use if l['k'] in ('leisure:park', 'leisure:garden', 'leisure:playground', 'natural:wood', 'amenity:hospital', 'amenity:college', 'amenity:university') and len(l['p']) >= 4]
    from buildings import OPEN
    parks += [Polygon(p) for p in OPEN]
    ptree = STRtree(parks)
    lines = [p[0] for p in pieces]
    ltree = STRtree(lines)

    river = []
    for part in water['river']:
        rings = [list(zip(r[0::2], r[1::2])) for r in part]
        river.append(Polygon(rings[0], rings[1:]).buffer(0))
    river = unary_union(river)

    # buildings (buildings.py): by tile, so each tile carries its own; trees must not stand inside them
    bpath = os.path.join(HERE, 'cache', 'outer_buildings.json')
    btile = defaultdict(list)
    for b in (json.load(open(bpath)) if os.path.exists(bpath) else []):
        btile[(int((b[0] - cx0) // T), int((b[1] - cz0) // T))].append(b)

    def column(i):
        regions, stats = defaultdict(dict), defaultdict(int)
        for j in range(j0, j0 + nj):
            if 0 <= i < CORE['nx'] and 0 <= j < CORE['nz']:
                continue                      # Ricky's tile
            ox, oz = cx0 + i * T, cz0 + j * T
            rect = box(ox, oz, ox + T, oz + T)
            near = [pieces[k] for k in ltree.query(rect.buffer(20))]
            wet = river.intersection(rect) if river.intersects(rect) else Polygon()
            bl = btile.get((i, j), [])
            if not near and wet.is_empty and not bl:
                continue
            main = unary_union([l.buffer(w / 2, quad_segs=3, cap_style='flat') for l, w, c, _, lk in near if c <= 2 and lk != 9]) if near else Polygon()
            lane = unary_union([l.buffer(w / 2, quad_segs=2) for l, w, c, _, lk in near if lk == 2]) if near else Polygon()
            minor = unary_union([l.buffer(w / 2, quad_segs=2, cap_style='round' if lk else 'flat') for l, w, c, _, lk in near if c >= 3 and lk != 2]) if near else Polygon()
            # round ends so junctions close up
            ends = unary_union([Polygon(l.buffer(w / 2, quad_segs=3).exterior) for l, w, c, _, lk in near if l.length < 25 and not lk]) if near else Polygon()
            allroad = unary_union([main, minor, ends, lane])
            main = main.intersection(rect)
            lane = clean(lane.difference(main).intersection(rect))
            minor = minor.union(ends).difference(main).difference(lane).intersection(rect)
            walk = unary_union([l.buffer(w / 2 + WALK, quad_segs=3, cap_style='flat') for l, w, c, _, lk in near if c <= 1 and lk != 9]) if near else Polygon()
            walk = clean(walk.difference(allroad).difference(river).intersection(rect))
            wet = clean(wet.difference(allroad.buffer(1.0)))   # bridges: no water under the deck
            verge = unary_union([l.buffer(w / 2 + (WALK if c <= 1 else 0) + VERGE, quad_segs=2, cap_style='flat') for l, w, c, _, lk in near if not lk] + [l.buffer(w / 2 + 1.4, quad_segs=1, cap_style='flat') for l, w, c, _, lk in near if lk in (1, 3, 9)]) if near else Polygon()
            verge = clean(verge.difference(allroad).difference(walk).difference(river).intersection(rect))
            main, minor = clean(main), clean(minor)
            g, k, l, m = [], [], [], []
            for layer, y, geom in ((24, 0, verge), (21, 0, main), (21, 0, lane), (22, 0, minor), (23, 0.14, walk), (31, -3.2, wet)):
                for p in polys(geom.buffer(0)):
                    p = p.simplify(0.05 if layer != 24 else .25)
                    if p.area < 0.5:
                        continue
                    t = tri(p, ox, oz)
                    if t:
                        g.append([layer, y, t[0], t[1], t[2]])
                        stats[layer] += 1
            # kerbs: where footpath meets road
            if not walk.is_empty and not main.is_empty:
                edge = walk.boundary.intersection(main.buffer(0.05))
                segs = []
                for ln in (edge.geoms if hasattr(edge, 'geoms') else [edge]):
                    if ln.geom_type != 'LineString':
                        continue
                    c = list(ln.coords)
                    for (ax, az), (bx, bz) in zip(c, c[1:]):
                        if math.hypot(bx - ax, bz - az) < 0.2:
                            continue
                        segs += [round((ax - ox + 50) * 100), round((az - oz + 50) * 100),
                                 round((bx - ox + 50) * 100), round((bz - oz + 50) * 100)]
                if segs:
                    k.append([0.14, 1, b64([min(65535, max(0, v)) for v in segs], 'H')])
            # centre dashes on two-way main roads
            for ln, w, c, two, lk in near:
                if c > 1 or not two or w < 8 or lk == 9:
                    continue
                part = ln.intersection(rect)
                for s in (part.geoms if hasattr(part, 'geoms') else [part]):
                    if s.geom_type != 'LineString' or s.length < DASH:
                        continue
                    d = 1.0
                    while d + DASH < s.length:
                        a, b = s.interpolate(d), s.interpolate(d + DASH)
                        l.append([round(a.x - ox, 1), round(a.y - oz, 1), round(b.x - ox, 1), round(b.y - oz, 1)])
                        d += GAP
            # roadside trees: both sides of main roads, every TREE_GAP[c] metres, clear of roads, footpaths and water
            trees = []
            rng = (i * 73856093 ^ j * 19349663) & 0x7fffffff
            def rnd():
                nonlocal_rng[0] = (nonlocal_rng[0] * 16807) % 2147483647
                return nonlocal_rng[0] / 2147483647
            nonlocal_rng = [rng or 1]
            foot = []
            for b in bl:
                ca, sa = math.cos(b[2]), math.sin(b[2])
                f0 = -b[4] / 2 + (3.0 if b[12] == 2 else 0)              # a yard may hold a tree
                foot.append(Polygon([(b[0] + ca * u - sa * v, b[1] + sa * u + ca * v) for u, v in ((-b[3] / 2, f0), (b[3] / 2, f0), (b[3] / 2, b[4] / 2), (-b[3] / 2, b[4] / 2))]).buffer(.7 if b[12] == 2 else 1.5))
            deck = unary_union([l.buffer(w / 2 + 2.5, quad_segs=2) for l, w, c, _, lk in near if lk == 9]) if near else Polygon()
            keep_out = unary_union([allroad.buffer(1.5), walk, river, deck] + foot) if near else unary_union([river] + foot)
            for ln, w, c, _, lk in near:
                gap = TREE_GAP.get(c) if not lk else {2: 34, 3: 60}.get(lk)
                if not gap:
                    continue
                part = ln.intersection(rect)
                for sgl in (part.geoms if hasattr(part, 'geoms') else [part]):
                    if sgl.geom_type != 'LineString' or sgl.length < 8:
                        continue
                    for side in (-1, 1):
                        d = rnd() * gap
                        while d < sgl.length:
                            off = side * (w / 2 + (WALK if c <= 1 else 0) + 2.2 + rnd() * 2.5) if not lk else side * (w / 2 + 1.9 + rnd() * .5)
                            a = sgl.interpolate(d)
                            b = sgl.interpolate(min(sgl.length, d + 0.5))
                            dx, dz = b.x - a.x, b.y - a.y
                            L = math.hypot(dx, dz) or 1
                            x, z = a.x - dz / L * off, a.y + dx / L * off
                            if rect.contains(Point(x, z)) and not keep_out.contains(Point(x, z)):
                                trees.append([0 if rnd() < .6 else 1, round(x, 1), round(z, 1), round((.6 if not lk else .42) + rnd() * (.4 if not lk else .22), 2), round(rnd() * 6.28, 2)])
                            d += gap * (.75 + rnd() * .5)
            # neighbourhood parks: scattered trees
            for k2 in ptree.query(rect, 'intersects'):
                pk = parks[k2].intersection(rect)
                want = min(16, int(pk.area / 260))
                a0, b0, a1, b1 = pk.bounds if want else (0, 0, 0, 0)
                for _ in range(want * 2):
                    x, z = a0 + rnd() * (a1 - a0), b0 + rnd() * (b1 - b0)
                    if want and pk.contains(Point(x, z)) and not keep_out.contains(Point(x, z)):
                        trees.append([0 if rnd() < .5 else 1, round(x, 1), round(z, 1), round(.6 + rnd() * .45, 2), round(rnd() * 6.28, 2)])
                        want -= 1
            # electricity poles along the galis; the game hangs wires between neighbours in this list
            for ln, w, c, _, lk in near:
                if lk not in (1, 3) or ln.length < 30:
                    continue
                side = 1 if int(ln.coords[0][0] * 10) % 2 else -1
                d = 6.0
                while d < ln.length - 3:
                    a, b = ln.interpolate(d), ln.interpolate(min(ln.length, d + .5))
                    L = math.hypot(b.x - a.x, b.y - a.y) or 1
                    dx, dz = (b.x - a.x) / L, (b.y - a.y) / L
                    x, z = a.x - dz * side * (w / 2 + .15), a.y + dx * side * (w / 2 + .15)
                    if rect.contains(Point(x, z)) and not allroad.contains(Point(x, z)) and not deck.contains(Point(x, z)):
                        trees.append([4, round(x, 1), round(z, 1), 1, round(math.atan2(dx, dz), 2)])
                    d += 31
            # river walls
            if not wet.is_empty:
                for p in polys(wet):
                    for r in [p.exterior] + list(p.interiors):
                        c = list(r.coords)
                        for (ax, az), (bx, bz) in zip(c, c[1:]):
                            if math.hypot(bx - ax, bz - az) < 0.5:
                                continue
                            # skip the straight cuts along the tile edge
                            if (abs(ax - bx) < 0.01 and (abs(ax - ox) < 0.01 or abs(ax - ox - T) < 0.01)) or \
                               (abs(az - bz) < 0.01 and (abs(az - oz) < 0.01 or abs(az - oz - T) < 0.01)):
                                continue
                            m.append([round(ax, 1), round(az, 1), round(bx, 1), round(bz, 1), 0])
            # buildings in Ricky's format, positions relative to this tile (flag bl): x, z, angle, w, d (x10 / x1000), floors, style, ground floor, r, g, b, seed, faces_road
            bv = []
            for b in bl:
                bv += [round((b[0] - ox) * 10), round((b[1] - oz) * 10), round(b[2] * 1000), round(b[3] * 10), round(b[4] * 10)] + [int(v) for v in b[5:13]]
            stats['buildings'] += len(bl)
            if not (g or k or l or m or trees or bl):
                continue
            regions[f'{i // REGION}_{j // REGION}'][f'{i},{j}'] = dict(g=g, b=b64([min(65535, max(0, v)) for v in bv], 'H') if bv else '', bl=1, o=[], k=k, t=trees, l=l, m=m)
            stats['trees'] += len(trees)
            stats['tiles'] += 1
        return dict(regions), dict(stats)

    global COLUMN
    COLUMN = column
    regions, stats = defaultdict(dict), defaultdict(int)
    with multiprocessing.get_context('fork').Pool(max(2, (os.cpu_count() or 4) - 3)) as pool:
        for rg, st in pool.imap(run_column, range(i0, i0 + ni), chunksize=2):
            for k, v in rg.items():
                regions[k].update(v)
            for k, v in st.items():
                stats[k] += v

    # the network of the smaller streets, by the region its middle lies in; a street's ends carry their place
    net = defaultdict(lambda: dict(n={}, e=[], j=[]))
    where = lambda x, z: f'{int((x - cx0) // T) // REGION}_{int((z - cz0) // T) // REGION}'
    at_node = defaultdict(set)
    for c, o, w, n, a, b, p, look in streets['edges']:
        m = len(p) // 4 * 2
        key = where(p[m], p[m + 1])
        net[key]['e'].append([c, o, w, n, a, b, p])
        for q in (a, b):
            net[key]['n'][q] = streets['nodes'][str(q)]
            at_node[q].add(key)
    for j in streets['joins']:
        for key in at_node[j[0]]:
            net[key]['j'].append(j)
    for key, s_ in net.items():
        if key in regions or s_['e']:
            regions[key]['_s'] = dict(n=[[k, *v] for k, v in s_['n'].items()], e=s_['e'], j=s_['j'])


    for name in os.listdir(DATA):          # clear old outer tiles
        if name.startswith('o_') and name.endswith('.json'):
            os.remove(os.path.join(DATA, name))
    total = 0
    for key, tiles in regions.items():
        path = os.path.join(DATA, f'o_{key}.json')
        with open(path, 'w') as f:
            json.dump(tiles, f, separators=(',', ':'), ensure_ascii=False)
        total += os.path.getsize(path)
    # the land under the whole map: box + margin, minus Ricky's core square, minus the river (bridges keep land
    # under the deck). Without the holes the land would cover the Gomti's water, which lies 3.2 m lower.
    M = 2600
    land = box(BOX['x0'] - M, BOX['z0'] - M, BOX['x0'] + ni * T + M, BOX['z0'] + nj * T + M).difference(core_rect)
    decks = unary_union([l.buffer(w / 2 + 0.3, quad_segs=2, cap_style='flat') for l, w, c, *_ in pieces if river.intersects(l)])
    land = clean(land.difference(clean(river.difference(decks))))
    LV, LI = [], []
    for poly in polys(land):
        rings = [poly.exterior] + list(poly.interiors)
        pts, ends = [], []
        for r in rings:
            pts.extend(list(r.coords)[:-1]); ends.append(len(pts))
        idx = earcut.triangulate_float64(np.array(pts, dtype=np.float64), np.array(ends, dtype=np.uint32))
        base = len(LV) // 2
        for x, z in pts:
            LV += [round(x, 1), round(z, 1)]
        LI += [base + int(k) for k in idx]
    with open(os.path.join(DATA, 'land.json'), 'w') as f:
        json.dump(dict(v=[*LV], i=LI), f, separators=(',', ':'))
    print(f'land: {len(LV) // 2} points, {len(LI) // 3} triangles, {os.path.getsize(os.path.join(DATA, "land.json")) / 1e3:.0f} kB')
    world = dict(v=1, x0=cx0, z0=cz0, T=T, i0=i0, j0=j0, ni=ni, nj=nj, region=REGION,
                 core=dict(ni=CORE['nx'], nj=CORE['nz']),
                 box=[BOX['x0'], BOX['z0'], BOX['x0'] + ni * T, BOX['z0'] + nj * T],
                 outer=sorted(regions))
    with open(os.path.join(DATA, 'world.json'), 'w') as f:
        json.dump(world, f, separators=(',', ':'))
    print(f"{stats['tiles']} outer tiles in {len(regions)} region files, {total / 1e6:.1f} MB")
    print(f"pieces: verge {stats[24]}, asphalt {stats[21]}, gali {stats[22]}, footpath {stats[23]}, river {stats[31]}, trees {stats['trees']}, buildings {stats['buildings']}")


if __name__ == '__main__':
    main()
