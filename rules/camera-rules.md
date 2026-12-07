# Camera director rules (added 2026-12-02)

Engine: `sc.dir = [{t, z, who|x,y, dy, ax, ay, g, creep}]` (scene-local seconds). Shots glide (smoothstep over `g` seconds, zoom in log space) from the previous shot; `who` tracks that actor's live position. `dy` = height above the feet (320 = face), `ax` = screen offset of the focus (-0.12 puts a right-facing actor left of centre so he looks into the frame). `creep` = slow push during the hold. Micro hand-held drift is always on.
While a close-up is on (zoom > 1.4): the background blurs more, and every actor except the focus gets a focus-pull blur. The focus actor is exposed to the checkers through `VIS.react`, so sweep.py only checks that actor's head.

Tools:
- `director.py in.json words.json needsNN out.json` adds shots from the acting data: push-in, reveal, two-shot, slow track, shot/reverse-shot, insert on a narrated prop, punch-in on a shock/fear/anger beat.
- `dirfix.py dayNNd.json needsNN words_dayNN.json` runs qa13 and drops the shots of any scene where a "must be visible" word fails, repeating until clean.
- Pipeline order: build -> autoact -> stagger -> director -> dirfix -> sweep -> stills only. Render with the final json.
Rules: close-ups never cover a label; keep wide shots at scene ends so crowds and props read; no more than one hard cut per scene (shots are glides, not cuts).

## Depth stagger and arms (2026-12-02, later)
- `stagger.py in.json out.json`: alternate neighbours (< 450 px apart) into two depth rows (back row y-26, scale x0.93). Pipeline: build -> autoact -> stagger -> director -> dirfix -> sweep.
- Engine arms: tapered arms with one smooth elbow joint (capsule()). Five idle styles chosen per actor (rest, hands clasped, hand on chest, arms folded, hand on hip) with a slow sway; they only apply when the actor is not walking, seated, holding or carrying anything. Gesture arms are relaxed (reach capped, forward-horizontal poses lowered) unless the actor holds an item; set `noRelax:1` on an actor to keep a full-reach pose (e.g. pointing).
