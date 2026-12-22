# /// script
# requires-python = ">=3.10"
# dependencies = ["osmium>=4"]
# ///
"""Find OSM things that say which area they are in: cache/area_evidence.json (#8).

    uv run src/map/evidence.py      (after fetch.py)

A hospital whose address says "Mahanagar", "Hazratganj Police Station", "Aliganj Post Office":
each is a point with the area it names. areas.py uses them to draw the approximate area lines
(the ground nearest such points goes to that area) and to score the lines.
Roads, flyovers and railway lines are skipped: "Daliganj Railway Crossing Flyover" or
"Kanpur Road" are named after where they lead, not where they are.
"""
import json, os, re

import osmium

from fetch import CACHE, PBF
from proj import box_ll, to_game

HERE = os.path.dirname(os.path.abspath(__file__))
SKIP_NAMES = {'chowk'}   # also a plain word ("... Chowk" = square): only addresses count, see below
ALIASES = {'kaiserbagh': 'qaisarbagh', 'quaiserbagh': 'qaisarbagh', 'gomtinagar': 'gomti-nagar',
           'indiranagar': 'indira-nagar', 'aashiyana': 'ashiyana', 'alam bagh': 'alambagh',
           'char bagh': 'charbagh', 'sadar': 'cantonment', 'cantt': 'cantonment'}
KEYS = ('name', 'name:en', 'addr:suburb', 'addr:neighbourhood', 'addr:place', 'addr:district', 'addr:full')


def main():
    spec = json.load(open(os.path.join(HERE, 'areas_list.json')))['areas']
    names = dict(ALIASES)
    for a in spec:
        for n in {a['n'], a.get('osm', a['n'])}:
            n = re.sub(r'\s*\(.*\)', '', n).lower()
            if n not in SKIP_NAMES:
                names[n] = a['id']
    rx = re.compile(r'\b(' + '|'.join(re.escape(k) for k in sorted(names, key=len, reverse=True)) + r')\b', re.I)
    s, w, n, e = box_ll()
    out = []
    for o in osmium.FileProcessor(PBF).with_locations():
        if o.is_relation():
            continue
        t = o.tags
        if 'place' in t or 'highway' in t or 'bridge' in t or ('railway' in t and t['railway'] != 'station'):
            continue
        txt = ' | '.join(t[k] for k in KEYS if k in t)
        m = rx.search(txt) if txt else None
        area = names[m.group(1).lower()] if m else None
        if not m:   # "Chowk" counts only in an address ("addr:suburb=Chowk"), not in "Tedhi Pulia Chowk"
            addr = ' | '.join(t[k] for k in KEYS[2:] if k in t)
            m = re.search(r'\bChowk\b(?! *(chauraha|circle))', addr, re.I) if addr else None
            area = 'chowk' if m else None
        if not area:
            continue
        try:
            if o.is_node():
                lon, lat = o.location.lon, o.location.lat
            else:
                pts = [(nd.lon, nd.lat) for nd in o.nodes]
                lon = sum(p[0] for p in pts) / len(pts)
                lat = sum(p[1] for p in pts) / len(pts)
        except osmium.InvalidLocationError:
            continue
        if not (s < lat < n and w < lon < e):
            continue
        x, z = to_game(lat, lon)
        out.append(dict(a=area, x=round(x), z=round(z),
                        id=('n' if o.is_node() else 'w') + str(o.id), t=txt[:80]))
    with open(os.path.join(CACHE, 'area_evidence.json'), 'w') as f:
        json.dump(out, f, ensure_ascii=False, separators=(',', ':'))
    print(len(out), 'points that name their area')


if __name__ == '__main__':
    main()
