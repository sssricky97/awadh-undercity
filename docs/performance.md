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
- **Landmarks far away** use a lighter triangle list over the same points (`tools/lm-pack`, two steps). Phones switch at 110 / 380 m, computers at 300 / 850 m. The danav fight always uses the full model.
- **Rider:** 32k → 8k triangles on phones.
- Software renderer at the same spot: 1.96 → 1.0 µs per pixel (city shading), triangles at the Rumi start −107k before the lighter rider.

## Old city models (22 Dec, night)
Per frame on a phone view, before → after: Rumi chowk 1,612k → 711k triangles, Burlington 1,511k → 646k, Imambara gate 1,856k → 685k. Same picture.
- Parked rickshaws, autos and tangas: near model, light copy, nothing beyond 170 m (`parked()`).
- Models over 20k triangles are drawn in 55 m blocks, each with its own detail by distance (`lmBlocks()`).
- Ridable ground and walls of a landmark are worked out in a worker (`lgCalc`), kept in cm, and freed with the landmark.
- Crowd and parked vehicles are set up in the menu (`hSetup()`), not on first approach.
- `tools/phone-test` checks all this in about a minute.
