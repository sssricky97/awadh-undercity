# /// script
# requires-python = ">=3.10"
# dependencies = ["osmium>=4"]
# ///
"""Search the OSM extract for named things inside the map box.

    uv run src/map/find.py Daliganj "Kapoorthala" ...

Prints each match with its OSM type/id, main tag and game x/z, so places that OSM
has no `place=` point for (Daliganj, Lalbagh...) can be located from stations,
junctions, markets or schools that carry the name.
"""
import os, sys

import osmium

from proj import box_ll, to_game
from fetch import PBF

MAIN = ('place', 'railway', 'highway', 'junction', 'amenity', 'shop', 'landuse', 'building', 'leisure',
        'public_transport', 'office', 'tourism', 'historic')


def main():
    words = [w.lower() for w in sys.argv[1:]]
    if not words:
        raise SystemExit(__doc__)
    s, w, n, e = box_ll()
    fp = osmium.FileProcessor(PBF).with_locations().with_filter(osmium.filter.KeyFilter('name'))
    hits = []
    for o in fp:
        nm = o.tags.get('name', '')
        low = nm.lower()
        if not any(x in low for x in words):
            continue
        if o.is_node():
            lon, lat = o.location.lon, o.location.lat
        elif o.is_way():
            try:
                pts = [(nd.lon, nd.lat) for nd in o.nodes]
            except osmium.InvalidLocationError:
                continue
            lon = sum(p[0] for p in pts) / len(pts)
            lat = sum(p[1] for p in pts) / len(pts)
        else:
            continue
        if not (w <= lon <= e and s <= lat <= n):
            continue
        kind = next((f'{k}={o.tags[k]}' for k in MAIN if k in o.tags), '')
        x, z = to_game(lat, lon)
        hits.append((nm, f'{o.type_str()}{o.id}', kind, round(x), round(z)))
    for h in sorted(hits):
        print(f'{h[0][:48]:48s} {h[1]:13s} {h[2][:28]:28s} x={h[3]:6d} z={h[4]:6d}')


if __name__ == '__main__':
    main()
