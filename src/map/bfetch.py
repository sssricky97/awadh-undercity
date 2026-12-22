# /// script
# requires-python = ">=3.10"
# dependencies = ["osmium>=4"]
# ///
"""Cut building outlines and land use for the map box from the OSM extract (cache/buildings.json, cache/landuse.json).

    uv run src/map/bfetch.py

Only what lies outside Ricky's core square is kept (the core has its own buildings).
"""
import json, os, time

import osmium

from fetch import CACHE, PBF
from proj import BOX, CORE, TILE, box_ll, to_game

LAND = {'residential', 'commercial', 'retail', 'industrial', 'farmland', 'farmyard', 'meadow', 'orchard',
        'grass', 'forest', 'cemetery', 'military', 'railway', 'construction', 'institutional', 'education',
        'religious', 'recreation_ground', 'village_green', 'allotments', 'brownfield', 'greenfield'}
LEIS = {'park', 'garden', 'golf_course', 'stadium', 'pitch', 'sports_centre', 'nature_reserve', 'playground'}


def main():
    s, w, n, e = box_ll()
    cx0, cz0 = CORE['x0'], CORE['z0']
    cx1, cz1 = cx0 + CORE['nx'] * TILE, cz0 + CORE['nz'] * TILE
    keys = osmium.filter.KeyFilter('building', 'landuse', 'leisure', 'amenity', 'natural')
    blds, land = [], []
    t0 = time.time()
    for o in osmium.FileProcessor(PBF).with_locations().with_areas().with_filter(keys):
        if not o.is_area():
            continue
        t = o.tags
        kind = None
        if 'building' in t and t['building'] != 'no':
            kind = 'b'
        elif t.get('landuse') in LAND:
            kind = 'landuse:' + t['landuse']
        elif t.get('leisure') in LEIS:
            kind = 'leisure:' + t['leisure']
        elif t.get('amenity') in ('university', 'college', 'school', 'hospital', 'parking'):
            kind = 'amenity:' + t['amenity']
        elif t.get('natural') in ('wood', 'scrub', 'grassland', 'wetland'):
            kind = 'natural:' + t['natural']
        if not kind:
            continue
        try:
            outer = next(iter(o.outer_rings()))
            ring = [(nd.lon, nd.lat) for nd in outer]
        except (StopIteration, osmium.InvalidLocationError):
            continue
        lon = sum(p[0] for p in ring) / len(ring); lat = sum(p[1] for p in ring) / len(ring)
        if not (w <= lon <= e and s <= lat <= n):
            continue
        pts = [[round(v, 1) for v in to_game(la, lo)] for lo, la in ring]
        mx = sum(p[0] for p in pts) / len(pts); mz = sum(p[1] for p in pts) / len(pts)
        if kind == 'b':
            if cx0 <= mx < cx1 and cz0 <= mz < cz1:
                continue
            lv = t.get('building:levels', '')
            blds.append(dict(p=pts, lv=int(lv) if lv.isdigit() else None, k=t['building'], n=t.get('name', '')))
        else:
            land.append(dict(k=kind, p=pts, n=t.get('name', '')))
    json.dump(blds, open(os.path.join(CACHE, 'buildings.json'), 'w'), separators=(',', ':'))
    json.dump(land, open(os.path.join(CACHE, 'landuse.json'), 'w'), separators=(',', ':'))
    from collections import Counter
    print(f'{len(blds)} buildings outside the core, {sum(1 for b in blds if b["lv"])} with floors; {len(land)} land-use areas; {time.time() - t0:.0f} s')
    print('building kinds', Counter(b['k'] for b in blds).most_common(8))
    print('land use', Counter(l['k'] for l in land).most_common(14))


if __name__ == '__main__':
    main()
