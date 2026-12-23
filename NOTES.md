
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
Night: anything on layer WH (30) with gl above .87 glows (shop glass, sign letters, lanterns).
Crowd frame 13 and carts use frame 7.

## Vidhan Sabha and its road (from Ricky's two YouTube links, Dec 2026)
`src/blender/vs.py`: models vidhan (replaces the old one, on the real footprint), vma, vmb, vmc, vmd (road and what stands along it) and lokb (secretariat block across the road). Wiring `src/steps/vs.py`, then edited in `src/game.js`. Road frame 8: t runs from the end of frame 2 (Burlington side) to the Hazratganj crossing, 979 m; the assembly gate is at t=638 on the right. `vsZ` clears the old buildings and trees from the grounds.
Crowd frame 14. No state emblem (a carved flower wheel stands in its place), statues are of nobody in particular, office names between the landmarks are placeholders.
