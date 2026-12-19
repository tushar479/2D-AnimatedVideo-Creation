# Engine v3 + beats (rewritten 2026-11-29, updated 2026-12-04)
Own 2D canvas engine for the "Bible in 365 Days" series: 1920x1080 @ 24 fps, Playwright frame render + ffmpeg. All files below live in the Project under engine-v3/ (copy to /home/claude/proto, drop the .txt suffix, run `bash mk_full.sh` after editing engine.html / engine2.js / engine3_night.js).

## READ FIRST: required steps for every new day
1. LOCATION PLAN: make `placesNN.json` before building (rules: claude/scene-setting-rules.md; example places16.json.txt). Pick backgrounds from the plan; if the engine has no fitting place, build it first.
2. CAST PLAN: list every character with culture, age, body type; choose presets (claude/cast-and-acting-rules.md); view them with `python3 castsheet.py --keys ... out.jpg`.
3. BUILD the day (copy build_day16.py as template). Use beats.py for key moments.
4. ACTING: `python3 autoact.py dayN.json words.json dayN_act.json --report` adds emotions/gestures from the narration; review with `acttest3.py`; hand-tune key moments with emo()/gest()/gaze().
5. CHECKS (all must pass): `python3 locqa.py dayN.json placesN.json --lines <dayDir>/data/lines.json` ("location QA: all scenes fit"), `python3 timecheck_sky.py dayN.json words.json` ("0 error(s)": night/day narration vs scene sky), `python3 castqa.py dayN.json` (0 FAIL), `WORDS=<words json> python3 qa13.py dayN.json needsN` (0 failed), `python3 timecheck.py dayN.json words.json` (0 slow), sweep.py, qasheet.py (look at the sheets). Also LOOK at one still of every night scene.
6. RENDER: `bash mk_full.sh` (builds engine_full.html = engine.html + engine2.js + engine3_night.js, in that order); `/root/ensure_server.sh` running; after rendering check that frame files have new timestamps (a dead server silently reproduces the old video).
7. AUDIO: follow rules/audio-rules.md; build the final mix with tools/final_mix.sh (checks the mix automatically).
7b. DELIVER: upload copy <= 30 MiB, landscape + vertical thumbnails, title/description per claude/youtube-title-description-format.md.
See CHANGES-2026-11-28.md (places), CHANGES-2026-11-29.md (characters + acting) and CHANGES-2026-12-04.md (night skies).

## What the engine has now
- Backgrounds (scene `bg`): camp/desert, gate, field, wild, night, mountain, interior, chamber (palace bedchamber), throne (opt theme egypt|babylon|persia|assyria), prison, temple, sea (opt river:1 / parted:1), cave (opt fire:1). Props include bed, blanket, throne, coffin, boat, basket, menorah, torch, wagon, camel, altar, bars and many more.
- Night: scene opt `sky:'night'` (use NGT). engine3_night.js makes camp/desert/wild draw the night backdrop, night sea water dark, and the moon the light source. Indoor backgrounds ignore the sky.
- Characters: 40+ presets (Egyptians, Hebrews, Midian, children, body types), per-actor `costume` override, headwear/accessory/held-item library, gait styles.
- Acting: emotion beats, gesture library, listener reactions, gaze, blink schedule, walking weight, wider face range (details in claude/cast-and-acting-rules.md).
- Cards (title, verse, point, prayer, preview, subscribe), auto-framing, light wrap, hands with separate fingers, label dodge.
- Scene keys: t0,dur,n0,bg,opt,cam,rays,vig,tint,flash,beams,props,actors,toff,hard,shake,lift,blur,nomist,nofg,nocut,react,frame,light,drift,noact,noreact,noweight, or `card`.
- Actor keys: s,x,y,face,bow,sq,smile,cry,laugh,tilt,look,amp,lin,aw,armN,armF,sit,hold,rot,mood,talk,chain,exit,gripN,gripF,carry,costume,faceok,emo,gest,gaze,noreact,noweight,empathy. Grip codes: -2 open wide, -1 flat, .3 relaxed, 1.5 fist, 2 pointing.

## Tools
- beats.py: merge(), many hand beats (fall, bow_down, embrace, kneel_pray, cower, jump_joy, point_finger, pray_hands, ...), crowd(), and the new emo()/gest()/gaze().
- autoact.py (acting from narration), acttest.py / acttest2.py / acttest3.py (acting test sheets), castsheet.py, castqa.py.
- qa13.py + needsNN.py (word-timed must-see checks), qasheet.py, sweep.py (cropped/hidden/label/card checks), timecheck.py (slow scenes), timecheck_sky.py (night/day vs narration), locqa.py + mkplaces.py (place checks), mkneeds.py + lexicon.py (draft manifest), camera.py (narration cuts), align.py (PocketSphinx forced alignment; not yet validated against a hand-timed reference).
- Preview server on port 8766 serves /root/proto; restart with /root/ensure_server.sh.
- Partial re-render: rebuild the day JSON, diff scenes against the old JSON, re-render only changed frame ranges (+-8 frames), re-encode (master crf18 veryfast; upload two-pass 510k + aac 96k).

## Status (2026-12-04)
- Day 19 delivered; its night scenes were first drawn in daylight (engine bug), so the delivered video was fixed by color-grading the finished frames (not an engine re-render). Days 18 and older may have the same bug where they used NGT on camp/desert.
- Day 16 (Genesis 46-50) delivered v4 with bedchamber + throne hall; engine upgrades since then (places, characters, acting) are NOT yet in its video.
- Days 14 and 15 videos still have the old joined-finger hands and wrong places (mkplaces flags 59 and 18 scenes); not re-rendered.
- Regression after round 3 on Day 16: qa13 0/62 fail, timecheck 0 slow scenes, locqa fits, castqa 0 FAIL.

## History (short)
- 11-24: moods, talking mouth, camera narr_cut, action checks. 11-25: label dodge, idle sway. 11-26: new hands, arm IK cap, lighting/shadows, auto-framing, cards, aligner; act() listener eye-lines; grip codes; hand-pose beats. 11-27: label fix, Day 14 re-render. 11-28: finger fix, chamber/throne, location QA. 11-29: new places (prison, temple, sea, cave), pointing fix, auto location check, character variety, acting layer v2. 12-04: night skies (engine3_night.js), time-of-day check.
- Limits: 2D ceiling ~8/10; checkers prove visibility, place fit and cast fit, not artistic quality: always look at stills.

## Publish step (required)
Before delivery run `bash tools/publish_day.sh NN` (needs `days/dayNN/metaNN.json`, copy `days/day26/meta26.json`). It builds thumbnails, `youtubeNN.md`, `shortsNN.md` and must report 0 FAIL. Rules: `rules/youtube-rules.md`.
