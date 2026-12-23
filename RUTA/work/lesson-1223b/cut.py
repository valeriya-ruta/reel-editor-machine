"""Cleanup cut for chatbot lesson 2 (raw 20261223_164118, «Тригери» in SendPulse).

    python3 cut.py RAW.mp4 words.json OUT.mp4 [--plan]

Removes retakes / false starts (CUTS, chosen from the faster-whisper transcript)
and squeezes every pause longer than MAX_GAP down to KEEP_GAP. Each boundary is
snapped to the quietest 10 ms frame nearby so no word gets clipped; audio gets
a 15 ms fade at every join. Prints the keep list and the old->new time map.
"""
import json, subprocess, sys
import numpy as np

raw, wordsf, out = sys.argv[1:4]
PLAN = "--plan" in sys.argv

# (from, to) in raw seconds: content to drop. Reason in the comment.
CUTS = [
    (0.0, 2.85),       # first «Привіт-привіт знову!», keep the second
    (110.40, 114.00),  # «Для будь-якої публікації означає, що на...» false start
    (173.10, 192.85),  # «Що ж робити? І тут ми... Давайте зараз уявимо» fumbling
    (271.50, 275.60),  # first «Наступний»
    (300.40, 305.62),  # «то коли люди будуть писати ключове слово в своєму ефірі» repeat
    (391.35, 441.45),  # whole first take of «містить / збігається з» (redone at 441)
    (863.05, 868.35),  # «Тому з тригерами... До речі, в Телеграмі вони…» abandoned
    (878.30, 9999),    # tail
]
MAX_GAP, KEEP_GAP = 0.9, 0.55

pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", raw, "-f", "s16le", "-ac", "1",
                      "-ar", "16000", "-"], capture_output=True, check=True).stdout
a = np.frombuffer(pcm, np.int16).astype(np.float32)
fr = 160
n = len(a) // fr
db = 10 * np.log10((a[:n * fr].reshape(n, fr) ** 2).mean(1) + 1e-9)
DUR = len(a) / 16000

def snap(t, win=0.15):
    i0, i1 = max(0, int((t - win) * 100)), min(n - 1, int((t + win) * 100))
    if i1 <= i0:
        return t
    return (i0 + int(np.argmin(db[i0:i1 + 1]))) / 100

W = json.load(open(wordsf, encoding="utf-8"))["words"]
cuts = list(CUTS)
for x, y in zip(W, W[1:]):
    g0, g1 = x["e"], y["s"]
    if g1 - g0 > MAX_GAP:
        h = (g1 - g0 - KEEP_GAP) / 2
        cuts.append((g0 + KEEP_GAP / 2 + 0.0, g1 - KEEP_GAP / 2))
cuts = sorted((max(0, s), min(DUR, e)) for s, e in cuts)
merged = []
for s, e in cuts:
    if merged and s <= merged[-1][1]:
        merged[-1] = (merged[-1][0], max(merged[-1][1], e))
    else:
        merged.append((s, e))
keeps, t = [], 0.0
for s, e in merged:
    s2 = snap(s) if s > 0 else 0
    e2 = snap(e) if e < DUR else DUR
    if s2 - t > 0.05:
        keeps.append((round(t, 3), round(s2, 3)))
    t = e2
if DUR - t > 0.05:
    keeps.append((round(t, 3), round(DUR, 3)))
# whole frames, so each part's audio and video are the same length (no drift)
keeps = [(round(round(s * 30) / 30, 4), round(round(e * 30) / 30, 4)) for s, e in keeps]

tot = 0
for s, e in keeps:
    print(f"keep {s:8.2f}-{e:8.2f}  -> new {tot:7.2f}")
    tot += e - s
print(f"{len(keeps)} segments, {DUR:.1f}s -> {tot:.1f}s")
json.dump(keeps, open(out + ".keeps.json", "w"))
if PLAN:
    sys.exit()

F = 0.015
# One encode per segment, then a stream-copy concat: a single filter graph with
# 27 trims of a 15-min 1080p source runs out of memory (killed at 16 GB).
# Parts carry PCM audio so the concat has no per-part AAC priming drift.
import os
from concurrent.futures import ThreadPoolExecutor
tmp = out + ".parts"
os.makedirs(tmp, exist_ok=True)

def enc(i):
    s, e = keeps[i]
    d = e - s
    f = f"{tmp}/{i:03d}.mkv"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{s:.3f}", "-i", raw, "-t", f"{d:.3f}",
                    "-af", f"afade=t=in:d={F},afade=t=out:st={d - F:.3f}:d={F}",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                    "-r", "30", "-c:a", "pcm_s16le", "-ar", "48000", f], check=True)
    return f

with ThreadPoolExecutor(2) as ex:
    files = list(ex.map(enc, range(len(keeps))))
open(tmp + "/list.txt", "w").write("".join(f"file '{os.path.abspath(f)}'\n" for f in files))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", tmp + "/list.txt",
                "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], check=True)
