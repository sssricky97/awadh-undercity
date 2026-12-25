# /// script
# requires-python = ">=3.10"
# dependencies = ["shapely>=2"]
# ///
"""Check every named road of the game against OpenStreetMap: how many km agree, and which names differ where.

    uv run src/map/road_check.py        (after fetch.py)
"""
import json, re, os, sys, collections
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); sys.path.insert(0, 'src/map')
from proj import to_game
from shapely.geometry import LineString,Point
from shapely.strtree import STRtree
raw=json.load(open('src/map/cache/roads.json'));raw=raw['features'];st=json.load(open('src/map/cache/streets.json'));st=st if isinstance(st,list) else st['features']
O=[]
for f in raw+st:
    if f['kind']!='line' or len(f['geom'])<2:continue
    t=f['tags'];O.append((LineString([to_game(b,a) for a,b in f['geom']]),t.get('name',''),{t.get(k,'') for k in('name','name:en','alt_name','old_name','official_name','ref','loc_name')}-{''}))
T=STRtree([o[0] for o in O]);nz=lambda s:re.sub(r'[^a-z0-9]','',s.lower().replace('road','rd').replace('marg','rd').replace('buddha','buddh'))
for nm,F in(('core','data/city.json'),('outer','data/roads.json')):
    D=json.load(open(F));bad=collections.defaultdict(lambda:[0,collections.Counter(),None]);km=ok=no=0
    for e in D['edges']:
        n=D['names'][e[3]]
        if not n:continue
        l=LineString(list(zip(e[6][0::2],e[6][1::2])));km+=l.length
        c=collections.Counter()
        for i in range(1,6):
            p=l.interpolate(i/6,normalized=True)
            for k in T.query(p.buffer(14)):
                if O[k][0].distance(p)<14:
                    c['=' if any(nz(q)==nz(n) or nz(n) in nz(q) or nz(q) in nz(n) and len(nz(q))>5 for q in O[k][2]) else O[k][1] or '(no name in OSM)']+=1
        if c['=']:ok+=l.length
        else:b=bad[n];b[0]+=l.length;b[1]+=c;m=l.interpolate(.5,normalized=True);b[2]=b[2] or (round(m.x),round(m.y));no+=l.length
    print(f'\n== {nm}: {km/1000:.0f} km named, {ok/1000:.0f} km agree with OSM, {no/1000:.1f} km differ')
    for n,b in sorted(bad.items(),key=lambda q:-q[1][0])[:32]:print(f'{b[0]:6.0f} m  {n:38s} at {b[2]}  OSM: {dict(b[1].most_common(4))}')
