# Night run, Dec 9 → 10: Ruta asked "render them tonight to protect my 5h window"

One sonnet subagent per reel, run one after another (not in parallel), with short briefs. Each agent:
renders once, checks ≤5 frames, doesn't commit or upload, and replies in ≤4 lines.
After each one: re-encode to <100 MB (crf 21–22, -c:a copy), upload to Cloudinary (overwrite), update the
Notion leftovers row (Cloudinary URL, and drop « — IN EDITING, не ставити» from the title), mkprev (delete the old
preview first), update the review page entry, then commit and push.

Schedule (Notion leftovers / RUTA): 95 → Dec 16, 96 → Dec 19, 97 → Dec 22.

## Reel 95 (reel-95/build.py, Cloudinary reels/b1202/REEL-95)
1. Safe zone: everything inside x 60–1020, y 220–1500. Make the screen recording smaller and move it up
   (crop the Android status bar and nav bar). Put the ~280 px circle inside the safe zone too, never over a
   tap ring or «Карусель». Tap rings follow the screen transform.
2. Captions never overlap the screen or the circle.
3. Proof card (reel-95/assets/proof-insights.jpg) appears in the INTRO over her full screen, on
   «…в мене дуже класно залетів рілс… про OpenRouter», for ~3–4 s, with rings on Views 8,425 and Follows 71.
   Remove it from the 26–32 s spot.
4. Audio: rebuild voice from the raw /home/user/raw-1203/20261203_120415.mp4 with the same cut and speed map
   (work/r95/speedinfo.json), 48 kHz, matched loudness. Final mux: -c:v copy, AAC 256k.
Note: the stopped fix agent may have half-edited build.py (git diff vs HEAD 2bd4e06). Start from HEAD unless
the diff is clean progress.

## Reel 96 (reel-96/, Cloudinary reels/b1208/REEL-96)
1. Put back «Привіт, Ірина. Тому я зараз показую.» in the cut and the captions.
2. NO blur anywhere: drop the work/r96/priv.py pass. The Claude screen must be visible.
(The cut.py re-render with both changes may already be done: check reel-96/assets/voice.mp4, then rebuild
index.html and render.)
Keep everything else. The punch-ins stay removed.

## Reel 97 (reel-97/, Cloudinary reels/b1208/REEL-97)
1. Cut out the WHOLE CRM and calling-platform part (pipeline, salon list, script card, Quo, «Start a call»
   and the lines about them). This also removes every blur. No blur anywhere.
2. Punch-in zooms: her eyes stay at the same screen height in and out of a zoom (anchor the zoom on the
   eye line, no vertical jump). Check one zoom pair.
3. Keep the length ≤180 s. Everything else stays.

## All reels: NEVER cut profanity (Ruta: "those are load-bearing profanities")
Reel 97: put back «це піз*ець як страшно» (~481 s in the raw), captioned as she says it, uncensored.
Check that 95 and 96 dropped no swear words either.
