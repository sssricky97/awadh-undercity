# Landmarks made from code

Famous buildings of Lucknow as short recipes, so each is recognisable from far, small to download and cheap to draw.

| File | What |
|---|---|
| `kit.py` | The parts: arch rows, onion / pear / low domes, chhatris, minarets, battlements, cornices, columns, fish crest, glass fronts, raised letters |
| `heritage.py` | Heritage buildings (real names) |
| `modern.py` | Malls, stadium, court (malls carry the game's own names, no logos), on their real outlines (`outlines.json`, from OSM) |
| `build.py` | Where each stands, which way it looks, its fact line, and how much is kept clear in front. Writes `data/lm_<id>.json` and `data/places3d.json` and reports any wall that would block a road |

```
uv run src/landmarks/build.py                 # all, or: build.py shahnajaf ekana
cd tools/lm-pack && npm install && node pack.mjs   # the small .mbin files with near / middle / far versions
```

To add one: write a function in `heritage.py` or `modern.py` (x = right, y = up, z = front, metres), call `m.solid(...)` for what can't be ridden through, add a line to `SITES`, build, pack.

Looks were modelled from our own reading of freely licensed photos (Wikimedia Commons); no photo is used in the game.
