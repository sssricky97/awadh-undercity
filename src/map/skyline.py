# /// script
# requires-python = ">=3.10"
# dependencies = ["shapely>=2"]
# ///
"""The developed side of Lucknow: tall offices and apartment towers along Shaheed Path, round Ekana, in Golf City and Gomti Nagar Extension.

    uv run src/map/skyline.py        (after tiles.py; changes only the region files it touches, running it twice changes nothing more)

A few houses near the big road make way for one tower that stands where they stood, front on the same line. Nothing is put on a road,
lane, park, water or near a landmark. Purana Lucknow is left alone.
"""
import base64, glob, json, math, os, random, struct
from collections import defaultdict

from shapely.geometry import LineString, Point, Polygon
from shapely.ops import unary_union
from shapely.strtree import STRtree

from buildings import NOGO
from proj import CORE, TILE

HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.join(HERE, '..', '..', 'data')
GLASS = [(150, 178, 186), (120, 146, 160), (206, 212, 214), (92, 116, 140), (188, 176, 156), (70, 84, 98), (226, 228, 228)]
PALE = [(238, 232, 218), (226, 230, 232), (240, 226, 206), (214, 220, 226), (232, 214, 194)]
# where: roads by name or a circle, metres to the side, metres between offices and between apartment towers
ZONES = [dict(road=('Shaheed Path', 'Shaheed Path Flyover'), out=95, office=70, tower=170), dict(at=(8450, 4750), r=1100, out=0, office=75, tower=120)]
AREAS = {'sushant-golf-city': (130, 150), 'gomti-nagar-extension': (120, 135)}


def box(x, z, a, w, d, m=0):
    c, s = math.cos(a), math.sin(a); return Polygon([(x + c * u - s * v, z + s * u + c * v) for u, v in ((-w / 2 - m, -d / 2 - m), (w / 2 + m, -d / 2 - m), (w / 2 + m, d / 2 + m), (-w / 2 - m, d / 2 + m))])


def main():
    R = json.load(open(os.path.join(DATA, 'roads.json'))); S = json.load(open(os.path.join(HERE, 'cache', 'streets_out.json')))['edges']; ln = lambda e: LineString(list(zip(e[6][0::2], e[6][1::2])))
    main_ = [(ln(e), e[2], R['names'][e[3]]) for e in R['edges'] if e[0] <= 2]; hard = [l.buffer(w / 2 + 2.2) for l, w, _ in main_] + [ln(e).buffer(e[2] / 2 + .9) for e in S if len(e[6]) > 3]
    zone = [(unary_union([l.buffer(z['out']) for l, w, n in main_ if n in z['road']]) if 'road' in z else Point(z['at']).buffer(z['r']), z['office'], z['tower']) for z in ZONES]
    for a in json.load(open(os.path.join(DATA, 'areas.json')))['areas']:
        if a['id'] in AREAS: zone.append((unary_union([Polygon(list(zip(p[0][0::2], p[0][1::2]))).buffer(0) for p in a['parts']]), *AREAS[a['id']]))
    P3 = json.load(open(os.path.join(DATA, 'places3d.json')))
    for l in P3['L']:
        for x, z, ux, uz, hl, hw in [c[:6] for c in l['clear']]: hard.append(box(x, z, math.atan2(uz, ux), 2 * hl, 2 * hw, 4))
    hard += [Polygon(l['p']).buffer(0) for l in json.load(open(os.path.join(HERE, 'cache', 'landuse.json'))) if l['k'] in NOGO and len(l['p']) > 3]
    keep = STRtree(hard); big = STRtree([l for l, _, _ in main_]); whole = unary_union([z[0] for z in zone]); wx0, wz0, wx1, wz1 = whole.bounds
    files, B = {}, []          # B: [row, file, tile] of every building there
    for f in sorted(glob.glob(os.path.join(DATA, 'o_*.json'))):
        i0, j0 = (int(v) for v in os.path.basename(f)[2:-5].split('_')); T = json.load(open(f)); hit = False
        for k, t in T.items():
            if k == '_s' or not t.get('b'): continue
            i, j = (int(v) for v in k.split(',')); ox, oz = CORE['x0'] + i * TILE, CORE['z0'] + j * TILE
            if ox > wx1 or ox + TILE < wx0 or oz > wz1 or oz + TILE < wz0: continue
            v = struct.unpack('<%dH' % (len(base64.b64decode(t['b'])) // 2), base64.b64decode(t['b'])); hit = True
            for q in range(0, len(v), 13): r = v[q:q + 13]; B.append([[ox + r[0] / 10, oz + r[1] / 10, r[2] / 1000, r[3] / 10, r[4] / 10, *r[5:]], f, k, r])
        if hit: files[f] = T
    tree = STRtree([box(*b[0][:5]) for b in B]); gone, new, spots = set(), [], {0: defaultdict(list), 1: defaultdict(list)}
    def far(kind, x, z, m):
        c = (int(x // 200), int(z // 200)); return all(math.dist(p, (x, z)) >= m for i in (-1, 0, 1) for j in (-1, 0, 1) for p in spots[kind][c[0] + i, c[1] + j])
    def note(kind, x, z): spots[kind][int(x // 200), int(z // 200)].append((x, z))
    for b in B:
        if b[0][5] >= 6 and b[0][3] >= 18: note(0 if b[0][12] == 3 else 1, *b[0][:2])
    n = [0, 0]; done = []
    for q in sorted(range(len(B)), key=lambda q: (round(B[q][0][0]), round(B[q][0][1]))):
        if q in gone: continue
        x, z, a, w, d = B[q][0][:5]; p = Point(x, z); zz = next((k for k in zone if k[0].contains(p)), None)
        if not zz or B[q][0][5] >= 6: continue
        rnd = random.Random(f'{round(x)},{round(z)}'); gap = big.geometries[big.nearest(p)].distance(p)
        for kind in ((0,) if gap < 26 else (1,) if gap < 230 else ()):
            if not far(kind, x, z, zz[1 + kind] * rnd.uniform(.8, 1.3)) or not far(1 - kind, x, z, 34): continue
            W, D = (rnd.uniform(24, 36), rnd.uniform(17, 23)) if kind == 0 else (rnd.uniform(20, 25), rnd.uniform(16, 19))
            cx, cz = x - math.sin(a) * (D - d) / 2, z + math.cos(a) * (D - d) / 2; F = box(cx, cz, a, W, D)          # front stays where the house had it
            if len(keep.query(F, 'intersects')) or any(F.intersects(o) for o in done): continue
            lv = rnd.choice((6, 7, 7, 8, 9, 10, 11)) if kind == 0 else rnd.choice((11, 12, 13, 14, 15, 17, 19)); col = rnd.choice(GLASS if kind == 0 else PALE)
            gone |= {int(k) for k in tree.query(F.buffer(1.2), 'intersects')}; done.append(F.buffer(2)); note(kind, cx, cz); n[kind] += 1
            new.append(([cx, cz, a, W, D, lv, 7, rnd.choice((10, 11, 12)) if kind == 0 else 15, *col, rnd.randrange(65535), 3 if kind == 0 else 0], F)); break
    rows, dirty = defaultdict(list), set()
    for q, b in enumerate(B):
        if q in gone: dirty.add((b[1], b[2]))
        else: rows[b[1], b[2]].append(b[3])
    # weathered old-city houses do not belong here either: showrooms on the main roads, houses with yards behind
    m = 0
    for q, b in enumerate(B):
        r = b[0]
        if q in gone or r[12] not in (0, 1) or r[5] > 7 and r[7] == 15 or not whole.contains(Point(r[0], r[1])): continue
        rnd = random.Random(f'm{round(r[0])},{round(r[1])}'); gap = big.geometries[big.nearest(Point(r[0], r[1]))].distance(Point(r[0], r[1])); L = rows[b[1], b[2]]; i = L.index(b[3])
        if gap < 30 and r[3] >= 6: t = (*b[3][:5], max(r[5], rnd.choice((2, 3, 3, 4, 5))), 7, rnd.choice((10, 11, 12)), *rnd.choice(GLASS), b[3][11], 3)
        elif r[3] >= 8.5 and r[4] >= 10: t = (*b[3][:5], rnd.choice((1, 1, 2)), 8, 15, *rnd.choice(PALE), b[3][11], 2)
        else: t = (*b[3][:6], 8, 15, *rnd.choice(PALE), b[3][11], b[3][12])
        if t != b[3]: L[i] = t; dirty.add((b[1], b[2])); m += 1
    index = {k: f for f, T in files.items() for k in T}
    for r, F in new:
        i, j = int((r[0] - CORE['x0']) // TILE), int((r[1] - CORE['z0']) // TILE); k = f'{i},{j}'; f = index.get(k)
        if not f: continue
        ox, oz = CORE['x0'] + i * TILE, CORE['z0'] + j * TILE; rows[f, k].append((round((r[0] - ox) * 10), round((r[1] - oz) * 10), round(r[2] * 1000), round(r[3] * 10), round(r[4] * 10), *r[5:])); dirty.add((f, k))
        files[f][k]['t'] = [t for t in files[f][k]['t'] if not F.buffer(1.5).contains(Point(t[1], t[2]))]
    for f, k in dirty: v = [min(65535, max(0, int(u))) for r in rows[f, k] for u in r]; files[f][k]['b'] = base64.b64encode(struct.pack('<%dH' % len(v), *v)).decode() if v else ''
    F_ = {f for f, _ in dirty}
    for f in F_: json.dump(files[f], open(f, 'w'), separators=(',', ':'), ensure_ascii=False)
    print(m, 'old houses made new;', end=' '); print(f'{n[0]} offices, {n[1]} apartment towers in place of {len(gone)} houses; {len(F_)} of {len(glob.glob(os.path.join(DATA, "o_*.json")))} region files changed')


if __name__ == '__main__': main()
