# Batch 2026-12-02 (reels 73-94) — what's different from BUILD-BRIEF.md

Follow `BUILD-BRIEF.md` in full. Only these things change:

## Environment (this container)

```bash
cd /home/user/reel-editor-machine/RUTA
export CUT_SCRATCH=$PWD/work/scratch REELS_SCRATCH=$PWD/work/scratch MATTE_REMBG=1
HF=${HF:-/tmp/claude-0/-home-user-reel-editor-machine/274e9e6e-b7cf-5aa5-828b-092b3b74e213/scratchpad/hf/node_modules/.bin/hyperframes}   # other sessions: see SESSION-SETUP.md
H="sh work/b1021/heavy.sh"
```
Raw takes: `/home/user/raw-1202/20261202_HHMMSS.mp4` (1080p HEVC, rotation -90; cut.py handles it).
`work/rNN/` has `SOURCE.txt`, `utt.jsonl`, `script.txt` (from RUTA, edited toward what she
actually said) and `RUTA_ID.txt`. Where there is no `script.txt` (her RUTA entry was only an
outline, or the take isn't in the plan), write `script.txt` yourself from `utt.jsonl` — her own
words, filler and restarts removed, spelling fixed (brand names: Claude/Клод, SendPulse,
Notion, Buffer, Apify, OpenRouter, Whisper, Supabase, Vercel, Mobbin, Refero, Threads, Fathom).
There is no `old-sketch-build.py` in this batch.

## Animation level — HER call per reel (2026-12-02). This overrides the default density.

- **normal** — the locked look exactly as reel-61.
- **less** — behind-me word(s) + at most 2 other graphic moments in the whole reel; memes 1-2.
  No moment just for motion. Her own cuts/punch-ins carry the pacing.
- **way less / barely any** — captions, ONE behind-me word for the cover frame, her cuts and
  punch-ins, at most one meme, and at most one other moment (only if it's real proof, e.g.
  her screenshot). No half screens, no full-screen UI sequences, no shuffles.
- **more screenshots** — show HER real screenshots (from `app-screenshots/b1202/`) as the
  graphic: a clean card/phone frame, a slow zoom to the part she names. Prefer the real
  image over rebuilding the UI; rebuild in HTML only if it would blur past ~1.5x.
  Blurred/hidden bits in her screenshots stay hidden (links, phone numbers).

Screenshots in `app-screenshots/b1202/` (what each shows):
- `claude-134659.jpg` Claude: "На жаль, я не можу відкрити цей рілс… Instagram не пускає…" (reel link + "Хочу такий рілс повторити")
- `claude-135153.jpg` Claude: "Підтвердила дзвінок з Анею: вівторок 24.11, 11:30… 1. Ops 2. Календар 3. Instagram… Коли оплатить, напиши мені, і я закрию угоду." (DM screenshot thumbnail on top)
- `insta-135314.jpg` the DM she got: "Дякую! Запрошення вже на пошті… посилання на Google Meet… посилання на оплату… — AI-асистентка Рути" (links already blurred)
- `claude-135359.jpg` Ruta app stats: Активні 38 з 106, нові сьогодні 0, платять 13 (circled)
- `claude-135412.jpg` Ruta app money: витрати $67.15 (OpenRouter $22.15 + Supabase + Vercel), оплати $80, MRR $80, +$10.85 (circled)
- `insta-1201-1742xx.jpg` (5) Instagram insights screens: 30-day summary 47,611 views / 2,506 followers / +142, and four reels' views/watch time
- `phone-1033xx/1034xx.jpg` (4) Digital Wellbeing: 8h26m, 10h7m, 7h4m, 9h33m total screen time, top apps Instagram/Claude/Threads

## The reels

See `work/b1202/PLAN.md` (reel -> take -> RUTA title, date, level, screenshots).
The ТЕСТ CTA rule and the memes rule still hold.

## Report and don't

Same as BUILD-BRIEF: ≤ 15 lines, never message Ruta, don't commit/push/post/touch RUTA.

## Sound kit (2026-12-02)

`assets/sfx/` is the stand-in kit from `tools/sfxsynth.py` (+ `tools/sfx.py synth` for kaching),
already generated. Don't synthesize your own sounds; if a cue name is missing, use one that exists.

## Cover text geometry (2026-12-02, learnt on reel 85)

The cover is a 2-6 word phrase (table in PLAN.md), so it usually needs two lines. Measure HER head
top in the plate at the cover moment (`ffmpeg -ss T -i assets/base.mp4 -frames:v 1`) — on wide shots
it's ≈ y 480-540, not 640. Size the text so the top line starts at y ≥ 290 and her hair covers at most
the bottom quarter of the LAST line (reel 85: `top:290px; font-size:125px`, two lines). A cover she
can't read is a failed cover — check it on the render's first second.
