# Audio rules (approved by the user 2026-12-13, Day 23 v3). Use for every video from Day 24.
1. The main speaker is the loudest and must be clear. Voice at least 12 dB above music+ambience while speaking (tools/mixcheck.py enforces median >= 12, p10 >= 3, -14 +-2 LUFS, peak <= -0.5 dBTP).
2. Music (mixbuild_dNN.py): `out/max * .2`, ducked `1-.85*env` (env low-passed at 4 Hz so it fades smoothly), reverb on the bed (synthetic IR, wet 1.6 / dry .55). Copy days/day23/mixbuild_d23.py as the template.
3. NO noise-burst sparkles or any high-frequency hiss/crackle. Only tonal sounds (pads, plucks, bells, soft thumps).
4. Ambience (ambience.py) is filtered 90-1800 Hz and set to volume .3 (done by tools/final_mix.sh). No crickets/birds/crowd bright noise above 1.8 kHz.
5. Final: limiter 0.7, loudnorm I=-13.5 TP=-3.5 LRA=11, AAC 160k. Run tools/final_mix.sh dNN video.mp4 upload.mp4; it runs mixcheck at the end. If MIX FAIL, fix before delivering.
6. Voice: Kokoro bm_george speed 0.9 (the channel voice). Changing the voice needs the user's approval.
