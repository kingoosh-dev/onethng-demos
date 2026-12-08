# Weekly reel pipeline
Setup: copy this repo to /home/claude/reels2; copy themes_preview/_fonts to /home/claude/themes/preview/_fonts; copy seg2.py to /home/claude/ad5/, build_vo.py to /home/claude/ad6/.
Per video V: write V.json (kind pack|theme, story, segs) like examples/, add shots to shots.json, add V's HOT words in render.js, make VO (ElevenLabs eleven_v4, voice qxePw1S1QmBgjlU3GIy5 "Older Joe") -> audio/vo_V.wav, build timeline tl_V.json with build_vo.py/seg2.py (see examples), stills img/<v>_N.jpg 1080x1920 (Higgsfield nano_banana_2_1 2k, image_references = style ref), animate 3-4 shots with minimax_h3 (start_image, 9:16, 5s) -> clips_mp4/<name>.mp4, `bash ext.sh <name>`, then `bash all.sh V` -> out/V.mp4.
used_topics.txt lists topics already made — never repeat.

## Notes added 24 Nov 2026
- kind `free` = Drape Lite tail (G, F1 phone "Drape Lite", F2 "Free download", E). Tail lines: "Drape Lite is a free Shopify theme for fashion and streetwear stores." / "Free download. Try the live demo first." / "Grab a free Shopify theme. Link in bio."
- `"g":1` in V.json = one-line pivot: the pivot line is the last story shot (a generated still of a phone/laptop showing a store), and G (judged-in-seconds grid) covers only the pain line. `story` = index of the pain line. The SCROLLED PAST stamp fires on the last caption of that line.
- build_vo.py takes DEFGAP (default gap between lines). Used TEMPO=1.1 DEFGAP=0.3 (Venus TEMPO=1.05) -> 65-68s reels. Run from audio/: `SCR=../V.segs.json TAKE=take_V.mp3 OUT=vo_V.wav TLO=../tl_V.json TEMPO=1.1 SKIP='[]' GAPS='{}' DEFGAP=0.3 python3 build_vo.py` after `SCR=V.segs.json python3 seg2.py audio/take_V.mp3`.
- Higgsfield limits: 8 concurrent jobs total, 4 concurrent video jobs. nano_banana_2_1 2k = 2 credits, minimax_h3 5s = 10 credits. eleven_v4 VO ~1,000-1,100 credits per ~70s script.
- Prompt tip: the phrase "top 20% and bottom 25% only background" sometimes produces inset panels/bands; use "one single continuous scene that fills the whole frame edge to edge; no inset panels, frames, borders or lighter rectangles" instead. For mantis shrimp say "NO crab pincers".
- img/drapelite-mobile.jpg = full-page mobile screenshot of the drape-lite demo (demo banner and tab bar hidden).

## Notes added 1 Dec 2026
- Hook-first openings: line 0 is the curiosity line, shot 0 is an animated scroll-stopper (title pops at 0.15s, frame 0 is the image).
- wk/build_vo2.py = build_vo.py plus TAIL (first tail seg index) and TTEMPO (tempo for tail segs) to keep the product part <= 12s. e.g. bigben TEMPO=1.03 TTEMPO=1.18 TAIL=12.
- Short stills prompt wrapper (works fine): "Art style from the reference image only: pastel cartoon illustration, clean dark outlines, soft aqua, pink and orange palette, textured coloured-pencil shading. Subject: ... Vertical 9:16, a single full-bleed image, not a collage; one continuous scene filling the frame edge to edge, no inset panels, frames or borders. Main subject centred in the middle band (25% to 72% of the height), fully visible. No text, no letters, no words."
- minimax_h3 clips take ~7-8 min per batch of 4. If a clip zooms in hard, delete the later frames in clips/<name>/ so the ping-pong stays wide (done for ben_0).
- wk/chk.sh V grabs frame 0 + a frame 0.6s into each sentence into wk/chk_V.jpg for the shot-match review.

## Notes added 8 Dec 2026
- Only 3 reels this week (anglerfish free, Golden Gate free, Pisa pack): Higgsfield balance was 318 with no refill visible, ~60/reel; made 3 (180 credits incl. 7 regenerated stills), 138 left after.
- eleven_v4 VO: generate_speech reports a pre-charge estimate (~2,600-2,900); actual charge from get_flow_run_status was ~1,090-1,240 per ~75s take.
- Stills come back 1536x2752; wk/get.sh NAME URL downloads + crops to img/NAME.jpg (cloudfront is reachable from the shell).
- Style ref leaks characters (emu, bush hat) into scenery shots; add "(do not copy any character, animal, hat or object from it)" to the wrapper.
- For "males have no lure" type lines say "plain smooth head, NO rod, NO lure, NO light; only the female has a lure" or the model copies the lure.
- wk/chk.sh V = sampled frames at each sentence (pre-render); wk/vchk.sh V = same check on out/V.mp4.
- Pack tail kept <=12s with TEMPO=1.1 TTEMPO=1.28 TAIL=13 GAPS 0.2 on the tail lines.
