# -*- coding: utf-8 -*-
"""Reel 1218 «Проблема з застосунком» (raw 20261218_160231, 3:12 talking head).
Ruta's ask: cut all pauses and double takes, keep the LAST take (CHECKLIST #24), no
animations, 2-3 word subtitles, title behind her on the opening (cover).

    python3 work/r1218/cut.py RAW.mp4 OUTDIR     -> OUTDIR/plate.mp4 + OUTDIR/cut.json
"""
import json, os, subprocess, sys, wave
import numpy as np

RAW, OUT = sys.argv[1], sys.argv[2]
FPS, SR = 30, 48000
# raw ranges kept (whisper large-v3 word times); everything between is a retake or dead air
KEEP = [
    (0.40, 10.50),    # hook .. «щось думати.»  (raw 11.02-11.35 was a noise blip -> mid-word jump at 9 s, dropped)
    (12.50, 34.75),   # «Вона пов'язана…» .. «…завжди відмінити.»
    (37.15, 43.20),   # «Але в мене WayForPay…» .. «ніякі Stripe,»  (raw 34.8-37.1 = dead noise, cut per Ruta 12-18)
    (54.86, 57.18),   # last take «І я думала, що замість того, щоб створювати це все,»
    (69.12, 84.30),   # «я просто виведу оплату з застосунку на веб-сторінку» (last take) .. «такий план.»
    (92.95, 106.16),  # «І поки застосунок був в Telegram…» (drops the abandoned «І все було окей… але»)
    (125.30, 142.95), # last take (the 122-125 s tail was an aborted take: «і виявилось» was said twice) «І виявилось, що на останньому етапі онбордингу…» .. «приб'є»
    (147.72, 174.75), # «і я тепер не знаю, що робити» .. «самому Google за оплату» (drops «І я тепер думаю… Думаю,»)
    (181.08, 186.30), # 3rd (last) take «Якщо що, то в мене немає рішення цієї проблеми. Я просто з вами ділюся…»
    (188.95, 190.60), # «Отака п'ятниця.» (drops «Отакі…»)
]
PRE, POST, MINGAP = 0.09, 0.10, 0.28   # a silence over MINGAP becomes POST + PRE

a = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", RAW, "-vn", "-ac", "2", "-ar", str(SR), "-f", "s16le", "-"],
                   capture_output=True, check=True).stdout
A = np.frombuffer(a, np.int16).reshape(-1, 2).astype(np.float32)
f = SR // 100
k = len(A) // f
db = 20 * np.log10(np.sqrt((A[:k * f].reshape(k, f, 2) ** 2).mean(axis=(1, 2))) + 1)
TH = np.percentile(db, 30) + 6
sp = db > TH

pieces = []
for a0, b0 in KEEP:
    i0, i1 = int(a0 * 100), int(b0 * 100)
    s = sp[i0:i1]
    # speech runs inside the kept range
    runs, j = [], 0
    while j < len(s):
        if s[j]:
            e = j
            while e < len(s) and s[e]: e += 1
            runs.append([j, e]); j = e
        else: j += 1
    # merge runs separated by < MINGAP
    m = []
    for r in runs:
        if m and (r[0] - m[-1][1]) / 100 < MINGAP: m[-1][1] = r[1]
        else: m.append(r)
    m = [r for r in m if (r[1] - r[0]) >= 6]   # drop clicks < 60 ms
    for x, y in m:
        pa = max(a0, a0 + x / 100 - PRE); pb = min(b0, a0 + y / 100 + POST)
        pieces.append([round(pa, 3), round(pb, 3)])
# join pieces that overlap / touch
P = []
for p in pieces:
    if P and p[0] <= P[-1][1] + 0.02: P[-1][1] = max(P[-1][1], p[1])
    else: P.append(p)
# snap to frames
clips, tl = [], 0
for x, y in P:
    n = max(1, int(round((y - x) * FPS)))
    clips.append({"src_in": x, "frames": n, "tl": round(tl / FPS, 4)}); tl += n
os.makedirs(OUT, exist_ok=True)
# video: one trim per piece by frame index of the 30 fps source
sel = "+".join("between(n,%d,%d)" % (int(round(c["src_in"] * FPS)), int(round(c["src_in"] * FPS)) + c["frames"] - 1) for c in clips)
open(os.path.join(OUT, "sel.txt"), "w").write(sel)
# audio with 8 ms fades at each join
fd = int(0.008 * SR)
parts = []
for c in clips:
    s0 = int(round(c["src_in"] * FPS)) * SR // FPS
    seg = A[s0:s0 + c["frames"] * SR // FPS].copy()
    r = np.linspace(0, 1, fd)[:, None]; seg[:fd] *= r; seg[-fd:] *= r[::-1]
    parts.append(seg)
aud = np.vstack(parts)
wp = os.path.join(OUT, "voice.wav")
with wave.open(wp, "w") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes(np.clip(aud, -32768, 32767).astype(np.int16).tobytes())
pl = os.path.join(OUT, "plate.mp4")
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", RAW, "-i", wp, "-filter_complex",
                "[0:v]select='%s',setpts=N/30/TB,scale=1080:1920:flags=lanczos,format=yuv420p[v];"
                "[1:a]loudnorm=I=-15:TP=-1.5:LRA=9,aresample=48000[a]" % sel,
                "-map", "[v]", "-map", "[a]", "-r", "30", "-c:v", "libx264", "-crf", "15", "-preset", "fast",
                "-c:a", "aac", "-b:a", "192k", "-shortest", pl], check=True)
json.dump({"frames": tl, "duration": round(tl / FPS, 3), "clips": clips}, open(os.path.join(OUT, "cut.json"), "w"), indent=1)
print("pieces %d, plate %d frames = %.2f s (raw kept %.1f s)" % (len(clips), tl, tl / FPS, sum(b - a for a, b in KEEP)))
