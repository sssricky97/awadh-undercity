# /// script
# requires-python = ">=3.10"
# dependencies = ["shapely>=2"]
# ///
"""City bus routes along the real roads: data/bus_routes.json.

    uv run src/map/bus_routes.py        (after roads.py)

Numbers and order of stops: the published Lucknow city bus list (getbus.blogspot.com, 7 Dec 2013, the same 32 routes on lucknowonline.in). It is old;
Wikipedia's metro pages still name 11, 12, 15, 23, 24, 31, 33, 45, 66 and 68 for these stops. Stops stand where OpenStreetMap has the place; the way
between two stops is the shortest one along main roads. A stop or a route can be changed in the two tables here.
Output: {"r": [[number, first stop, last stop, first in Hindi, last in Hindi, [x, z, x, z ...]], ...]}
"""
import heapq, json, math, os
from collections import defaultdict

from shapely.geometry import LineString

HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.join(HERE, '..', '..', 'data')
S = dict(scooter=(-6100, 10900, 'Scooter India', 'स्कूटर इंडिया'), krishna=(-3797, 6482), alam=(-2254, 3819, 'Alambagh', 'आलमबाग'), char=(-560, 2250, 'Charbagh', 'चारबाग'), vidhan=(1308, 997), burl=(730, 1370), ganj=(1500, 600), sikandar=(2138, -265),
         nishat=(2690, -1950), poly=(6531, -2262), chinhat=(9596, -2407), bbd=(12500, -3500, 'BBD', 'बीबीडी'), gol=(2735, -2200, 'Gol Market', 'गोल मार्केट'), kapoor=(1820, -3205), engg=(1168, -7038, 'Engineering College', 'इंजीनियरिंग कॉलेज'),
         vikas=(3384, -4559), gudamba=(4302, -8448, 'Gudamba', 'गुडंबा'), munshi=(6540, -3857, 'Munshipulia', 'मुंशीपुलिया'), indira=(5600, -3300), patrakar=(6902, 51), ambedkar=(4300, -180), dalibagh=(2803, 402), sgpgi=(795, 11585, 'SGPGI', 'एसजीपीजीआई'),
         telibagh=(1389, 7999), iim=(-3171, -9273, 'IIM', 'आईआईएम'), kaiser=(-175, -4), daliganj=(-240, -2469), north=(800, -10900, 'Bakshi Ka Talab', 'बख्शी का तालाब'), husain=(431, 1612), medical=(-1556, -1306), balaganj=(-4993, -2551, 'Balaganj', 'बालागंज'),
         dubagga=(-7357, -2364, 'Dubagga', 'दुबग्गा'), smarak=(-163, -1145), chowk=(-2100, -1150), thakur=(-3932, -2398), rajaji=(-5313, 1419, 'Rajajipuram', 'राजाजीपुरम'), mawaiya=(-1999, 3063), viraj=(9300, 160, 'Viraj Khand', 'विराज खंड'),
         lohia=(7103, -1705), rdso=(-3559, 3765, 'RDSO', 'आरडीएसओ'), rajni=(-341, 8333, 'Rajni Khand', 'रजनी खंड'), malhaur=(10912, -290, 'Malhaur', 'मल्हौर'))
R = {'11': 'scooter krishna alam char vidhan sikandar dalibagh ambedkar patrakar chinhat bbd', '11A': 'malhaur patrakar dalibagh ganj char alam sgpgi', '12': 'bbd chinhat poly nishat sikandar ganj burl char alam krishna scooter', '15': 'char alam rdso',
     '23': 'gudamba vikas nishat sikandar ganj char alam rajni', '24': 'engg munshi indira nishat sikandar ganj burl char alam krishna scooter', '24A': 'alam char ganj nishat gol indira munshi', '31': 'alam char ganj nishat gol kapoor engg iim',
     '33': 'engg kapoor gol nishat sikandar ganj burl char alam krishna scooter', '35': 'char burl kaiser daliganj north', '44': 'alam char husain burl kaiser medical balaganj', '45': 'viraj lohia poly nishat sikandar ganj burl char alam rajni',
     '46': 'sgpgi telibagh alam char husain kaiser smarak chowk thakur dubagga', '66': 'gol nishat sikandar ganj burl char mawaiya rajaji'}


def main():
    G, at = defaultdict(list), {}; K = lambda p: (round(p[0] / 8), round(p[1] / 8)); drop = set(json.load(open(os.path.join(DATA, 'relocate.json')))['drop_edges'])
    for f in ('roads.json', 'city.json'):
        for i, e in enumerate(json.load(open(os.path.join(DATA, f)))['edges']):
            if e[0] > (3 if f == 'city.json' else 2) or f == 'city.json' and i in drop: continue
            p = [tuple(e[6][k:k + 2]) for k in range(0, len(e[6]), 2)]; cost = (1, 1.05, 1.25, 2.4)[e[0]]
            for a, b in zip(p, p[1:]):
                n = max(1, math.ceil(math.dist(a, b) / 7)); L = [(a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n) for k in range(n + 1)]
                for u, v in zip(L, L[1:]):
                    at.setdefault(K(u), u); at.setdefault(K(v), v)
                    if K(u) != K(v): d = math.dist(u, v) * cost; G[K(u)].append((K(v), d)); G[K(v)].append((K(u), d))
    for k in list(at):
        for i in (-1, 0, 1):
            for j in (-1, 0, 1):
                m = (k[0] + i, k[1] + j)
                if m != k and m in at: G[k].append((m, math.dist(at[k], at[m]) * 3))
    s0 = min(at, key=lambda k: math.dist(at[k], S['char'][:2])); net, todo = {s0}, [s0]          # only roads that hang together with Charbagh
    while todo:
        for y, _ in G[todo.pop()]:
            if y not in net: net.add(y); todo.append(y)
    at_ = {k: at[k] for k in net}; near = {s: min(at_, key=lambda k: math.dist(at_[k], v[:2])) for s, v in S.items()}
    for s, k in near.items():
        if math.dist(at[k], S[s][:2]) > 260: print(f'  {s}: nearest road {math.dist(at[k], S[s][:2]):.0f} m away')
    out, seen = [], {}
    for n, stops in R.items():
        W = stops.split(); P = []; crow = 0
        for a, b in zip(W, W[1:]):
            if (a, b) not in seen:
                s, t = near[a], near[b]; D, prev, H, done = {s: 0}, {}, [(0, s)], set()
                while H:
                    d, x = heapq.heappop(H)
                    if x in done: continue
                    done.add(x)
                    if x == t: break
                    for y, w in G[x]:
                        if d + w < D.get(y, 1e12): D[y] = d + w; prev[y] = x; heapq.heappush(H, (d + w, y))
                if t not in done: raise SystemExit(f'{n}: no way {a} > {b}')
                q = [t]
                while q[-1] != s: q.append(prev[q[-1]])
                seen[a, b] = [at[k] for k in reversed(q)]
            P += seen[a, b] if not P else seen[a, b][1:]; crow += math.dist(S[a][:2], S[b][:2])
        l = LineString(P); A, B = S[W[0]], S[W[-1]]; q = l.simplify(7); out.append([n, A[2], B[2], A[3], B[3], [round(v) for p in q.coords for v in p]]); print(f'{n:4s} {A[2]} - {B[2]}: {l.length / 1000:.1f} km, straight from stop to stop {crow / 1000:.1f}')
    json.dump(dict(v=1, about='City bus routes along real roads (src/map/bus_routes.py). Map data (c) OpenStreetMap contributors, ODbL.', r=out), open(os.path.join(DATA, 'bus_routes.json'), 'w'), ensure_ascii=False, separators=(',', ':')); print(os.path.getsize(os.path.join(DATA, 'bus_routes.json')), 'bytes')


if __name__ == '__main__': main()
