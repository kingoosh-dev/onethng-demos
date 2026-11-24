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
