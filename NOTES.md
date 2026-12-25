
## Burlington -> Charbagh road (from Ricky's 60 street photos, Dec 2026)
Shared kit `src/blender/cbkit.py`, part files `cb1.py` (models burl, vsm, husg), wiring `src/steps/cbag.py` (frames BLW/BLU: t metres along, o metres right of travel).
Done: Burlington crossing, Vidhan Sabha Marg, Husainganj chowk, first 200 m of Motilal Nehru Marg.
Built after that (`src/blender/cb2.py`, models cba, cbb, cbc, cbd, cbe, cbf and a new `station`): Motilal Nehru Marg, Chitwapur/Lalkuan, Udayganj board, AP Sen Road, red gate park, Barron Road corner, petrol pump, triangular island, metro ramp, viaduct, metro station, tempo stand, Charbagh forecourt and station. Road frames 5 and 6 (BLW/BLU).
Edit `src/game.js` directly now; `src/steps/cbag2.py` only records how it was wired.
Not built: the white chhatri with a golden statue (place unknown).
No brands, no faces, no emblems, no phone numbers.

## Hazratganj (from Ricky's street video, Dec 2026)
`src/blender/hz.py` (models hza, hzb, hzc, hzd; `ONLY=hza` builds one), wiring `src/steps/hz.py`. Road frame 7 (BLW/BLU): t runs from the flag mast crossing north-west, 850 m; o>0 is the north-east side.
Row function `ganj()` makes the cream and pink arcaded front, `front()` a lit shop with a black board. All names on boards are invented.
The finished models are then set on the real plots by `src/landmarks/hazratganj.py` (run it after changing hz.py). `hzw` is the long arched building by itself: `washMat()` lights it in changing colours after dark.
Night: anything on layer WH (30) with gl above .87 glows (shop glass, sign letters, lanterns).
Crowd frame 13 and carts use frame 7.

## Vidhan Sabha and its road (from Ricky's two YouTube links, Dec 2026)
`src/blender/vs.py`: models vidhan (replaces the old one, on the real footprint), vma, vmb, vmc, vmd (road and what stands along it) and lokb (secretariat block across the road). Wiring `src/steps/vs.py`, then edited in `src/game.js`. Road frame 8: t runs from the end of frame 2 (Burlington side) to the Hazratganj crossing, 979 m; the assembly gate is at t=638 on the right. `vsZ` clears the old buildings and trees from the grounds.
Crowd frame 14. No state emblem (a carved flower wheel stands in its place), statues are of nobody in particular, office names between the landmarks are placeholders.

## Speed (Dec 2026)
Solid outlines are looked up through a 24 m grid (`solNear`); never loop over `C.solid` in the ride. Landmark detail falls at `LOD` metres (desktop 95/320, phone 65/220), in fights as well, except for a landmark that is being broken. Parked old-city vehicles are only drawn west of x=-900.
Phones: empty instanced pools are taken off the draw list (`poolSweep`), the old city style crowd uses 8 figures, the rider's shirt moves every second picture, and a smaller picture that brings no speed is taken back (`PRT`). The "Bike ka feel" panel shows where the frame time goes; ask for a screenshot of it. "rest" is time outside our code, mostly the graphics chip.

## Opening time (Dec 2026)
Large json files also lie in `data/` as `.jz` (gzip, made by `src/jz.py` in `mk.sh`, names go into the build); `getJ` takes those first. Atlas pictures are webp and are unpacked with `createImageBitmap` off the main thread. `eFar` skips roads by their box in ramp and cart placement. The feel panel ends with "load … s: files … s": files = waiting for the network, the rest is the phone.
Phones draw far fewer triangles: `LOD` for phones is [-20,150] (full detail only in the block you stand in), so the middle version in the .mbin has to look right near by; `pack.mjs` keeps colours apart and lit letters fine. `behind`/`bhdSet` leave out street things behind the camera (foliage runs again after a turn of 30 degrees), `liteG` thins the carts, police, barriers, rails and lamps.
Rivals keep a short list of ramps near them (`u.jn`): there are 2560 ramps, and looking at all of them for every rival, 120 times a second, was half of the race's processor time. On phones `foliage` spreads its work over three frames, and the picture size stops shrinking when our own code is most of the frame (`CPT`), because a smaller picture can't help then; it grows back by itself. `photo()` in pack.mjs makes the middle version of Rumi Darwaza with its picture seams kept.
On a phone the time goes into points, not triangles. `LITE` (phones, unless Graphics is High) uses `liteF`, a compact version of the city material: same look as the light surfaces mode with the unused parts compiled out and sky light from six directions (`acProbe`). No MSAA on phones (triangles are tiny, it shaded most points several times), film look off unless asked for, quality steps fixed from the start so nothing recompiles mid-ride. `picStep` sets the picture size from the frame time that isn't our code. Don't put CSS backdrop blurs over the canvas on phones.
The FPS chip (`#fpc`, on from the pause sheet) and the settings bar (`#feel`) sit over the running game.
Phones draw up to 1.7 points per css point (`PRMAX`); `picStep` lets the picture grow while there is time to spare and aims at 55-60 FPS. The picture goes through one edge-softening pass (`FXA`), so phones always draw into `FXA.rt`, and `warm()` compiles for that target.
Graphics levels on phones and tablets are in `TIER` (low, med, high, ultra); `tierTo` switches at once, also mid-ride. Default: Low on Android, Ultra on iPhone/iPad. Saved in `lr-gfx2` ({g, u:1 when picked by hand}). `picStep` goes one level down after ten slow seconds at the smallest picture; a ride cut off by the browser (`lr-live` still set) opens one level lower next time. Desktop keeps its own numbers (`GLV`).
