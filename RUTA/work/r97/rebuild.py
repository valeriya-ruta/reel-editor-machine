# -*- coding: utf-8 -*-
"""Rebuild reel-97/assets/voice.mp4 from the committed work/r97/timeline.json (no ASR needed).
The clip list, source ranges and zooms are exactly what edl.py planned for the final cut.
usage: python3 work/r97/rebuild.py     (raws in /home/user/raw-1208/20261208_224128.mp4 + 20261208_232002_1.mp4)"""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
ROOT = os.path.dirname(os.path.dirname(HERE))
RAW = "/home/user/raw-1208"
SRC, KELLY = RAW + "/20261208_224128.mp4", RAW + "/20261208_232002_1.mp4"
FPS, EYE_Y = 30, 880
SCR = os.environ.get("CUT_SCRATCH", ROOT + "/work/scratch") + "/r97clips"
os.makedirs(SCR, exist_ok=True)

def face_for(a):
    return (0.50, 0.43) if a < 92 else (0.55, 0.43) if a < 168 else (0.62, 0.43)

def vf(z, a):
    if z == 1.0:
        f = "scale=1080:1920"
    else:
        fx, _ = face_for(a)
        cw, ch = 1080 / z, 1920 / z
        cx = min(max(fx * 1080 - cw / 2, 0), 1080 - cw)
        cy = min(max(EYE_Y * (1 - 1.0 / z), 0), 1920 - ch)   # eyes stay at EYE_Y in and out of a zoom
        f = "crop=%.2f:%.2f:%.2f:%.2f,scale=1080:1920:flags=lanczos" % (cw, ch, cx, cy)
    return f + ",fps=30,format=yuv420p"

tl = json.load(open(HERE + "/timeline.json"))
files, n = [], 0
for c in tl["clips"]:
    total = int(round((c["t1"] - c["t0"]) * FPS))
    left = total
    for si, (a, b, z) in enumerate(c["subs"]):
        fr = left if si == len(c["subs"]) - 1 else int(round((b - a) * FPS))
        left -= fr
        d = fr / FPS
        p = "%s/c%03d.mkv" % (SCR, n); n += 1; files.append(p)
        if c["id"] == "CARD":
            cmd = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", "1.6", "-i", KELLY, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
                   "-frames:v", str(fr), "-vf", "tpad=stop_mode=clone:stop=100,fps=30,format=yuv420p", "-t", "%.3f" % d,
                   "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "16", "-preset", "veryfast", "-g", "30", "-c:a", "pcm_s16le", p]
        else:
            src = KELLY if c["id"] == "kelly" else SRC
            af = "aresample=48000,afade=t=in:d=0.012,afade=t=out:st=%.3f:d=0.02" % (d - 0.02)
            cmd = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", "%.3f" % a, "-i", src, "-t", "%.3f" % d,
                   "-vf", vf(z, a), "-af", af, "-c:v", "libx264", "-crf", "16", "-preset", "veryfast", "-g", "30",
                   "-pix_fmt", "yuv420p", "-ac", "2", "-c:a", "pcm_s16le", p]
        subprocess.run(cmd, check=True)
open(SCR + "/list.txt", "w").write("".join("file '%s'\n" % f for f in files))
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", SCR + "/list.txt", "-c", "copy", SCR + "/cat.mkv"], check=True)
out = ROOT + "/reel-97/assets/voice.mp4"
os.makedirs(os.path.dirname(out), exist_ok=True)
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", SCR + "/cat.mkv", "-c:v", "libx264", "-crf", "17", "-preset", "fast",
                "-pix_fmt", "yuv420p", "-r", "30", "-g", "30", "-keyint_min", "30", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], check=True)
print("done", out)
