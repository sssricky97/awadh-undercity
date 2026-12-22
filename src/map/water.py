# /// script
# requires-python = ">=3.10"
# dependencies = ["shapely>=2"]
# ///
"""Build data/water.json: the Gomti's water area, lakes and ponds, canals and the riverfront park.

    uv run src/map/water.py        (after fetch.py)

Output (game metres, x east, z south):
{"v": 1, "fetched", "box",
 "river": [part, ...],                    the Gomti's water area (and Kukrail where mapped)
 "lakes": [{"n", "parts"}],               named lakes and ponds
 "canals": [{"n", "line"}],               canals and small rivers as centre lines
 "parks": [{"n", "parts"}]}               riverfront park(s)
A part is a list of rings (outer first), each a flat list [x, z, x, z, ...].
"""
import json, os

from shapely.geometry import LineString, Polygon, box
from shapely.ops import unary_union

from proj import box_xz, to_game

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', '..', 'data', 'water.json')


def xz(ring):
    return [to_game(lat, lon) for lon, lat in ring]


def poly(f):
    ps = []
    for rings in f['geom']:
        p = Polygon(xz(rings[0]), [xz(r) for r in rings[1:]])
        ps.append(p if p.is_valid else p.buffer(0))
    return unary_union(ps)


def flat(ring):
    return [v for x, z in ring.coords for v in (round(x, 1), round(z, 1))]


def parts(g, tol=1.5):
    out = []
    for p in ([g] if g.geom_type == 'Polygon' else list(g.geoms)):
        if p.area < 50:
            continue
        p = p.simplify(tol)
        out.append([flat(p.exterior)] + [flat(r) for r in p.interiors])
    return out


def main():
    w = json.load(open(os.path.join(HERE, 'cache', 'water.json')))
    x0, z0, x1, z1 = box_xz()
    frame = box(x0, z0, x1, z1)
    river, lakes, canals, parks = [], [], [], []
    for f in w['features']:
        t = f['tags']
        name = t.get('name', '')
        if 'riverfront' in name.lower():
            if f['kind'] == 'area':
                parks.append(dict(n=name, parts=parts(poly(f).intersection(frame))))
            continue
        if f['kind'] == 'area' and (t.get('water') == 'river' or t.get('waterway') == 'riverbank'):
            river.append(poly(f))
        elif f['kind'] == 'area':
            g = poly(f).intersection(frame)
            if not g.is_empty:
                lakes.append(dict(n=name, parts=parts(g)))
        elif f['kind'] == 'line' and t.get('waterway') in ('canal', 'river') and 'gomti' not in name.lower():
            g = LineString(xz(f['geom'])).intersection(frame)
            for l in (g.geoms if hasattr(g, 'geoms') else [g]):
                if l.geom_type == 'LineString' and l.length > 20:
                    canals.append(dict(n=name, line=flat(l.simplify(2))))
    r = unary_union(river).intersection(frame)
    # one park can come twice (as a way and as an area); keep one per name
    seen, uniq = set(), []
    for p in parks:
        if p['n'] not in seen:
            seen.add(p['n'])
            uniq.append(p)
    data = dict(v=1, fetched=w['fetched'], box=[x0, z0, x1, z1],
                about='Water of Lucknow. Map data (c) OpenStreetMap contributors, ODbL.',
                river=parts(r), lakes=lakes, canals=canals, parks=uniq)
    with open(OUT, 'w') as f:
        json.dump(data, f, ensure_ascii=False, separators=(',', ':'))
    print(f'river {r.area / 1e6:.2f} km2 in {len(data["river"])} parts, {len(lakes)} lakes, '
          f'{len(canals)} canal lines, parks: {[p["n"] for p in uniq]}')
    print('wrote', os.path.relpath(OUT), f'{os.path.getsize(OUT) / 1e3:.0f} kB')


if __name__ == '__main__':
    main()
