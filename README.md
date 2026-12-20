# 2D Animated Video Creation ("Bible in 365 Days")
Own 2D canvas engine (1920x1080, 24 fps) rendered with Playwright + ffmpeg.
- `engine/`: engine.html + engine2.js + engine3_night.js + engine4_cinema.js. `bash engine/mk_full.sh` builds `engine_full.html` (order matters).
- `tools/`: per-day builders, QA checks (castqa, locqa, timecheck, timecheck_sky, qa13), director/storyboard, voice (`mkvoice.py`, Kokoro via kokoro-onnx), ambience and mix, render drivers.
- `days/`: per-day script, scene plan, places and YouTube copy.
- `rules/`: camera, cast/acting, scene-setting and title/description rules. `docs/`: change notes.
Large media (frames, audio, mp4) are not stored here.

## Publish step (required)
Before delivery run `bash tools/publish_day.sh NN` (needs `days/dayNN/metaNN.json`, copy `days/day26/meta26.json`). It builds thumbnails, `youtubeNN.md`, `shortsNN.md` and must report 0 FAIL. Rules: `rules/youtube-rules.md`.

Trend research: before scripting run `python3 tools/research_day.py init NN "Book a-b" "topic"` and fill it (see rules/youtube-rules.md Step 0). ytcheck enforces it from Day 27.
