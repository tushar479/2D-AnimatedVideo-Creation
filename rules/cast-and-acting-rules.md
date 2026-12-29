# Cast and acting rules (Bible in 365 Days)

Added 2026-11-29 after the engine review: every character looked alike, and acting had to be placed by hand.

## 1. Cast plan BEFORE building scenes
For every day list who appears, their culture, age, body type and role, then pick presets (`python3 castsheet.py --keys a,b,c out.jpg` shows them; `--all` shows every preset; `--day dayN.json` shows the cast of a built day).
`python3 castqa.py dayN.json` warns about: Hebrew-only cast in a Pharaoh's hall, adult-sized children, 4+ identical characters in a crowd, characters not in the culture table (add them to CULT in castqa.py).

## 2. Presets (engine.html CAST)
- Egyptians: egSoldier, egSoldier2, egGuard, egTaskmaster (hold whip), egOfficial, egMagician, egQueen, egMaid, pharaohN (nemes, false beard, collar), mosesPrince.
- Hebrews/Israelites: hebSlave1-3, hebWorker, hebMother, midwife1, midwife2, moses (young), mosesOld (white beard, stoop), aaron (mitre + ephod).
- Midian: zipporah, jethro.
- Body types: childA, childB, girlA, toddler (big head, short body), elderBent, heavyMan, thinMan.
- Per-actor override: actor key `costume:{...}` merges over the preset (hold items: `hold:'spear'|'sword'|'shield'|'whip'|'scroll'|'crook'|'rod'`).
- Costume properties: hem, bare, slv, barefoot, sandal, trim, w/h (body), head (head scale), stoop, fw/fh, nose, freckles, scar, kohl, bw, nemes/nemes2, wig/wigBand, mitre, headband, beard:'pharaoh', collar, armor, ephod, gait (walk style: heavy elder child march tired brisk).
- Rules: Egyptians never wear plain Hebrew tunics; slaves are barefoot; children use child presets AND scale <= 1; no more than 3 copies of one preset in a scene (use `crowd()` with several presets).

## 3. Acting (engine keys, all scene-local seconds)
- `emo:[[t,'fear',k],[t2,'none']]` emotions: fear grief joy anger awe shame relief love worry shock pride resolve weary plead suspicion hope. Face + posture + build-up/settle; grief/fear also tremble, grief shows tears. Faces also available via `mood` (older key).
- `gest:[[t,'plead',dur]]` gestures: beckon plead shield mourn facehands bowlow chest gasp wring handsup reach fist embrace point shrug recoil.
- `gaze:[[t,target]]` target = world x | char name | 'down' 'up' 'away' 'cam'. Eyes lead, head follows .15 s later. Sad/ashamed emotions look down automatically.
- Automatic: listeners nod at the end of the speaker's phrases and mirror the speaker's emotion (fear->worry, grief->sad, joy->joy ...), blinking is irregular with double blinks, characters lean forward when they start walking and settle after stopping, gait styles per body type. Switch off with scene `noreact` / `noweight` or actor `noreact` / `noweight`; `empathy` (0-1) sets the mirror strength.
- beats.py helpers: `emo(t0,name,k,until)`, `gest(t0,name,dur)`, `gaze(t0,target)` -> merge()-friendly.

## 4. Place acting from the narration automatically
`python3 autoact.py dayN.json words.json out.json [--report] [--force]`
Scans the narration words per scene: wept/died/afraid/rejoiced/bowed/embraced/pleaded ... add emotion + gesture to the NAMED subject (name found in the 12 words before), or to the whole scene for group words (famine, died). Skips negations ("do not be afraid"), lying/sitting actors for gestures, and actors with hand-authored arm keys or emo/gest. Always look at one still per changed scene and run qa13.py afterwards.
On Day 16: 26 acting words found, 34 beats added, qa13 0 of 62 fail.

## 5. Tests
`acttest.py emo|gest out.jpg [char] [T]` all emotions / gestures on one char; `acttest2.py scene.json out.jpg t1,t2,..` strip of a scene JSON; `acttest3.py day.json words.json out.jpg sceneIdx t1,t2,..` strip from a built day (served from /root/proto).

## 6. Named people must look different (Day 27 lesson)
When 2+ named people share a scene (sons, brothers, disciples, priests), each must differ from every other in at least 3 of: height/build (`h`,`w`), skin tone, hair colour, beard (none / short / long, colour), robe or sash colour. Never give one shared costume to several named people: define a per-person LOOK table (see `LOOK` in `days/day27/body27.py`) and merge it into `costume`. After building, look at the scenesheet of every scene with 2+ named people and ask "could I tell them apart in a thumbnail-sized frame?". Day 27's first render dressed Nadab, Abihu, Eleazar and Ithamar identically; the user caught it.


## 7. Narrated physical actions (engine 19)
Pour/anoint/wash/dress/dab/prostrate/censer are real actions (see docs/CHANGES-2026-12-23.md). Example: Moses anoints Aaron -> Moses `'do':[[0.4,'anoint',2.4,{'who':'aaron'}]]` plus `'hold':'jaroil'`. acttiming fails if the narration has the verb and the scene has no matching action.

## 8. Two-person scenes and weight (engine 19/20)
- Run `tools/actionframe.py dayNNg.json` after the director: it spaces and frames both people for every pour/anoint/dab/dress/bless/hug/give scene.
- Anyone carrying something heavy: `load:'heavy'`; a child: `load:'child'`. Use `[t0,'step',dur,{dx}]` for a small step toward someone, `[t0,'strain',dur]` / `'heave'` for lifting.

## 9. Variety: the same stage and pose at most twice per video (2026-12-26)
Day 28 reused one scene (Moses and the priest standing at a scroll, same spots, same gestures) 7 times, and one leper-and-priest two-shot 4 times.
- STAGE = background + which characters + where they stand (200 px buckets) + which way they face + prop types + camera zoom bucket. POSE = STAGE + the gestures/actions used.
- `tools/stagevar.py dayNNf.json` FAILS when any STAGE or POSE is used in more than 2 scenes. `tools/actqa.sh dayNNf.json words_dayNN.json` runs it together with acttiming. Run before rendering.
- Fix by: a different camera (zoom/side/focus), swapping who stands where, a new place, moving/adding props, different actions, or merging/cutting scenes. Do not fix by nudging x by a few pixels.

## 10. Narrated tearing: use `do [t0,'tear',dur]` (engine 21)
"Tore/tear his clothes" must be SEEN: both fists grab the collar, jerk apart, cloth scraps fly, and a jagged rip stays on the robe (`a.torn:1` in later scenes). A sad gesture ('mourn', 'facehands') is not a tear. `acttiming.py` fails 'tear/tore/torn' with no `tear` action.

## 11. Checker rules for narration (acttiming.py)
A narrated action word is NOT required to be acted when it is negated ("do not touch", "no one could touch"), hypothetical ("what would you do"), inside a question, or a general statement ("the word covered many kinds"). These print `skip ...` lines so they can be checked by eye.

## 12. Action library (engine 22/23) — use these instead of generic gestures
Narrated verb → matching `do` (acttiming now requires it):
- Body: sitdown, standup, lie{dir,sleep}, fall, getup, stumble, flee, crawl, jump{h}, climb
- Objects: pickup{item}, putdown, handover{who,item}, shouldercarry, drag, push, pull, dig, plant, reap, knock{n}, opencurtain
- Contact: armaround, hug, kiss{part}, layhands, whisper, liftup, turnaway, refuse
- Bible: slaughter, lightfire, shofar, play{item:harp|timbrel}, write, eat, drink, washfeet{who}, breakbread, heal, bleed{part}, sweat, shiver, breath, laugh, nod, headshake
- Props: flybird{path,white,arc,flap}, sparks, smoke. Holds: knife, sickle, spade, torch, shofar, harp, timbrel, pen, sack, wheat, bread2
- Crowd (beats2.crowdx): sitall=t, standall=t, scatter=(t,fromx), ripple=(t,mood)
Status: solid = sit/stand/lie/fall/pickup/handover/carry/drag/dig/plant/reap/knock/hug/kiss/liftup/whisper/eat/drink/shofar/harp. Rough = flee (needs fast x move), climb, layhands (target barely kneels), turnaway (head turn subtle), slaughter (tiny prop sheep), write (small stylus). Not tested on a real day yet; crowd extras untested.

## 13. Engine 24/25 additions (2026-12-27)
- Gestures (`gest:[[t,'name',dur]]`): clap wipetears scratchhead handtoear shadeeyes armsfolded facepalm dismiss beatbreast handforehead wipebrow stretch holdbelly salute pointself shush smackfist. Hand-at-head ones look alike at wide shots: use them in close-ups and vary head tilt.
- Emotions (`emo:[[t,'name',k]]`): guilt jealousy embarrassed bored confused longing contempt despair numb amused anxious excited disbelief defiant.
- Blends: join with '+', e.g. `'joy+grief'`, `'fear+resolve'`, `'anger+shame'` (smile wins when any part smiles).
- Props (x,y = ground point): goat horse lion fish millstone plow loom net table stool lamp winepress palm wall gate city mountain{snow} water{w,h}. Weather overlays (position ignored): rain{k} storm{k} lightning{at:[t..],bx:[x..]} windlines{k}.
- Already existed before: boat, chariot, well, donkey, camel, cow, sheep, ram, snake, frog, ladder, ark, river, stream, hail, swarm, oath/stop/count/think/hips gestures, gratitude/reverence/serenity/compassion/hesitation emotions.
- Known weak: clap reads like one raised hand; mountain is a plain pyramid; guilt/longing/numb faces are subtle; no phoneme lip-sync; no ox/ass pulling a plow.

## 14. Engine 26/27 — faces, bodies, scene tools (2026-12-28)
**Faces / cast (engine26).** A CAST entry can carry `ft:{eyes,nose,ears,wr,mark,hs,hat,hc}`: eyes almond|narrow|heavy|wide; nose broad|hooked|button|long|flat; ears 0.8-1.6; wr 0-3 wrinkles; mark tattoo|birthmark|bruise|smudge|warpaint|scarL; hs topknot|braids|sidelocks|curls|receding|bun; hat dblcrown|priest|crest|kefiyeh|laurel|kingcrown|hood|wrap. Also fw/fh (face width/height), bw (brow thickness), w/h/head (body), stoop. Extras: preg, belly, wings, tassels, mantle, patches, kinghem. Per scene: `costume:{ft:{...}}`.
New cast: goliath dwarfman miriamOld maryYoung pregWoman angelWing kingWise kingShep pharaohDbl highPriest shepBoy beggarBlind mournerSack widow bride fisherman romanSoldier philistine nazirite hasidElder tradeWomanTat.
**RULE:** named people in one scene must differ in at least two of: skin, hair/headwear, body type, eye/nose set. Use `ft` to make siblings different.
**Scene tools (engine27).** scene: `sil:{sun:[x,y]}` silhouette; `grade:'dusk'|'dawn'|'night'|'storm'|'sepia'|'noon'`; `fire:{x,y,k}` firelight on faces; `drift:{z,x,y,dur}` slow push-in; `shake:{k,t0,t1}`; `rack:[[t,blurPx]]` background blur. Actors get automatic idle behaviours (weight shift, glance, breath, head tilt); `noidle:1` turns them off. Old props get a ground shadow with `shadow:1`.
Diagram props: `ftree{nodes:[[name,x,y,parentIdx]]}` `timeline{marks:[[0-1,label]],t0,dur}` `counter{from,to,t0,dur,label}` `routemap{pts:[[x,y,label]],t0,dur}` `fitcard{text,w,h}` (auto-fits text, use instead of clipped headlines) `lightfig{}` (presence of God as light only).
Riders: `beats2.ride(A,'horse'|'camel'|'donkey',x,y,char)` returns (prop, actor).
Known weak: eyes/nose variants are subtle at wide shots; camel rider floats a little; sidelocks look like rings; mountain still a plain pyramid; no phoneme lip-sync; idles change every future video slightly (use noidle:1 to switch off); nothing here has been used in a real episode yet.

## 15. Lip-sync (engine28 + tools/lipsync.py, 2026-12-28)
Every day, after the voice and words file exist and BEFORE rendering:
  `python3 tools/lipsync.py words_dayNN.json voice.wav words_dayNN.json --mode acoustic`   (adds viseme data to each word; run in the folder with kokoro-v1.0.onnx + voices-v1.0.bin)
  `python3 tools/lipcheck.py words_dayNN.json voice.wav`   (must show "loudness inside words" clearly above "outside" and a correlation above the old-cycle number)
The engine then draws the speaking mouth from real phonemes (lips close for m/b/p, round for oo/w, teeth on lip for f/v), 0.055 s ahead of the audio. Words without data fall back to the old syllable cycle.
Day 28 test: mouth-openness vs voice loudness correlation: old cycle 0.128, phoneme spread 0.201, phoneme + audio alignment 0.404. Not heard/seen in a real render yet. `tools/liptest.py` renders a face-crop sheet.
Limits: ~8 mouth shapes; beards hide the mouth on some characters; pocketsphinx was not used (it has no pronunciation for names like Abihu); the audio alignment uses loudness and zero-crossing rate, so noisy or music-heavy audio would hurt it — always feed the dry voice file.


## 16. Engine 29 and pre-render feature QA (2026-12-29)
- Bearded speakers get a ~20% larger mouth; two standing actors closer than ~125 px x scale are nudged apart for the frame (scene key `nospace:1` to disable; not for crowds >6, `do`/`lin`/`sit` actors).
- Mountain prop redrawn (ridges, shaded face, jagged snow). Side-locks drawn as hanging ringlets. Kneeling bows deeper. Clap hands meet at chest height (still reads as a wave in 3/4 view: use face 0).
- Before rendering any day run `python3 featqa.py NN` (needs the :8766 server): unknown characters, JS errors in any scene, lip-sync coverage, frame time. Scene option formats: fire {x,y,k}, drift {z,x,y}, rack [[t,px]..], grade 'dusk'|... (wrong types crash the canvas).
- YouTube rules were updated the same day (title A/B test, 2-3 word headline, layout rotation).
