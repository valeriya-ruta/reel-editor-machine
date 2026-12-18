import os, glob
from PIL import Image
from rembg import new_session, remove
s = new_session("u2net_human_seg")
os.makedirs("mask", exist_ok=True)
for p in sorted(glob.glob("frames/*.png")):
    o = "mask/" + os.path.basename(p)
    if os.path.exists(o): continue
    m = remove(Image.open(p).convert("RGB"), session=s, only_mask=True)
    m.save(o)
