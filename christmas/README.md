# Christmas Horror: Krampus, Dark Santa, snow (phase 1, tested apart from the game)

Nothing in this folder is loaded by the game, and no file of the game was changed. Open `Testing/BattleArena/index.html` through a web server.

| Folder | What |
| --- | --- |
| `Characters/Krampus`, `Characters/DarkSanta` | model (`.glb`: skin mesh, hair cards, 26/29 bones, 2048 px textures) and mind of each character |
| `Characters/Shared` | glb reader, skin and hair materials, rig (foot and hand IK, blending, look-at, hanging beard and hat), fighter base (movement, health, hit volumes, strikes) |
| `Animations/Krampus`, `Animations/DarkSanta` | all clips; `Animations/Shared/gait.js` ties steps to ground speed |
| `Effects/Snowfall/snow.js` | snow for any scene: flakes, wind, lying snow, footprints |
| `Effects/Puffs/puffs.js` | smoke, embers, dust, ash |
| `Testing/BattleArena` | grey test ground, test player, sounds, panel |

Models are built by `src/assets/christmas/krampus.py` and `santa.py` (python: numpy, numba, scipy, scikit-image, xatlas, fast_simplification, opencv).

## Bringing them into a map
A character asks the map only for: `world.ground(x,z,y)`, `world.push(pos,r,y)`, `world.free(x,z,r)`, `world.perches` (roofs: `{x,y,z,face:[x,z,yaw]}`).

```js
const K = await Krampus.make({ id: 'k' }, tier), X = await DarkSanta.make({ id: 's' }, tier);
scene.add(K.group, X.group);
K.foes = [X, player]; X.foe = K; X.people = [player, ...people];
// each frame
K.update(dt, world); X.update(dt, world); K.strike(dt, K.foes); X.strike(dt, [K]);
```
`tier`: `{ fur: 0..1, furShadow, msaa, plain }`. On Low the whole arena draws about 143k triangles in 16 calls, on High about 330k in 26.
A player needs `pos, y, r, alive, touched(point, r), damage(n, dir, strike, from, at)`.

## Attack on Christmas (stage in the game)
`Game/xmas.js` is loaded by `src/game.js` (`xmLoad()`) only when the mode `xmas` is chosen. The fight is the one of Raat-e-Qayamat: every Krampus is a giant `g` of `TN.L` with `g.kx`, so the hero's strings, blades and camera are untouched. `Game/clips.js` holds the extra moves; `*_lod.glb` are the light models used here.

### The story at the cathedral
- `Church/church.js`: yard, lamps, crowd, parked bikes, walls; `Church/places.js` and `data/lm_xyard`, `data/xhall.json` come from `src/landmarks/churchyard.py`; the cathedral itself from `src/landmarks/cathedral.py`.
- `Game/film.js`: the opening film (47 s, Skip button; the stage always starts at the cathedral). `Audio/`: made by `src/assets/christmas/sound.py`.
- When Santa has no strength left the Krampus carry him up: kill the ones that hold him, or the stage is lost.
- `data/tops.json` (`src/map/tops.py`): heights of the street sections, so nobody flies through the houses of Hazratganj. Run it again after changing a `lm_hz*`, `lm_vm*` ... model.

## The Winter Colossus, the last round
- `Game/colossus.js`: the boss of round 6. Santa's clips and own ones on the same rig; cloak, rags, beard and bells hang behind. States: stalk, punch, pound, slam, stomp (ice), grab/hold/smash, paw/charge, leap/crater, mist, up/hover/glide/high/dive, swat, rage, dazed, down, dead. His entrance is the small film at the end of the file.
- `Characters/Colossus/*.glb` come from `src/assets/christmas/colossus.py` (options in its header), his voice from `sound.py`.
- Merry Santa: `merry()` in `Game/xmas.js`, `X.joy` 1 = merry, 0 = dark. The opening film turns it off when the Krampus attack; it comes back when you win.
- Geerate, the smoke demon with eight arms, was the last boss before: commit 8407bd2.
- `Church/stand.js`: the bike stand on the road along the church fence (never in the yard), piece by piece.

## Roofs, duel and rescue
- `XM.roost` (xmas.js) puts Krampus on flat roofs in sight at the start of every round: lying (`lie`, `lieback`) or standing (`gape`, `perch`). `XM.peek` is the short film of them in rounds 1 and 2.
- The Colossus fights Santa (`duel`), takes hold of him (`seize`) and carries him up (`carry`) at the start of the last round and again below a third of his health. `GE.cr` is how far he has got (1 = Santa is lost), `GE.gp` what must still be cut before he lets go. While he carries him, `g.pri` makes the sword and the wire choose him first.
- `flame`: spikes of fire from the ring that follow the hero; a blade in time puts them out.

## With friends (`Game/net.js`)
A friend room plays what its host has chosen (race, Danav raat or this stage). The host's phone runs Krampus, Santa and the Colossus and sends them ten times a second inside the usual `g` message (`X`); the others only show them. Every phone works out what hits its own hero. The films run on every phone; when the host's film is over, it is over for all. If the host leaves, the next phone goes on with the same fight (`takeover`). More friends bring more Krampus and a stronger Colossus.
