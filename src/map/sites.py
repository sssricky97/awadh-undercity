# /// script
# requires-python = ">=3.10"
# dependencies = ["osmium>=4"]
# ///
"""Cut the outlines of the real sites the game's attractions move to (cache/sites.json).

    uv run src/map/sites.py

Ways are the OSM objects found with find.py; their outlines are written in game metres.
"""
import json, os

import osmium

from fetch import CACHE, PBF
from proj import to_game

SITES = {  # game id -> OSM way (closed outline)
    'hathi': 211343722,   # Ambedkar Memorial Park
    'dino': 508418521,    # Janeshwar Mishra Park (Lucknow's real dinosaur park is inside it)
    'prerna': 1462556400, # Rashtra Prerna Sthal
    'fun': 390999298,     # Fun Republic Mall
    'mega': 1108297857,   # Phoenix Palassio / Lulu side of Shaheed Path
    'lu': 212818836,      # Lucknow University campus (only checked, not moved)
}


def main():
    want = {v: k for k, v in SITES.items()}
    out = {}
    fp = osmium.FileProcessor(PBF).with_locations().with_filter(osmium.filter.IdFilter(list(want))).with_filter(osmium.filter.EntityFilter(osmium.osm.WAY))
    for o in fp:
        if o.is_way() and o.id in want:
            out[want[o.id]] = dict(osm=o.id, name=o.tags.get('name', ''),
                                   ring=[[round(v, 1) for v in to_game(n.lat, n.lon)] for n in o.nodes])
    # Amausi airport: the runway and terminals (the game's airport moves onto the real runway)
    air = dict(runway=[], terminals=[])
    keys = osmium.filter.TagFilter(('aeroway', 'runway'), ('aeroway', 'terminal'))
    for o in osmium.FileProcessor(PBF).with_locations().with_filter(keys):
        if not o.is_way():
            continue
        pts = [[round(v, 1) for v in to_game(n.lat, n.lon)] for n in o.nodes]
        xs, zs = [p[0] for p in pts], [p[1] for p in pts]
        if not (-8000 < min(xs) < 0 and 8000 < min(zs) < 13000):
            continue
        kind = o.tags.get('aeroway')
        (air['runway'] if kind == 'runway' else air['terminals']).append(dict(osm=o.id, ref=o.tags.get('ref', o.tags.get('name', '')), pts=pts))
    # roads inside the airport (terminal access, car parks): our main-road set leaves these out
    roads = []
    ok = {'service', 'unclassified', 'residential', 'tertiary', 'secondary', 'primary', 'trunk'}
    for o in osmium.FileProcessor(PBF).with_locations().with_filter(osmium.filter.KeyFilter('highway')):
        if not o.is_way() or o.tags.get('highway') not in ok or o.tags.get('service') in ('parking_aisle', 'driveway'):
            continue
        try:
            pts = [[round(v, 1) for v in to_game(n.lat, n.lon)] for n in o.nodes]
        except osmium.InvalidLocationError:
            continue
        if all(-6000 < x < -1400 and 9300 < z < 10900 for x, z in pts):
            roads.append(dict(osm=o.id, hw=o.tags['highway'], name=o.tags.get('name', ''), oneway=o.tags.get('oneway') == 'yes', pts=pts))
    air['roads'] = roads
    out['airport'] = air
    with open(os.path.join(CACHE, 'sites.json'), 'w') as f:
        json.dump(out, f)
    for k, v in out.items():
        if k == 'airport':
            print(f'airport runways {[r["ref"] for r in v["runway"]]}, terminals {[t["ref"] for t in v["terminals"]]}, {len(v["roads"])} roads inside')
        else:
            print(f'{k:7s} {v["name"]:32s} {len(v["ring"])} points')
    missing = set(SITES) - set(out) - {'airport'}
    if missing:
        raise SystemExit(f'missing: {missing}')


if __name__ == '__main__':
    main()
