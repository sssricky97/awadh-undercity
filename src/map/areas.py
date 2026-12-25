# /// script
# requires-python = ">=3.10"
# dependencies = ["shapely>=2"]
# ///
"""Build data/areas.json: the major areas of Lucknow as shapes, plus smaller places as points.

    uv run src/map/areas.py        (after fetch.py)

Rules (agreed 22 Dec 2026, see docs/lucknow-map-plan.md):
- An area whose OSM place has a real outline uses that outline as it is (src "osm").
- Every other area gets an approximate shape (src "approx"): space is shared out to the
  nearest area centre (Voronoi), the Gomti is a hard edge, real outlines are cut out,
  and no shape reaches more than MAX_R from its centre (the rest stays outskirts).
  All approx lines are corrected later (#8).
- Other OSM places (suburb, neighbourhood, locality...) are kept as level-2 points with
  the level-1 area they fall in, for phase 2 (#9). OSM outlines of small places are kept
  as level-2 shapes (src "osm").

Output (game metres, x east, z south):
{"v": 1, "fetched": ..., "box": [x0, z0, x1, z1],
 "areas":  [{"id", "n", "hi", "lv", "src", "c": [x, z], "parts": [part, ...], "note", "in", "gate"}],
 "points": [{"n", "hi", "lv": 2, "kind", "c": [x, z], "in": "<area id>"}]}
A part is a list of rings, each a flat list [x, z, x, z, ...]: the outer ring first, then holes.
Most areas have one part; an area cut by the river or a real outline can have several.
`in` (level 2 only) is the level-1 area it lies in. `gate`: name boards where roads enter it, [x, z, heading of someone riding in, road width].
"""
import glob, json, math, os, re

import shapely
from shapely.geometry import LineString, MultiLineString, MultiPoint, Point, Polygon, box
from shapely.ops import linemerge, split, unary_union

from names_hi import hindi_of

from proj import box_xz, to_game

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, 'cache')
OUT = os.path.join(HERE, '..', '..', 'data', 'areas.json')
MAX_R = 4000      # metres: an approximate area never reaches further than this from its centre
SIMPLIFY = 4      # metres

# Sub-areas (level 2, #9): OSM's named residential outlines (khands, sectors, blocks, colonies,
# villages) and its place points. Housing societies and builder names are left out (naming rule).
SUB_WORDS = re.compile(r'\b(khand|sector|block|colony|nagar|puram|puri|palli|purwa|vihar)\b', re.I)
SUB_SKIP = re.compile(r'apartment|appartment|aparment|hostel|institute|villa|bhawan|court|castle|residency|'
                      r'heights|homes|states|city|greens|eternia|plaza|flats|lane|market|complex|road|'
                      r'settlements|inn|vista|world|crest|waterscapes|manhattan|plumeria|aadyant|fountain|'
                      r'udyan|grace|enclave|omaxe|eldeco|sahara|ansal|shalimar|rohtas|metro|kendranchal', re.I)
SUB_FIX = {'Vijyant Khand': 'Vijayant Khand', 'Vastu Khan': 'Vastu Khand', 'विराम खंड': 'Viram Khand',
           'Block-A': 'Block A', 'Sector C - Vivekanand Puri ward': 'Sector C, Vivekanand Puri',
           'Nishat Ganj': None, 'Narahi': None, 'Lucknow Cantonment Area': None, 'pasi ka purwa': 'Pasi ka Purwa', 'Postal and Telecom colony': 'Postal and Telecom Colony'}
SUB_PAD = 160     # metres a sub-area reaches past its OSM outline (roads around it)
SUB_POINT = 320   # radius for a sub-area known only as a point


def load(name):
    with open(os.path.join(CACHE, name + '.json')) as f:
        return json.load(f)


def ring_xz(ring):
    return [to_game(lat, lon) for lon, lat in ring]


def poly_of(feature):
    parts = []
    for rings in feature['geom']:
        outer = ring_xz(rings[0])
        holes = [ring_xz(r) for r in rings[1:]]
        p = Polygon(outer, holes)
        parts.append(p if p.is_valid else p.buffer(0))
    return unary_union(parts)


def gomti(water):
    lines = []
    for f in water['features']:
        t = f['tags']
        name = (t.get('name', '') + ' ' + t.get('name:en', '')).lower()
        if f['kind'] == 'line' and t.get('waterway') == 'river' and 'gomti' in name:
            lines.append(LineString([to_game(lat, lon) for lon, lat in f['geom']]))
    if not lines:
        raise SystemExit('Gomti not found in water.json')
    return linemerge(MultiLineString(lines))


def flat(ring):
    return [v for x, z in ring.coords for v in (round(x), round(z))]


def geom_out(g):
    """Polygon or MultiPolygon -> list of polys, each a list of flat rings."""
    polys = [g] if g.geom_type == 'Polygon' else list(g.geoms)
    out = []
    for p in polys:
        if p.area < 2000:  # drop slivers under 0.2 ha
            continue
        p = p.simplify(SIMPLIFY)
        out.append([flat(p.exterior)] + [flat(r) for r in p.interiors])
    return out


EV_R = 3000       # metres: evidence further than this from its area's centre is a namesake elsewhere


def evidence(A):
    """OSM points that name their area (cache/area_evidence.json), cleaned. With AREAS_HOLDOUT=1
    every other point is kept back for the score only."""
    path = os.path.join(CACHE, 'area_evidence.json')
    if not os.path.exists(path):
        print('no cache/area_evidence.json (run evidence.py): lines from centres only')
        return dict(train=[], test=[])
    C = {a['id']: a['c'] for a in A}
    ev = [e for e in json.load(open(path)) if e['a'] in C and math.dist(C[e['a']], (e['x'], e['z'])) <= EV_R]
    # drop a lone point that sits nearer three other centres than its own (a branch office named
    # after its head office...) unless another point naming the same area is close by
    keep = []
    for e in ev:
        p = (e['x'], e['z'])
        own = math.dist(C[e['a']], p)
        closer = sum(1 for k, c in C.items() if k != e['a'] and math.dist(c, p) < own)
        mates = sum(1 for f in ev if f is not e and f['a'] == e['a'] and math.dist(p, (f['x'], f['z'])) < 600)
        if closer < 3 or mates:
            keep.append(e)
    hold = os.environ.get('AREAS_HOLDOUT') == '1'
    test = [e for i, e in enumerate(keep) if hold and i % 2]
    train = [e for i, e in enumerate(keep) if not (hold and i % 2)]
    if os.environ.get('AREAS_NOEV') == '1':      # compare: lines from centres only
        train = []
    return dict(train=train, test=test or keep, all=ev)


def score(A, ev):
    """Share of evidence points (EV_R of their centre) that fall inside the area they name."""
    pts = ev.get('test') or []
    if not pts:
        return
    ok, miss = 0, {}
    for e in pts:
        p = Point(e['x'], e['z'])
        got = next((a['id'] for a in A if a['shape'].contains(p)), None)
        if got == e['a']:
            ok += 1
        else:
            miss[e['a']] = miss.get(e['a'], 0) + 1
    print(f'evidence inside the area it names: {ok}/{len(pts)} = {ok / len(pts):.0%}'
          + (' (held-out half)' if os.environ.get('AREAS_HOLDOUT') == '1' else '')
          + f'; misses by area: {dict(sorted(miss.items(), key=lambda kv: -kv[1]))}')


SNAP_MAX = 5e6    # m2: blocks bigger than this (outskirts) keep their nearest-centre split


def snap_to_roads(A, banks, frame, ev=()):
    """Cut the box into blocks along main roads, railways and the river; a block mostly in one
    area goes to it whole, so borders run along real roads rather than straight Voronoi lines."""
    lines = [b.boundary for b in banks]
    for f in load('roads')['features']:
        if f['kind'] == 'line' and re.match(r'(trunk|primary|secondary)$', f['tags'].get('highway', '')):
            lines.append(LineString([to_game(lat, lon) for lon, lat in f['geom']]))
    for f in load('rail')['features']:
        t = f['tags']
        if f['kind'] == 'line' and t.get('railway') == 'rail' and t.get('service') is None:
            lines.append(LineString([to_game(lat, lon) for lon, lat in f['geom']]))
    every = [b for b in shapely.polygonize(list(shapely.get_parts(unary_union(lines)))).geoms
             if frame.contains(b.representative_point())]
    blocks = [b for b in every if b.area < SNAP_MAX]
    moved = 0
    for b in blocks:
        cs = [a for a in A if b.contains(Point(a['c']))]
        if len(cs) > 1:
            continue
        share = sorted(((a['shape'].intersection(b).area, a) for a in A if a['shape'] is not None), key=lambda t: -t[0])
        if not share or share[0][0] <= 0:
            continue
        votes = {}   # places in the block that name their area vote first
        for e in ev:
            if b.contains(Point(e['x'], e['z'])):
                votes[e['a']] = votes.get(e['a'], 0) + 1
        top = max(votes, key=votes.get) if votes else None
        byid = {a['id']: a for a in A}
        if cs and top and top != cs[0]['id']:
            continue          # the places say otherwise: keep the finer split
        if cs:
            win = cs[0]
        elif top and byid[top]['shape'] is not None and byid[top]['shape'].distance(b) < 1:
            win = byid[top]
        elif share[0][0] >= 0.5 * b.area:
            win = share[0][1]
        else:
            continue
        for _, a in share:
            if a is win:
                a['shape'] = a['shape'].union(b)
            elif a['shape'].intersects(b):
                a['shape'] = a['shape'].difference(b)
        moved += 1
    for a in A:
        a['shape'] = a['shape'].buffer(0)
    print(f'{len(blocks)} road blocks, {moved} given whole to one area')
    return every


def sub_name(n):
    n = SUB_FIX.get(n.strip(), n.strip())
    if not n:
        return None
    if n.islower():
        n = n.title()
    n = re.sub(r'\s+-\s+(\w+)$', r' \1', n)            # "Viraj Khand - 5", "Sector - C"
    n = re.sub(r'^(Sector|Block)[- ]+(\w+)$', r'\1 \2', n)
    return n


def sub_cores(places, taken, frame):
    """Named residential outlines and place points -> one core shape per sub-area."""
    land = load('landuse')
    raw = []
    for l in land:
        if l['k'] != 'landuse:residential' or not l['n']:
            continue
        n = sub_name(l['n'])
        if not n or n.lower() in taken or SUB_SKIP.search(n):
            continue
        if not (SUB_WORDS.search(n) or re.fullmatch(r'[A-Z][a-z]+', n)):
            continue
        g = Polygon(l['p']).buffer(0)
        if g.area > 3000 and frame.contains(g.centroid):
            raw.append(dict(n=n, g=g, src='osm', hi=''))
    for f in places['features']:
        if f['kind'] != 'point' or not f['tags'].get('name'):
            continue
        n = sub_name(f['tags']['name'])
        if not n or n.lower() in taken or SUB_SKIP.search(n):
            continue
        lon, lat = f['geom']
        p = Point(to_game(lat, lon))
        if frame.contains(p):
            hi = f['tags'].get('name:hi', '') or (f['tags']['name'] if re.search('[\u0900-\u097F]', f['tags']['name']) else '')
            raw.append(dict(n=n, g=p.buffer(SUB_POINT - SUB_PAD), src='point', hi=hi))
    # pieces with the same name less than 600 m apart are one sub-area; an outline beats a point
    out = []
    for n in sorted({r['n'] for r in raw}):
        rs = [r for r in raw if r['n'] == n]
        blob = unary_union([r['g'].buffer(300) for r in rs])
        for comp in (blob.geoms if hasattr(blob, 'geoms') else [blob]):
            mine = [r for r in rs if comp.contains(r['g'].representative_point())]
            if any(r['src'] == 'osm' for r in mine):
                hi = next((r['hi'] for r in mine if r['hi']), '')
                mine = [r for r in mine if r['src'] == 'osm']
            else:
                hi = next((r['hi'] for r in mine if r['hi']), '')
            out.append(dict(n=n, g=unary_union([r['g'] for r in mine]), src=mine[0]['src'], hi=hi))
    return out


def sub_shapes(subs, by_id):
    """Each sub-area takes the ground nearer to it than to any other sub-area of the same major
    area, up to SUB_PAD past its outline, so the roads around a khand belong to it too."""
    W = json.load(open(os.path.join(HERE, 'hindi_words.json')))['words']
    res, seen = [], {}
    for pid in sorted({sb['in'] for sb in subs}):
        parent = by_id[pid]['shape']
        mine = [sb for sb in subs if sb['in'] == pid]
        if len(mine) == 1:
            cells = {0: parent}
        else:
            pts, lab = [], []
            for k, sb in enumerate(mine):
                for ring in ([sb['g']] if sb['g'].geom_type == 'Polygon' else list(sb['g'].geoms)):
                    ext = ring.exterior
                    for d in range(0, int(ext.length) + 1, 40):
                        q = ext.interpolate(d)
                        pts.append(q); lab.append(k)
            vor = shapely.voronoi_polygons(MultiPoint(pts), extend_to=parent.envelope.buffer(SUB_PAD * 4))
            tree = shapely.STRtree(pts)
            groups = {}
            for cell in vor.geoms:
                hit = tree.query(cell, predicate='contains')
                if len(hit):
                    groups.setdefault(lab[hit[0]], []).append(cell)
            cells = {k: unary_union(v) for k, v in groups.items()}
        drawn = unary_union([sb['ring'] for sb in mine if sb.get('ring')] or [Point(0, 0).buffer(0)])
        for k, sb in enumerate(mine):
            if sb.get('ring'):          # drawn by hand: all of it, except the outlines OSM knows inside
                g = sb['ring'].intersection(parent).difference(unary_union([o['g'] for o in subs if o is not sb and o['src'] == 'osm' and not re.search(r' Khand\b', o['n'])] or [Point(0, 0).buffer(0)]))
            elif k not in cells:
                continue
            else:
                g = cells[k].buffer(0).intersection(sb['g'].buffer(SUB_PAD)).intersection(parent)
                if g.intersects(drawn):
                    g = g.difference(drawn.difference(sb['g']))
            parts = geom_out(g)
            if not parts:
                continue
            slug = re.sub(r'[^a-z0-9]+', '-', sb['n'].lower()).strip('-')
            seen[slug] = seen.get(slug, 0) + 1
            gate = [b for b in sb.get('gate') or [] if g.contains(Point(b[:2]))]
            c = sb['g'].representative_point()
            res.append(dict(id='sub-' + slug + ('' if seen[slug] == 1 else f'-{seen[slug]}'), n=sb['n'],
                            hi=sb['hi'] or hindi_of(sb['n'], W), lv=2, src=sb['src'],
                            c=[round(c.x), round(c.y)], parts=parts, **({'gate': gate} if gate else {}), **{'in': pid}))
    return res


def main():
    spec = json.load(open(os.path.join(HERE, 'areas_list.json')))['areas']
    places = load('places')
    water = load('water')
    x0, z0, x1, z1 = box_xz()
    frame = box(x0, z0, x1, z1)

    by_name = {}
    for f in places['features']:
        n = f['tags'].get('name')
        if n:
            by_name.setdefault(n.lower(), []).append(f)

    # 1. centres and real outlines
    A = []
    for s in spec:
        a = dict(id=s['id'], n=s['n'], hi=s.get('hi', ''), note=s.get('note', ''), real=None, r=s.get('r', MAX_R))
        fs = by_name.get(s.get('osm', '').lower(), [])
        outline = next((f for f in fs if f['kind'] == 'area'), None)
        point = next((f for f in fs if f['kind'] == 'point'), None)
        if outline:
            a['real'] = poly_of(outline).intersection(frame)
        if s.get('land'):          # a named land-use outline (the Cantonment's military land)
            lu = [Polygon(l['p']).buffer(0) for l in load('landuse') if l['n'] == s['land']]
            if not lu:
                raise SystemExit(f'{s["id"]}: no land use named "{s["land"]}"')
            a['real'] = unary_union(lu).intersection(frame)
        if 'at' in s:
            a['c'] = tuple(s['at'])
        elif point:
            lon, lat = point['geom']
            a['c'] = to_game(lat, lon)
        elif a['real'] is not None:
            a['c'] = a['real'].representative_point().coords[0]
        else:
            raise SystemExit(f'{s["id"]}: no OSM place "{s.get("osm")}" and no "at"')
        if not a['hi']:
            a['hi'] = (point or outline or {}).get('tags', {}).get('name:hi', '')
        A.append(a)
    ids = {a['id'] for a in A}

    # 2. split the box along the Gomti; areas only grow on their own bank
    river = gomti(water)
    banks = [g for g in split(frame, river).geoms] if river.intersects(frame) else [frame]
    real_all = unary_union([a['real'] for a in A if a['real'] is not None])

    # Seeds: each area's centre plus the OSM things that name it (evidence.py), so a line falls
    # between "Hazratganj Police Station" and "Narhi ..." rather than midway between two centres.
    ev = evidence(A)
    side = lambda g: min(range(len(banks)), key=lambda i: banks[i].distance(g.representative_point()))
    for a in A:
        a['shape'] = None
        a['side'] = side(Point(a['c']))   # leftovers are never given to an area across the river
    for bank in banks:
        members = [a for a in A if bank.buffer(1).contains(Point(a['c']))]
        if not members:
            continue
        mid = {a['id'] for a in members}
        seeds = [(Point(a['c']), a['id']) for a in members]
        seeds += [(Point(e['x'], e['z']), e['a']) for e in ev['train'] if e['a'] in mid and bank.contains(Point(e['x'], e['z']))]
        if len(members) == 1:
            cells = {members[0]['id']: bank}
        else:
            pts = [p for p, _ in seeds]
            vor = shapely.voronoi_polygons(MultiPoint(pts), extend_to=bank)
            tree, groups = shapely.STRtree(pts), {}
            for cell in vor.geoms:
                hit = tree.query(cell, predicate='intersects')
                hit = [h for h in hit if cell.buffer(0.5).contains(pts[h])]
                if hit:
                    groups.setdefault(seeds[hit[0]][1], []).append(cell)
            cells = {k: unary_union(v) for k, v in groups.items()}
        for a in members:
            c = Point(a['c'])
            shape = cells[a['id']].intersection(bank).intersection(c.buffer(a['r'], 64))
            # keep only the pieces joined to the centre or holding real evidence (no stray islands)
            parts = shape.geoms if hasattr(shape, 'geoms') else [shape]
            keep = [g for g in parts if g.distance(c) < 1 or g.area > 250_000]
            shape = unary_union(keep) if keep else shape
            a['shape'] = shape if a['shape'] is None else a['shape'].union(shape)

    # 2b. borders follow the main roads, railways and the river instead of straight lines
    every = snap_to_roads(A, banks, frame, ev['train'])
    # an area with a short reach ('r') ends at the road blocks around it, not in a circle
    for a in A:
        if a['r'] < MAX_R and a['real'] is None:
            disk = Point(a['c']).buffer(a['r'], 64)
            near = [b for b in every if b.intersection(disk).area >= 0.4 * b.area]
            keep = unary_union(near + [Point(a['c']).buffer(a['r'] * 0.6, 64)])
            a['shape'] = a['shape'].intersection(keep).buffer(0)

    # 2c. a small locality ('small': metres) keeps only that much; the rest goes to the neighbour it touches most
    for s_ in spec:
        if not s_.get('small'):
            continue
        a = next(q for q in A if q['id'] == s_['id'])
        keep = a['shape'].intersection(Point(a['c']).buffer(s_['small'], 64)).difference(unary_union(
            [Point(e['x'], e['z']).buffer(150) for e in ev['train'] if e['a'] != a['id']] or [Point(0, 0).buffer(0)]))
        rest, a['shape'] = a['shape'].difference(keep), keep
        for piece in (rest.geoms if hasattr(rest, 'geoms') else [rest]):
            if piece.is_empty:
                continue
            best = max((q for q in A if q is not a and q['shape'] is not None and q['side'] == side(piece)),
                       key=lambda q: piece.buffer(2).intersection(q['shape'].boundary).length)
            best['shape'] = best['shape'].union(piece)

    # 3. real outlines win: cut them out of everyone else
    for a in A:
        if a['real'] is not None:
            leftover = a['shape'].difference(a['real'])
            a['shape'] = a['real']
            a['src'] = 'osm'
            a['leftover'] = leftover
        else:
            a['shape'] = a['shape'].difference(real_all)
            a['src'] = 'approx'
    # what a real area gave up goes to the approx neighbour it touches most
    for a in A:
        lo = a.pop('leftover', None)
        if lo is None or lo.is_empty:
            continue
        for piece in (lo.geoms if hasattr(lo, 'geoms') else [lo]):
            best, touch = None, 0
            for b in A:
                if b['src'] != 'approx' or b['side'] != side(piece):
                    continue
                t = piece.buffer(2).intersection(b['shape'].boundary).length
                if t > touch:
                    best, touch = b, t
            if best is not None:
                best['shape'] = best['shape'].union(piece)

    # 3b. sub-areas (#9): gather them, then let an area claim the ones its spec names (an
    # approximate line that put Gomti Nagar's khands in Chinhat is moved to take them in)
    taken = {s.get('osm', '').lower() for s in spec} | {a['n'].lower() for a in A}
    mine = json.load(open(os.path.join(HERE, 'areas_list.json'))).get('subs', [])      # at = only a point
    # Gomti Nagar's khands: one file each in khands/ (made by khands.py), instead of what OSM has of them ("Viraj Khand", "Viraj Khand 5"...)
    mine += [json.load(open(p)) for p in sorted(glob.glob(os.path.join(HERE, 'khands', '*.json')))]
    ringed = [x['n'] for x in mine if 'rings' in x]
    shape = lambda x: unary_union([Polygon(list(zip(r[0::2], r[1::2]))).buffer(0) for r in x['rings']])
    subs = [s for s in sub_cores(places, taken, frame) if not any(s['n'] == n or s['n'].startswith(n + ' ') for n in ringed)] + \
           [dict(n=x['n'], hi=x.get('hi', ''), src='approx' if 'rings' in x else 'point', gate=[b[:4] for b in x.get('boards', [])], at_in=x.get('in'),
                 g=shape(x).buffer(-20) if 'rings' in x else Point(x['at']).buffer(SUB_POINT - SUB_PAD), ring=shape(x) if 'rings' in x else None) for x in mine]
    by_id = {a['id']: a for a in A}
    claims = [(re.compile(s['claims']), s['id']) for s in spec if s.get('claims')]
    theirs = lambda pid: unary_union([Point(e['x'], e['z']).buffer(250) for e in ev['train'] if e['a'] != pid] or [Point(0, 0).buffer(0)])
    bank_of = lambda g: next((b for b in banks if b.contains(g.representative_point())), frame)
    for sb in subs:
        sb['in'] = sb.get('at_in') or next((i for rx, i in claims if rx.search(sb['n'])), None)
        if sb['in']:
            reach = (sb.get('ring') or sb['g'].buffer(SUB_PAD)).intersection(bank_of(sb['g']))
            if not sb.get('ring'): reach = reach.difference(theirs(sb['in']))
            for a in A:
                a['shape'] = a['shape'].union(reach) if a['id'] == sb['in'] else a['shape'].difference(reach)
    # close the gaps between a claiming area and the khands it took, on its own bank only
    for pid in {i for _, i in claims}:
        a0 = by_id[pid]
        sh = a0['shape']
        add = sh.buffer(300).buffer(-300).difference(sh).intersection(bank_of(Point(a0['c']).buffer(1))).difference(theirs(pid))
        for a in A:
            a['shape'] = a['shape'].union(add) if a is a0 else a['shape'].difference(add)
    for sb in subs:
        if not sb['in']:
            c = sb['g'].representative_point()
            sb['in'] = next((a['id'] for a in A if a['shape'].contains(c)), None)
    subs = [sb for sb in subs if sb['in']]
    sub_out = sub_shapes(subs, by_id)
    score(A, ev)

    # 4. level-2 points and small real outlines
    level1 = unary_union([a['shape'] for a in A])
    inside_of = lambda p: next((a['id'] for a in A if a['shape'].contains(p)), None)
    points, small = [], []
    for f in places['features']:
        t = f['tags']
        n = t.get('name')
        if not n or n.lower() in taken:
            continue
        if f['kind'] == 'point':
            lon, lat = f['geom']
            x, z = to_game(lat, lon)
            if not frame.contains(Point(x, z)):
                continue
            points.append(dict(n=n, hi=t.get('name:hi', ''), lv=2, kind=t.get('place', ''),
                               c=[round(x), round(z)], **{'in': inside_of(Point(x, z))}))
        elif f['kind'] == 'area':
            g = poly_of(f).intersection(frame)
            if g.is_empty:
                continue
            c = g.representative_point()
            small.append(dict(id='osm-' + f['id'], n=n, hi=t.get('name:hi', ''), lv=2, src='osm',
                              c=[round(c.x), round(c.y)], parts=geom_out(g), note='OSM outline',
                              **{'in': inside_of(c)}))

    out = []
    for a in A:
        parts = geom_out(a['shape'])
        e = dict(id=a['id'], n=a['n'], hi=a['hi'], lv=1, src=a['src'],
                 c=[round(a['c'][0]), round(a['c'][1])], parts=parts)
        if a['note']:
            e['note'] = a['note']
        out.append(e)
    data = dict(v=1, fetched=places['fetched'], box=[x0, z0, x1, z1],
                about='Areas of Lucknow. src osm = real OSM outline; approx = drawn by areas.py, '
                      'to be corrected (#8). Map data (c) OpenStreetMap contributors, ODbL.',
                areas=out + small + sub_out, points=points)
    with open(OUT, 'w') as f:
        json.dump(data, f, ensure_ascii=False, separators=(',', ':'))

    km2 = lambda g: g.area / 1e6
    for a in A:
        over = a['shape'].difference(banks[a['side']].buffer(60)).area / 1e6
        if a['src'] == 'approx' and over > .02:
            print(f'  WARNING {a["id"]} reaches {over:.2f} km2 across the river')
    print(f'{len(out)} major areas ({sum(a["src"] == "osm" for a in out)} with real OSM outlines), '
          f'{len(small)} small OSM outlines, {len(points)} level-2 points')
    print(f'{len(sub_out)} sub-areas ({sum(1 for q in sub_out if not q["hi"])} without Hindi: '
          f'{sorted({q["n"] for q in sub_out if not q["hi"]})})')
    print(f'box {km2(frame):.0f} km2, covered by major areas {km2(level1):.0f} km2')
    for a in A:
        print(f'  {a["id"]:24s} {a["src"]:6s} {km2(a["shape"]):6.2f} km2')
    print('wrote', os.path.relpath(OUT), f'{os.path.getsize(OUT) / 1e3:.0f} kB')


if __name__ == '__main__':
    main()
