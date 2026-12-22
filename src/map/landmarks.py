"""Build data/landmarks.json: each game landmark (LMN in src/game.js) next to its real position.

    python3 src/map/landmarks.py

Real positions are in landmarks_real.json (from OSM via find.py). The output lists, for every
landmark, the game position, the real position (game x/z) and how far apart they are.
"""
import json, math, os, re

from proj import to_game

HERE = os.path.dirname(os.path.abspath(__file__))
GAME = os.path.join(HERE, '..', 'game.js')
OUT = os.path.join(HERE, '..', '..', 'data', 'landmarks.json')
OK = 120  # metres: closer than this counts as in the right place (or inside the real site outline, see sites.py)


def game_landmarks():
    src = open(GAME, encoding='utf-8').read()
    body = re.search(r'const LMN=\[(.*?)\];', src, re.S).group(1)
    out = []
    for m in re.finditer(r"\['(\w+)','([^']*)',(-?[\d.]+),(-?[\d.]+),", body):
        out.append((m.group(1), m.group(2), float(m.group(3)), float(m.group(4))))
    return out


SITES_PATH = os.path.join(HERE, 'cache', 'sites.json')
SITES = json.load(open(SITES_PATH)) if os.path.exists(SITES_PATH) else {}


def in_ring(ring, x, z):
    c = False
    for (x1, z1), (x2, z2) in zip(ring, ring[1:] + ring[:1]):
        if (z1 > z) != (z2 > z) and x < (x2 - x1) * (z - z1) / (z2 - z1) + x1:
            c = not c
    return c


def moved(key, gx, gz):
    """Apply data/relocate.json (the game moves venue attractions to their real sites when it loads)."""
    path = os.path.join(HERE, '..', '..', 'data', 'relocate.json')
    if not os.path.exists(path):
        return gx, gz
    R = json.load(open(path))
    if key == 'airport' and R.get('airport'):
        t = R['airport']['term']
        return gx + t['to'][0] - t['from'][0], gz + t['to'][1] - t['from'][1]
    g = R['groups'].get(key)
    if not g:
        return gx, gz
    dx, dz, c, s = gx - g['from'][0], gz - g['from'][1], math.cos(g['rot']), math.sin(g['rot'])
    return g['to'][0] + dx * c - dz * s, g['to'][1] + dx * s + dz * c


def main():
    real = json.load(open(os.path.join(HERE, 'landmarks_real.json')))['real']
    rows = []
    for key, name, gx, gz in game_landmarks():
        gx, gz = moved(key, gx, gz)
        r = real.get(key, {})
        row = dict(id=key, n=name, game=[round(gx), round(gz)], real_n=r.get('n'), osm=r.get('osm'),
                   note=r.get('note', ''))
        if r.get('ll'):
            x, z = to_game(*r['ll'])
            d = math.hypot(x - gx, z - gz)
            inside = 'ring' in SITES.get(key, {}) and in_ring(SITES[key]['ring'], gx, gz)
            row.update(real=[round(x), round(z)], off=round(d), ok=d <= OK or inside)
            if inside:
                row['note'] = (row['note'] + ' ' if row['note'] else '') + '(inside the real site outline)'
        else:
            row.update(real=None, off=None, ok=None)
        rows.append(row)
    with open(OUT, 'w') as f:
        json.dump(dict(v=1, ok_within=OK, landmarks=rows), f, ensure_ascii=False, separators=(',', ':'))
    for r in rows:
        state = 'no real match' if r['ok'] is None else ('ok' if r['ok'] else 'WRONG')
        off = '' if r['off'] is None else f"{r['off']:6d} m"
        print(f"  {r['n']:24s} {off:>9s}  {state:13s} {r['note']}")
    print('wrote', os.path.relpath(OUT))


if __name__ == '__main__':
    main()
