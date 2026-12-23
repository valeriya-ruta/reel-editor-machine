# -*- coding: utf-8 -*-
"""Chatbot lesson 1 (raw 20261223_162742, 12:19, 1920x1080 talking head).
Ruta's ask: clean out mistakes and retakes (keep the LAST take), tighten pauses.
Cut is word-based (whisper large-v3-turbo words in utt.jsonl): a gap between words over
MINGAP becomes POST + PRE, so room noise between sentences never survives.

    python3 cut.py RAW.mp4 OUTDIR   -> OUTDIR/plate.mp4 + OUTDIR/cut.json
"""
import json, os, subprocess, sys, wave
import numpy as np

RAW, OUT = sys.argv[1], sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
FPS, SR = 30, 48000
# raw time ranges DROPPED (retakes / aborted lines)
DROP = [
    (51.6, 55.15),    # 1st «В цьому відео ми спочатку поговоримо про те,» -> retake «В цьому відео ми поговоримо про те, як…» (whisper hid it in a 4.7 s «те,»)
    (69.0, 76.0),     # aborted «Далі ми поговоримо...» -> retake «Далі ми створимо…»
    (250.5, 252.35),  # «Ну і загалом мені...» false start -> «Ну і загалом мені насправді…»
    (449.30, 466.5),  # 1st take of «якщо в тебе вже були чат-боти… / якщо ні…»; keep 2nd (466.6)
    (609.0, 627.4),   # «Після чого тобі треба постійно натискати на…» + «…знову відключиться» take; keep 627.46
    (650.03, 654.78), # «але ми зробимо зараз / і після / і зараз ми зробимо» stumbles
    (716.0, 726.10),  # 1st «І, в принципі, на цьому все. Тепер я вас вітаю.»; keep 2nd
]
PRE, POST, MINGAP = 0.12, 0.16, 0.45

words = []
for l in open(os.path.join(HERE, "utt.jsonl")):
    for s, e, w in json.loads(l)["w"]:
        if not any(a <= s < b for a, b in DROP):
            words.append((s, e))
words.sort()
spans = []
for s, e in words:
    if spans and s - spans[-1][1] < MINGAP: spans[-1][1] = max(spans[-1][1], e)
    else: spans.append([s, e])
# energy (10 ms dB) splits pauses whisper hid inside stretched words
w16 = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", RAW, "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                     capture_output=True, check=True).stdout
x16 = np.frombuffer(w16, np.int16).astype(np.float32)
k = len(x16) // 160
DB = 20 * np.log10(np.sqrt((x16[:k * 160].reshape(k, 160) ** 2).mean(1)) + 1)
SIL, SILMIN = 40, 0.40
sp2 = []
for s, e in spans:
    i0, i1, cur = int(s * 100), int(e * 100), s
    j = i0
    while j < i1:
        if DB[j] < SIL:
            q = j
            while q < i1 and DB[q] < SIL: q += 1
            if (q - j) / 100 >= SILMIN and j > i0 and q < i1:
                sp2.append([cur, j / 100]); cur = q / 100
            j = q
        else: j += 1
    sp2.append([cur, e])
spans = sp2
P = []
for s, e in spans:
    a, b = max(0, s - PRE), e + POST
    for d0, d1 in DROP:       # never pad into a dropped take
        if d0 <= b <= d1 and s < d0: b = d0
        if d0 <= a <= d1 and e > d1: a = d1
    if P and a <= P[-1][1]: P[-1][1] = max(P[-1][1], b)
    else: P.append([a, b])

a = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", RAW, "-vn", "-ac", "2", "-ar", str(SR), "-f", "s16le", "-"],
                   capture_output=True, check=True).stdout
A = np.frombuffer(a, np.int16).reshape(-1, 2).astype(np.float32)
clips, tl, parts, fd = [], 0, [], int(0.010 * SR)
for x, y in P:
    f0 = int(round(x * FPS)); n = max(1, int(round((y - x) * FPS)))
    clips.append({"src_in": round(f0 / FPS, 4), "frames": n, "tl": round(tl / FPS, 4)}); tl += n
    s0 = f0 * SR // FPS
    seg = A[s0:s0 + n * SR // FPS].copy()
    r = np.linspace(0, 1, fd)[:, None]; seg[:fd] *= r; seg[-fd:] *= r[::-1]
    parts.append(seg)
os.makedirs(OUT, exist_ok=True)
wp = os.path.join(OUT, "voice.wav")
with wave.open(wp, "w") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes(np.clip(np.vstack(parts), -32768, 32767).astype(np.int16).tobytes())
sel = "+".join("between(n,%d,%d)" % (int(round(c["src_in"] * FPS)), int(round(c["src_in"] * FPS)) + c["frames"] - 1) for c in clips)
open(os.path.join(OUT, "sel.txt"), "w").write("select='%s',setpts=N/30/TB" % sel)
json.dump({"frames": tl, "duration": round(tl / FPS, 3), "clips": clips}, open(os.path.join(OUT, "cut.json"), "w"), indent=1)
print("pieces %d, plate %d frames = %.2f s" % (len(clips), tl, tl / FPS))
if "--norender" in sys.argv: sys.exit()
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", RAW, "-i", wp, "-filter_complex_script", "/dev/stdin",
                "-map", "[v]", "-map", "[a]", "-r", "30", "-c:v", "libx264", "-crf", "17", "-preset", "fast",
                "-c:a", "aac", "-b:a", "192k", "-shortest", os.path.join(OUT, "plate.mp4")],
               input=("[0:v]select='%s',setpts=N/30/TB,format=yuv420p[v];"
                      "[1:a]loudnorm=I=-16:TP=-1.5:LRA=9,aresample=48000[a]" % sel).encode(), check=True)
