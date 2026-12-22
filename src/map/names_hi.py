"""Hindi road names for the street signs: data/road_names.json.

    python3 src/map/names_hi.py

Each English road name is written word by word from hindi_words.json. If a word is not in the
list, OSM's own Hindi name is used if there is one; otherwise the sign stays English-only.
Names that are really adverts (taxi, travels...) get no sign at all.
"""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', '..', 'data')


def hindi_of(n, W=None):
    """English name -> Hindi, word by word from hindi_words.json; '' if a word is missing."""
    if W is None:
        W = json.load(open(os.path.join(HERE, 'hindi_words.json')))['words']
    words = n.replace(';', ' / ').replace('(', ' ( ').replace(')', ' ) ').replace(',', ' , ').split()
    hi = []
    for w in words:
        m = re.fullmatch(r"([A-Za-z][A-Za-z.'-]*?)(-?)(\d*)([A-Z]?)", w)
        if w in ('-', '/', '(', ')', ','):
            hi.append(w)
        elif w in W:
            hi.append(W[w])
        elif m and m.group(1) in W:
            hi.append(W[m.group(1)] + m.group(2) + m.group(3) + (W.get(m.group(4), '') if m.group(4) else ''))
        elif w.isdigit():
            hi.append(w)
        else:
            return ''
    return ' '.join(hi).replace('( ', '(').replace(' )', ')').replace(' ,', ',')


def main():
    D = json.load(open(os.path.join(HERE, 'hindi_words.json')))
    W, skip = D['words'], {w.lower() for w in D['skip_names_with']}
    city = json.load(open(os.path.join(DATA, 'city.json')))
    roads = json.load(open(os.path.join(DATA, 'roads.json')))
    osm_hi = {n: h for n, h in zip(roads['names'], roads['names_hi']) if n and h}
    names = sorted({n for n in city['names'] if n} | {n for n in roads['names'] if n})
    out, eng_only, no_sign = {}, [], []
    for n in names:
        if re.search('[\u0900-\u097F]', n):          # already Hindi
            out[n] = {'hi': n, 'en': ''}
            continue
        words = n.replace(';', ' / ').replace('(', ' ( ').replace(')', ' ) ').split()
        if any(w.lower().strip('.') in skip for w in words):
            out[n] = {'sign': 0}
            no_sign.append(n)
            continue
        hi = hindi_of(n, W)
        ok = bool(hi)
        if ok:
            out[n] = {'hi': hi}
        elif n in osm_hi:
            out[n] = {'hi': osm_hi[n]}
        else:
            out[n] = {'hi': ''}
            eng_only.append(n)
    with open(os.path.join(DATA, 'road_names.json'), 'w') as f:
        json.dump(out, f, ensure_ascii=False, separators=(',', ':'))
    print(f'{len(out)} names: {sum(1 for v in out.values() if v.get("hi"))} with Hindi, {len(eng_only)} English only, {len(no_sign)} without a sign')
    print('English only:', eng_only)
    print('no sign:', no_sign)
    print('samples:', [(k, out[k]['hi']) for k in ['Shaheed Path', 'Mahatma Gandhi Marg', 'Kanpur-Lucknow Road', 'Faizabad Road', 'Ashok Marg', 'Rana Pratap Marg', 'Lucknow Outer Ring Road'] if k in out])


if __name__ == '__main__':
    main()
