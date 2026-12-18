# -*- coding: utf-8 -*-
"""Final composite for reel 1218: plate + title behind her (matte, 0-TITLE_OFF s) + subtitles.
Plain numpy/PIL over an ffmpeg pipe (no hyperframes: no animations by her ask).
    python3 work/r1218/compose.py PLATE.mp4 MASKDIR TITLE.png OUT.mp4 [--until SEC]
Subtitle look lives in sub_png() only, so a new style is a one-function change.
"""
import json, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, "..", "..", "assets")
PLATE, MASKS, TITLE, OUT = sys.argv[1:5]
UNTIL = float(sys.argv[sys.argv.index("--until") + 1]) if "--until" in sys.argv else None
W, H, FPS = 1080, 1920, 30
TITLE_OFF, TITLE_FADE = 2.9, 0.25
SUBS = json.load(open(os.path.join(HERE, "subs.json"), encoding="utf-8"))

# ---------------------------------------------------------------- subtitle look
SUB_FONT = ImageFont.truetype(os.path.join(R, "fonts", "GoogleSans-700.ttf"), 64)
SUB_TOP = 1410

def sub_png(txt):
    """RGBA full-width strip and its top y. Batch-1217 look: Google Sans 700 64 px, white, soft shadow."""
    img = Image.new("RGBA", (W, 200), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    f = SUB_FONT
    while d.textlength(txt, font=f) > 960: f = ImageFont.truetype(f.path, f.size - 2)
    x = (W - d.textlength(txt, font=f)) / 2
    d.text((x, 40), txt, font=f, fill="white")
    a = img.split()[3]
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0)); sh.putalpha(a.point(lambda v: int(v * .55)).filter(ImageFilter.GaussianBlur(6)))
    o = Image.new("RGBA", img.size, (0, 0, 0, 0)); o.alpha_composite(sh, (0, 2)); o.alpha_composite(img)
    return o, SUB_TOP - 40

def rgba(im):
    a = np.asarray(im, dtype=np.float32)
    return a[..., :3], a[..., 3:] / 255.0

subimgs = [rgba(sub_png(t)[0]) + (sub_png(t)[1],) for _, _, t in SUBS]
t_rgb, t_a = rgba(Image.open(TITLE).convert("RGBA"))

# optional dissolve over the jump cut at 8.87 s, OFF by default (ghosts badly: camera moves). XF_DIR=dir of 6 outgoing raw frames turns it on
XF_AT, XF_N = 266, 6
XF = [np.asarray(Image.open(os.path.join(os.environ.get("XF_DIR", "xf"), "%02d.png" % (k + 1))).convert("RGB"), np.float32) for k in range(XF_N)] \
    if os.environ.get("XF_DIR") else []
meta = json.load(open(os.path.join(os.path.dirname(PLATE), "cut.json")))
N = meta["frames"] if UNTIL is None else int(UNTIL * FPS)
dec = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-i", PLATE, "-frames:v", str(N), "-f", "rawvideo",
                        "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, H),
                        "-r", str(FPS), "-i", "-", "-i", PLATE, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "17",
                        "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "copy", "-shortest", "-movflags", "+faststart", OUT],
                       stdin=subprocess.PIPE)
for i in range(N):
    buf = dec.stdout.read(W * H * 3)
    if len(buf) < W * H * 3: break
    fr = np.frombuffer(buf, np.uint8).reshape(H, W, 3).astype(np.float32)
    t = i / FPS
    if XF and XF_AT <= i < XF_AT + XF_N:
        al = (i - XF_AT + 1) / (XF_N + 1); fr = XF[i - XF_AT] * (1 - al) + fr * al
    if t < TITLE_OFF + TITLE_FADE:
        k = 1.0 if t < TITLE_OFF else 1 - (t - TITLE_OFF) / TITLE_FADE
        mp = os.path.join(MASKS, "%03d.png" % (i + 1))
        m = np.asarray(Image.open(mp).convert("L"), np.float32)[..., None] / 255.0
        a = t_a * k * (1 - m)                       # title only where she is not
        fr = fr * (1 - a) + t_rgb * a
    for (t0, t1, _), (rgb, al, y) in zip(SUBS, subimgs):
        if t0 <= t < t1:
            h = rgb.shape[0]
            fr[y:y + h] = fr[y:y + h] * (1 - al) + rgb * al
    enc.stdin.write(np.clip(fr + 0.5, 0, 255).astype(np.uint8).tobytes())
enc.stdin.close(); enc.wait(); dec.wait()
print("wrote", OUT, i + 1, "frames")
