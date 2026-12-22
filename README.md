# Awadh Undercity

A GTA-style open-world bike and giant-fight game set in Lucknow, for phone and browser.
Built with Three.js (r149) as a single `index.html` plus a `data/` folder.

## Modes
- **Raat-e-Qayamat (Battle)** — fight the Danav giants, with AKKI on call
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

## Credits
- Map data © OpenStreetMap contributors (ODbL)
- Three.js (MIT)
- Sound effects: CC0 sources, cut and re-pitched
- AKKI character and voice used with permission

© Ricky (RickyLaserArt). All rights reserved.
