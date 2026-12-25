# Landmarks made from code

Famous buildings of Lucknow as short recipes, so each is recognisable from far, small to download and cheap to draw.

| File | What |
|---|---|
| `kit.py` | The parts: arch rows, onion / pear / low domes, chhatris, minarets, battlements, cornices, columns, fish crest, glass fronts, raised letters |
| `heritage.py` | Heritage buildings (real names) |
| `hazratganj.py` | Puts the buildings of Ricky's Hazratganj street models on their real plots (sides and metres from OpenStreetMap, order from a drive through the street). The plan is the `NEW` list |
| `ganj.py` | Next to that street: gate of Imambara Sibtainabad, the white arch with Gandhi ji's statue, the mouth of the metro tunnel at the west end |
| `vibhuti.py` | Vibhuti Khand, both sides of the main road from Shaheed Path to the painted flyover: offices, hotel, campus, hospital, towers, round apartments on their real outlines (`vibhuti.json`), the median. Plots and lanes from OSM, order from a ride along the road |
| `modern.py` | Malls, stadium, court (malls carry the game's own names, no logos), on their real outlines (`outlines.json`, from OSM) |
| `build.py` | Where each stands, which way it looks, its fact line, and how much is kept clear in front. Writes `data/lm_<id>.json` and `data/places3d.json` and reports any wall that would block a road |

```
uv run src/landmarks/build.py                 # all, or: build.py shahnajaf ekana
cd tools/lm-pack && npm install && node pack.mjs   # the small .mbin files with near / middle / far versions
```

To add one: write a function in `heritage.py` or `modern.py` (x = right, y = up, z = front, metres), call `m.solid(...)` for what can't be ridden through, add a line to `SITES`, build, pack.

Looks were modelled from our own reading of freely licensed photos (Wikimedia Commons); no photo is used in the game.

## Metro

`src/map/metro_fetch.py` gets the line and stations from OpenStreetMap, `metro.py` turns them into `data/metro.json` (track points with rail height and pillars) and one small model per station. Run `uv run src/landmarks/metro.py`, then `node tools/lm-pack/pack.mjs`.

- The viaduct is built inside the map tiles, so it loads and unloads with them.
- Pillars never stand on a road; over a road the deck sits on a frame with a leg on each side.
- Where the real line goes underground the ramp may not cross a road at bike height. If it would, the viaduct ends up in the air there. At Hazratganj the game brings it down itself (`mtInit`): between the two carriageways of the west end into the tunnel mouth of `ganj.py`.
