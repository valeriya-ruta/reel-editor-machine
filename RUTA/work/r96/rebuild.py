# -*- coding: utf-8 -*-
"""Reel 96 plate, no blur: raw take 20261208_215625 -> reel-96/assets/voice.mp4.
Keeps all speech (the «Привіт, Ірина. Тому я зараз показую.» line included), drops the long silences and the
restarted «І якщо ти хочеш сьогодні зустрітися, то можна.» (raw 78.4-80.35). Framing alternates 1.0 / 1.1,
centred (no punch-ins), no blur anywhere.
usage: python3 work/r96/rebuild.py [plan|render]"""
import json, os, subprocess, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SRC = "/home/user/raw-1208/20261208_215625.mp4"
SCR = os.environ.get("CUT_SCRATCH", ROOT + "/work/scratch") + "/r96clips"
FPS = 30
_pcm = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", SRC, "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                      capture_output=True, check=True).stdout
_a = np.frombuffer(_pcm, np.int16).astype(float)
_m = len(_a) // 320
db = 20 * np.log10(np.sqrt((_a[:_m * 320].reshape(_m, 320) ** 2).mean(1)) + 1)   # 20 ms energy of the raw take
sp = db > np.percentile(db, 10) + 8.0
DROP = [(1.0, 2.5), (78.40, 80.35)]      # 1.3-1.84 is a false start: the take proper opens at 3.1
GAP_KEEP = 0.5                                       # silences shorter than this stay as they are

runs, i, m = [], 0, len(sp)
while i < m:
    if sp[i]:
        j = i
        while j < m and (sp[j] or sp[min(j + 1, m - 1)] or sp[min(j + 2, m - 1)]): j += 1
        runs.append([i * .02, j * .02]); i = j
    else: i += 1
runs = [r for r in runs if r[1] - r[0] > 0.12 and r[0] > 1.0 and r[1] < 88.6]
spans = []
for r in runs:
    if any(a <= r[0] < b and r[1] <= b + 0.1 for a, b in DROP): continue
    if spans and r[0] - spans[-1][1] < GAP_KEEP: spans[-1][1] = r[1]
    else: spans.append(list(r))
segs = [(round(max(a - 0.12, 0), 3), round(b + 0.16, 3)) for a, b in spans]
# a drop that fell inside a span (start of a kept run) is handled by the run filter above
FIRST = 0
clips, t = [], 0.0
for k, (a, b) in enumerate(segs):
    n = max(1, int(round((b - a) * FPS)))
    clips.append(dict(i=k, a=a, frames=n, tl=round(t, 3), z=1.0 if k % 2 == 0 else 1.1)); t += n / FPS
json.dump(dict(source=SRC, duration=round(t, 3), clips=clips), open(HERE + "/cut.json", "w"), indent=1)
print("clips", len(clips), "duration %.2f" % t)
if len(sys.argv) < 2 or sys.argv[1] != "render": sys.exit()
os.makedirs(SCR, exist_ok=True)
files = []
for c in clips:
    p = "%s/c%03d.mkv" % (SCR, c["i"]); files.append(p)
    d = c["frames"] / FPS
    z = c["z"]
    vf = "scale=1080:1920" if z == 1.0 else "scale=1080:1920,crop=%d:%d:%d:%d,scale=1080:1920:flags=lanczos" % (
        int(1080 / z) // 2 * 2, int(1920 / z) // 2 * 2, (1080 - int(1080 / z) // 2 * 2) // 2, (1920 - int(1920 / z) // 2 * 2) // 2)
    af = "aresample=48000,afade=t=in:d=0.012,afade=t=out:st=%.3f:d=0.02" % (d - 0.02)
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", "%.3f" % c["a"], "-i", SRC, "-t", "%.3f" % d,
                    "-vf", vf + ",fps=30,format=yuv420p", "-af", af, "-c:v", "libx264", "-crf", "16", "-preset", "veryfast", "-g", "30",
                    "-ac", "2", "-c:a", "pcm_s16le", p], check=True)
open(SCR + "/list.txt", "w").write("".join("file '%s'\n" % f for f in files))
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", SCR + "/list.txt", "-c", "copy", SCR + "/cat.mkv"], check=True)
out = ROOT + "/reel-96/assets/voice.mp4"
os.makedirs(os.path.dirname(out), exist_ok=True)
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", SCR + "/cat.mkv", "-c:v", "libx264", "-crf", "17", "-preset", "fast",
                "-pix_fmt", "yuv420p", "-r", "30", "-g", "30", "-keyint_min", "30", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], check=True)
print("done", out)
