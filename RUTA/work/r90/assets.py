"""Rebuild reel-90's per-reel images (reel-NN/assets is not in git). Run from RUTA/ after
tools/cut.py 90 --render:  python3 work/r90/assets.py"""
import glob, os, subprocess
from PIL import Image, ImageOps
S, D = "assets/screenshots/", "reel-90/assets/"
for d in ("wall", "logos", "shots"):
    os.makedirs(D + d, exist_ok=True)
WALL = [57, 24, 70, 26, 60, 125, 25, 76, 133, 27, 102, 128, 28, 135, 131, 141, 88, 97, 142, 139]
for i, n in enumerate(WALL):
    f = sorted(glob.glob(S + "%d-*.jpg" % n))[0]
    ImageOps.fit(Image.open(f).convert("RGB"), (270, 384), centering=(0.5, 0.0)).save(D + "wall/w%02d.jpg" % i, quality=80)
for n, o in (("43-app-laptop-l01-home", "home"), ("52-app-laptop-l09-plan", "plan")):
    Image.open(S + n + ".jpg").convert("RGB").save(D + "shots/%s.jpg" % o, quality=88)
for n, ext in (("claude", "webp"), ("chatgpt", "png"), ("notion", "png"), ("gemini", "webp"), ("canva", "jpg"), ("figma", "webp")):
    im = Image.open("assets/%s logo short.%s" % (n, ext)).convert("RGBA"); im.thumbnail((160, 160)); im.save(D + "logos/%s.png" % n)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "8.533", "-i", D + "voice.mp4", "-frames:v", "1", "-q:v", "2", D + "freeze.jpg"], check=True)
print("reel-90 assets ok")
