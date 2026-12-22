# Lucknow map: where it stands and the plan

Written 22 Dec 2026 from the code on `main` (3d93200). Real coordinates come from OpenStreetMap (Overpass), checked the same day.

## 1. Branch state

- `main` and `develop` are identical. 40 commits, 18 to 22 Dec 2026, all by Ricky.
- Issue numbers like (#7) in the code and docs belong to the map fork where this was built.
- Last 5 commits (21 and 22 Dec): Rumi Darwaza rebuilt in 3D, coins and clothes to buy, shorter races, rooms to play with friends ("Doston ke saath"), quiet battle mode, the old game kept at `/purana/`.

## 2. How the map is built today

| Part | File(s) | What it holds |
|---|---|---|
| Road graph | `data/city.json` | 2,808 junctions and 3,708 road pieces, 337 km. Each has a class 0 to 4 (main road to gali), width, one-way flag and name index. Also 85 street names, parks, the river, solid areas, arches and the venue. |
| City tiles | `data/r_0_0.json` to `r_3_3.json` (3.6 MB) | 650 tiles of 200 × 200 m in 16 region files. A tile has ground polygons, kerbs, **46,463 box buildings** (position, angle, size, floors, style, colour), **687 buildings with real outlines**, and 22,100 trees and poles. |
| Landmarks | `data/lm_*.json` (20 MB in all) | 21 hand-built 3D models. The biggest are Charbagh at 4.2 MB, Rumi at 3.2 MB, Vidhan Sabha at 2.3 MB and Lucknow University at 2.2 MB. |
| Labels | `LMN`, `AREA` in `src/game.js` | 19 landmarks with a short fact each, and 22 mohalla names (Chowk, Aminabad, Hazratganj...). |
| Streaming | `stream()` and `buildTile()` | Loads tiles in a ring round the bike (2 tiles on phones, 3 on computers), at most 1 tile built per frame, drops tiles beyond ring + 1.6. Landmarks load within 1 km. |
| Quality | `Q`, `GLV`, `#gfx` | Pixel ratio, ring size, trees, cars and people per Low/Medium/High. A slow-frame ladder lowers quality by itself. |

**The script that turned OSM into these files is not in the repo.** `src/` has the game code and asset scripts, but nothing that makes `city.json` or `r_*.json`. Today the map can only be hand-patched, not rebuilt.

## 3. How close it is to real Lucknow

The world is in **real metres at 1:1 scale**. x points east and z points south. Point (0, 0) is about **26.8530 N, 80.9300 E**, near Kaiserbagh. A best-fit check over 9 landmarks gave scale 1.002 and rotation −0.2°.

| Place | Off from the real spot |
|---|---|
| Bara Imambara, Clock Tower, Chhatar Manzil, Cathedral, Vidhan Sabha | 17 to 22 m |
| Charbagh, Chhota Imambara, Residency, Rumi Darwaza | 44 to 86 m (marker placement) |
| KD Singh Babu Stadium, Lucknow University | about 200 to 225 m (marker sits at a gate or edge) |
| Fun Mall, Hathi Park, Dino Park, Prerna Sthal, Mega Mall | **about 2.5 km off.** They are really in Gomti Nagar, outside the map, and were pulled inside the east edge. |
| Airport | **8 km off.** A small copy near Charbagh (the in-game text says so). |

Real against game distances: Rumi to Charbagh 4,573 m real and 4,579 m in game. Charbagh to Vidhan Sabha 2,452 m and 2,456 m. Rumi to Clock Tower 581 m and 519 m.

**The map covers** a 6.5 × 5.8 km box, about 26.827 to 26.879 N and 80.900 to 80.965 E: Old Lucknow (Chowk, Husainabad), Aminabad, Kaiserbagh, Hazratganj, Charbagh and the Gomti bank up to the University. Gomti Nagar, Aliganj, Indira Nagar, Alambagh and the airport are outside.

**Gaps:**
- Only 88 of 337 km of road (26%) has a name, and names show only on the big map. There are no street signs in the world.
- The current road label (`#road`) uses the nearest mohalla when a road has no name.
- Shops are random fronts from a texture atlas with no real names. Ricky's notes ask that real shop and station names not be used, so this needs a decision (section 6).
- Most buildings are boxes. Only 687 have real outlines.

## 4. Plan

### Phase 0: rebuild the map pipeline (needed before anything else)
1. Add `src/map/` with Python scripts. They fetch OSM for the box (a Geofabrik extract or Overpass), project with the transform above, and write `city.json` and `r_*.json` **in the current format**, so the game code doesn't change.
2. Check the result against today's files: same tile keys, road count within a few percent, landmarks in the same place. Store the transform in one place (`src/map/proj.py`) and record it in `city.json` (`ll0`) for later tools.
3. Keep Ricky's hand fixes, such as Rumi's surroundings, the GATE, SITES and the venue, as a patch list applied after generation.

### Phase 1: accuracy
- Move the landmark markers (stadium, University, Rumi) onto the real points.
- Decide what to do with the Gomti Nagar group (section 6): grow the map east or keep them where they are, labelled honestly.
- Pull extra road names from OSM (`name`, `name:hi`, `alt_name`, junction names like "Hazratganj Chauraha"). Mark the rest "Gali" plus the mohalla instead of leaving them blank.

### Phase 2: names in the world
- **Street signs:** green signboards at junctions on named roads (Hindi and English). All names go into one canvas texture atlas made at load time, and signs are one instanced mesh, so it costs about 1 draw call. Show only within about 120 m.
- **Road toast:** show the road's name when you turn onto a new named road. `#road` already exists.
- **Mohalla entry:** "Aminabad" banner when you cross into an area. Use real neighbourhood outlines from OSM `place=*` instead of the nearest-point `AREA` list.
- **Big map:** keep street labels, add mohalla names and POI icons.

### Phase 3: famous places and shops (list in section 5)
- Store each one as a point of interest (`data/poi.json`): name, kind, real coordinates converted to game x/z, facing, short fact. Every coordinate is taken from OSM, not typed by hand.
- Show each as a signboard on the nearest facade (same atlas as the street signs), plus a map icon and a fact in Lucknow Darshan mode.
- Gameplay: Delivery pickups at real food places, Darshan stops at real monuments.
- Add more 3D landmarks only for the most famous ones. Each costs MBs, so compress them first (Phase 5).

### Phase 4: buildings
- Use real OSM outlines where Lucknow has them mapped, with height from `building:levels` (else a guess by area and road class). Keep the box generator only for blocks OSM has no outlines for.
- Keep tiles merged into one mesh each, as now. Cap the triangles per tile. Far tiles get a simple version (outline walls only, no windows or rooftop clutter).

### Phase 5: performance (keep it smooth on phones)
The game already does the main things: tiles with streaming, one mesh per tile, instancing for traffic and people, flat tree cards far away, reduced models, a quality ladder. Next steps, roughly in order of value:
1. **Build tiles in a Web Worker.** `buildTile()` runs on the main thread and is the most likely cause of hitches while riding. The worker sends back ready buffers, so the main thread only uploads them.
2. **Measure first:** an FPS, draw-call and triangle readout (`renderer.info`) behind a debug key, and a fixed test ride. Targets: 60 fps on a laptop, steady 30+ on a mid-range Android, under about 150 draw calls on phones.
3. **Smaller downloads:** turn landmark JSON (base64 inside JSON) into binary glTF with meshopt or Draco compression, and textures into KTX2 (Basis). The 20 MB of landmarks could likely fall to a quarter. GitHub Pages already gzips JSON.
4. **Cache:** a service worker caches tiles and landmarks so a second visit loads at once.
5. **Labels and signs:** one atlas, instanced quads, distance limits and fewer on Low graphics.
6. **New world features** each come with a Low-graphics setting and a check on a real phone before they ship.

### Phase 6 (optional): grow the map
Push the box east to Gomti Nagar (Ambedkar Park, the real Fun Mall, the riverfront), north to Aliganj or south to Alambagh. Streaming makes the size mostly a download and memory cost. Then put the parks and malls in their real places.

## 5. Famous places to add (coordinates to be taken from OSM)

**Monuments and sights inside the current map, not yet modelled:** Shah Najaf Imambara, Sikandar Bagh, Satkhanda, Husainabad Picture Gallery, Jama Masjid (Husainabad), Teele Wali Masjid, Kaiserbagh Baradari, Safed Baradari, Lal Baradari, Saadat Ali Khan tombs, Begum Hazrat Mahal Park, Shaheed Smarak, Moti Mahal, Lucknow Zoo (Banarasi Bagh), Raj Bhavan, Hanuman Setu temple, Gomti riverfront, Kaiserbagh bus station, Charbagh bus stand.

**Markets:** Aminabad, Hazratganj market, Chowk chikan market, Akbari Gate, Nakhas (Sunday market), Janpath, Lalbagh, Naaz market.

**Famous food and shops** (only if real names are allowed, see section 6): Tunday Kababi (Aminabad and Chowk), Idris Biryani (Chowk), Rahim's Kulcha Nihari (Chowk), Prakash Kulfi (Aminabad), Royal Cafe basket chaat (Hazratganj), Shukla Chaat (Hazratganj), Sharma Tea Stall (Lalbagh), Ram Asrey sweets (Chowk), Indian Coffee House (Hazratganj), Wahid Biryani (Aminabad), Dastarkhwan (Lalbagh), Mubeen's (Chowk). Check each one's location in OSM; some have moved or have several branches.

**Outside the map today:** Ambedkar Memorial Park, Janeshwar Mishra Park, the real Fun Republic Mall, Phoenix Palassio, Lohia Park, La Martiniere College, Ekana Stadium, the real airport.

## 6. Decisions

**Made (22 Dec 2026)**
- **Map size:** grow it. The box runs from Dubagga (west) to Chinhat and Gomti Nagar Extension (east), and from IIM Lucknow and Jankipuram Extension (north) to Telibagh and Amausi airport (south): x −9040 to 12760, z −11100 to 12100 in game metres (21.8 × 23.2 km). Ricky's core stays; fix it only where something is wrong.
- **Phases:** major areas and the main roads that join them first; khands, sectors, galis and shops later.
- **Area lines:** use the real OSM line wherever one exists. Elsewhere draw an approximate line and mark it `approx`. **All approximate lines get corrected later (#8).**
- **Outer areas:** main roads plus light buildings.
- **Order:** a 2D check map first, then 3D.
- **Language:** stay with JavaScript + Three.js for the game and Python for the tools. Look at Rust/WebAssembly only if measurement says so (#20).
- **Workflow:** work on the fork, one PR per step linked to its issue; a PR to Ricky's repo when things work.

- **Names (#17):** real names for heritage monuments, government buildings, roads and areas. Local nicknames and plain descriptive names people use are fine when they aren't a brand (Hathi Park, Fun Mall, Dino Park). Never a brand name or a near-copy (Fun Republic, Lulu, Phoenix, Tunday). Shops and restaurants get invented names. List: `src/map/names.json`; `src/map/names_check.py` checks the invented ones against all OSM names in the box.
- **Not open source:** Ricky's game is "All rights reserved". Only the map data is open (OSM, ODbL): credit OSM in the game, and share the map data we derive from it under ODbL.
