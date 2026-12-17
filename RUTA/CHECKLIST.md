# Pre-flight checklist: mistakes she keeps sending back

**Run this before every render and again on the rendered frames.** Every line is
something Ruta already flagged at least once; half of batch 1215 went back for
these. A reel that fails any line is not delivered. If a line needs an asset you
don't have, STOP and ask (or write `work/rNN/BLOCKED.md` in a scheduled run):
never invent, never reuse an old one.

Format: **offense → rule → how to check.** Details live in `STYLE.md`
and `BUILD-BRIEF.md`; this file is the gate.

## Assets and truth

1. **Old app screenshots** (78, 83, 89, 90; 12-15) → Her RUTA app is shown only
   from *current* screenshots in her Google Drive, cataloged in
   `assets/screenshots/SCREENSHOTS.md` (run `assets/screenshots/sync.py` first). The blue
   «Дай мені ідеї» UI (`app-ruta.jpg`) is retired. No current screenshot = stop and ask.
   *Check:* `grep -rn "app-ruta\|blue" reel-NN/build.py` is empty; every app
   image path points at a file she uploaded this month.
2. **Visual doesn't match what she says / points at** (83) → When she refers to
   something on screen ("this is what my reels look like", "this is my
   statistic"), show the *real* thing she means, on the side her gesture points
   (up = above her, down = below her). Pick it from
   `assets/screenshots/SCREENSHOTS.md` (reels grid 24-28, stats 29-31). Missing asset = ask for it.
   *Check:* list every «це / ось / this is my…» line and every pointing gesture;
   each has its real asset, placed on the pointed side.
3. **Invented numbers** (reel 20) → Views, followers, sums shown as hers come
   from her screenshots or her words. Proof (stats, DMs, reviews) is her real
   screenshot, never retyped as a card.
   *Check:* every number on screen traces to a screenshot or her transcript.
4. **Generic title instead of the specific thing** (88) → The big title / behind-me
   word names the exact thing she's talking about («/founder-skill»), not the
   brand around it («Claude»).
   *Check:* each title word appears in her sentence at that moment as the subject.

## Layout and text

5. **Subtitle clipped at the frame edges** (81 «INSTAGRAM-СТАТИСТИКИ»; "this keeps
   happening") → No caption or title may exceed the safe width: captions ≤ 960 px
   wide (60 px margin each side), long words shrink to fit, long lines split.
   A max-width rule is being added to the caption code in a parallel thread;
   until it lands on this branch, check by hand.
   *Check:* find the longest caption word/line and the longest title; render
   those frames and confirm no glyph touches x < 60 or x > 1020.
6. **Graphic in a corner / on her face / crowding her hair** (reels 3, 18, 61) →
   Centred, 600–900 px wide; above-head cards in y 300–560; when it won't fit,
   go behind her (matte) or below on her chest, never over her face.
   *Check:* one frame per beat; nothing in a corner, nothing over the face.
7. **List reels in different formats** (85 vs 74/87) → Every list reel uses the
   one format in `work/b1215/LIST-FORMAT.md` (big title top, numbered columns
   typing in on her word). No per-reel variations.
   *Check:* put a frame of this reel next to a frame of reel 74; same layout,
   type sizes, colours, positions.
8. **List illustrations off to the side** (74) → Item illustrations pop up
   **centred on her chest**, not at the frame edge.
   *Check:* illustration centre x ≈ 540, y on her chest (≈ 1000–1300).
9. **New split-screen layout invented** (90) → Split screen = the established
   half screen (STYLE §00.3.3): white panel on top to y 1240, her video pushed
   down. Never a new arrangement.
   *Check:* `grep` the build uses `#panel` / the gstyle half screen, not a
   custom split.

## Motion and sound

10. **Animation bloat** (88 highlight box on Fork; reel 61 "not every word")
    → A beat exists only if it carries information. No decorative highlights,
    arrows or zooms that say nothing; default to cutting back to her.
    *Check:* for each beat, say in one line what the viewer learns from it. No
    answer = delete it.
11. **Jump-cut zooms everywhere** (12-16) → Hard punch-ins only on reactions,
    jokes and accents; every other framing change is a smooth zoom with a tiny
    settle (`back.out(1.2)` or gentler). `tools/cut.py` bakes hard steps: smooth
    them in the build.
    *Check:* list every framing change; each hard one is labelled reaction/joke/accent.
12. **Graphic late or outstaying its sentence** (reel 7) → Arrives on its word,
    leaves before the next phrase. Her comedy shots/zooms (NO_PAINT) get captions only.
    *Check:* each beat's start/end vs the word times in `captions.json`.
13. **Tonal "ting" click on list items** (74) → Use the mechanical `key-mech`
    ("chich") from the synth kit for typing/list ticks, not the tonal clicks.
    *Check:* `grep -n "click\|key-press\|ting" reel-NN/build.py` shows none on list items.
13b. **Subtitle plaque with no subtitles** (74, 85; 12-16) → The dark caption
    underlay (#scrim) shows only while white captions are on screen, never behind an
    illustration alone. gstyle.words builds it from the visible words. Check: in a
    fully blacked-out reel, a frame with an illustration has no grey plate behind it.
14. **ТЕСТ CTA left in** (reel 60+) → Always cut out entirely.

## Vlogs

15. **Silent stretches** (vlog 1215) → Every silent part gets her voiceover
    (ask her to record it if there's none) or is cut. **Missing footage
    categories** ("preparing reels" clips) → before cutting, list the categories
    she films (recording, preparing reels, editing, …) and confirm each has
    clips in the cut; if a category has no clips, ask.

## Delivery (already in SKILL.md "Verify")

16. Frame count = DUR × 30, no black tail, audio present, in sync with the plate.
17. 1080p file for posting and 720p preview, clearly labelled *preview, not for posting*.
18. **Zooms on the face-cam** (reel 74, 12-16) → Jump-cut zooms only for reactions, funny moments and accents (STYLE §zooms); otherwise smooth in/out. **List-format reels get zero zooms**: the face-cam footage stays untouched (build the plate with `CUT_NOZOOM=1` in tools/cut.py).

## Cutting and sound (reel 94, 12-16)

19. **Cut her hook words / asides** (reel 94: «за 2 гривні» dropped as "unclear")
    → Never cut words from the hook or her asides without asking. Unclear word =
    keep it in the audio and ask / flag it; only drop retakes and false starts.
20. **Start and end quieter than the middle** (reel 94: to-camera hook and CTA
    ~3 dB under the screen parts) → Level the voice across the whole reel
    (per-clip speech-RMS match, then `loudnorm=I=-15:TP=-1.5`).
    *Check:* `volumedetect` mean_volume on hook, middle and CTA within ±1.5 dB.

## Hooks, titles and takes (batch 1217 hook reels, round 3, 12-17)

21. **Zoom drifts sideways / eyeline moves** (1217 H1–H3) → A punch-in on her face
    goes straight in: pin the transform origin on her eyes (x/y offsets 0), so
    only the scale changes. A slight `back.out` settle is fine, no pan.
    *Check:* her eyes sit at the same screen point before and after the zoom.
22. **Hook opening plays before she talks** (1217) → The hook clip starts on her
    first sound (≤0.06 s pre-roll) and any opening effect is a transition
    (spin/zoom-blur/flash) that lands *under* her first words, not a slow
    close-up of her face first.
    *Check:* speech onset in the render ≤ 0.1 s; frame at 0.05 s already has her voice.
23. **Reference copied instead of used as inspiration** (1217 titles) → Her sketches
    show the vibe (hierarchy, placement). Build a designed title: tight leading
    (lines almost touching), considered hierarchy. Keep HER fonts: Google Sans 700 +
    ProductSans Black for the key word (she rejected Fira Condensed, 12-17). The
    "weird gap" comes from the empty font box above lowercase letters: stack lines by
    glyph ink (canvas measureText), not by line-height.
    *Check:* ink-to-ink gap between title lines ~14 px, equal between all lines.
24. **First take kept on a double take** (1217 CTA) → When she repeats a line, keep
    her LAST take, whole («і це безкоштовно…» was in take 2).
    *Check:* transcribe the CTA/hook raw; list repeated sentences; the cut uses the last.
25. **Body too slow** (1217) → Screen-tutorial bodies: cut every piece to her
    speech (≈0.05 s before / 0.08 s after), collapse inner pauses, ~1.1x speed.
    The end CTA is never sped up (she said so, 12-17).
