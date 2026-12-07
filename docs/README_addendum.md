
## 2026-12-05 addendum: cinema layer (read with CHANGES-2026-12-05.md)
- Build order is now engine.html + engine2.js + engine3_night.js + engine4_cinema.js (mk_full.sh handles it; engine4 goes last).
- New per-day steps: after director.py/dirfix.py run `python3 storyboard.py dayNN.json dayNN_sb.json --apply` (shot variety), look at its report for runs with no wide/close-up, hand-add `sil`/`sym` where a scene suits them, then render. After the mix run `python3 ambience.py dayNN_sb.json amb.wav` and mix it under the voice (amix, normalize=0).
- New keys: scene roll, sil, sym, weather, opt.life; actor prof, kneel, link kinds shield/support/lift/comfort/runhand. Details in CHANGES-2026-12-05.md.
- Status: tested on a synthetic 40 s test day only; not yet used in a delivered day. Check stills of a few scenes the first time with the full engine2.js.
