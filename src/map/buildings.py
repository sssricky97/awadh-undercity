# /// script
# requires-python = ">=3.10"
# dependencies = ["shapely>=2"]
# ///
"""Buildings for the tiles outside Ricky's core: cache/outer_buildings.json (used by tiles.py).

    uv run src/map/buildings.py        (after bfetch.py, roads.py, water.py, relocate.py)

Each building is a box in Ricky's own format, so the game's house() builds the facade the
same way as in the old city: [x, z, angle, width, depth, floors, style, ground floor,
r, g, b, seed, faces_road]. The front of a box is its -v side (see house() in game.js).

1. Real OSM outlines (cache/buildings.json) become boxes fitted to the outline.
2. Elsewhere, buildings line both sides of the roads, facing them, set back past the
   footpath. Dense in residential/commercial land use and near area centres, thinning out
   with distance; none in parks, fields, water, the airport or the attraction plots.
Style, ground floor and colour are copied from random real old-city buildings, so the palette
matches Ricky's; big roads get more shops and a floor more.
"""
import base64, json, math, os, random, struct
from collections import defaultdict

from shapely import affinity
from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import unary_union
from shapely.strtree import STRtree

from proj import BOX, CORE, TILE

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', '..', 'data')
CACHE = os.path.join(HERE, 'cache')
WALK = 2.4
CELL = 60.0
BUSY = {'landuse:residential', 'landuse:commercial', 'landuse:retail', 'landuse:industrial', 'landuse:institutional'}
NOGO = {'leisure:park', 'leisure:garden', 'leisure:golf_course', 'leisure:stadium', 'leisure:pitch', 'leisure:sports_centre',
        'leisure:nature_reserve', 'leisure:playground', 'landuse:farmland', 'landuse:meadow', 'landuse:forest', 'landuse:grass',
        'landuse:cemetery', 'landuse:orchard', 'landuse:railway', 'landuse:military', 'landuse:recreation_ground',
        'landuse:village_green', 'natural:wood', 'natural:wetland', 'natural:scrub', 'natural:grassland', 'amenity:parking'}


def core_rows():
    rows = []
    for name in os.listdir(DATA):
        if name.startswith('r_') and name.endswith('.json'):
            for t in json.load(open(os.path.join(DATA, name))).values():
                raw = base64.b64decode(t['b'])
                if raw:
                    v = struct.unpack('<%dH' % (len(raw) // 2), raw)
                    rows += [v[i:i + 13] for i in range(0, len(v), 13)]
    return rows


def main():
    rnd = random.Random(1857)
    rows = core_rows()
    roads = json.load(open(os.path.join(DATA, 'roads.json')))
    city = json.load(open(os.path.join(DATA, 'city.json')))
    water = json.load(open(os.path.join(DATA, 'water.json')))
    reloc = json.load(open(os.path.join(DATA, 'relocate.json')))
    areas = json.load(open(os.path.join(DATA, 'areas.json')))
    osmb = json.load(open(os.path.join(CACHE, 'buildings.json')))
    land = json.load(open(os.path.join(CACHE, 'landuse.json')))
    cx0, cz0 = CORE['x0'], CORE['z0']
    core = box(cx0, cz0, cx0 + CORE['nx'] * TILE, cz0 + CORE['nz'] * TILE)
    frame = box(BOX['x0'], BOX['z0'], BOX['x0'] + BOX['nx'] * TILE, BOX['z0'] + BOX['nz'] * TILE)

    # roads (same pieces the tiles draw)
    pieces = [(LineString(list(zip(e[6][0::2], e[6][1::2]))), e[2], e[0]) for e in roads['edges']]
    for e in city['edges']:
        if len(e) > 7 and e[7]:
            continue
        l = LineString(list(zip(e[6][0::2], e[6][1::2]))).difference(core)
        for g in (l.geoms if hasattr(l, 'geoms') else [l]):
            if g.geom_type == 'LineString' and g.length > 1:
                pieces.append((g, e[2], min(3, e[0])))
    road_polys = [l.buffer(w / 2 + (WALK if c <= 1 else 0) + 0.4, quad_segs=4) for l, w, c in pieces]   # round ends keep junction corners clear
    road_tree = STRtree(road_polys)

    # places nothing may be built
    nogo = [Polygon(l['p']).buffer(0) for l in land if l['k'] in NOGO and len(l['p']) >= 4]
    for part in water['river']:
        nogo.append(Polygon(list(zip(part[0][0::2], part[0][1::2]))).buffer(3))
    for l in water['lakes']:
        for part in l['parts']:
            nogo.append(Polygon(list(zip(part[0][0::2], part[0][1::2]))).buffer(3))
    V = city['venue']
    for g in reloc['groups'].values():        # attraction plots at their new sites
        cx, cz, hu, hv = V['r'][g['rect']]
        (ux, uz), (vx, vz) = V['u'], V['v']
        p = Polygon([(cx + ux * a * hu + vx * b * hv, cz + uz * a * hu + vz * b * hv) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
        p = affinity.rotate(p, g['rot'], origin=tuple(g['from']), use_radians=True)
        nogo.append(affinity.translate(p, g['to'][0] - g['from'][0], g['to'][1] - g['from'][1]).buffer(15))
    if reloc.get('airport'):
        x0, x1, zc = reloc['airport']['runway']
        tx, tz = reloc['airport']['term']['to']
        nogo.append(box(x0 - 150, zc - 260, x1 + 150, zc + 260))          # runway strip
        nogo.append(box(tx - 450, tz - 260, tx + 450, tz + 120))           # terminal and apron
    nogo_tree = STRtree(nogo)
    busy = [Polygon(l['p']).buffer(0) for l in land if l['k'] in BUSY and len(l['p']) >= 4]
    busy_tree = STRtree(busy)
    centres = [tuple(a['c']) for a in areas['areas'] if a['lv'] == 1]

    placed = defaultdict(list)   # grid cell -> footprints
    def cells(p):
        a, b, c, d = p.bounds
        return [(i, j) for i in range(int(a // CELL), int(c // CELL) + 1) for j in range(int(b // CELL), int(d // CELL) + 1)]
    def free(p):
        if not frame.contains(p) or p.intersects(core):
            return False
        for k in road_tree.query(p):
            if road_polys[k].intersects(p):
                return False
        for k in nogo_tree.query(p):
            if nogo[k].intersects(p):
                return False
        for c in cells(p):
            for q in placed[c]:
                if q.intersects(p):
                    return False
        return True
    def keep(p):
        for c in cells(p):
            placed[c].append(p)

    out = []
    def look(c_road=3, busy_here=False):
        r = rows[rnd.randrange(len(rows))]
        st, gf, cr, cg, cb = r[6], r[7], r[8], r[9], r[10]
        lv = r[5]
        if c_road <= 1:                        # big roads: shops and a floor more
            lv = min(6, lv + rnd.choice((0, 1, 1)))
            if gf == 15 and rnd.random() < .55:
                gf = rnd.choice((10, 11, 12, 13))
        elif not busy_here and rnd.random() < .5:
            lv = max(1, lv - 1)
        return st, gf, cr, cg, cb, lv

    # 1. real OSM outlines -> fitted boxes
    n_osm = 0
    for b in osmb:
        if len(b['p']) < 4:
            continue
        poly = Polygon(b['p']).buffer(0)
        if poly.is_empty or poly.area < 12 or not frame.contains(poly.centroid) or poly.intersects(core):
            continue
        mrr = list(poly.minimum_rotated_rectangle.exterior.coords)[:4]
        e1 = math.hypot(mrr[1][0] - mrr[0][0], mrr[1][1] - mrr[0][1])
        e2 = math.hypot(mrr[2][0] - mrr[1][0], mrr[2][1] - mrr[1][1])
        ang = math.atan2(mrr[1][1] - mrr[0][1], mrr[1][0] - mrr[0][0]) if e1 >= e2 else math.atan2(mrr[2][1] - mrr[1][1], mrr[2][0] - mrr[1][0])
        w, d = max(e1, e2), min(e1, e2)
        if w > 120 or d < 3:
            continue
        c = poly.centroid
        fp = poly.minimum_rotated_rectangle
        if any(road_polys[k].buffer(-0.4).intersects(fp) for k in road_tree.query(fp)):
            continue
        # face the nearest road if one is close
        near = [pieces[k] for k in road_tree.query(c.buffer(25))]
        fr = 0
        if near:
            l = min(near, key=lambda q: q[0].distance(c))[0]
            q = l.interpolate(l.project(c))
            nx, nz = q.x - c.x, q.y - c.y
            L = math.hypot(nx, nz) or 1
            nx, nz = nx / L, nz / L
            a2 = math.atan2(nx, -nz)
            if abs(math.cos(a2 - ang)) > .8 or abs(math.cos(a2 - ang - math.pi)) > .8:
                ang, fr = a2, 1
        st, gf, cr, cg, cb, lv = look()
        if b['lv']:
            lv = max(1, min(8, b['lv']))
        out.append((c.x, c.y, ang % (2 * math.pi), w, d, lv, st, gf, cr, cg, cb, rnd.randrange(65535), fr))
        keep(fp)
        n_osm += 1

    # 2. buildings along the roads
    n_gen = 0
    for line, w, c in pieces:
        if line.length < 14:
            continue
        mid = line.interpolate(.5, normalized=True)
        dc = min(math.hypot(mid.x - a, mid.y - b) for a, b in centres)
        busy_here = any(busy[k].contains(mid) for k in busy_tree.query(mid))
        dens = 1.0 if busy_here or dc < 1300 else (.75 if dc < 2500 else (.35 if dc < 4000 else .12))
        if c >= 3:
            dens *= .9
        setback = w / 2 + (WALK if c <= 1 else 0) + 0.8
        for side in (-1, 1):
            d = rnd.uniform(2, 8)
            while d < line.length - 4:
                if rnd.random() > dens:
                    d += rnd.uniform(8, 30)
                    continue
                st, gf, cr, cg, cb, lv = look(c, busy_here)
                bw = min(14.0, max(5.5, rnd.gauss(9.2, 2.2)))
                bd = min(15.0, max(7.0, rnd.gauss(10.5, 2.0)))
                a = line.interpolate(d + bw / 2)
                b2 = line.interpolate(min(line.length, d + bw / 2 + 1))
                tx, tz = b2.x - a.x, b2.y - a.y
                L = math.hypot(tx, tz) or 1
                tx, tz = tx / L, tz / L
                nx, nz = -tz * side, tx * side              # from the road to the building
                cx, cz = a.x + nx * (setback + bd / 2), a.y + nz * (setback + bd / 2)
                ang = math.atan2(-nx, nz)                   # front (-v side) faces the road
                ca, sa = math.cos(ang), math.sin(ang)
                fp = Polygon([(cx + ca * u - sa * v, cz + sa * u + ca * v) for u, v in ((-bw / 2, -bd / 2), (bw / 2, -bd / 2), (bw / 2, bd / 2), (-bw / 2, bd / 2))])
                if free(fp):
                    out.append((cx, cz, ang % (2 * math.pi), bw, bd, lv, st, gf, cr, cg, cb, rnd.randrange(65535), 1))
                    keep(fp)
                    n_gen += 1
                    d += bw + (rnd.uniform(0, 1.5) if dens >= .75 else rnd.uniform(1, 8))
                else:
                    d += 4
    with open(os.path.join(CACHE, 'outer_buildings.json'), 'w') as f:
        json.dump([[round(v, 2) if isinstance(v, float) else v for v in b] for b in out], f, separators=(',', ':'))
    print(f'{n_osm} buildings from real OSM outlines, {n_gen} placed along roads, {len(out)} in all')


if __name__ == '__main__':
    main()
