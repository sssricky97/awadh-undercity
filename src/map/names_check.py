# /// script
# requires-python = ">=3.10"
# dependencies = ["osmium>=4"]
# ///
"""Check that no invented name in names.json is used by a real place in the map box.

Names marked "allow" (local nicknames, descriptive names, public places) are listed but not checked.

    uv run src/map/names_check.py

Reads every name in the OSM extract inside the box (name, name:en, name:hi, alt_name,
old_name, brand). An invented name fails if a real name equals it, or shares its
distinctive word (generic words such as mall, park, chaat, ghar don't count).
"""
import json, os, re, sys

import osmium

from proj import box_ll
from fetch import PBF

HERE = os.path.dirname(os.path.abspath(__file__))
KEYS = ('name', 'name:en', 'name:hi', 'alt_name', 'old_name', 'brand', 'official_name')
GENERIC = set('''mall park bagh udyan duniya ghar corner bhandar adda nukkad chaat chai tea coffee
kebab kabab biryani kulfi sweets mishthan thaal handi the and of shop store cafe restaurant
baithak rasoi रसोई बाग उद्यान घर मॉल कॉर्नर भंडार अड्डा नुक्कड़ चाट चाय कॉफ़ी बिरयानी कुल्फ़ी मिष्ठान थाल हांडी बैठक दुनिया'''.split())


def words(s):
    return [w for w in re.findall(r'[\w\u0900-\u097F]+', s.lower()) if len(w) > 2]


def main():
    spec = json.load(open(os.path.join(HERE, 'names.json')))
    ours = [(v['n'], v['hi']) for v in list(spec['landmarks'].values()) + spec['shops'] if 'allow' not in v]
    for v in spec['landmarks'].values():
        if 'allow' in v:
            print(f"  allowed {v['n']}: {v['allow']}")
    s, w, n, e = box_ll()
    real = {}
    fp = osmium.FileProcessor(PBF).with_locations().with_filter(osmium.filter.KeyFilter(*KEYS))
    for o in fp:
        if o.is_node():
            loc = o.location
            if not (loc.valid() and w <= loc.lon <= e and s <= loc.lat <= n):
                continue
        elif o.is_way():
            try:
                nd = o.nodes[0]
                if not (w <= nd.lon <= e and s <= nd.lat <= n):
                    continue
            except (osmium.InvalidLocationError, IndexError):
                continue
        else:
            continue
        for k in KEYS:
            v = o.tags.get(k)
            if v:
                real.setdefault(v.lower(), f'{o.type_str()}{o.id} {k}={v}')
    print(f'{len(real)} real names in the box')
    bad = 0
    for en, hi in ours:
        hits = []
        for name in (en, hi):
            low = name.lower()
            if low in real:
                hits.append('same name: ' + real[low])
            for wd in words(name):
                if wd in GENERIC:
                    continue
                for r, src in real.items():
                    if wd in words(r):
                        hits.append(f'word "{wd}": {src}')
                        break
        print(f'  {"FAIL" if hits else "ok  "} {en} / {hi}')
        for h in hits[:4]:
            print('        ', h)
        bad += bool(hits)
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
