# Reel 1222 «Студія волосся 3D» (v2, 23.6 s)

Raw (Drive folder 1OlsTGi9HKdvc3t0pkSpf-vUK0FHuEL0A), saved as a/b/h.mp4 in $RAW:
- h = 20261222_144411 (id 1ncXB2-tiPN3bt9krz2Lj0YSS1_a3cbcf): «я просто в ахуї», kept 0.8–3.2 s, voice +7 dB
- b = 20261222_144434 (id 17oWsnKPsPwVNqgV2ZoPdo4PPY4aEVMJ0): 3D views. Scenes by time: 0–22 фолікул і шкіра,
  24–53 уся довжина (31–33 lightening, 50–53 roots coloured), 54–62 бази 1–10, 64–78 волосина, 80–128 labelled strand + dye
- a = 20261222_144657 (id 1mI-fT-UkeaijIK7DfzUw3Sa9nRifuqvf): settings clicks. Results: 11.3–14.3 damage, 24.2–26 green bg,
  29.8–33 format 16:9 → 4:5, 37.4–38.9 video. Mostly menus otherwise.

v2 (Ruta's rework): explanation **cards** (badge + title + subtitle, STYLE §5a) instead of plain captions, and
"no waiting mode": each beat = a ≤0.7 s click, then straight to the result. Download: `curl -L
"https://drive.usercontent.google.com/download?id=<id>&export=download&confirm=t"`.

Build: `HOOK=$RAW/h.mp4 HOOK_RANGE=0.8,3.2 RAW=... FONTS=RUTA/assets/fonts OUT=<abs path> python3 build.py`
(absolute paths; ~2.5 min). `CARDS_ONLY=1` stops before the final encode.
No music; SFX whoosh per beat, pop per card, mouse per click. Cloudinary reels/REEL-1222-STUDIO (+-PREVIEW-720p).
