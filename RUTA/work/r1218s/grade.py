# -*- coding: utf-8 -*-
"""Her line «зараз я зроблю своє відео трошечки більш таким теплим» -> the plate
warms up over the phrase; «а зараз я поверну до свого типового холодного» -> back.
cut.mp4 -> voice.mp4 (graded plate, her voice).   usage: python3 work/r1218/grade.py"""
import os, subprocess
R = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "reel-1218s", "assets")
W0, W1 = 17.19, 19.62     # «зараз я зроблю ... теплим»
C0, C1 = 20.29, 22.22     # «а зараз я поверну ... холодного»
vf = ("[0:v]split[a][b];[b]trim=start=%.3f:end=%.3f,setpts=PTS-STARTPTS,"
      "colortemperature=temperature=4500:mix=0.6:pl=0.6,"   # 12-18: a slight, natural warmth (was 3300/0.9, too orange)
      "colorbalance=rm=0.03:bm=-0.035:rh=0.015:bh=-0.02,eq=saturation=1.06,format=yuva420p,"
      "fade=t=in:st=0:d=%.3f:alpha=1,fade=t=out:st=%.3f:d=%.3f:alpha=1,setpts=PTS+%.3f/TB[w];"
      "[a][w]overlay=eof_action=pass:format=auto,format=yuv420p[v]"
      % (W0, C1, W1 - W0, C0 - W0, C1 - C0, W0))
subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(R, "cut.mp4"), "-filter_complex", vf,
                       "-map", "[v]", "-map", "0:a", "-c:v", "libx264", "-crf", "15", "-preset", "medium",
                       "-pix_fmt", "yuv420p", "-c:a", "copy", os.path.join(R, "voice.mp4")])
