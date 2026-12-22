# /// script
# requires-python = ">=3.10"
# dependencies = ["shapely>=2"]
# ///
"""Famous places and shops: data/poi.json (#12).

    uv run src/map/poi.py

Places: real positions from OSM (found with find.py; the OSM object is noted). Facts are kept to
what is well established. Shops: the invented names from names.json, put on market streets in
their areas (a road point near the market, at least 60 m from each other).
Memorials are not added here without a name chosen by the project owner.
kind: heritage (brown sign), place (teal), market / transport / education (blue), shop (orange).
"""
import json, math, os, random

from shapely.geometry import LineString, Point
from shapely.strtree import STRtree

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, '..', '..', 'data')

PLACES = [  # id, English, Hindi, kind, x, z, OSM object, fact
    ('shahnajaf', 'Shah Najaf Imambara', 'शाह नजफ़ इमामबाड़ा', 'heritage', 1599, -582, 'w212818843', 'Nawab Ghazi-ud-din Haidar ka maqbara, 1816–17 mein bana'),
    ('teele', 'Teele Wali Masjid', 'टीले वाली मस्जिद', 'heritage', -1510, -2034, 'w212500886', 'Mughal daur ki masjid, Gomti kinare ek teele par'),
    ('satkhanda', 'Satkhanda', 'सतखंडा', 'heritage', -2385, -2397, 'n10770841599', 'Saat manzil ki meenar banni thi, sirf chaar manzil bani'),
    ('gallery', 'Husainabad Picture Gallery', 'हुसैनाबाद पिक्चर गैलरी', 'heritage', -2230, -2435, 'w1269878461', 'Awadh ke Nawabon ki purani tasveerein'),
    ('jama', 'Jama Masjid, Husainabad', 'जामा मस्जिद, हुसैनाबाद', 'heritage', -2871, -2207, 'w214212797', 'Nawab Muhammad Ali Shah ne banwana shuru kiya'),
    ('akbari', 'Akbari Darwaza', 'अकबरी दरवाज़ा', 'heritage', -2254, -1012, 'n4102825492', 'Chowk ka purana darwaza'),
    ('saadat', 'Saadat Ali Khan ka Maqbara', 'सआदत अली ख़ान का मक़बरा', 'heritage', 363, -147, 'n13418238401', 'Nawab Saadat Ali Khan ka maqbara, Kaiserbagh ke paas'),
    ('kaiserbagh', 'Kaiserbagh', 'कैसरबाग', 'heritage', 145, 343, 'n4102939589', 'Nawab Wajid Ali Shah ke mahalon ka ilaaka'),
    ('sikandarbagh', 'Sikandar Bagh', 'सिकंदर बाग', 'heritage', 2246, -321, 'w1466743843', 'Nawab Wajid Ali Shah ka bagh, 1857 ki ladaai ka gawah'),
    ('begumpark', 'Begum Hazrat Mahal Park', 'बेगम हज़रत महल पार्क', 'place', 435, -303, 'n13418240001', '1857 ki yoddha Begum Hazrat Mahal ke naam par'),
    ('hanuman', 'Hanuman Setu Mandir', 'हनुमान सेतु मंदिर', 'place', 760, -828, 'n6898823017', 'Gomti par Hanuman Setu ke paas mashhoor mandir'),
    ('rajbhawan', 'Raj Bhawan', 'राज भवन', 'place', 1495, 1019, 'w643953626', 'Uttar Pradesh ke Rajyapal ka nivas'),
    ('lohiapark', 'Ram Manohar Lohia Park', 'राम मनोहर लोहिया पार्क', 'place', 4938, -144, 'w211375521', 'Gomti Nagar ka bada park'),
    ('janeshwar', 'Janeshwar Mishra Park', 'जनेश्वर मिश्र पार्क', 'place', 6001, 1843, 'w508418521', 'Lucknow ka sabse bada park; Dino Park isi ke andar'),
    ('ekana', 'Ekana Stadium', 'इकाना स्टेडियम', 'place', 8620, 4617, 'n10902298853', 'International cricket stadium, Shaheed Path ke paas'),
    ('iim', 'IIM Lucknow', 'आईआईएम लखनऊ', 'education', -3171, -9273, 'w214770819', 'Desh ke jaane-maane management institute mein se ek, 1984 mein bana'),
    ('martiniere', 'La Martiniere College', 'ला मार्टिनियर कॉलेज', 'education', 2780, 1266, 'w154080415', '1845 mein bana, Claude Martin ki vasiyat se'),
    ('aminabad', 'Aminabad Bazaar', 'अमीनाबाद बाज़ार', 'market', -359, 687, 'n10759426376', 'Purana bazaar: kapde, chikan aur khaana'),
    ('chowk', 'Chowk Bazaar', 'चौक बाज़ार', 'market', -2421, -906, 'n245754072', 'Chikankari aur Awadhi khaane ka purana bazaar'),
    ('kaiserbaghbus', 'Kaiserbagh Bus Adda', 'कैसरबाग बस अड्डा', 'transport', -175, -4, 'w210669885', 'Shehar ke bade bus adde mein se ek'),
    ('charbaghbus', 'Charbagh Bus Adda', 'चारबाग बस अड्डा', 'transport', -978, 2270, 'w213249437', 'Charbagh station ke paas'),
]
SHOP_AREAS = {'Aminabad': (-359, 687), 'Chowk': (-2300, -1000), 'Hazratganj': (1200, 300), 'Lalbagh': (650, 640)}


def main():
    rnd = random.Random(1775)
    names = json.load(open(os.path.join(HERE, 'names.json')))
    city = json.load(open(os.path.join(DATA, 'city.json')))
    roads = json.load(open(os.path.join(DATA, 'roads.json')))
    lines = [LineString(list(zip(e[6][0::2], e[6][1::2]))) for e in city['edges'] if e[0] <= 3 and not (len(e) > 7 and e[7])]
    lines += [LineString(list(zip(e[6][0::2], e[6][1::2]))) for e in roads['edges']]
    tree = STRtree(lines)

    def road_point(x, z):
        """Nearest road point to (x, z): where the sign and the map 'go here' point sit."""
        p = Point(x, z)
        l = lines[int(tree.nearest(p))]
        q = l.interpolate(l.project(p))
        return [round(q.x, 1), round(q.y, 1)], round(p.distance(q))

    out = []
    for pid, en, hi, kind, x, z, osm, fact in PLACES:
        rp, d = road_point(x, z)
        out.append(dict(id=pid, n=en, hi=hi, kind=kind, at=[x, z], road=rp, osm=osm, f=fact))
        print(f'  {en:30s} road {d:4d} m away')
    used = []
    for s in names['shops']:
        cx, cz = SHOP_AREAS[s['area']]
        for _ in range(200):
            a, r = rnd.uniform(0, 6.283), rnd.uniform(30, 260)
            rp, d = road_point(cx + math.cos(a) * r, cz + math.sin(a) * r)
            if d < 25 and all(math.hypot(rp[0] - u[0], rp[1] - u[1]) > 60 for u in used):
                break
        used.append(rp)
        out.append(dict(id='shop-' + s['n'].lower().replace(' ', '-'), n=s['n'], hi=s['hi'], kind='shop', at=rp, road=rp,
                        f=f"{s['kind'].capitalize()} — {s['area']}"))
    with open(os.path.join(DATA, 'poi.json'), 'w') as f:
        json.dump(dict(v=1, about='Famous places (real OSM positions) and invented shops. Built by src/map/poi.py.', poi=out), f, ensure_ascii=False, separators=(',', ':'))
    print(f'{len(PLACES)} places, {len(names["shops"])} shops -> data/poi.json')


if __name__ == '__main__':
    main()
