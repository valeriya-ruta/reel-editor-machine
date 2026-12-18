# -*- coding: utf-8 -*-
"""Reel 1218 (DM-answer showcase, raw 20261218_161952): the under-a-minute cut.
Ruta (12-18): "total reel should be under a minute, cut redundant parts".
Keeps (raw seconds) in keeps_raw.json: intro question, refs, subtitle demos,
grade demo, here/here/here, fonts, word/all/typing, half screen, behind-me wall,
"possibilities unlimited" (last take, from 69.95), CTA. Dropped: "I decided to
show you everything", "Claude adapts the way you want", the whole "my style /
I don't check reels / +700" part (78-121 s) and "Побачимось".
usage: python3 work/r1218s/cut.py RAW.mp4 -> reel-1218s/assets/cut.mp4, keeps.json"""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
FPS = 30
raw = sys.argv[1]
K = [(round(a * FPS) / FPS, round(b * FPS) / FPS) for a, b in json.load(open(os.path.join(HERE, "keeps_raw.json")))]
tmp = "/tmp/r1218cut"; os.makedirs(tmp, exist_ok=True)
parts = []
for i, (a, b) in enumerate(K):
    p = os.path.join(tmp, "p%02d.mkv" % i)
    n = int(round((b - a) * FPS))
    subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-ss", "%.4f" % max(0, a - 2), "-i", raw, "-ss", "%.4f" % (a - max(0, a - 2)),
        "-frames:v", str(n), "-an", "-vf", "scale=1080:1920:flags=lanczos,fps=30",
        "-c:v", "libx264", "-crf", "14", "-preset", "fast", "-pix_fmt", "yuv420p", p])
    parts.append(p)
lst = os.path.join(tmp, "list.txt")
open(lst, "w").write("".join("file '%s'\n" % p for p in parts))
# her voice: cut sample-exact from the raw audio in one graph, each keep exactly
# n frames long, 12 ms fades at the joins. (12-18 fix: the old per-part fades ran
# on the 2 s pre-roll clock and muted the last 2 s of every keep; per-part audio
# also drifted up to 50 ms against the picture.)
fl = []
for i, (a, b) in enumerate(K):
    d = int(round((b - a) * FPS)) / FPS
    fl.append("[0:a]atrim=start=%.5f:duration=%.5f,asetpts=PTS-STARTPTS,aresample=48000,"
              "afade=t=in:d=0.012,afade=t=out:st=%.5f:d=0.012[a%d]" % (a, d, d - 0.012, i))
fl.append("".join("[a%d]" % i for i in range(len(K))) + "concat=n=%d:v=0:a=1,loudnorm=I=-15:TP=-1.5,aresample=48000[ao]" % len(K))
wav = os.path.join(tmp, "voice.wav")
subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-i", raw, "-filter_complex", ";".join(fl), "-map", "[ao]",
                       "-c:a", "pcm_s16le", wav])
out = os.path.join(ROOT, "reel-1218s", "assets", "cut.mp4")
subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-i", wav,
    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", out])
m, t = [], 0.0
for a, b in K:
    m.append({"raw0": a, "raw1": b, "cut0": round(t, 4)}); t += int(round((b - a) * FPS)) / FPS
json.dump({"keeps": m, "dur": round(t, 4)}, open(os.path.join(HERE, "keeps.json"), "w"), indent=1)
print("dur", t)
