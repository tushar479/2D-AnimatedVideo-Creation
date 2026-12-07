# Scene-setting rules (Bible in 365 Days)

Added after Day 16 review, when the user found: old, sick Jacob shown sitting in the desert; Pharaoh sitting on the ground in front of a desert gate; Joseph's palace scenes shown outdoors. A scene's PLACE must fit the story, not only the action and the words.

## 1. Make a location plan BEFORE building the scene list
For every script line write one row: line -> where is this, who is present, what state are they in (healthy / old / sick / dying / dead).
Save it as `places<N>.json` (see `places16.json`):
`{"indoor":[chars that may never be outdoors],"scenes":[{"from":t0,"to":t1,"bg":["throne"],"why":"..."}]}`
Times come from the built `dayN.json` scene starts, so fill it in after the first build and re-check after every edit.

## 2. Place -> engine background (what to use)
| Story place | bg | props |
|---|---|---|
| Pharaoh / any king's court, Joseph as ruler in his palace | `throne` | king sits on prop `throne` at (x,Y), `dy:-300`; king actor y = Y-60, sit=[[0,1]] |
| Sick, old or dying person, deathbed, a family in a house | `chamber` | `BED()` + person via `JBed`; dying = lie down (rot -1.5) in the bed |
| Burial / coffin | `chamber` (Egypt) or `cave` (tomb in Canaan) | `coffin` prop |
| Prison, dungeon | `prison` | `bars` prop in front for the cell door |
| Temple, tabernacle | `temple` | `menorah`, altar |
| Sea, river, boat, baby in a basket | `sea` (opt `river:1`; `parted:1` for the Red Sea) | `boat`, `basket` |
| Cave | `cave` (opt `fire:1`) | |
| Court of another land | `throne` with opt `theme`: babylon / persia / assyria | `throne` |
| Travel, tents, fields, wells, famine fields, camps | `camp` / `field` / `wild` / `night` | |
| City gate, meeting arrivals outdoors | `gate` | |
| Humble home / bakery | `interior` | |
Rules of thumb:
- Anyone old, sick, injured or dying is never outdoors, unless the text says so.
- Anyone of royal or high rank at work (king, ruler) is in a palace hall, seated if a king.
- Nobody sits on bare ground unless poor, travelling or mourning; kings sit on a throne.
- Seated person must have a seat or bed prop under them; lying person must have a bed or coffin.

## 3. Automatic check (run before every render)
`python3 locqa.py dayN.json placesN.json` - must print `location QA: all scenes fit`.
Built-in rules: seated Pharaoh/Abimelech needs bg throne + throne prop; a lying actor needs bg chamber + bed/coffin; plan rows force the bg per time range.
Also run it again after ANY scene edit. Then do a visual spot-check of one frame per new place.

## 4. Re-render only what changed
Rebuild the day JSON, diff against the previous JSON (scene by scene), re-render the changed scene frame ranges (+-8 frames for the fade), re-encode. `engine_full.html` must be rebuilt with `bash mk_full.sh` after engine2.js edits, and the preview server (`/root/ensure_server.sh`) must be running (a dead server silently produces an unchanged video: check frame file timestamps before encoding).

## 5. Automatic narration check
`python3 locqa.py dayN.json placesN.json --lines <dayDir>/data/lines.json` also runs `mkplaces.py`, which reads the narration of each scene and FAILs when a strong place word (prison, palace/throne, temple, bed/sick/dying) does not match the scene bg. It writes a draft plan with `mkplaces.py lines.json dayN.json out.json`. REVIEW lines are hints only (look at the scene).

## 6. TIME OF DAY must match the narration (added 2026-12-04)
Found by the user in Day 19: "by night, a pillar of fire" was drawn in daylight, because `bgDesert`/`bgWild` ignored `opt.sky:'night'`, `bgSea` left the water bright, and the light source stayed a sun.
- Night narration (night, midnight, moon, stars, darkness, evening) => scene `opt.sky='night'` (use `NGT`). Day narration (morning, dawn, noon, daylight) => never `night`.
- Engine: append `engine-v3/engine3_night.js` after `engine2.js` when building `engine_full.html`. It makes camp/desert/wild draw `bgNightCamp` (stars, moon, dark hills), darkens night water and shore, and uses the moon as the light source. Indoor backgrounds (interior, chamber, throne, prison, temple, cave) ignore the sky by design.
- Check before every render: `python3 timecheck_sky.py dayNNf.json words_dayNN.json` must print `0 error(s)`.
- Look at one still of EVERY night scene before delivering (the earlier stills never covered them).
