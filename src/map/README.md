# Map tools

Scripts that turn OpenStreetMap data into the game's map. Plan: `docs/lucknow-map-plan.md`; tracking issue #19 on the fork.

| Script | What it does |
|---|---|
| `proj.py` | Game x/z ↔ latitude/longitude, the map box and a landmark check. Run it to see the box. |
| `find.py` | Searches the extract by name (stations, junctions, markets...) to place areas OSM has no point for. |
| `areas.py` | Builds `data/areas.json` from `areas_list.json` (the major areas, editable) and the OSM places, plus the sub-areas (khands, sectors, blocks, colonies) from OSM's named residential outlines and place points. Gomti Nagar's khands come from `khands/<name>.json`, one file each. An area can `claims` sub-areas by name: Gomti Nagar takes every "V... Khand". |
| `khands.py` | Works out the borders of Gomti Nagar's khands (they end at a main road, the railway or the river) and where their name boards stand; `--take vivek` writes `khands/vivek.json`, which `areas.py` reads. The files can be edited by hand. |
| `evidence.py` | OSM things that name their area ("Hazratganj Police Station", an address saying "Mahanagar"), into `cache/area_evidence.json`. `areas.py` draws the approximate lines through them and prints how many land in the area they name (`AREAS_HOLDOUT=1` keeps half back for a fair score). |
| `roads.py` | Builds `data/roads.json`: the main roads outside the core as one network, joined to the core's roads. |
| `streets.py` | The smaller streets and galis outside the core as one network joined to the main roads (`cache/streets_out.json`): width, one-way, and the look of the neighbourhood (old, planned colony, edge of town). `tiles.py` writes them into the region files (key `_s`), so the game loads them with the tiles. |
| `bus_routes.py` | City bus routes along the real roads, into `data/bus_routes.json`: two tables (stops, routes) edited by hand. Buses carry the number of a route that runs on their road. |
| `road_check.py` | Compares every road name in the game with OpenStreetMap and lists the ones that differ. |
| `road_state.py` | Which roads have potholes and which are kept smooth, into `data/road_state.json`. Two lists at the top of the file, edited by hand, each entry with its source; all other roads only get cracks and tar patches. |
| `skyline.py` | Run after `tiles.py`: tall offices and apartment towers along Shaheed Path, round Ekana, in Golf City and Gomti Nagar Extension, no weathered houses there. Changes only the region files it touches. |
| `flyovers.py` | Height along every flyover outside the core (`data/flyovers.json`): ramps, pillars that keep off the roads below, open parapets where raised roads join. The game draws them (`flyTile`) and rides on them (`flyH`). |
| `water.py` | Builds `data/water.json`: the Gomti's water area, lakes, canals and the riverfront park. |
| `landmarks.py` | Builds `data/landmarks.json`: each game landmark (LMN in `src/game.js`) next to its real OSM position (`landmarks_real.json`). |
| `names.json`, `names_check.py` | Invented names for shops, malls, memorials and game-only places, and a check that no real place in the box uses them. |
| `tiles.py` | Builds the tiles outside Ricky's core (`data/o_*.json`, same format as `r_*.json`), the land with river holes (`data/land.json`) and `data/world.json` (grid, box, region list). Roads use the core's look: asphalt, footpaths with kerbs, lane dashes, dusty verges, roadside trees, the Gomti with walls; water is cut out under bridges. |
| `sites.py`, `relocate.py` | Real outlines of the sites (cache) and where each venue attraction lands (`data/relocate.json`): best spot inside the site, clear of roads; the venue's other plots and streets are dropped. |
| `bfetch.py`, `buildings.py` | Building outlines and land use from OSM (cache), then ~517k buildings for the outer tiles in Ricky's format: real outlines as boxes, the rest along roads and lanes (planned colonies get plots with a yard, drawn by `villa()` in the game) (`cache/outer_buildings.json`, written into tiles by `tiles.py`). |
| `names_hi.py`, `hindi_words.json` | Hindi road names for the street signs (`data/road_names.json`), word by word; OSM Hindi only as a fallback; adverts get no sign. |
| `poi.py` | Real places (heritage, parks, markets, bus addas, colleges) from OSM with a short fact each, plus the invented food shops, into `data/poi.json`. The game shows them on the big map, as signboards and as Delivery pickups / Darshan stops. |
| `fetch.py` | Downloads Geofabrik's India central-zone extract (contains Lucknow, ~350 MB) and cuts the layers for the box: places, ward and admin lines, main roads, water, railways. Output in `cache/` (not in git). |

## Facts
- The world is in real metres at 1:1 scale: **x = east, z = south**. Game (0, 0) = **26.85301 N, 80.92999 E**.
- Tiles are 200 m. Ricky's detailed core is `x0 −2640, z0 −2500`, 26 × 25 tiles.
- The full box is **x −9040 to 12760, z −11100 to 12100** (21.8 × 23.2 km, 109 × 116 tiles). It reaches Dubagga, Chinhat and Gomti Nagar Extension, IIM Lucknow and Jankipuram Extension, Telibagh and Amausi airport.

## Run
```
python3 src/map/proj.py        # box and landmark check (should print ok)
uv run src/map/fetch.py        # download the extract once, then cut the layers (a few minutes)
uv run src/map/fetch.py --update   # get a fresh extract first
uv run src/map/areas.py        # areas -> data/areas.json
uv run src/map/roads.py        # main roads -> data/roads.json
uv run src/map/water.py        # river, lakes, canals -> data/water.json
python3 src/map/landmarks.py   # game landmarks vs real -> data/landmarks.json
uv run src/map/bfetch.py       # building outlines and land use
uv run src/map/streets.py      # smaller streets (after fetch, roads, relocate)
uv run src/map/flyovers.py     # flyover heights (after roads, streets)
uv run src/map/buildings.py    # outer buildings (after roads, water, relocate, streets)
uv run src/map/tiles.py        # outer tiles, land, world.json (after roads.py, water.py, buildings.py)
uv run src/map/find.py Daliganj   # where is it?
```
Needs Python 3.10+ and [uv](https://docs.astral.sh/uv/). uv installs each script's packages (listed at the top of the script) by itself.

**Why an extract and not Overpass:** the public Overpass servers returned 502/504 errors for city-sized queries (22 Dec 2026), and later phases (every building in the box) are far too big for them.

Map data © OpenStreetMap contributors (ODbL).
