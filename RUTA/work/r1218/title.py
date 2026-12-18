from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets") + "/"
GS = R + "fonts/GoogleSans-700.ttf"; PSB = R + "captions/ProductSans-Black.woff"
X0, GAP, BOTTOM, MAXW = 70, 14, 540, 940
lines = [("проблема з", GS, None), ("застосунком", PSB, MAXW)]
def fit(txt, path, w):
    s = 400
    while True:
        f = ImageFont.truetype(path, s); b = f.getbbox(txt)
        if b[2] - b[0] <= w: return f, b
        s -= 2
f2, b2 = fit("застосунком", PSB, MAXW)
f1 = ImageFont.truetype(GS, int(f2.size * 0.62)); b1 = f1.getbbox("проблема з")
img = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
y2 = BOTTOM - b2[3]                     # ink bottom of key word at BOTTOM
top2 = y2 + b2[1]
y1 = top2 - GAP - b1[3]
d.text((X0 - b1[0], y1), "проблема з", font=f1, fill="white")
d.text((X0 - b2[0], y2), "застосунком", font=f2, fill="white")
a = img.split()[3]
sh = Image.new("RGBA", img.size, (0, 0, 0, 0)); sh.putalpha(a.point(lambda v: v * 0.32).filter(ImageFilter.GaussianBlur(11)))
out = Image.new("RGBA", img.size, (0, 0, 0, 0)); out.alpha_composite(sh, (0, 4)); out.alpha_composite(img)
out.save("title.png")
print("sizes", f1.size, f2.size, "ink top", y1 + b1[1], "bottom", BOTTOM)
