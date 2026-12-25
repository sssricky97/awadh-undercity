# /// script
# requires-python = ">=3.10"
# dependencies = ["shapely>=2"]
# ///
"""Buildings for the tiles outside Ricky's core: cache/outer_buildings.json (used by tiles.py).

    uv run src/map/buildings.py        (after bfetch.py, roads.py, water.py, relocate.py, streets.py)

Each building is a box in Ricky's own format, so the game's house() builds the facade the
same way as in the old city: [x, z, angle, width, depth, floors, style, ground floor,
r, g, b, seed, faces_road]. The front of a box is its -v side (see house() in game.js).

1. Real OSM outlines (cache/buildings.json) become boxes fitted to the outline.
2. Elsewhere, buildings line both sides of the roads, facing them, set back past the
   footpath. Dense in residential/commercial land use and near area centres, thinning out
   with distance; none in parks, fields, water, the airport or the attraction plots.
3. The smaller streets of streets.py get houses too, by the look of the neighbourhood: planned colonies
   have a yard with a boundary wall and gate (faces_road = 2: the box is the whole plot, YARD metres of it
   yard), older localities stand wall to wall on the gali, the edge of town has gaps. A few apartment
   towers where the city really has them.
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
from streets import PLANNED

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', '..', 'data')
CACHE = os.path.join(HERE, 'cache')
WALK = 2.4
YARD = 3.0
# how built-up the streets of an area are (rest: by look), and how many plots carry an apartment tower
FULL = {'Sushant Golf City': .5, 'Gomti Nagar Extension': .5, 'Jankipuram Extension': .66, 'Vrindavan Colony': .74, 'Basant Kunj': .6,
        'IIM Lucknow (Prabandh Nagar)': .6, 'Cantonment (Sadar)': .3, 'Dilkusha': .3, 'Amausi': .4, 'Malhaur': .4, 'Matiyari': .55, 'Dubagga': .5, 'Telibagh': .6}
TOWERS = {'Sushant Golf City': .035, 'Gomti Nagar Extension': .06, 'Gomti Nagar': .008, 'Vrindavan Colony': .008, 'Jankipuram Extension': .004}
# plots kept open although OSM calls them commercial land: conference centre and its grounds in Vibhuti Khand
OPEN = [[(7668, -1716), (8080, -1694), (8095, -1966), (7702, -1924)]]
MODERN = [(236, 238, 240), (205, 210, 214), (120, 128, 138), (178, 96, 72), (214, 190, 160), (92, 116, 140), (232, 222, 206), (70, 78, 88)]
PALE = [(238, 226, 200), (244, 236, 222), (232, 214, 186), (226, 232, 226), (240, 214, 196), (222, 230, 238), (246, 232, 190), (232, 222, 232), (214, 226, 210), (242, 242, 238)]
CELL = 25.0
BUSY = {'landuse:residential', 'landuse:commercial', 'landuse:retail', 'landuse:industrial', 'landuse:institutional'}
NOGO = {'leisure:park', 'leisure:garden', 'leisure:golf_course', 'leisure:stadium', 'leisure:pitch', 'leisure:sports_centre',
        'leisure:nature_reserve', 'leisure:playground', 'landuse:farmland', 'landuse:meadow', 'landuse:forest', 'landuse:grass',
        'landuse:cemetery', 'landuse:orchard', 'landuse:railway', 'landuse:military', 'landuse:recreation_ground',
        'landuse:village_green', 'amenity:hospital', 'amenity:college', 'amenity:university', 'amenity:conference_centre', 'natural:wood', 'natural:wetland', 'natural:scrub', 'natural:grassland', 'amenity:parking'}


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
    streets = json.load(open(os.path.join(CACHE, 'streets_out.json')))['edges']
    lanes = [(LineString(list(zip(e[6][0::2], e[6][1::2]))), e[2], e[0], e[7], e[4], e[5]) for e in streets]
    road_polys = [l.buffer(w / 2 + (WALK if c <= 1 else 0) + 0.4, quad_segs=4) for l, w, c in pieces + [q[:3] for q in lanes]]   # round ends keep junction corners clear
    road_tree = STRtree(road_polys)

    apoly = [(a['n'], unary_union([Polygon(list(zip(q[0::2], q[1::2]))).buffer(0) for part in a['parts'] for q in part[:1]])) for a in areas['areas'] if a['lv'] == 1]
    atree = STRtree([g for _, g in apoly])
    # places nothing may be built
    nogo = [Polygon(p) for p in OPEN] + [Polygon(l['p']).buffer(0) for l in land if l['k'] in NOGO and len(l['p']) >= 4]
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
        if len(road_tree.query(p, 'intersects')) or len(nogo_tree.query(p, 'intersects')):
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
        near = [(pieces[k] if k < len(pieces) else lanes[k - len(pieces)]) for k in road_tree.query(c.buffer(25))]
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
        hit = atree.query(mid, 'intersects'); modern = len(hit) and apoly[hit[0]][0] in PLANNED      # main roads of planned colonies: showrooms and offices, houses with yards in between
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
                fr = 1
                if modern:
                    if rnd.random() < (.9 if c <= 1 else .62):
                        fr, bw, bd = 3, min(17.0, max(8.0, rnd.gauss(11.5, 2.4))), min(15.0, max(9.0, rnd.gauss(12, 1.6))); lv, gf = rnd.choice((1, 2, 2, 3, 3, 4)), rnd.choice((10, 11, 12)); cr, cg, cb = rnd.choice(MODERN)
                    else:
                        fr, bw, bd, lv, st, gf = 2, max(9.0, bw), 13.5, rnd.choice((1, 1, 2)), 8, 15; cr, cg, cb = rnd.choice(PALE)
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
                    out.append((cx, cz, ang % (2 * math.pi), bw, bd, lv, st, gf, cr, cg, cb, rnd.randrange(65535), fr))
                    keep(fp)
                    n_gen += 1
                    d += bw + (rnd.uniform(0, 1.5) if dens >= .75 else rnd.uniform(1, 8))
                else:
                    d += 4

    # 3. houses along the smaller streets
    acent = [(a['n'], a['c']) for a in areas['areas'] if a['lv'] == 1]
    mtree = STRtree([l for l, _, _ in pieces])
    n_lane = defaultdict(int)
    for line, w, c, look, na, nb in lanes:
        if line.length < 11:
            continue
        mid = line.interpolate(.5, normalized=True)
        hit = atree.query(mid, 'intersects')
        an = apoly[hit[0]][0] if len(hit) else min(acent, key=lambda a: math.dist(a[1], (mid.x, mid.y)))[0]
        dens = FULL.get(an, (.93, .86, .6)[look]) * (1 if c == 3 else .85)
        tower = TOWERS.get(an, 0)
        by_main = len(mtree.query(mid.buffer(55), 'intersects')) > 0       # shops gather where a gali meets the main road
        shop = (.2, .05, .1)[look] + (.35 if by_main else 0)
        col = rnd.choice(PALE)
        for side in (-1, 1):
            d = rnd.uniform(1, 4)
            while d < line.length - 5:
                if rnd.random() > dens:
                    d += rnd.uniform(9, 16)
                    continue
                r0 = rows[rnd.randrange(len(rows))]
                fr, yard, gf, seed = 1, 0, 15, rnd.randrange(65535)
                shops = rnd.random() < shop
                if tower and rnd.random() < tower and line.length - d > 26:
                    bw, bd, lv, st = rnd.uniform(18, 24), rnd.uniform(15, 19), rnd.randint(8, 13), rnd.choice((3, 7, 8))
                    cr, cg, cb = rnd.choice(PALE)
                    yard = 6
                elif look == 1:                                              # planned colony
                    bw, bd = min(16, max(8.5, rnd.gauss(11.6, 1.8))), rnd.uniform(9.5, 12)
                    lv, st = rnd.choice((1, 1, 1, 2, 2, 3)), rnd.choice((3, 4, 8, 8, 3, 2, 5))
                    cr, cg, cb = rnd.choice(PALE) if rnd.random() < .75 else col
                    if not shops:
                        fr, bd = 2, bd + YARD
                    else:
                        yard = 1
                else:                                                        # older locality: narrow, wall to wall
                    bw, bd = min(12.5, max(5.4, rnd.gauss(8.3, 1.5))), rnd.uniform(7.5, 11)
                    lv, st = rnd.choice((1, 1, 2, 2, 3) if look == 0 else (0, 1, 1, 2)), r0[6] if r0[6] not in (0, 6, 7) else rnd.choice((3, 4, 5, 8))
                    cr, cg, cb = r0[8], r0[9], r0[10]
                if shops:
                    gf = rnd.choice((10, 11, 12, 13, 13))
                elif look != 1 and not yard:
                    gf = rnd.choice((14, 14, 15, 16))
                a = line.interpolate(d + bw / 2)
                b2 = line.interpolate(min(line.length, d + bw / 2 + 1))
                if d + bw > line.length or a.distance(b2) < .2:
                    break
                L = a.distance(b2)
                tx, tz = (b2.x - a.x) / L, (b2.y - a.y) / L
                nx, nz = -tz * side, tx * side
                off = w / 2 + .55 + yard + bd / 2
                cx, cz = a.x + nx * off, a.y + nz * off
                ang = math.atan2(-nx, nz)
                ca, sa = math.cos(ang), math.sin(ang)
                fp = Polygon([(cx + ca * u - sa * v, cz + sa * u + ca * v) for u, v in ((-bw / 2, -bd / 2), (bw / 2, -bd / 2), (bw / 2, bd / 2), (-bw / 2, bd / 2))])
                if free(fp):
                    out.append((cx, cz, ang % (2 * math.pi), bw, bd, lv, st, gf, cr, cg, cb, seed, fr))
                    keep(fp)
                    n_lane[look] += 1
                    d += bw + (rnd.uniform(.05, .5) if look == 0 else rnd.uniform(.3, 1.6) if look == 1 else rnd.uniform(.5, 5))
                else:
                    d += 3
    print('along the smaller streets:', dict(zip(('old', 'planned', 'edge'), (n_lane[0], n_lane[1], n_lane[2]))))
    with open(os.path.join(CACHE, 'outer_buildings.json'), 'w') as f:
        json.dump([[round(v, 2) if isinstance(v, float) else v for v in b] for b in out], f, separators=(',', ':'))
    print(f'{n_osm} buildings from real OSM outlines, {n_gen} placed along roads, {len(out)} in all')


if __name__ == '__main__':
    main()
