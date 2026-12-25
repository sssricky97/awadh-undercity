# /// script
# requires-python = ">=3.10"
# dependencies = ["osmium>=4"]
# ///
"""Get the OpenStreetMap data the map builder needs, for the whole map box.

    uv run src/map/fetch.py            # download the extract if missing, then cut the layers
    uv run src/map/fetch.py --update   # download a fresh extract first

Source: Geofabrik's India central-zone extract (it contains Lucknow, ~350 MB, updated daily).
The public Overpass servers were too busy for city-sized queries, and later phases
(every building in the box) would be far too big for them anyway.

Writes src/map/cache/<layer>.json (not in git). Each file:
  {"fetched": "<extract date>", "bbox": [s, w, n, e], "features": [...]}
A feature is {"id": "w123", "tags": {...}, "kind": "point"|"line"|"area", "geom": ...}
with coordinates as [lon, lat]: a point, a list of points, or for areas a list of
polygons, each a list of rings (outer first).
Map data (c) OpenStreetMap contributors, ODbL.
"""
import json, os, re, subprocess, sys, time
from datetime import datetime, timezone

import osmium

from proj import box_ll

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, 'cache')
URL = 'https://download.geofabrik.de/asia/india/central-zone-latest.osm.pbf'
PBF = os.path.join(CACHE, 'central-zone-latest.osm.pbf')

MAJOR = re.compile(r'^(motorway|trunk|primary|secondary|tertiary)(_link)?$')
MINOR = re.compile(r'^(unclassified|residential|living_street|service|pedestrian)$')
PLACE = re.compile(r'^(suburb|neighbourhood|quarter|locality|village|hamlet)$')


def layer_of(tags, kind):
    """Which layer(s) an object belongs to."""
    out = []
    if PLACE.match(tags.get('place', '')):
        out.append('places')
    if kind == 'area' and (tags.get('boundary') == 'administrative' and tags.get('admin_level', '') in
                           ('8', '9', '10', '11') or 'ward' in tags.get('name', '').lower()):
        out.append('bounds')
    if kind == 'line' and MAJOR.match(tags.get('highway', '')):
        out.append('roads')
    if kind == 'line' and MINOR.match(tags.get('highway', '')):
        out.append('streets')   # smaller streets and galis
    if kind == 'line' and tags.get('waterway') in ('river', 'canal'):
        out.append('water')
    if kind == 'area' and tags.get('natural') == 'water' and ('name' in tags or tags.get('water') == 'river'):
        out.append('water')   # named lakes and ponds, and the river's water area (usually unnamed)
    if kind == 'area' and tags.get('waterway') == 'riverbank':
        out.append('water')
    if 'riverfront' in tags.get('name', '').lower() and kind in ('area', 'line'):
        out.append('water')   # Gomti RiverFront Park and riverfront roads
    if kind == 'line' and tags.get('railway') == 'rail':
        out.append('rail')
    return out


def download():
    os.makedirs(CACHE, exist_ok=True)
    print('downloading', URL, flush=True)
    tmp = PBF + '.part'
    subprocess.run(['curl', '-sSL', '-f', '-o', tmp, URL], check=True)
    os.replace(tmp, PBF)


def ll(nd):
    return [round(nd.lon, 6), round(nd.lat, 6)]


def main():
    if '--update' in sys.argv or not os.path.exists(PBF):
        download()
    s, w, n, e = box_ll()
    inside = lambda lon, lat: w <= lon <= e and s <= lat <= n
    layers = {k: [] for k in ('places', 'bounds', 'roads', 'streets', 'water', 'rail')}
    keys = osmium.filter.KeyFilter('place', 'boundary', 'highway', 'waterway', 'natural', 'railway', 'name', 'water')
    t0 = time.time()
    fp = osmium.FileProcessor(PBF).with_locations().with_areas().with_filter(keys)
    for o in fp:
        if o.is_node():
            tags = dict(o.tags)
            if not tags.get('place') or not o.location.valid() or not inside(o.location.lon, o.location.lat):
                continue
            for L in layer_of(tags, 'point'):
                layers[L].append({'id': f'n{o.id}', 'tags': tags, 'kind': 'point', 'geom': ll(o.location)})
        elif o.is_way():
            tags = dict(o.tags)
            ls = layer_of(tags, 'line')
            if not ls:
                continue
            try:
                pts = [ll(nd) for nd in o.nodes]
            except osmium.InvalidLocationError:
                continue
            if not any(inside(*p) for p in pts):
                continue
            for L in ls:
                layers[L].append({'id': f'w{o.id}', 'tags': tags, 'kind': 'line', 'geom': pts})
        elif o.is_area():
            tags = dict(o.tags)
            ls = layer_of(tags, 'area')
            if not ls:
                continue
            polys = []
            try:
                for outer in o.outer_rings():
                    rings = [[ll(nd) for nd in outer]]
                    for inner in o.inner_rings(outer):
                        rings.append([ll(nd) for nd in inner])
                    polys.append(rings)
            except osmium.InvalidLocationError:
                continue
            if not any(inside(*p) for poly in polys for p in poly[0]):
                continue
            src = ('w' if o.from_way() else 'r') + str(o.orig_id())
            for L in ls:
                layers[L].append({'id': src, 'tags': tags, 'kind': 'area', 'geom': polys})
    made = datetime.fromtimestamp(os.path.getmtime(PBF), timezone.utc).date().isoformat()
    for name, feats in layers.items():
        path = os.path.join(CACHE, name + '.json')
        with open(path, 'w') as f:
            json.dump({'fetched': made, 'bbox': [s, w, n, e], 'features': feats}, f)
        print(f'{name:7s} {len(feats):6d} features  {os.path.getsize(path) / 1e6:5.1f} MB')
    print(f'done in {time.time() - t0:.0f} s')


if __name__ == '__main__':
    main()
