"""Speed-ramped phone clips from her RUTA app screen recordings (assets/screenshots 144/148/149),
timed to her words. Each segment: (src_from, src_to, plate_duration). Not in git (mp4)."""
import os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SS = os.path.join(ROOT, "assets", "screenshots")
OUT = os.path.join(ROOT, "reel-1218-ruta", "assets", "ui")
CLIPS = {
    "voice": ("144-app-video-01-braindump-to-reel.mp4", [(4.5, 11.5, 2.8), (12.0, 18.6, 3.9), (20.0, 28.0, 3.4)]),
    "comp": ("149-app-video-06-competitor-and-reel-scan.mp4", [(1.0, 6.0, 2.25), (13.0, 17.6, 1.75)]),
    "ins": ("148-app-video-05-insights-week-recap.mp4", [(0.0, 2.9, 4.2), (2.9, 4.2, 1.35), (4.2, 6.0, 1.35), (12.7, 13.75, 1.1)]),
}
for name, (src, segs) in CLIPS.items():
    f, parts = [], []
    for i, (a, b, d) in enumerate(segs):
        f.append("[0:v]trim=%.3f:%.3f,setpts=(PTS-STARTPTS)*%.5f,fps=30,scale=1080:2338,setsar=1[v%d]" % (a, b, d / (b - a), i))
        parts.append("[v%d]" % i)
    f.append("%sconcat=n=%d:v=1:a=0,format=yuv420p[o]" % ("".join(parts), len(segs)))
    dst = os.path.join(OUT, name + ".mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(SS, src), "-filter_complex", ";".join(f),
                    "-map", "[o]", "-an", "-c:v", "libx264", "-crf", "20", "-g", "15", "-preset", "fast", dst], check=True)
    print(name, sum(s[2] for s in segs))
