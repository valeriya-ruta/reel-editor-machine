# One scheduled session = one reel of batch 1215

You were started by a scheduled task with a reel number NN. Ruta is asleep: never ask
her anything, never wait for her. Keep tokens low: you orchestrate, one builder subagent builds.

1. `cd RUTA` (repo root is the working dir). Pull the batch files from the planning branch:
   `git fetch origin claude/dreamy-gauss-jkd5we && git checkout FETCH_HEAD -- work/b1215 work/b1005/utt_env.py app-screenshots/widgets app-screenshots/founder app-screenshots/list-format tools work/rNN`
   (work/rNN holds script.txt, her RUTA script saved on 12-15, and maybe NOTE.md with the format idea.)
2. Find row NN in `work/b1215/PLAN.md` → STEM, DRIVE id, RUTA id.
3. `sh work/b1215/setup.sh` (installs whisper/rembg/hyperframes + sound kit, ~5-8 min).
4. `sh work/b1215/prep.sh NN STEM DRIVE RUTAID` (download + per-utterance whisper).
5. `work/rNN/script.txt` is already there (scheduled sessions have no RUTA connector). Check that `work/rNN/utt.jsonl` is the same reel (first lines vs script). Reels 79 and 89 may be
   swapped (both open on «120 $ MRR»): if utt doesn't match, rerun prep with the other row's STEM/DRIVE.
   If NO file in the table matches, stop and report.
6. Invoke the `reel` skill's process via ONE general-purpose subagent: brief it to follow
   `RUTA/BUILD-BRIEF.md` with NN, `HF=/tmp/hf/node_modules/.bin/hyperframes`, the facts from step 5,
   the format idea from work/rNN/NOTE.md if it exists, and: after verification also make `reel-NN/renders/REEL-NN-PREVIEW-720p.mp4` (720p CRF 28);
   no commit/push/RUTA/Buffer/Cloudinary. If the script uses real UI that exists in
   `app-screenshots/`, rebuild it 1:1 from there.
7. When it reports: `SendUserFile` REEL-NN.mp4 + the preview (caption: title, «1080p = post, 720p = preview»),
   if a RUTA tool is available, `update_content_status` RUTAID → `ready` (else say so in the final message), commit work/rNN + reel-NN (renders are ignored), push your
   branch, open a draft PR titled «Reel NN: <title>». Do NOT post to Buffer.
8. Final message ≤ 6 lines: title, duration, anything she improvised, anything that failed.

If anything blocks (download 403, render fails twice), report it in the final message and stop — no retries loops.

## Vlog (task «V»)
RUTA 07476b5d-2f71-48fe-9846-d35cf9f3cd14 «Як я створюю контент (vlog)». Clips: Drive folder
1aidCk58HATvhBG0qlt7YoLIR1wTfHmgQ («How i record vlog», 8 videos): ids in work/b1215/vlog-files.txt; download each with the `drive.usercontent.google.com/download?id=…&export=download&confirm=t` URL.
Use the `video-use` skill: chronological vlog cut, phrase captions (`tools/phrasecaps.py`), no full-screen
animations, 60–90 s. Then steps 7–8 with NN = V (`VLOG-1215.mp4`).
