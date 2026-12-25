# /// script
# requires-python = ">=3.10"
# dependencies = ["shapely>=2"]
# ///
"""Choose where each venue attraction lands on its real site: data/relocate.json.

    uv run src/map/relocate.py        (after sites.py, roads.py)

Ricky built Hathi Park, Prerna Sthal, Dino Park, Fun Mall and Awadh Mega Mall on plots in a
made-up venue near Sikandar Bagh (city.json "venue"). Each attraction moves as one group
(model, plot, paths, statues, lamps, trees...) to its real site. For every attraction the
script tries positions inside the real outline and a few turns, and keeps the one where the
plot lies most inside the site and least on real roads.

The game applies: p' = to + R(rot) (p - from) to everything in the group.
Also listed: the venue's other plots and streets, which are dropped so the area shows the
real buildings again. Ricky's "Gomti Riverfront" promenade stays: the real riverfront runs
about 8 km along both banks, including that stretch.
"""
import json, math, os

from shapely import affinity
from shapely.geometry import LineString, Point, Polygon
from shapely.ops import unary_union
from shapely.strtree import STRtree

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', '..', 'data')
NEAR = {'dino': (6497, 1778)}      # the site is a huge park: as close as possible to where the real thing stands in it (OSM "Jurassic Park")
GROUP = {'hathi': 0, 'prerna': 1, 'dino': 2, 'fun': 3, 'mega': 4}   # attraction -> venue plot


def plot(V, r):
    """Venue plot r = [cx, cz, half_u, half_v] as a polygon in game metres."""
    (ux, uz), (vx, vz) = V['u'], V['v']
    cx, cz, hu, hv = r
    return Polygon([(cx + ux * a * hu + vx * b * hv, cz + uz * a * hu + vz * b * hv) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))])


def main():
    city = json.load(open(os.path.join(DATA, 'city.json')))
    roads = json.load(open(os.path.join(DATA, 'roads.json')))
    sites = json.load(open(os.path.join(HERE, 'cache', 'sites.json')))
    V = city['venue']
    lines = [LineString(list(zip(e[6][0::2], e[6][1::2]))).buffer(e[2] / 2 + 3) for e in roads['edges']]
    tree = STRtree(lines)
    out = {}
    for gid, ri in GROUP.items():
        lm = json.load(open(os.path.join(DATA, f'lm_{gid}.json')))
        frm = (lm['x'], lm['z'])
        foot = plot(V, V['r'][ri])
        site = Polygon(sites[gid]['ring']).buffer(0)
        # candidate turns: keep Ricky's angle, or line up with the site's long sides
        mrr = list(site.minimum_rotated_rectangle.exterior.coords)
        site_ang = math.atan2(mrr[1][1] - mrr[0][1], mrr[1][0] - mrr[0][0])
        plot_ang = math.atan2(V['u'][1], V['u'][0])
        turns = sorted({round(t, 4) for t in [0.0] + [site_ang - plot_ang + k * math.pi / 2 for k in range(4)]})
        best = None
        minx, minz, maxx, maxz = site.bounds
        step = max(8.0, min(maxx - minx, maxz - minz) / 30)
        for rot in turns:
            shape0 = affinity.rotate(foot, rot, origin=frm, use_radians=True)
            z = minz
            while z <= maxz:
                x = minx
                while x <= maxx:
                    if site.contains(Point(x, z)):
                        shp = affinity.translate(shape0, x - frm[0], z - frm[1])
                        inside = shp.intersection(site).area / shp.area
                        hits = [lines[k] for k in tree.query(shp)]
                        road = unary_union(hits).intersection(shp).area / shp.area if hits else 0
                        score = inside - 2.0 * road
                        if gid in NEAR: score = min(score, .98) - math.dist((x, z), NEAR[gid]) / 4000
                        if best is None or score > best[0]:
                            best = (score, x, z, rot, inside, road)
                    x += step
                z += step
        score, x, z, rot, inside, road = best
        out[gid] = dict(rect=ri, site=sites[gid]['name'], osm=sites[gid]['osm'], **{'from': [round(frm[0], 2), round(frm[1], 2)]},
                        to=[round(x, 1), round(z, 1)], rot=round(rot, 4), inside=round(inside, 3), on_road=round(road, 3))
        print(f'{gid:7s} -> {sites[gid]["name"]:28s} at ({x:7.1f},{z:7.1f}) turn {math.degrees(rot):6.1f} deg  '
              f'inside site {inside:5.1%}  on roads {road:5.1%}  moved {math.hypot(x - frm[0], z - frm[1]) / 1000:.1f} km')

    # the rest of the venue: other plots, its streets and paths, the wrong riverfront road
    names = city['names']
    drop_edges = []
    for i, e in enumerate(city['edges']):
        x = e[7] if len(e) > 7 else 0
        # the airport moves in its own step; Ricky's riverfront promenade is real (the riverfront runs ~8 km on both banks)
        if x and names[e[3]] != 'Gomti Riverfront' and i != 3680:      # 3680: the lane beside Charbagh station, once called Airport Road
            drop_edges.append(i)
    # Ricky also added the venue's own streets as plain roads (no flag); drop those inside the venue too
    VENUE_STREETS = {'Park Road', 'Mall Road', 'Smarak Marg', 'Dino Marg'}
    venue_area = unary_union([plot(V, r).buffer(40) for r in V['r']]).convex_hull
    for i, e in enumerate(city['edges']):
        if i not in drop_edges and names[e[3]] in VENUE_STREETS:
            mid = LineString(list(zip(e[6][0::2], e[6][1::2]))).interpolate(0.5, normalized=True)
            if venue_area.contains(mid):
                drop_edges.append(i)
    drop_edges.sort()
    zone = unary_union([plot(V, r).buffer(25) for r in V['r']] +
                       [LineString(list(zip(city['edges'][i][6][0::2], city['edges'][i][6][1::2]))).buffer(15) for i in drop_edges])
    zone = zone.convex_hull if zone.geom_type == 'MultiPolygon' else zone
    # the airport: Ricky's terminal set goes onto Terminal 3, his runway is drawn along the real runway 09/27
    air = sites.get('airport')
    airport = None
    if air and air['runway']:
        rw = [p for r in air['runway'] for p in r['pts']]
        xs, zs = [p[0] for p in rw], [p[1] for p in rw]
        t3 = next((t for t in air['terminals'] if t['ref'] == 'Terminal 3'), air['terminals'][0])
        tx = sum(p[0] for p in t3['pts']) / len(t3['pts'])
        tz = sum(p[1] for p in t3['pts']) / len(t3['pts'])
        airport = dict(term={'from': [-1399, 2434], 'to': [round(tx, 1), round(tz, 1)]},
                       runway=[round(min(xs), 1), round(max(xs), 1), round(sum(zs) / len(zs), 1)],
                       plane=[round(tx + 600, 1), round(sum(zs) / len(zs), 1)])
        print(f"airport: terminal -> {airport['term']['to']} (Terminal 3), runway x {airport['runway'][0]}..{airport['runway'][1]} at z {airport['runway'][2]}")
    data = dict(v=1, about='Where the venue attractions move (see src/map/relocate.py). p\' = to + R(rot)(p - from).', airport=airport,
                groups=out, drop_rects=[i for i in range(len(V['r'])) if i not in GROUP.values()],
                drop_edges=drop_edges, zone=[round(v, 1) for p in zone.exterior.coords for v in p])
    with open(os.path.join(DATA, 'relocate.json'), 'w') as f:
        json.dump(data, f, separators=(',', ':'))
    print(f'drop: {len(data["drop_rects"])} small plots, {len(drop_edges)} venue streets/paths '
          f'({sorted({names[city["edges"][i][3]] for i in drop_edges})})')


if __name__ == '__main__':
    main()
