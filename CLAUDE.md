# Awadh Undercity: working rules

Most players are on phones, many of them cheap ones. The game must stay smooth there. A new place that looks great but makes a phone stutter is not finished.

## Build and run
- Edit `src/game.js` and `src/head.html`, then `cd src && bash mk.sh && mv index.html ../index.html`. Never edit the root `index.html` by hand.
- Run: `python3 -m http.server 8000`, open http://localhost:8000. `?perf=1` (or F8) shows fps, draws, triangles and where the frame time goes.
- `node --check src/game.js` before every commit. The file has very long lines: a `//` comment inside one hides the rest of that line, use `/* */`.

## Before every push that adds models or per-frame work
```
cd tools/phone-test && npm install && node test.js
```
It must pass: under 800k triangles and 260 draws at every spot, no stall over 200 ms (CPU slowed 6 times). Add the new place to `SPOTS`. If it fails, fix it; don't raise the limits.

## Budgets
| | Limit |
|---|---|
| One landmark or street section | 40k triangles, better 20k. Over 60k needs a good reason |
| One small thing used many times (rickshaw, cart, person) | 1,500 triangles; far copy 300 |
| Work in one frame outside the renderer | 4 ms on a laptop |
| New download for one place | 500 kB packed |

## How to add a landmark
1. Make `data/lm_<name>.json` as before (Blender export or `src/landmarks/`, which builds arches, domes, minarets, glass fronts from code with very few triangles).
2. Pack it: `cd tools/lm-pack && npm install && node pack.mjs`. This writes `lm_<name>.mbin`: about half the download, plus the middle and far versions. **After every change to a `lm_*.json`, pack again and commit both files**, or phones keep loading the old model.
3. The game does the rest: far versions by distance, big models drawn in 55 m blocks so what's behind you costs nothing, one landmark loading at a time.
4. **Holy places: no bike goes in, in any mode.** Every place in `data/places3d.json` whose name has mandir, masjid, imambara, dargah, gurudwara, church, cathedral, maqbara, karbala ... gets this by itself (`holyAdd` in `src/game.js`): the bike stops at the edge, P parks it, and one walks in. Look at it once: if the gate is on the wrong side, add `"holy":{"g":[x,z],"o":[outward x,z],"b":[metres out, metres to the side]}` (and `"v":[x,z,...]` for another outline). A holy place whose name does not say so gets `"holy":{}`. Places that are not in that file go into the `HOLY` list. No road, race gate or delivery stop inside.
4. Flat things (lettering, tiles, patterns) belong in a texture, not in triangles. Skip faces nobody can see: undersides, backs against walls, insides.

## Things that made phones stutter, and what to do instead
- **Reading a whole model on the main thread** (floors, walls, height maps): up to 0.8 s per landmark. Do it in a worker, like `lgCalc` / `LGW`.
- **Repeated things drawn everywhere:** 22 rickshaws and 17 autos were drawn twice a frame even 4 km away. Instanced meshes are never skipped by three.js here (`frustumCulled = false`). For things at fixed spots call `parked(mesh)` after placing them; for moving ones keep only those near the player.
- **Setting things up on first approach** (pools, copies of models, new materials): a freeze in the middle of a ride. Do it while the menu is up, see `hSetup()`.
- **New materials or `needsUpdate` during a ride:** compiles a shader, 100–300 ms. Reuse `MAT`, `MATL`, `MATI`; add new ones to the compile list at start-up.
- **Shadows from far away:** only things within about 45 m (phone) need `castShadow`.
- **Extra texture reads in the city shader:** put them behind `uLt<.5`, so weak phones skip them ("light surfaces").
- **Allocating every frame** (new arrays, vectors, Maps in a step function): makes the garbage collector stop the game. Reuse.
- **Memory:** free what you load. Landmarks beyond 3 km are dropped; anything kept per landmark must go with them (`lmFree`).

## Map
- Real metres, x east, z south, (0, 0) = 26.85301 N, 80.92999 E. Convert with `src/map/proj.py`. Real positions and outlines come from OpenStreetMap (`src/map/README.md`).
- Solid parts must not touch roads; keep house rows from hiding landmarks (`clear` in `data/places3d.json`).
- Shops, malls and hoardings get invented names, no brands or logos. Heritage and public buildings keep their real names.

More numbers and how they were measured: `docs/performance.md`.

## Where the game is live
- **https://awadhundercity.com** (Cloudflare Pages, project `awadhundercity`): every push to `main` goes there by itself in 1-2 minutes. A push to `develop` goes to https://develop.awadhundercity.pages.dev for a look.
- The old address https://sssricky97.github.io/awadh-undercity/ is still built from `main`. It hands the player's save over and opens the new one (first script in `src/head.html`); `?purana=1` stays there. Do not switch it off and do not set a custom domain on GitHub Pages: the saves could not be moved then.
- Cloudflare takes no file over 25 MB and at most 20,000 files. `_headers` holds the cache times, `ping.txt` tells the old address that the new one answers.
- The stats and rooms workers only accept the addresses in `OK_ORIG` / `OK`.
