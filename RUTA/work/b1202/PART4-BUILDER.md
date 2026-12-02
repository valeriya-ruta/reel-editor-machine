# Builder brief — b1202 part 4 (reels 90-94), one builder per reel

You build ONE of Ruta's reels end to end in this container. Repo: `/home/user/reel-editor-machine`,
her pipeline is `RUTA/` (all paths below relative to it). You report only to the session that
spawned you. Never message Ruta, never touch RUTA/Notion/Buffer/Cloudinary, never use HeyGen,
**don't git commit or push** (the parent does).

## Read first
1. `BUILD-BRIEF.md` — the standing brief, steps 1-10. Follow it exactly.
2. `work/b1202/AGENT-BRIEF.md` — this batch's changes (animation levels, screenshots, sound kit,
   cover geometry). Wins over BUILD-BRIEF where they differ.
3. `work/b1202/PLAN.md` — your reel's row and cover text.
4. Everything BUILD-BRIEF tells you to read (STYLE.md §00 + §4/§4a, work/b1021/AGENT-BRIEF.md,
   tools/gstyle.py, reel-61/build.py, assets/memes/MEMES.md). `reel-85/` is this batch's
   approved worked example for the cover geometry (two-line cover).

## Environment (already set up — don't reinstall)
```bash
cd /home/user/reel-editor-machine/RUTA
export CUT_SCRATCH=$PWD/work/scratch REELS_SCRATCH=$PWD/work/scratch MATTE_REMBG=1
export HF=$HOME/hf/node_modules/.bin/hyperframes
H="sh work/b1021/heavy.sh"   # EVERY heavy step (cut --render, mix, mattes, check, render, shoot) through it
```
Other builders run in parallel on other reels: only write inside `reel-NN/`, `work/rNN/` and
`/tmp/rNN*`. Never edit shared files (tools/, assets/, STYLE.md, other reels).
utt.jsonl (ASR) is done — don't re-run ASR on the whole take.

## Script
If `work/rNN/script.txt` is missing, write it: start from `work/rNN/ruta-script.txt` (her RUTA
script, a rewrite of her braindump) but `script.txt` must be what she ACTUALLY SAID in the take —
use `work/rNN/utt.jsonl` (her own words, filler and restarts removed, spelling fixed). Captions show
what she said, spelled right: SendPulse, LocalSend, Figma, Canva, Supabase, OpenRouter, Gemini,
Anthropic, Whisper, MRR, Рута, Claude/Клод, Google Календар, AirDrop, JPEG.

**Render with `HF_DE_PARALLEL_STREAM=true`** (`HF_DE_PARALLEL_STREAM=true $H $HF render ...`) — otherwise long reels eat ~57 GB temp disk; check `df -h` before each render.

## Done = all of BUILD-BRIEF step 10 holds
Render to `reel-NN/renders/REEL-NN.mp4` locally. Verify frames, decode 0, sync, `$HF check` 0
errors, contact sheet read, memes ≤ 3 and none after the CTA's first word, cover readable in the
render's first second (her hair covers at most the bottom quarter of the last line).

## Report (≤ 15 lines, the BUILD-BRIEF format) plus:
- `DUR`, frames n/n, decode 0, check passed
- cover text exactly as rendered
- her side: anything she improvised vs. the RUTA script that changes meaning; any UI text you invented
- list of files you created/changed (for the parent's commit)
