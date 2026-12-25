# /// script
# requires-python = ">=3.10"
# dependencies = ["osmium>=4"]
# ///
"""Cut the Lucknow metro (stations and tracks) from the OSM extract: cache/metro.json.

    uv run src/map/metro_fetch.py      then   uv run src/landmarks/metro.py
"""
import json, os

import osmium

from fetch import CACHE, PBF
from proj import box_ll, to_game


def main():
    s, w, n, e = box_ll()
    st, tr = {}, []
    for o in osmium.FileProcessor(PBF).with_locations().with_filter(osmium.filter.KeyFilter('railway', 'station', 'subway')):
        t = dict(o.tags)
        if o.is_node():
            if t.get('railway') == 'station' and (t.get('station') == 'subway' or t.get('subway') == 'yes') and w < o.location.lon < e and s < o.location.lat < n:
                st[t.get('name:en') or t.get('name')] = [round(v, 1) for v in to_game(o.location.lat, o.location.lon)]
        elif o.is_way() and t.get('railway') == 'subway':
            try:
                p = [[round(v, 1) for v in to_game(q.lat, q.lon)] for q in o.nodes]
            except osmium.InvalidLocationError:
                continue
            tr.append(dict(tn=1 if t.get('tunnel') else 0, sv=t.get('service', ''), p=p))
    json.dump(dict(st=st, tr=tr), open(os.path.join(CACHE, 'metro.json'), 'w'))
    print(len(st), 'stations', len(tr), 'track pieces')


if __name__ == '__main__':
    main()
