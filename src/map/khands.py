# /// script
# requires-python = ">=3.10"
# dependencies = ["shapely>=2", "numpy", "matplotlib"]
# ///
"""Borders of Gomti Nagar's khands: src/map/khands/<id>.json (one file each, read by areas.py).

    uv run src/map/khands.py [picture.png]        (after areas.py, roads.py, streets.py; writes proposals into cache/khands.json)
    uv run src/map/khands.py --take vivek         takes one proposal over into src/map/khands/

OSM has outlines of the housing blocks of most khands and only a point for others, with gaps between them. A khand really ends at
a main road, the railway or the river, so the ground is cut into blocks along those lines and every block goes to the khand that
fills most of it; a block shared by several is divided between them. Names written in addresses count as well.
boards: where a lane or road enters the khand, [x, z, heading of someone riding in].
"""
import json, math, os, re, sys
from collections import Counter, defaultdict

import numpy as np
import shapely
from shapely.geometry import LineString, MultiPoint, Point, Polygon
from shapely.ops import polygonize, unary_union

from proj import to_game

HERE = os.path.dirname(os.path.abspath(__file__)); CACHE = os.path.join(HERE, 'cache'); DATA = os.path.join(HERE, '..', '..', 'data')
KH = re.compile(r'\b(V[a-z]+)\s*[Kk]h?and\b')
FIX = {'Vikash': 'Vikas', 'Vijyant': 'Vijayant', 'Vardaan': 'Vardan'}
HI = dict(Vaibhav='वैभव', Vardan='वरदान', Vastu='वास्तु', Vibhav='विभव', Vibhuti='विभूति', Vijay='विजय', Vijayant='विजयंत', Vikalp='विकल्प', Vikas='विकास', Vikrant='विक्रांत', Vinamra='विनम्र', Vinay='विनय',
          Vineet='विनीत', Vipin='विपिन', Vipul='विपुल', Viraj='विराज', Viram='विराम', Virat='विराट', Vishal='विशाल', Vishesh='विशेष', Vishwas='विश्वास', Vivek='विवेक')
GIVE = [('Vipin', 4600, 0),                                        # Ambedkar Park: its address is Vipin Khand
        ('Vishesh', 8360, -760), ('Vibhav', 8880, -700)]             # the strip between their last houses and the railway
poly = lambda r: Polygon(list(zip(r[0::2], r[1::2]))).buffer(0)
load = lambda n: json.load(open(os.path.join(CACHE, n + '.json')))


def seeds():
    """What OSM says about each khand: outlines of housing blocks, points, addresses."""
    G, P = defaultdict(list), defaultdict(list)
    for l in load('landuse'):
        m = KH.search(l['n'] or '')
        if m and len(l['p']) > 3: G[FIX.get(m[1], m[1])].append(Polygon(l['p']).buffer(0))
    for f in load('named'):
        t, g = f['t'], f['g']; x, z = sum(q[0] for q in g) / len(g), sum(q[1] for q in g) / len(g)
        for k in ('name', 'addr:full', 'addr:street', 'addr:suburb', 'addr:place', 'addr:housenumber'):
            m = KH.search(t.get(k, '').title())
            if m: P[FIX.get(m[1], m[1])].append((x, z, 2 if k == 'name' else 1)); break
    for f in load('places')['features']:
        if f['kind'] == 'point':
            m = KH.search(f['tags'].get('name', '').title())
            if m: x, z = to_game(f['geom'][1], f['geom'][0]); P[FIX.get(m[1], m[1])].append((x, z, 3))
    return G, P


def main():
    A = json.load(open(os.path.join(DATA, 'areas.json')))['areas']; R = json.load(open(os.path.join(DATA, 'roads.json'))); NM, R = R['names'], R['edges']; S = load('streets_out')['edges']
    parent = unary_union([poly(p[0]) for a in A if a['id'] in ('gomti-nagar', 'gomti-nagar-extension') for p in a['parts']]).buffer(60).buffer(-60)
    gn = unary_union([poly(p[0]) for a in A if a['id'] == 'gomti-nagar' for p in a['parts']])
    G, P = seeds(); G = {k: unary_union(v) for k, v in G.items() if k in HI}; known = unary_union(list(G.values()))
    for k, L in P.items():          # addresses far from everything else of that khand are mistakes in OSM
        if k not in HI: continue
        ref = G[k] if k in G else MultiPoint([(x, z) for x, z, w in L if w == max(q[2] for q in L)])
        P[k] = [q for q in L if ref.distance(Point(q[:2])) < (260 if k in G else 700) and (k not in G or G[k].contains(Point(q[:2])) or not known.contains(Point(q[:2])))]
    lines = [LineString(list(zip(e[6][0::2], e[6][1::2]))) for e in R if e[0] <= 2]; rail = [LineString([to_game(b, a) for a, b in f['geom']]) for f in load('rail')['features'] if len(f['geom']) > 1]
    cut = unary_union([l for l in lines + rail if l.intersects(parent)] + [parent.boundary if parent.geom_type == 'Polygon' else unary_union([g.boundary for g in parent.geoms])])
    vib = poly(json.load(open(os.path.join(HERE, 'khands', 'vibhuti.json')))['rings'][0]); G.pop('Vibhuti', None); P.pop('Vibhuti', None)      # drawn by hand (OSM has only a point): between Lohia Path, Faizabad Road, Shaheed Path and the railway, after the addresses
    faces = [f for f in polygonize(shapely.node(cut)) if parent.contains(f.representative_point()) and not vib.contains(f.representative_point())]
    nogo = [Polygon(l['p']).buffer(0) for l in load('landuse') if l['k'] in ('leisure:golf_course', 'landuse:farmland', 'landuse:military', 'natural:wetland') and len(l['p']) > 3]; big_open = unary_union(nogo)
    # nobody's khand jumps over the railway, Shaheed Path or Faizabad Road by itself: only where OSM knows it on both sides
    wall = unary_union([l.buffer(4) for l in rail + [LineString(list(zip(e[6][0::2], e[6][1::2]))) for e in R if NM[e[3]] in ('Shaheed Path', 'Shaheed Path Flyover', 'Faizabad Road')]])
    zones = [z for z in parent.buffer(30).difference(wall).geoms if z.area > 20000]
    side = lambda f: max(range(len(zones)), key=lambda i: zones[i].intersection(f).area)
    core = {k: unary_union([g for g in (G.get(k),) if g is not None] + [Point(x, z).buffer(60 if w < 3 else 140) for x, z, w in P.get(k, [])]) for k in HI if k in G or P.get(k)}
    home = {k: {i for i, z in enumerate(zones) if z.intersection(g).area > .12 * g.area} for k, g in core.items()}
    own = defaultdict(list); left = []
    for f in faces:
        if f.area < 300: left.append(f); continue
        g = [q for q in GIVE if f.contains(Point(q[1:]))]
        if len(g) == 1: own[g[0][0]].append(f); continue
        if g:                       # one block, several khands: every bit to the nearest of them and of the khands with houses in it
            for c in shapely.get_parts(shapely.voronoi_polygons(MultiPoint([Point(x, z) for x in np.arange(f.bounds[0], f.bounds[2], 40) for z in np.arange(f.bounds[1], f.bounds[3], 40)]), extend_to=f.envelope.buffer(100))):
                if c.intersects(f): own[min({q[0] for q in g} | {k for k in G if G[k].intersection(f).area > 5000}, key=lambda k: G[k].distance(c.centroid))].append(c.intersection(f))
            continue
        ov = {k: f.intersection(g).area * (1.0 if k in G else .7) for k, g in core.items() if g.intersects(f) and side(f) in home[k]}; ov = {k: v for k, v in ov.items() if v > 400}; s = sum(ov.values())
        if not ov: left.append(f); continue
        top = max(ov, key=ov.get)
        also = [k for k in ov if k != top and f.area > 350000 and any(w >= 2 and f.contains(Point(x, z)) for x, z, w in P.get(k, []))]        # a khand with nothing but its name on the map, in a big block
        if (ov[top] > .82 * s or f.area < 40000) and not also: own[top].append(f); continue
        pts, lab = [], []            # shared block: the line runs half way between what is known of each
        for k in ov:
            if k not in also and ov[k] < .06 * s: continue
            for r in ([f.intersection(core[k])] if f.intersection(core[k]).geom_type == 'Polygon' else [g for g in f.intersection(core[k]).geoms if g.geom_type == 'Polygon']):
                for d in range(0, int(r.exterior.length) + 1, 25): pts.append(r.exterior.interpolate(d)); lab.append(k)
        for c in shapely.voronoi_polygons(MultiPoint(pts), extend_to=f.envelope.buffer(500)).geoms:
            i = min(range(len(pts)), key=lambda i: c.distance(pts[i])); own[lab[i]].append(c.intersection(f))
    # blocks nobody claims go to the neighbour they touch longest, a few times over, but not far away from it
    shape = {k: unary_union(v).buffer(1).buffer(-1) for k, v in own.items()}
    for _ in range(4):
        rest = []
        for f in left:
            t = {k: core[k].distance(f.centroid) for k, g in shape.items() if g.distance(f) < 12 and f.buffer(12).intersection(g).area > 200 and side(f) in home[k]}
            if t and min(t.values()) < 420 and f.intersection(big_open).area < .5 * f.area and (f.area < 3000 or not f.buffer(-14).is_empty): k = min(t, key=t.get); shape[k] = unary_union([shape[k], f.buffer(1)]).buffer(-1)
            else: rest.append(f)
        left = rest
    for k in list(shape):           # an island of one khand in the middle of another is a wrong address
        for q in shapely.get_parts(shape[k]):
            if q.area > 100000: continue
            j = max((j for j in shape if j != k), key=lambda j: shape[j].buffer(12).intersection(q.exterior).length)
            if shape[j].buffer(12).intersection(q.exterior).length > .7 * q.exterior.length: shape[k] = shape[k].difference(q.buffer(.5)); shape[j] = shape[j].union(q.buffer(12, join_style='mitre').difference(unary_union([g for i, g in shape.items() if i != j])))
    out = {}
    for k, g in shape.items():
        g = g.buffer(16, join_style='mitre').buffer(-16, join_style='mitre').buffer(0).difference(unary_union([o for j, o in shape.items() if j != k]))      # its blocks on both sides of a road belong together
        g = g.difference(wall)
        L = sorted(g.geoms if g.geom_type == 'MultiPolygon' else [g], key=lambda q: -q.area); shape[k] = unary_union([Polygon(q.exterior).simplify(4).buffer(0) for q in L if q.area > max(12000, .03 * L[0].area) and (not q.buffer(-22).is_empty)])
    shape['Vibhuti'] = vib; ext = unary_union([poly(p[0]) for a in A if a['id'] == 'gomti-nagar-extension' for p in a['parts']])
    SL = np.array([LineString(list(zip(e[6][0::2], e[6][1::2]))) for e in S]); RL = np.array([LineString(list(zip(e[6][0::2], e[6][1::2]))) for e in R])
    def km_in(L, g): shapely.prepare(g); q = L[shapely.intersects(g, L)]; return float(shapely.length(shapely.intersection(q, g)).sum()) / 1000
    for k, g in shape.items():
        # boards where someone rides in from a main road
        B = []; deep = g.buffer(-7)            # not along a road that is itself the border
        near = [(S[i], SL[i]) for i in np.flatnonzero(shapely.intersects(g.boundary, SL))] + [(R[i], RL[i]) for i in np.flatnonzero(shapely.intersects(g.boundary, RL)) if R[i][0] == 2 and not R[i][7] & 2]
        for e, l in near:
            if e[0] > 3 or not l.crosses(g.boundary): continue
            for p in ([l.intersection(g.boundary)] if l.intersection(g.boundary).geom_type == 'Point' else [q for q in getattr(l.intersection(g.boundary), 'geoms', []) if q.geom_type == 'Point']):
                s = l.project(p)
                for d in (1, -1):
                    a = l.interpolate(max(0, min(l.length, s + d * 14))); q = l.interpolate(max(0, min(l.length, s + d * 8)))
                    on = l.interpolate(max(0, min(l.length, s + d * 60)))
                    if deep.contains(a) and deep.contains(on) and a.distance(p) > 8: B.append([round(a.x, 1), round(a.y, 1), round(math.atan2(a.x - q.x, a.y - q.y), 2), e[2], l.length * (3 if e[0] == 2 else 1)])
        B.sort(key=lambda b: -b[4]); keep = []
        for b in B:
            if all(math.dist(b[:2], c[:2]) > 170 for c in keep): keep.append(b)
        km = km_in(SL, g); mk = km_in(RL, g)
        ad = [q for q in P.get(k, []) if q[2] < 3]; c = g.representative_point()
        out[k.lower()] = dict(id=k.lower(), n=k + ' Khand', hi=HI[k] + ' खंड', rings=[[round(v) for p in list(q.exterior.coords)[:-1] for v in p] for q in (g.geoms if g.geom_type == 'MultiPolygon' else [g])], boards=[b[:4] for b in keep[:8]],
                              check=dict(km2=round(g.area / 1e6, 2), lanes_km=round(km, 1), main_km=round(mk, 1), addresses=len(ad), addresses_inside=sum(g.buffer(40).contains(Point(q[:2])) for q in ad), outline='osm' if k in G else 'point', osm_outline_inside=round(g.intersection(G[k]).area / G[k].area, 2) if k in G else None))
        if ext.intersection(g).area > .5 * g.area: out[k.lower()]['in'] = 'gomti-nagar-extension'
    json.dump(out, open(os.path.join(CACHE, 'khands.json'), 'w'), ensure_ascii=False)
    tot = km_in(SL, gn); cov = unary_union(list(shape.values())); got = km_in(SL, gn.intersection(cov))
    for k in sorted(out): print(f"{out[k]['n']:16s}", out[k]['check'], len(out[k]['boards']), 'boards')
    print(f'lanes of Gomti Nagar inside a khand: {got:.0f} of {tot:.0f} km; overlaps {sum(shape[a].intersection(shape[b]).area for a in shape for b in shape if a < b):.0f} m2')
    if len(sys.argv) > 1 and sys.argv[1].endswith('.png'):
        import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
        fg, ax = plt.subplots(figsize=(17, 13)); cm = plt.get_cmap('tab20')
        for i, (k, g) in enumerate(sorted(shape.items())):
            [ax.fill(*q.exterior.xy, color=cm(i % 20), alpha=.45) for q in (g.geoms if g.geom_type == 'MultiPolygon' else [g])]; ax.annotate(k, (g.representative_point().x, g.representative_point().y), ha='center', weight='bold', fontsize=11)
            if k in G: [ax.plot(*q.exterior.xy, color='k', lw=.6) for q in (G[k].geoms if hasattr(G[k], 'geoms') else [G[k]])]
            for x, z, w in P.get(k, []): ax.plot(x, z, 'o', ms=3 + w, color=cm(i % 20), mec='k')
        for l in lines: ax.plot(*l.xy, color='#666', lw=.8)
        for l in rail: ax.plot(*l.xy, color='brown', lw=.8, ls=':')
        for e in S: ax.plot(e[6][0::2], e[6][1::2], color='#aaa', lw=.25)
        ax.set_xlim(3900, 11600); ax.set_ylim(3300, -2700); ax.set_aspect('equal'); fg.tight_layout(); fg.savefig(sys.argv[1], dpi=75)


if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == '--take':
        d = json.load(open(os.path.join(CACHE, 'khands.json')))[sys.argv[2]]
        with open(os.path.join(HERE, 'khands', sys.argv[2] + '.json'), 'w') as f: json.dump(d, f, ensure_ascii=False, indent=1)
        print('took', d['n'])
    else: main()
