"""Overlay the rendered windows (OUT/seg-*.mp4) on the plate -> OUT/LESSON-1.mp4 (+ 720p preview).
    python3 final.py PLATE.mp4 OUTDIR
"""
import glob, json, os, subprocess, sys
PLATE, OUT = sys.argv[1], sys.argv[2]
segs = sorted(glob.glob(os.path.join(OUT, "seg-*.mp4")))
cmd = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", PLATE]
fg, last = [], "0:v"
for i, s in enumerate(segs):
    m = json.load(open(s[:-4] + ".json")); t0 = m["start_frame"] / 30
    cmd += ["-i", s]
    fg.append("[%d:v]setpts=PTS-STARTPTS+%.4f/TB[s%d]" % (i + 1, t0, i))
    fg.append("[%s][s%d]overlay=eof_action=pass:enable='between(t,%.4f,%.4f)'[o%d]" % (last, i, t0, t0 + m["frames"] / 30 - 0.001, i))
    last = "o%d" % i
full = os.path.join(OUT, "LESSON-1.mp4")
cmd += ["-filter_complex", ";".join(fg), "-map", "[%s]" % last, "-map", "0:a", "-c:v", "libx264", "-crf", "18",
        "-preset", "fast", "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", full]
subprocess.run(cmd, check=True)
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", full, "-vf", "scale=1280:720", "-c:v", "libx264", "-crf", "26",
                "-preset", "fast", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart",
                os.path.join(OUT, "LESSON-1-PREVIEW-720p.mp4")], check=True)
print("ok")
