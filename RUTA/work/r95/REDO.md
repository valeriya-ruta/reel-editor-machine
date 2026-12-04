# Reel 95 redo — Ruta's notes (Dec 4)

She did not like v1. Rebuild the layout; keep the cut, speed map and captions alignment.
Source: raw camera /home/user/raw-1203/20261203_120415.mp4, screen /home/user/raw-1203/screen.mp4
(Stats screenshot is in app-screenshots/b1202, see 2.)

1. **0 → ~23.4 s: her, full screen** (talking head), no screen, until «…як це зробити.».
2. **Proof of the reel that worked**: when she says «всі рілси, які в мене спрацювали … OpenRouter … класно
   залетів, як бачите» (~25–36 s), show HER screenshot `app-screenshots/b1202/insta-1201-174244.jpg`
   (IG insights: 8,425 views, 6,534 viewers, 24s avg watch, 71 follows, + 193/11/2/124/375 row).
   Card style like reel 88's proof (rounded, shadow), pop in; highlight Views 8,425 and Follows 71
   (ring/marker). This is the exact screenshot she picked — use it, don't take one from the recording.
3. **Screen parts layout — NO matte cut-out** (she hates the halo/background showing through).
   Screen recording big and fully visible; her in a **small circle** (circular crop of the raw camera,
   white ring, ~300–340 px) at the bottom, tutorial style. The circle must never cover a button she taps
   or the word «Карусель» — check each tap moment and move the circle left/right per section if needed.
4. **Show where she taps**: a tap ripple/ring at each button she presses (find them by stepping through
   the screen recording frames where the UI changes). Keep it clean, one ring per tap.
5. **Makeup waits** (the sped-up waiting parts, «малюватись», «друге око» etc.): show **her full screen**
   doing makeup (sped up, ⏩ badge), not the screen.
6. **Ending**: when the screen part ends, cut cleanly to her full screen. No leftover cut-out with the
   screen gone (v1 had her cut-out stuck alone, then full screen).
7. **«RUTA» in English caps** everywhere: captions (whisper «руту/рута» → RUTA) and CTA
   «Пиши RUTA в коментарі». Same fix in RUTA caption (write_caption) and Notion leftovers row Caption.
8. Captions never over the circle or the tap targets.

Deliver: render (split in halves at 65 s and concat if it OOMs), verify, re-upload Cloudinary
reels/b1202/REEL-95 (overwrite), update Notion leftovers row Cloudinary + Caption, RUTA caption,
mkprev 95 (delete old preview first), review page entry 95 u:"Оновлено: …" + publish, commit+push.
