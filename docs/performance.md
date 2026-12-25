# Performance: how to measure

## Readout
- Press `` ` `` or **F8** in the game, or open it with `?perf=1`.
- Shows FPS, 1% low, worst frame, draw calls, triangles, geometries, textures, tiles loaded (outer tiles), JS heap, position and area.

## Fixed test ride
- Open `index.html?perf=ride` (optional `&speed=<m/s>`, default 25 = 90 km/h).
- Rides the GPS route Hazratganj → Gomti Nagar (4.85 km, crosses the Gomti) and prints a summary on screen and in the console (`PERF_RESULT {...}`, also `window.PERF_RESULT`).

## Long ride (memory)
- `index.html?perf=long` rides Rumi Darwaza → Fun Mall → Awadh Mega Mall → Airport (34 km) and also samples memory every 5 s: `[km, heap MB, region files held, landmark models loaded, geometries]`.

## Targets (#15)
- Laptop: 60 fps
- Mid-range Android: steady 30+ fps
- Phones: under about 150 draw calls

## Baseline (22 Dec 2026, after the world extension and landmark moves)
| Device | FPS | 1% low | Worst frame | Draws avg / max | Triangles max | Tiles max |
|---|---|---|---|---|---|---|
| MacBook (Chrome, Metal) | 60 | 59.5 | 16.8 ms | 118 / 181 | 801k | 49 |
| Simulated mid-range phone (Pixel 5 screen, CPU 4× slower) | 59.9 | 59.5 | 33 ms | 95 / 156 | 634k | 28 |
| Simulated low-end phone (CPU 6× slower) | 60 | 59.5 | 33 ms (0 frames over 40 ms) | – | – | – |
| Real mid-range Android | to measure on a real phone | | | | | |

Long ride, simulated phone (4×): 34 km, 0 frames over 40 ms; heap 113–211 MB (highest in the old city with its landmarks, then flat 113–140 MB for 30 km); at most 4 region files and 8 landmark models held; geometries steady at 226–269.

With 101,792 outer buildings (#7): long ride at 4× still 0 frames over 40 ms (heap 116–155 MB after the old city, draws max 126); low-end 6×: about 2 frames of ~50 ms per 4.85 km ride, when big landmark models load (to shrink with #16).

## What keeps it smooth
- Landmark models load in a Web Worker (fetch, JSON parse, base64 decode off the main thread; arrays are transferred, not copied). Before: 50–67 ms stalls when Fun Mall and Hathi Park loaded on a slow phone; after: none.
- Every city material is compiled at start-up, so a landmark coming into view doesn't stall on shader compilation (before: occasional ~300 ms frames).
- Region files are fetched, parsed and base64-decoded in the same worker; the tile builder receives ready arrays.
- Tiles build at most one per frame (Ricky's design; worst 8 ms on a 6× slower CPU), so tile building can stay on the main thread.
- Unloading: tiles beyond the ring are freed; region files with nothing loaded nearby are dropped; landmark models over 3 km away are freed from GPU memory and load again within 1 km.

The laptop loads a ring of 3 tiles (phones 2), so phone draw calls are lower.

## Weak phones (#15, 22 Dec)
Readout from a real Android phone at Narhi: 37 fps with only 54 draws and 155k triangles, so the limit was work per pixel and tiny triangles, not the number of objects.
- **Light surfaces** (`U.uLt`): the city shader skips its fine extra layers and mirror reflections. One number, no recompiling. On Low from the start; otherwise it comes on by itself.
- **Order when slow:** picture to 86% → film look off → light surfaces → smaller picture → fewer people. What the phone needed is remembered for a week (`lr-auto`).
- **Landmarks far away** use a lighter triangle list over the same points (`tools/lm-pack`, two steps). Distances now depend on the graphics level (`TIER` in `game.js`); on Low a phone shows the light version from close by, so `pack.mjs` keeps board letters whole. The danav fight always uses the full model.
- **Rider:** 32k → 8k triangles on phones.
- Software renderer at the same spot: 1.96 → 1.0 µs per pixel (city shading), triangles at the Rumi start −107k before the lighter rider.

## Old city models (22 Dec, night)
Per frame on a phone view, before → after: Rumi chowk 1,612k → 711k triangles, Burlington 1,511k → 646k, Imambara gate 1,856k → 685k. Same picture.
- Parked rickshaws, autos and tangas: near model, light copy, nothing beyond 170 m (`parked()`).
- Models over 20k triangles are drawn in 55 m blocks, each with its own detail by distance (`lmBlocks()`). When no block needs full detail, the whole building is one light mesh and one draw.
- Empty instanced pools hide themselves: three.js sorts and binds them every frame even with nothing in them.
- Ridable ground and walls of a landmark are worked out in a worker (`lgCalc`), kept in cm, and freed with the landmark.
- Crowd and parked vehicles are set up in the menu (`hSetup()`), not on first approach.
- `tools/phone-test` checks all this in about a minute.

## Public rooms of 20 (23 Dec)
- One player's phone runs the danavs, the server only passes messages on. Danavs 5 times a second, near players 7 times, far players once in 2 s, board once a second.
- Only the 5 nearest players are drawn as full fighters on a phone (8 on a computer, within 150 m), borrowed from the riders already in memory. Everyone else is a name: one mesh, one draw, 0.007 ms a frame.
- Simulated phone (4× slower), alone → 20 in the room: median 16.7 → 16.7 ms, longest frame 33 → 33 ms.
- Data in a full room: about 3 KB/s down for each player, under 2 MB for a 10-minute night (measured with short names and 4 danavs).
- Cloudflare free plan, per day: 100,000 requests and 13,000 GB-s. 20 incoming socket messages count as 1 request, outgoing ones are free. A player near others sends about 7 messages a second, so a full night costs about 210 requests: roughly 450 player-nights a day. The room's time is about 28 hours a day over all rooms.
- `tools/rooms-test.mjs` checks the server with 20 simulated players (run `npx wrangler dev` in `rooms/` first).

## Fight without hitches (23 Dec)
First 14 s of a night at Husainabad, simulated phone (4× slower), longest frame: about 230 ms → 50–67 ms.
- Height map of big buildings (`topSoon`): made in 4 ms slices when a fight is near, not at the moment a danav arrives.
- Buildings a danav will hit (`rdSoon`): cut into pieces while it walks up and winds up; the blow only sets them flying.
- Doom Raja's model: faster decoding.
- Race with 2 ghosts: same frame times as without (one mesh and one draw each).
- Festival nights: same median as normal nights.

## Data for profiles and boards
- One message of about 200 letters after each round, one when the khaata is opened. A race run is about 3 KB up, three ghosts about 8 KB down, only when a race is chosen.
- Nothing is asked before the first round is over or the khaata is opened, except the small festival list.

## After Ricky's phone work (24 Dec)
Simulated phone (CPU 6× slower), all 13 spots of `tools/phone-test`:
- Low (default on Android): 81k-347k triangles, 32-95 draws, longest frame 71 ms.
- Ultra (default on iPhone and iPad): 179k-666k triangles, 70-200 draws, longest frame 125 ms.
- After changing one of our models run `node pack.mjs <name>`, or the phone shows the old light version.

## Smaller streets (#10, 24 Dec)
5,900 km of lanes and 430,000 more houses outside the old city.
- The streets of a region come with its tile file and leave with it (`stAdd`, `stDrop`): about 600-2,300 pieces in memory instead of 92,000. Nothing more to load at start.
- Main roads stay whole; a chain of short pieces for route finding exists only while the lanes are loaded. Route search: 0.2 ms nearby, 3 ms across the city.
- Race routes look away from the lanes (`NOD`), so they are the same for everyone.
- Simulated phone (4x slower), 90 km/h through Gomti Nagar, Indira Nagar and Alambagh: median 16.7 ms, 99% 23 ms, worst 40 ms, no frame over 50 ms. 100-110k triangles, 37-45 draws.

## Flyovers (24 Dec)
75 km of raised roads, 9,336 deck pieces of 8 m.
- Drawn inside the city tiles (`flyTile`), so they load and leave with them: no extra draw calls.
- Riding, parapets and pillars ask a 32 m grid (`flyNear`), at most a handful of pieces.
- Heights and pillars are worked out before (`src/map/flyovers.py`), 63 kB.
- Ride over the Lohia Path flyovers on a simulated phone (4x slower), same as before them: median 16.6 ms, 99% 22 ms, worst 30 ms.
