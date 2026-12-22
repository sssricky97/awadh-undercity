# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "shapely>=2", "mapbox_earcut", "matplotlib"]
# ///
"""Build the landmarks made from code: data/lm_<id>.json for each, and data/places3d.json (where they stand).

    uv run src/landmarks/build.py [id ...]     then   cd tools/lm-pack && node pack.mjs

Every solid part is checked against the roads; a building that would block one is reported.
"""
import json, math, os, sys

from shapely.geometry import LineString, Point, Polygon
from shapely.strtree import STRtree

import heritage as H
import modern as M

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', '..', 'data')
S, E, N, W = 0, math.pi / 2, math.pi, -math.pi / 2     # headings: the side the front looks to

# id, name, recipe, x, z, heading ('road' = a gate standing across the nearest road), fact, metres kept clear in front
SITES = [
    ('shahnajaf', 'Shah Najaf Imambara', H.shahnajaf, 1599, -590, S, 'Nawab Ghazi-ud-din Haidar ka maqbara, 1816–17 mein bana', 34),
    ('jama', 'Jama Masjid, Husainabad', H.jama, -2871, -2199.7, E, 'Nawab Muhammad Ali Shah ne banwana shuru kiya', 30),
    ('akbari', 'Akbari Darwaza', H.akbari, -2254, -1012, 'road', 'Chowk ka purana darwaza', 3),
    ('saadat', 'Saadat Ali Khan ka Maqbara', H.saadat, 384, -132, .75, 'Nawab Saadat Ali Khan ka maqbara, Kaiserbagh ke paas', 6),
    ('baradari', 'Safed Baradari', H.baradari, 244, 198, -1.95, 'Nawab Wajid Ali Shah ke Kaiserbagh ka safed mandap', 22),
    ('lakhi', 'Lakhi Darwaza, Kaiserbagh', H.lakhi, 199, 180, 'road', 'Kaiserbagh ke mahalon ka darwaza, kehte hain ek lakh mein bana', 3),
    ('sikandarbagh', 'Sikandar Bagh', H.sikandar, 2236, -338, -2.2, 'Nawab Wajid Ali Shah ka bagh, 1857 ki ladaai ka gawah', 10),
    ('martiniere', 'La Martiniere College', H.martiniere, 2925, 1325, -.55, '1845 mein bana, Claude Martin ki vasiyat se', 40),
    ('dilkusha', 'Dilkusha Kothi', H.dilkusha, 3610, 2085, .6, 'Nawabon ki shikargah, 1857 mein khandahar bani', 20),
    ('kgmu', 'King George Medical University', H.kgmu, -1392, -1452, .385, '1911 mein bana, Lucknow ka mashhoor medical college', 22),
    ('palace', 'Nawab Palace Mall', M.palace, 8209.1, 4893.2, -2.278, 'Shaheed Path ka shahi mall, game mein', 95),
    ('lala', 'Awadh Lala Mall', M.lala, *M.LALA, 'Shehar ka sabse lamba mall, game mein', 130),
    ('ganjmall', 'Ganj Mall', M.ganjmall, *M.GANJ, 'Hazratganj ke paas sheeshe wala mall, game mein', 20),
    ('funmall', 'Fun Mall', M.funmall, *M.FUN, 'Shopping, cinema aur momo', 48),
    ('ekana', 'Ekana Stadium', M.ekana, 8622, 4616.8, -.85, 'International cricket stadium, Shaheed Path ke paas', 60),
    ('highcourt', 'Lucknow High Court', M.highcourt, *M.COURT, 'Allahabad High Court ki Lucknow bench, bada gumbad', 60),
]
DROP = ['fun', 'mega']      # old boxes these replace
# Teele Wali Masjid, the Picture Gallery and Satkhanda stand in Ricky's own old-city models (azad, husn, clock)


def roads():
    c, r = (json.load(open(os.path.join(DATA, f))) for f in ('city.json', 'roads.json'))
    drop = set(json.load(open(os.path.join(DATA, 'relocate.json')))['drop_edges'])
    out = []
    for i, e in enumerate(c['edges']):
        if i not in drop and not (len(e) > 7 and e[7]): out.append((LineString(zip(e[6][::2], e[6][1::2])), e[2], e[0], c['names'][e[3]]))
    for e in r['edges']: out.append((LineString(zip(e[6][::2], e[6][1::2])), e[2], e[0], r['names'][e[3]]))
    return out


def main():
    R = roads(); tree = STRtree([a[0] for a in R]); only = set(sys.argv[1:]); L = []; bad = 0
    for id_, name, fn, x, z, h, fact, front in SITES:
        gate = h == 'road'
        if gate:      # stand on the road, square across it
            k = tree.nearest(Point(x, z)); ln, w = R[k][0], R[k][1]; s = ln.project(Point(x, z)); a, b = ln.interpolate(max(0, s - 3)), ln.interpolate(min(ln.length, s + 3)); p = ln.interpolate(s)
            x, z, h = p.x, p.y, math.atan2(b.x - a.x, b.y - a.y); print(f'  {id_}: across "{R[k][3]}" ({w} m wide)')
        m = fn(); c, n = math.cos(h), math.sin(h); wd = lambda p: (x + p[0] * c + p[1] * n, z - p[0] * n + p[1] * c)
        solid = [[wd(p) for p in q] for q in m.solids]
        for q in solid:
            g = Polygon(q).buffer(0)
            for k in tree.query(g.buffer(12)):
                gap = R[k][0].distance(g) - R[k][1] / 2
                if gap < .4: bad += 1; print(f'  !! {id_}: solid part {gap:.1f} m from the edge of "{R[k][3]}" (class {R[k][2]})')
        xs = [p[0] for q in m.solids for p in q]; zs = [p[1] for q in m.solids for p in q]
        x0, x1, z0, z1 = min(xs) - 3, max(xs) + 3, min(zs) - 3, max(zs) + front
        cx, cz = wd(((x0 + x1) / 2, (z0 + z1) / 2))
        # where you stop to look: the nearest road to a point in front
        fp = Point(wd((0, max(zs) + (0 if gate else 20)))); near = sorted(tree.query(fp.buffer(500)), key=lambda k: R[k][0].distance(fp) + R[k][2] * 3)[0]
        rp = R[near][0].interpolate(R[near][0].project(fp))
        if not only or id_ in only:
            v = m.save(os.path.join(DATA, f'lm_{id_}.json'), x, z, h); print(f'{id_:13s} {m.tris():6d} triangles {v:6d} points, {len(solid)} solid parts, stop {rp.distance(Point(x, z)):.0f} m away')
        clear = [[cx, cz, c, -n, (x1 - x0) / 2, (z1 - z0) / 2]]
        # an open view from the road stop to the building: no shops in between
        dx, dz = cx - rp.x, cz - rp.y; far = math.hypot(dx, dz)
        if not gate and far < 300:
            ux, uz = dx / far, dz / far; off = R[near][1] / 2 + 2.5
            clear.append([rp.x + ux * (far + off) / 2, rp.y + uz * (far + off) / 2, ux, uz, (far - off) / 2, min(26 if far < 190 else 60, (x1 - x0) * .45)])
        L.append(dict(id=id_, n=name, x=round(x, 1), z=round(z, 1), road=[round(rp.x, 1), round(rp.y, 1)], f=fact,
                      clear=[[round(v, 4) for v in q] for q in clear], solid=[[round(v, 1) for p in q for v in p] for q in solid]))
    json.dump(dict(v=1, about='Landmarks built from code (src/landmarks). clear = rectangles [x, z, ux, uz, half length along u, half width] kept free of ordinary houses and trees.', drop=DROP, L=L),
              open(os.path.join(DATA, 'places3d.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
    print(len(L), 'landmarks;', 'no road blocked' if not bad else f'{bad} road conflicts')


if __name__ == '__main__':
    main()
