# Engine file order (mk_full.sh concatenates engine.html + these, later files wrap earlier ones)
engine2 .. engine21_tear (core, acting, weight, tear) → engine22_actions2, engine22_draw, engine23_bible (action library) → engine24_gest (gestures, emotions) → engine25_world (props: animals, objects, land, weather) → engine26_faces (face/hair/hat/body variety, cast) → engine27_scene (sil/grade/fire/drift/rack, idles, diagrams) → engine28_lip (phoneme mouth) → engine29_fix (bearded mouth, auto-spacing, mountain, deeper kneel).
Rules: new wrappers go LAST in the list; the outermost wrapper of drawProp/person/act/head/drawScene wins. Never reorder.
Per-day tools: lipsync.py + lipcheck.py (before render), featqa.py NN (JS errors, unknown chars, lip data, frame time), actionframe.py, stagevar.py, ytcheck.py.
Known limits: clap reads as a wave in 3/4 view (use face 0 for a front clap); crowd extras sitall/standall/scatter/ripple untested; auto-spacing skips crowds >6, actors with do/lin/sit (scene key nospace:1 turns it off); old titles are only auto-fit for `label` props (use fitcard for new headlines).
Regression (2026-12-29): Day 27/28 stills are pixel-identical old vs new except tiny idle head shifts and the new mouth shapes. Frame time old = new (~560 ms headless).

## engine30_look.js (2026-12-31) - richer look, on by default
Lighting on characters (warm key light, cool shade, ground bounce, cloth weave, robe folds, rim light), a redrawn goat, aerial haze between hills, sun glow and light shafts, ground grain and dune ripples, drifting dust and bokeh, warm-top/cool-bottom grade. Only desert/camp backgrounds and persons with scale > 0.5 are affected.
Switch off with `?look=0` (URL) or `window.__LOOK=0`; use it when re-rendering an older day so it looks the same as before. `window.__LKL` = light side (-1 left). Test: `python3 tools/looktest.py` writes /tmp/look0.png (old) and /tmp/look1.png (new). Frame time +~100 ms headless.
