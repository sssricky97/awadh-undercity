# Awadh Undercity

A GTA-style open-world bike and giant-fight game set in Lucknow, for phone and browser.
Built with Three.js (r149) as a single `index.html` plus a `data/` folder.

## Modes
- **Raat-e-Qayamat (Battle)** — fight the Danav giants, with Paul on call
- **Delivery** — hot orders, tight galis, clock running
- **Race** — street races across the city
- **Tour** — ride around Nawabon ka shehar

## Play locally
Any static server works (files must be served over http, not opened as file://):

```
python3 -m http.server 8000
# then open http://localhost:8000
```

## Deploy
Static site: point Cloudflare Pages / GitHub Pages at the repo root. No build step needed.

## Phone check
`cd tools/phone-test && npm install && node test.js` rides to the busiest spots as a slow phone and fails if the game got too heavy. Rules for keeping it smooth: `CLAUDE.md`.

## Source
`src/` holds the editable source (`head.html` + `game.js`, joined by `mk.sh` into `index.html`) and dev notes.
Build: `cd src && bash mk.sh && mv index.html ../index.html`.

## Lucknow map
The city is real Lucknow at 1:1 scale, from OpenStreetMap: about 22 × 23 km, from Dubagga to Chinhat and from IIM to Amausi airport.
- Plan and decisions: `docs/lucknow-map-plan.md`
- Scripts that build the map files (areas, roads, river, outer tiles, buildings, street names, places): `src/map/` (see its README)
- 2D check map (game positions next to the real ones): open `tools/map-check.html` from the local server

## Performance
- In-game readout: press `` ` `` or F8, or open with `?perf=1`
- Fixed test rides: `?perf=ride` (Hazratganj to Gomti Nagar) and `?perf=long`
- How to measure and the numbers so far: `docs/performance.md`
- Landmark models are packed smaller with `tools/lm-pack` (meshopt + gzip; the `.json` files stay as a fallback)

## Credits
- Map data © OpenStreetMap contributors (ODbL)
- Three.js (MIT)
- Sound effects: CC0 sources, cut and re-pitched
- AKKI character and voice used with permission

© Ricky (RickyLaserArt). All rights reserved.
