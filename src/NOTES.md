# Lucknow Rush - where we stopped (16 Dec 2026, 14:52 IST)
Live: see get_artifact (imp45 published 17 Dec evening)
Build: game/head.html + game/game.js -> bash game/mk.sh -> game/index.html ; data in game/data
Latest step scripts: imp14..imp25 (each takes the game.js before it and writes the next)
Cars: imp24/cars.py (+ masks.py) from the four-sided pictures ; people imp11 ; riders imp12/imp13/hero
Done last: new cars + city bus, dents, other riders fall, carts slide/tip, drift, wall scrape (falls only above 100 km/h), unstuck, people run / cross / hit back
Waiting: user playing it; phone FPS unknown. Next ideas: auto + e-rickshaw + drivers from pictures, aunty/didi/uncle riders to hero detail

# 16 Dec, evening: imp26 (textures, potholes, film look)
wire26.py on top of imp25. Textures: tex/src (Poly Haven / ambientCG CC0) ; walls.py + shops.py + atlas.py -> data/color.jpg, normal.jpg ; decal.py -> data/road.webp, road_n.webp ; masks.py -> data/photo9.webp (glass/paint mask)
Draw with LR.show() (film look = CIN, switch in Feel panel, turns itself off on slow phones). Potholes: gdRoad / gdPlace / gaddha

## imp27 – realistic sound
- data/awaaz.json (horns, crash, people, cows, nitro, traffic) + data/eng_<bike>.json (engine loops, loaded per bike). Old data/sfx.json = fallback.
- Engines: engine-sim (MIT) pulses + real recorded bangs; `engStart/engMix/engineSound`. Horns `hornOn/hornOff` (loop points), traffic `carHorn/trafficSound`, nitro `nitroSound`, one-shots `shot(name,vol)`, map `SFN`.
- Feel panel "Awaazein suno" = listening buttons (`EN.dm` = engine demo). Build: /home/claude/imp27/{engines,pack,wire27}.py. Test: /tmp/au.py <bike>.
- In Playwright tests use wait_for_timeout, not time.sleep, or fetches stall.

## imp28 – radio
- Stations n/d/l (own music + RJ) and m (player's own files, IndexedDB). Code: RAD, tune, radSong, radSay, radEv. Data: gaana_*.json, rj_*.json (base64 mp3).
- Music: imp28/songs.py (sargam text -> FluidR3 + Sonic Pi samples). RJ: imp28/rj.py (Kokoro; text in L), check with chk.py. pack.py, wire28.py. To use real RJ recordings: replace rj/<st>_<key>.wav, run pack.py.
- Station names are invented; never use real station or shop names.

## imp29 – Jugnu 8D + light show: REMOVED at Ricky's request (16 Dec). Keep only real vehicle lights. Copy in imp29/hataya.

## imp30 – indicators
- INDP positions per bike, indicators() builds, indicate(dt) blinks the side the rider steers to.

## imp31 – Khandahar ke Dev (night giants)
- Own design (ruined-haveli masonry giants). Reference images were Attack on Titan characters: do not copy those.
- imp31/dev.py sculpts (SDF) -> data/dev.json; dev.js = moon, giants, towers, dust, sound; wire31.py wires. Night only, switch "Dev (raat)" in Feel.
- DEV.L giants keep a ring 570-880 m round the rider; DT = falling towers; moonSet() puts the moon down the start road.

## imp32 – jumps, ground shake, storm
- jump.js: JR = all ramps (k:1 = big bamboo ramp over Rumi Darwaza, aimed flight clears 40 m), jumpY = height, jumpStep/launch/land, jumpAim = easy-mode line-up, carAside = traffic goes round, site heaps from MD.site layer 24. J.hi = passes over obstacles.
- quake(a) / QK = ground shake (Feel button "Screen kaampna"), thump() = sub hit, toofan(giant,v,len) / TF = storm from the giant's side.
- Fixed: imp31 had reused the name puff() and silenced exhaust/drift smoke; giants now use dpuff().

## imp33 – leaping attacks, map edge
- stepHit: run-up, leap (HT = moment of contact, HA = air time), poses 5 (flying kick) and 6 (leaping punch) in the WALK shader (twice: colour and depth). HS = short slow motion. No attacks near ramps.
- edge()/edgeBack()/edgeDraw(): past the bounds the picture blinks (#lap, at most 3 a second; one fade under reduced motion) and the bike is put back on a road facing inward.

## imp34 – big map, waypoint, air tricks
- map.js: mini-map tap / M opens #bmap (pauses). PLC = places, WP = chosen place (separate from G.job; navT() = WP or job). Arrow, blue line, easy steering all follow navT().
- trick.js: KRT angles in the air; left/right = spin, Drift/Space = backflip, Brake/Down = frontflip, Drift+side = barrel roll; turns finish themselves before landing. airWall keeps a flying bike off walls.

## imp35 – hawa ki physics (Jolt)
- udaan.js replaces trick.js: rigid body of bike+rider (mass per bike WKG, inertia K.I0). Jolt Physics 1.1.2 (MIT) is imported from jsdelivr on the first begin(); until then, or if it fails, an own solver does the same sums (KRT.eng says which).
- Buttons = limited push that builds up; tuck lowers inertia; letting go = limited self-righting. trickTouch → trickLand gives bad 0..1 (speed loss) or 2 (crash: up<.5 or yaw>1.45). trickSettle runs the touch-down bounce.
- Tests: /tmp/ph1.py, ph2.py (hold-time sweep), NOJOLT=1 for the own solver.

## imp36 – tried and taken back: Asphalt knee-down lean and closer rolling camera. He preferred the older road drift and camera. Do not bring back unasked.

## imp37 – hawa ka control
- imp37/hawa.js on top of imp35: Left/Right winds up a flat spin with light tilt (~25 deg), released it keeps turning, opposite button straightens (K.md 1 spin, 2 straighten; K.lk = button must be released first). No auto yaw help before landing; crooked landing only costs speed. Double tap drift/brake = flips.

## imp38 – mud kar jump + Space
- Launch remembers the side steered in the last .55 s (K.cd). Space/Drift held then turns the bike slowly that way (K.md 3, about one full turn per normal jump); let go = turn dies away and stays; opposite = straight. Straight jump: Space alone = nose up, twice = backflip.
- Two nights: TODS.raat (as before the giants) and TODS.toofan (giants, storm, quakes, blue moon). Inside, TOD is 'raat' for both; GD=1 means Toofan; todKey() gives the menu value. The old "Dev (raat)" switch is gone.

## imp39 – race mode, four mode cards on the menu
- imp39/race.js: RACES (11, real street routes via raceWay), PALS (3 friends on own bikes/riders), RC.st = off/seek/bet/count/go/done. Circle -> raceAsk (bet sheet, raceCam) -> raceGo -> raceEnd. Wallet = store 'lr-purse' (play money), best times 'lr-race'.
- Friends: palStep follows the line, dodges traffic/NAKA, falls when hit hard; speed = sk per level plus catch-up (gap/200). raceRamp stops easy mode from taking ramps before a bend. No lives or police in a race; traffic x0.6.
- Tests: /tmp/rt.py 0-11 raja 0|1|2 (times), /tmp/vis.py (screens), /tmp/cl9.py (clip + buttons). Never evaluate an expression that returns LR.frame in Playwright: it gets called.

## imp40 – maar-peet in the race (Road Rash style)
- data/fight.json (from imp40/rig.py): joints of every rider on every bike, limb vertex ranges, hero bone groups. limbAt() gives each rider mesh attribute wj; RIDE shader moves limbs with uJ[8] (armL up/fore, armR, legL, legR). limbIk() = two-bone IK; HITK/STK = key poses.
- Player ME.f, friends p.f (fighter()). Moves kick/hit/chain/fist in MOVE. Weapons WPN: hero chain (verlet), jacket danda, didi hockey, uncle chhata, aunty belan. J = weapon (fist when very close), K = kick; touch buttons #lat #jan only in .racing.
- hp 100 ("Dum"); 0 = falls. Friends attack when alongside (f.cd) and come alongside in spells (u.at/u.rest). No fighting outside a race.
- Tests: /tmp/fp.py (poses), /tmp/rt2.py 0-8 raja 3|0 (balance), /tmp/cf.py (clip), /tmp/rk.py (buttons, riders).

## imp41 – visible fight buttons, big crashes
- smash.js: slowmo() (HS), bits()/BIT = flying pieces (3 instanced meshes), carBang/carSlide = rammed cars shoved, palFly/palFall = friend's bike and rider (R.lie mesh) tumble apart, palSmoke. Traffic bikes: knock/downCar now with height, rolls, linear ground friction. Own crash(): bike and rider travel further when struck from the side. ploughOn keeps 58% speed after bowling over a bike.
- Fighting works in every mode. Keys Z/J weapon, X/K kick, mouse left/right on the picture; #fbt = on-screen buttons on computers, #lat/#jan on touch (always).

## imp42 – Danav Yuddh (replaces the Free ride card; begin('free') still works for tests)
- Word "Danav", not "Dev": Dev also means god in Hindi. Own design: gear = kite reels (charkhi) + copper gas bottles on the belt, two talwars; giants = our brick havelis (DEV.g). Reference picture was Attack on Titan: never copy its people, gear shape, emblem or titans.
- data/fly_<rider>.json = standing bodies with 15 bones (imp42/hero42.py, others.py, common.py; preview prev.py). JS parts imp42/dev1.js (giants, boulders, town heights topAt), dev2.js (bodies, poses TNP, gear, talwar), dev3.js (effects, sounds, hooks, blows), dev4.js (flight, friends, waves, camera, HUD, input); ui.html, dh.html, wire42.py.
- TN = state. tnStep replaces step() while G.kind==='dev'; P follows the flyer so town, traffic and map go on. Parts: nape (kills), eye (blinds), knees (2 hits = kneel), hands (2 = arm off). Second press while the ring is red = perfect. Josh full -> X = Maha Chakri. WAVES = sizes per wave.
- Tests: /tmp/d4.py <tod> <place> <skill> <n> (bot plays all waves), /tmp/clip.py (film), /tmp/d3.py (close-ups), /tmp/d5.py (phones), /tmp/d6.py (game over, restart, keys).

## imp43 – giants move like heavy bodies, targets, endless flight
- dev1.js tnGPose rewritten: feet planted (gFoot, stride = speed/cadence so no sliding), legs and arms by gLimb IK, fists reach real points, spring hands, gShove = hit reaction, g.roar (tnRoar: bows, jaw uniform opens, embers), tnDying = thrown back, knees, tips over 2.55-3.5 s, dust from 4.1 s.
- Space held = flies without end (tnWay gives the wanted direction: TN.fp point > TN.lk2 locked giant > giant under cursor > cursor/ahead; circles near a giant). Click/tap sets target (tnPoint, tnLock), Q next. Kill camera TN.kg/kt.
- Tests: /tmp/g1.py walk|roar|smash|swat|throw|stomp|die (side film with houses hidden), /tmp/g2.py (endless flight, clicks, ms per frame).

## imp44 – the people walk and run properly, camera never loses him
- dev2.js tnGait/tnFoot: planted feet, stride = speed/cadence, walk 1.7 m/s (small stick), jog 4.6, run 7.4 after ~2 s. f.hy = hip height. Hand bone turns to the grip (max 1.2 rad) and the blade follows the hand. Gear smaller and dark worn metal.
- dev4.js tnCam: camera offset is kept relative to him (no lag at speed), tries several angles for a free line, and clamps the look so he stays inside the picture. Test /tmp/w1.py prints % of frames off screen / behind a house (0 / ~5).
- He liked gta7.sebland.com (three.js too: OSM, aerial photos on roofs/ground, ~28 facade textures, online play).
- Music: credit alone is no licence. Own songs button exists; phonk station would have to be made by us.

## imp45 – giants break the town (dev5.js), entry after 10 s, new sounds
- Builds from the same game_before/head_before as imp42-44; e45.py already applied. Build: cd imp45 && python3 wire45.py && cd ../game && bash mk.sh.
- First giant after 10 s (TN.nx), far steps from 4.6 s before, rdEntry = low camera while he roars (TN.ec; any key skips after .9 s), rdShow = camera on a monument when it is broken far away.
- rdAt/rdBreak: house/poly/landmark triangles are cut into ~2.5 m chunks (rdCut), index entries of the town zeroed, pieces fly in the vertex shader (dc, dv, ds; uniform dT=TN.t). RD_.H = holes for topAt. rdClear puts everything back on leaving; rdTile after a tile is rebuilt; far ones (>330 m) are restored.
- rdWalk: giant stops and smashes what is ahead (atk.B), sweeps vehicles with the hand (g.sw), kicks with the feet. rdToss/rdFly = cars, police SUV and bikes in the air. rdCops = 3 police units per wave. rdPanic = people run, cars turn/stop.
- Sounds: snd45/pack45.py -> data/yuddh.json (32 kHz mu-law), CC0 recordings (artisticdude RPG Sound Pack, Kenney RPG Audio) + whooshes; yudWind = wind loop by speed. tnSnd falls back to the synth.
- Tests: /tmp/b1.py (opening), b3.py gate|road, b4.py (cut cost, restore), s1.py (which sounds start), film.py + amix.py (film with sound).

## imp46 – Attack on Lucknow (new name of Danav Yuddh), powers, gas by running, rescue, three levels, new menu
- Build: cd imp46 && python3 wire46.py && cd ../game && bash mk.sh (same game_before/head_before; menuhead.py rewrites the menu part of head.html; parts dev1,2,3,5,6,4 + menu.js). e46.py already applied.
- dev6.js: DFS = Easy/Medium/Hard (TN.df, store lr-df). No money in this mode: pwOrb/pwGive give one power per giant (tanki, charkhi, dhaar, kavach, up to 4 each) and one per 15 people saved. pwGas: gas drains in flight, running fills gas and TN.dc (run-up: higher jump, stronger first blow); f.dry = empty, must land and run.
- RS = rescue: green road, gate 145 m along a street away from the giants' side (RS.F), people follow rsWay (own route), 3 trapped people "Bachao!" (rsHelp/rsFree), rsMove moves the road when the fight wanders. rsPrey = giant goes for the crowd.
- menu.js: MN, mnSet(mode), mnScene, mnStep (living street), mnCam per mode; #start starts. Space for tests: LR.begin('dev'), store lr-mode.
- Tests: /tmp/mn.py w h places [t] (menu pictures), r1.py, r2.py (people saved per place), d4.py with DF=0|1|2, film2.py.
- Names: he asked for "Attack on Titans Lucknow"; kept "Attack on Lucknow" (no Titan in the name).

## imp47: compact phone HUD (18 Dec)
- /home/claude/imp47/hud47.py runs last from wire47.py (after menuhead). All phone look lives in one CSS block under `.touch`, last in head.html; desktop unchanged. Icons `.ic` in the round buttons, labels show for the first 14 s (body.lbl).
- Gauges: gas = ring round Taar (--n), josh = ring round Chakri, nitro = ring round Nitro. Radio/Sound/Feel sit in the pause sheet (#prad,#psnd,#pfeel). Map is dark on phones. nameTag() draws names without a box; TCH() = phone, tags .6 size.
- Tests: /tmp/h7.py w h out.jpg (all modes + everything at once), /tmp/h8.py (manual race, bet).

## imp48 (18 Dec)
- hud48.py (last in wire48.py). Control default is Manual: key changed to lr-ctl2, option text "Automatic" for easy.
- Nitro: NI.lv 1 = old boost, spends at most half the tank (NI.b), dt/6.4; press again while on = lv 2 (NIB()=1.75, drain dt/2.4, FOV more); third press off. #nblur = backdrop blur at screen edges (b1 1.8px, b2 3.6px).
- Button layout: Pause > "Buttons khiskao" (#play2) -> body.lay, drag .mv buttons, Save/Reset/Chhodo. Stored per lyKey() = lr-lay-(dev|manual|easy)-(p|l) as centre fractions; lyApply on setCtl, fight start/end, resize. Sticks are not movable.
- Tests: /tmp/n1.py (nitro + layout), n2.py (blur), m2.py/m3.py (all modes start, all 11 races run). t_s7e.py = t_s7 with Automatic chosen.
- BIG FIX (imp48 fix48b.py): ready() waited for the 3x3 tiles round the bike, but stream() only loads tiles inside (Q.ring+.45)*T. On phones quality drops Q.ring to 1 and the corner tile was never loaded -> start hung forever at every place whose start point is near a tile corner (only Rumi and Airport worked on Ricky's phone). ready() now uses stream's circle; settle() also streams itself and gives up waiting after 15 s.
- frame() wraps frame_() in try/catch; oops() shows "Galti: ..." small at bottom-left (#oops) so phone errors can be screenshotted. Baraat drawBaraat crashed every frame when pools were not built (fixed).
- LR debug: pend, rdy(), TL_(), dbgT(), Q_().  Full sweep: /tmp/full.py tod p|l thr all [RING1], env MODES=play,race,tour,dev. Race finish+bet: /tmp/r9.py.

## imp49 (18 Dec, fight controls + traffic)
- dev4: stick no longer turns the camera on the ground (air .45); drag-look holds 3.2 s (TN.lk); camera swings to a giant by itself only in the air near/hooked to it. TN.tg re-picked when >0.6 rad off view.
- dev3: tnTryHook picks the giant nearest the view centre (within .5 rad, <170 m, lk2 lock wins); else walls/roofs straight where you look (ix no longer bends it). tnPick ignores parts >~45 deg off view.
- fix49.py: cars always see the player on the ground (no creeping through after 1.6 s stuck), honk after 1.4 s; on foot in the fight cars are held at your body; folkSep() pushes people out of you.
- Tests: /tmp/v2.py (stick, taar to viewed giant, look away = wall, car stops before you on bike and on foot); /tmp/d4h.py = bot that turns the camera like a person (wins all 6).
## imp50: Ricky wanted the OLD camera/stick back (imp48 dev4.js restored). Real bug: tnWay() flew toward the target giant even when it was far and behind the view -> flew the wrong way; near giants worked. Now a giant steers the flight only if near (orbit range) or within 0.6 rad of the view; else fly where you look. Kept: view-based TN.tg pick, taar (tnTryHook) to the giant in view, traffic/people fixes. Test /tmp/v3.py.
## imp50 + katta.py: AKKI (Ricky's friend) shop "Katta Market"
- Menu button #katta (with face crop), overlay #kt using data/akki_shop.webp (Ricky's generated image). Store lr-akki {sw,own,belt,taar,tanki,cyl}. Wallet = purse() (lr-purse); bank() puts Delivery/Darshan G.cash into the purse at finish()/menu().
- Effects: sword SWD[AK.sw].d multiplies damage, glow colour/intensity on TN.me blades (dev2); belt: gas use /(+.15 per lvl) and flight speed +8% per lvl (tnWay wraps tnWay0); taar: +30 m range per lvl; tanki: gas regen +30% per lvl; cylinder: fight starts with full gas and one auto-refill.
- Character sheet image kept in uploads only (/mnt/user-data/uploads/f93a9348-image.png) for a future 3D AKKI.
- AKKI 3D (/home/claude/akki/build.py): views cut from the sheet, front+back photos on an inflated silhouette mesh, depth per height from the side views, side photos blended by normal (attribute suv = side uv + weight) -> data/akki.json + akki.webp (1536x1280). kattaw.py: stall + AKKI at KM (Aminabad sidewalk, -406.22,828.36, yaw -2.113), kmStep (build within 420 m, faces you, blocks the bike), #akb "AKKI se milo" (E key) opens the shop from the ride (pause), gold map dot KMQ, shop preview #ktpv (own small WebGLRenderer, pvSword/pvBelt/pvTaar/pvTank).
- Game renamed to Awadh Undercity (rename.py; artifact title too). Mode name 'Attack on Lucknow' unchanged - suggested 'Danav Darbar' (trademark closeness to Attack on Titan).
- Danav mode renamed Raat-e-Qayamat (menu button, MNM.dev.n, page description) via rename.py.
- menu51.py: premium glass menu (Cinzel logo, Outfit UI), labels Places/Time/Level, times Day/Evening/Night/Storm Night, rider hero=King, start = Start Battle/Delivery/Race/Tour, short taglines, English key hints.
- ktgun.py: Katta Market menu button shows a gold desi-pistol SVG mark instead of AKKI's face (Ricky asked). Shop overlay still uses akki_shop.webp.
- call.py (imp50): first giant entry -> TN.cld -> callStart: hand-to-ear pose TNP.call, close front camera callCam, glass call card #call, subtitles #csub, speechSynthesis lines (King: 'Akki! I can't move my body!' / AKKI: 'Switch!'), flash + gas .9 at SWITCH, controls frozen and TN.safe while TN.call>0, Skip button / any attack key skips. Uses TN.cT (TN.ct is the combo timer!).
- data/call_hero.mp3 = Ricky's recorded line 'Damn it, I can't move my body' (mono 96k, 2.75 s). callLoad() decodes it at fight start; callVoice() plays it via AC, speech fallback. CALL timeline now hero 1.0, akki 4.0, switch 4.7, end 5.7.
- call: full clip (hero 0.1-2.8 s, AKKI 'Switch' at 4.22 s) in data/call_hero.mp3; timeline ring 0, hero 1.0, wait 3.9, akki 5.2, switch 5.45, end 6.6. Pose: hand to ear from the side (Q[6..8]=.03,.19,-.04, elbow pole .95,-.12,-.3 while TN.call), right sword hidden during the call, rdShow blocked while on the call, call TN.safe .45 (above .5 makes the hero blink).
- call v3: AKKI calls you: ring 2 s (original marimba ringTone, not Apple's), auto-answer 'AKKI: Kahan ho be?' (text only), your clip (King line then AKKI 'Switch!' at +4.22 s), SWITCH ON 'Fly. Hook. Fight.'. Round AKKI photo (.cav crop of akki_shop.webp) with ring pulse + shake. Mid-fight tips akTip/tipStep (giant behind you, new wave, low HP, no gas; 11 s cooldown). Win -> akWin call 'Gazab bhai! Meri dukaan pe pahuncho... ek surprise hai.' sets AK.gift; ktOpen gives next sword free (or ₹1000).
- call v4: waits for the giant's 2 cinematic cuts (TN.cwq up to 5.5 s, player frozen meanwhile; rdShow allowed until the call starts), timeline ring 0, ans 2.0 ('Kahan ho be?' 2 s), hero 4.0, akki 8.22, switch 8.4 = powerUp() gold light pillar (PWU) + sparks + rings, text 9.3, end 11.2; hand leaves the ear at 8.4. Tips stay 4.5 s. On foot the hero walks up jump ramps/bridges (jumpY in the fight floor). NOTE TN.cq, TN.ct, PWR already exist in the code - do not reuse.
- call v5: SWITCH = blackOut() (black screen #cblk + 2 heartbeats) at 8.45, wakeUp() at 10.0 (fade in, jerk: land->cock->slash pose via TN.wk, slash sound), text 10.7, end 12.4. Pillar effect (powerUp) no longer used. Round tips: 'Be ready for Round N!' when a round is cleared. Every round now opens with a short entry cinematic (2.4 s, bosses keep 3.7 s).

## imp52 — Race badla (badla.py, after call.py)
- rgHit(u,mv,cx,cz) in land_ when I hit a rider: weight kick/chain 1, hit .85, fist .55; stn sums within 7 s; >=1.6 → fall (hp 0 → palDown). Else stagger: u.svx/svz shove (6+4w m/s, decay 1.9/s), u.wbl=1.25 wobble, speed cut, grudge u.rgd 9–13 s; 35% of riders within 22 m join (5–8 s). Toast "Name: RGQ line" (3 s cooldown).
- palStep: rg riders chase (|ds|<45, want up to top*1.2); when I lead late (RC.pr<45% len) riders behind within 80 m attack more (at triggers), catch up to top*1.12; riders 2.5–14 m ahead block my lane (g=RC.lat) late in race or with grudge.
- fightStep: grudge riders target only me, cooldown .8–1.5 s, kick 60%. No swings while wobbling.
- raceEnd clears rgd/wbl/sv/stn. Test: /tmp/bd3.py (kick → slides ~4 m, returns, hits me 100→60, 2nd kick → falls). r9 races finish.

## imp53 — Race dhamaal (badla.py rewritten)
- Riders pick a foe (u.foe, re-pick every 4–8 s, within 60 m, 90%) and ride beside him (lateral foe.lt ±1.05, want=foe.v+fd*1.1). u.lt = rider's lateral target. Riders >40 m behind me drop the foe and catch up (top*1.1).
- Any landed blow (AI on AI too) → rgHit stagger/fall (2nd good hit within 7 s drops); AI-on-AI damage .95. Victim takes the attacker as foe.
- dmBlow: sparks, hit-stop (HS.t .07 on my hits), shake, comic words in #pows (pow3: DHAD!/DHISHOOM!/THAP!/CHHANN!/THOK!, COMBO xN, K.O.!). dmKO toast "X ne Y ko gira diya!" + slowmo near me. dmChain: a falling bike can drop riders within 3 m (65%), shakes me.
- fightStep: AI candidate reach |r0|<2.1 (me 2.4), |r1|<1.4; cooldowns grudge .7–1.3, foe .9–1.7, else 1.4–2.8.
- Tests: /tmp/dm1.py (45 s race: ~4–7 falls, 5–9 wobbles, my hp 100→32–70), /tmp/dm3.py screenshots with pows; r9 races finish.

## imp54 — Race police (rcpol.py, after badla.py)
- rcPolice(dt) at stepPolice start: race 'go', RC.t>6, no CH: speed >= min(100, bikeTop*.88) km/h for 1.2 s → rcChase() (cooldown 28 s): CH.rc=1, 2 pbikes via copSpawn, CH.w=2.
- In race pbikes ride beside you (offset .2 instead of 3.2 behind, hold 1.4 m) and catch up at min(top*1.12, P.v+8).
- rcGrab: pbike within |lat|<2.5,|ahead|<2.2 → CH.pk rises (.32+.08w)/s, slows you; lathi every 1.3 s (-7 hp, PAKAD!/THOK!/LATHI!). pk>=1 → endChase('caught') race branch: fine 100*w from purse, stopped 2.6 s (RCP.hold), G.safe 3.
- copHit (from land_ when no rider target): 1st blow shove+wobble (u.cwb), 2nd within 7 s → u.cko knocked down (tips over, removed), G.ko++, 60% CH.w++ (3 → SUV). Each blow cuts pk by .45. meStrike also aims at pbikes.
- Fix: after rcGrab, endChase may null CH → return.
- LR exports CH_, POL_, F_, BS_. Tests /tmp/pl2.py (kick KO), /tmp/pl3.py (caught, fine).

## imp55 — AKKI ka offer + Aandhi 1000 (akrace.py, model /home/claude/work/sb/sb.py)
- Model: Blender (bpy) script sb.py with bl/mb.py + vehicles.py helpers, authored in game coords; export L.export(...,.5,800) → data/akbike.json (sb_body, sb_fork, sb_wf, sb_wr + sb_rider = copy of bijli_rider). Review renders: work/sb/view.py (workbench). Candy red/black, gold 5-split-spoke wheels, twin silencers, long beak fairing. No brand.
- BIKES.sb 'Aandhi 1000 (AKKI wali)' top 1.5 acc 1.55 r .31 f .76 b -.70 head .42. LAMP/EXH/INDP/ERV/kbox entries; eng_sb.json & rider_hero_sb.json copied from bijli; FGT.J/R and rider r_sb aliased to bijli.
- Bike select hides sb until store lr-sb=1 (akBikes rebuilds list). BK init ignores sb if not owned.
- Race mode: akTick in raceStep, AKO.t=3.5 s after begin('race') while seeking → akCall (#call ring, AKKI subtitle) → akOpen sheet #akof with 3 random races: Level 3 (lv0) ₹50,000, Level 2 (lv1) ₹1,00,000, Level 1 (lv2) vs AKKI (AKP rider jacket on sb, +.045 skill) for the bike (₹2,00,000 if owned). akGo: teleport + settle(), bet 0, raceAsk+raceGo. raceEnd → raceEnd_ + akEnd (prize, texts, restore RC.bet, AKO.t=25). 'Baad mein'/Esc → AKO.t=60.
- kmBike: Aandhi parked at AKKI's stall (local 2.75,0,1.5) until owned.
- Tests /tmp/ak1.py (call→sheet→Level1→AKKI racing→win→unlock), /tmp/ak2.py stall shot.
- imp55b: AKL remembers the last AKKI race; 'Phir se race' (#again, label 'AKKI se phir race') replays it with the same terms; raceNext / a normal race clears it. akLabel sets the job line 'AKKI race · prize · Pehla number chahiye'. Winning the bike switches you onto it (setBike('sb')). Lose text shows your position. Test /tmp/ak3.py.
- imp55c: progression store lr-akst (0→Race1 ₹50k open, 1→Race2 ₹1L, 2→Race3 duel, 3 done). Sheet shows locked cards (🔒) and ✓. Call line by stage. Race 3 = 1v1: RC.U=[AKP], grid me slot[1]; AKKI top = max(BS.top*1.06, sb.top*.72) * sk(+.12) → ~6% faster than you; AKKI never strikes, never falls (palDown → wobble), weapon hidden.
- akRide(g): AKKI photo mesh (akki.json) bent into a riding pose by rigid segments (torso lean .86, head, upper arm/forearm to grips, thigh/shin to pegs) with blends; akDress puts it on AKP.body and hides the jacket rider (palFallDraw respects p.akm). Tests /tmp/ak4.py, ak5 (close view), ak6 (stage 0→1), ak7 (duel → bike).
- imp55d: one-time reset on load (lr-akv!==2): removes lr-sb, lr-akst=0, bike sb→raja; later wins stay. Test /tmp/rs1.py.
- imp55e: purse default 0 (was 500); one-time lr-p0 sets lr-purse 0; ktj/betc show ₹0. Race bet still lends ₹200 when purse < ₹50 (Bablu udhaar).
- imp55f: Race 3 easier: AKKI top back to your bike's top, sk +.03 (≈.895), strong rubber band (gap/110, -.3..+.22) so he stays near. AKKI now fights (cd 2.2–3.6 s, damage x.4 → ~30 hp per 6 s alongside), weapon shows only while swinging, his mesh leans into the swing. AKKI can fall again (2 good hits); his photo mesh stays on the falling bike (akFall), no jacket lie mesh. Tests ak9 (swings, hp 100→70), ak10, ak7.
- imp55g: offer sheet has '🧪 Seedha AKKI se test race' (while Race 3 locked): akGo(1,test) → duel, no prize/progress, 'Test race phir se' replays. AKKI races no longer trigger Bablu's ₹200 loan. Test /tmp/ak11.py.

## imp56 — police5.py (after akrace.py)
- Stars 1..5 (STAR shows 5). CH.heat += dt, +16 per cop KO, +12 bike ram, +8 car ram, +3 per blow. w: >18 →2, >40 →3, >65 →4, >95 →5. Units: 1★ 1 pbike, 2–3★ 3 pbikes, 4★ +1 suv, 5★ helicopter. Pools pbike/prider 9.
- Race chase starts with 1 bike. Grab slower (.15+.03w), lathi -5, blows reach +.5/+.7 further, cut grip .7; land_ tries copHit first; meStrike aims at nearest of riders/cops.
- Ramming: pbike at >7 m/s within 1.9 m → cop knocked (cko), bits, dust, DHADAAM; suv at >6 m/s → THOK, stunned 1.3 s. dust() = grey puffs; knocked cops slide in dust.
- HELI: Three.js primitive helicopter (navy/white, no emblem), flies ~12 m up, 26+ m ahead of you circling, beam cone, rotor noise (filtered noise + 13 Hz LFO), downwash dust. While it's within 70 m CH.far can't grow. heliOff on endChase/clearCops.
- AKKI duel brutal: always grudge (hunts you, catches up to top*1.25, blocks), strikes every .8–1.5 s, damage x.75, taunts. Tests /tmp/pl5.py (stars, heli, ram), ak9, ak7, pl2, r9.

## imp57 — police6.py (after police5.py)
- Guns from 3★: pbikes (and the car at 4★, heli at 5★) fire bursts of 3 within 46 m (heli 60) every 2–3.4 s; tracer lines + muzzle flash + synth gunshot. Hit chance .4 × distance × (1-.55·steer) × drift .5 × speed>20 .75 × air .3. Hit −7 hp, GOLI!; hp 0 → crash 'Goli lag gayi!' and in races G.life-- (life 0 → caught, life 2).
- copSay: toast '📢 Police: …' + speechSynthesis (hi-IN if present), every ~9 s near, on star-ups, heli, search.
- Heli: comes from 140 m behind, hovers ~15 m up just behind you; leaves after 40 s (fuel), may return after 35 s.
- Seen/hide: seen if a unit <45 m, heli <70 m, roadblock <45 m, or before first contact (<40 s). Unseen → 'Chhupo! Ns' on plate, police route to last-known spot, no new spawns; 9 s unseen → escaped. (replaces far>5 escape).
- Roadblock (RB) from 3★: dynamic NAKA 150–190 m ahead (race route or road ahead): barricades across the road, suv + pbike, 2 constables; 45 s life. rbSmash: only BK==='sb' at >11 m/s smashes barricades/vehicles/constables (bits, dust, DHADAAM, slowmo); other bikes hit it ('…taakat wali bike chahiye: AKKI ki Aandhi!'). Footpath still open.
- Tests /tmp/pl6.py [sb], pl5, r9, ak7.
- imp57b police7.py: roadblock = wall of 3–4 police cars across the road (angled ±1.18 rad, staggered), barricades at the edges, bike + 2 constables behind. Aandhi hit shoves a car aside (vx/vz, spin wa, dust) instead of deleting it (o.sm). Pools suv 8 / swheel 32. Test /tmp/pl7.py sb (smashed 1110).
- imp57c folkhit.py: fightStep now also runs outside races (free/delivery/tour) so your blows land everywhere (raceStep early-return calls it). atkHit: the flying-punch attacker (ATK.on, j.k hit) can be hit by laat/janjeer/mukka (reach +.9): j.kd knock-back arc + spin, dust, K.O., then he flees; his blow is cancelled. meStrike aims at him too. Test /tmp/fh1.py.

## imp58 — akng.py + work/ng/ng.py: AKKI's green bike "Sher 650 (AKKI ki hari)"
- New model ng (Blender, angular sup p≈.45–.6, lime #5ccf1e, black belly, white/black slashes, upswept tail, single right-side muffler, black 6-spoke rims with green ring, silver forks). data/akbike2.json (ng_body/fork/wf/wr + ng_rider = bijli_rider); eng_ng / rider_hero_ng copied from bijli.
- BIKES.ng top 1.45 acc 1.5 f .72 b -.66 r .30; LAMP/EXH/INDP/ERV/kbox entries; FGT + rider r_ng aliases.
- Ownership bOwn(k): sb needs lr-sb, ng needs lr-ng. AKKI (AKP) rides ng; Race 3 prize is ng (lr-ng); stall shows ng until won. Red Aandhi stays for owners. Roadblock smash works with sb or ng. Offer card l1 tinted green.
- Test /tmp/ak12.py (owner of sb wins ng → list raja,toofan,nawab,sb,ng,bijli), ak5 close view.
- imp58b FIX: akng.py had put the ng alias outside the for-loop in needFight → ReferenceError → FGT never loaded → no fighter (ME.f undefined), no blows anywhere. Now braced. Quick check after any change: /tmp/kk1.py (ME.f exists) + bd3/dm1/fh1/pl2/ak9.
- imp59 nightdev.py: Battle (dev) Time list shows only Night / Storm Night (other options hidden+disabled); switching to Battle sets night (remembers lr-todd), other modes restore lr-tod. Test /tmp/nd1.py. Public link: https://sssricky97.github.io/awadh-undercity/ (GitHub Pages from main /root, .nojekyll).

## 20 Dec: AKKI -> Paul (LOCAL ONLY, not pushed / not in artifact yet)
- imp50/paul.py (last step): every shown 'AKKI' -> 'Paul' in game.js/head.html (40). Store keys lr-akki*, files data/akki*, code names AK*, unchanged.
- New Paul photo (long wavy hair + gold aviators) -> data/akki_shop.webp (1600x900 from user's 1672x941). Face crops changed to 74.1% 12.1%/750% (call + offer avatar).
- New 3D Paul from user's long-hair sheet (/mnt/user-data/uploads/4c55ca51-image.png): /home/claude/paul/seg.py cuts f,sl,b,sr (order left->right: front, left-side, back, right-side; BGR+alpha), build.py -> data/akki.json + akki.webp. Old files backed up in /home/claude/paul/old/.
- At publish: copy index.html, data/akki.json, data/akki.webp, data/akki_shop.webp, src steps; also redeploy stats worker label 'AKKI race' -> 'Paul race'.

## 20 Dec: real bike sounds (artifact only, NOT pushed to GitHub yet)
- Ricky picked Pixabay recordings (raw in /home/claude/sfx/bike/raw, meta2.json; picker artifact 407902ac..., engine A/B artifact 60d1b4b5...).
- /home/claude/sfx/eng/rec.py: recordings -> eng_<bike>.json (pitch tracked, loops at rpm labels). NEW for raja, toofan, nawab, sb. bijli + ng kept OLD (too few recordings). Old files: /home/claude/sfx/extra/eng_before/.
- /home/claude/sfx/extra/mk.py adds to awaaz.json: estart (ride start), e_bike (scooter loop for two-wheelers in traffic), bpass0-2 (pass-bys). Old: sfx/extra/awaaz_before.json.
- imp50/sfx.py: shot('estart') at ride start; 4th traffic slot e_bike for c.m.two; pass-by at3('bpass') when a fast two-wheeler closes in ~1 s.
- To push: index.html, data/awaaz.json, data/eng_{raja,toofan,nawab,sb}.json, src steps.

## 20 Dec: mobile (artifact only, NOT pushed yet)
- imp50/mobile.py (before paul.py): 2-D floating joystick in #pad (up=touch.gas, down=touch.brk, sideways=touch.x), #gas/#brk hidden in Manual on touch; right buttons re-laid (#nit #drf #jan #lat #horn) + new #cam; #bfs fullscreen in #sys (hidden where unsupported, e.g. iPhone Safari); auto fullscreen + landscape lock on Start (lr-nofs=1 turns off); #rot "Phone ghumao" overlay in portrait + auto pause; gesture/dblclick/pinch/long-press blocked on touch; Graphics select #gfx (lr-gfx low/med/high; phone default low, med on strong phones) -> start pixel ratio + start level of the slow-frame ladder (GLV high0 med1 low4: fewer trees/people/cars, smaller ring, shadows off, giants i>2 hidden); small landscape (<=700px) menu compact layout. CSS block appended after the LAST </style> of head.html (later blocks override earlier ones).
- Tests: /tmp/mob1.py android|iphone|small (Chromium emulation; WebKit could not be installed here), /tmp/desk.py.

## 21 Dec: Raat-e-Qayamat film, Awadh Mela, Doom Raja (pushed)
- Steps (src/steps, run by wire50.py before paul.py): qayamat.py/js (film intro, per-stage perch, trailer music on Switch), mela.py/js (Awadh Mela + Chor Pakdo chase and bike fight), short.py (short landscape menu), jumpover.py (bike in the air passes fences), doom.py/js (Doom Raja boss).
- Doom Raja: photo mesh from Ricky's sheet (src/assets/doom: prep.py, build.py from akki build, rig.py two-bone skin on DEVB joints) -> data/doom.json/webp. Wings, red eyes, hand power orbs, red chain. Final-wave boss with kavach until the others die; entry floats, voice, lands.
- Film after Lehar 0: Doom Raja floats where the camera can see him (dmSpot), eyes zoom, "Hum hi hain Doom Raja" (data/doomraja.mp3, music removed with demucs), chain lash, hero leaps, half of Rumi Darwaza clipped away (clipping planes on a cityMat copy), yodha voice (data/yodha.mp3) while the hero flies at him, he melts away, then only "Switch!" (data/switch.mp3, Paul's call removed).
- Rumi perch: the top chhatri is a ring of picture cards open from above, so the hero stands on the solid roof beside it (qyApex raycast).
- Audio: qayamat.mp3 (horror), qroar1/2, qtrailer.mp3, mela_amb1/2, mela_chor; cheel cry and chain crack are made in code.

## 21 Dec: Instagram follow button (pushed)
- steps/insta.py (before paul.py): "📸 Follow" in the menu header and "📸 Insta pe follow karo" in the pause card, both to instagram.com/goricky97; trk insta, insta_menu, insta_pause.
- insta.py also: Paul call card and subtitle hidden while the pause card is open (body.pzd + :has), subtitles never catch taps.

## Dec 21, 2026: Apna Rider + Doston ke saath
- Backup: tag `stable-21dec` = the game before this push; a playable copy of it is at /purana/.
- Apna Rider: 15 shirts/jackets, 12 lowers, 12 topi, 8 chashma, 8 gamchha (data/avcloth.webp, avacc.webp, avthumb.webp, avcat.json; cut by src/avcat/*.py). Clothes mapped in the FLYM shader; accessories on the head bone; saved in localStorage 'lr-av2'.
- Battle riders without helmets: the helmet shell is fitted as a ball, pulled onto the skull and coloured as hair (avHair); eye heights per rider in EY. Topi/gamchha squash the hair (uHc).
- Doston ke saath (mp.js): rooms of 2-4 on the Cloudflare worker awadh-rooms (rooms/worker.js, Durable Object Room). Host runs the danav and sends them 10x a second ('g'); friends send their blows ('hit'); each rider sends his state 15x a second ('s').

- Dec 21 (later): room card compact on phones (name+button and code+Judo on one line; card moves above the keyboard); rooms have no AI saathi, only the players.

- Dec 22: no police radio voice/text in the chase; battle shows only "Round N" banners (HUD says Round x/6); win banner "Fateh mubarak! / Qayamat tal gayi" (step quiet.py). Stats dashboard got a Multiplayer card (src/stats/worker.js).

- Dec 22 (later): Paul race 3 fairer + ladder counted (ak_s1-3/ak_w1-3); races cut to ~1.3 km ("ki taraf" in names); Sikke (coins.js): kills 10/40, win 100, Apna Rider items locked with prices; end card: like button and "Doston ke saath khelo".

## 22 Dec 2026 — Rumi Darwaza 3D, film fixes, brick blasts
- Rumi rebuilt in 3D (imp2/rumi3d.py + rumi_parts.py): depth-mapped front from the photo, real cut windows in wings, back gate with three arches, arcade and half-octagon pavilion, momo balustrades, 3D minarets, 3D chhatri, buds instead of flat photo spikes.
- Film: music starts 11.5 s in (QYSK); perch raycasts hit a small top-only copy (qyTop) — no 7 s freeze; wait for tiles max 2.5 s; camera kept out of the chhatri.
- Breaking buildings / Rumi: flying bricks (instanced), fireball flash, smoke (brkBlast/brkDraw in chh.py).

## 22 Dec 2026 (develop) — landmark ground, Ghanta Ghar
- Landmarks become ground and walls for the bike (lmMap/lmGround/lmWall in chh.py): steps and plinths up to 1.65 m can be ridden up, taller walls stop the bike.
- Ghanta Ghar rebuilt (bl/clock2.py): tower from photos (balcony, lattice band, scalloped dials, belfry, gallery, copper domes), paved square, brick-edged grass terraces, palms, lamps, Husainabad Talab, Picture Gallery, Satkhanda; park trees cleared there (FCLR).

## Map transform (game x/z ↔ lat/lon)
- 1 game unit = 1 metre. x = east, z = south. Game (0, 0) = 26.85301 N, 80.92999 E (near Kaiserbagh); best fit over nine landmarks: scale 1.002, rotation −0.2°.
- x = (lon − 80.92999) × 111320 × cos(26.855°); z = −(lat − 26.85301) × 110574.
- Tiles 200 m. Core (Ricky's hand-made tiles): x0 −2640, z0 −2500, 26 × 25 tiles. Full box: x −9040..12760, z −11100..12100 (109 × 116 tiles).
- One place for it in code: `src/map/proj.py` (`to_game`, `to_ll`).
