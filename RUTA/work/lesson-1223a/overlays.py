# -*- coding: utf-8 -*-
"""Lesson 1 overlays (16:9, 1920x1080), drawn with PIL over the cut plate.
Look = RUTA/STYLE.md §00 colours/type (white cards, #7A1424 accent, Google Sans,
rough hand-drawn underlines), adapted to landscape:
  * intro name card while she presents herself
  * half screen: white panel on the LEFT, her video slides RIGHT (lesson plan)
  * small «з комп'ютера» card
Each window renders to OUT/seg-NAME.mp4 (full frames); final.py overlays them on the plate.

    python3 overlays.py PLATE.mp4 OUTDIR [name ...]
"""
import json, math, os, random, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

PLATE, OUT = sys.argv[1], sys.argv[2]
ONLY = sys.argv[3:]
HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "..", "..", "assets", "fonts")
W, H, FPS = 1920, 1080, 30
INK, ACC, CHIP_B, CHIP_F = (36, 25, 25), (122, 20, 36), (222, 191, 191), (255, 248, 247)
_fc = {}
def font(wt, px):
    k = (wt, px)
    if k not in _fc: _fc[k] = ImageFont.truetype(os.path.join(FONTS, "GoogleSans-%d.ttf" % wt), px)
    return _fc[k]

def bez(x1, y1, x2, y2):
    def f(t):
        t = min(1, max(0, t)); lo, hi = 0.0, 1.0
        for _ in range(30):
            m = (lo + hi) / 2
            bx = 3 * x1 * m * (1 - m) ** 2 + 3 * x2 * m * m * (1 - m) + m ** 3
            lo, hi = (m, hi) if bx < t else (lo, m)
        m = (lo + hi) / 2
        return 3 * y1 * m * (1 - m) ** 2 + 3 * y2 * m * m * (1 - m) + m ** 3
    return f
PANEL = bez(.65, 0, .25, 1)
OUTQ = bez(.2, .8, .3, 1)
def back(t):  # ease-out-back for pops
    t = min(1, max(0, t)); c = 1.4
    return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2
def clamp(x): return min(1, max(0, x))

def shadow_card(w, h, r=40, pad=40):
    """RGBA card with soft shadow; returned image is (w+2pad, h+2pad)."""
    im = Image.new("RGBA", (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0))
    sh = Image.new("L", im.size, 0)
    ImageDraw.Draw(sh).rounded_rectangle([pad, pad + 10, pad + w, pad + h + 10], r, fill=34)
    sh = sh.resize((im.width // 4, im.height // 4)).filter(ImageFilter.GaussianBlur(5)).resize(im.size)
    im.paste((36, 25, 25, 255), (0, 0), sh)
    ImageDraw.Draw(im).rounded_rectangle([pad, pad, pad + w, pad + h], r, fill=(255, 255, 255, 255))
    return im

def chip(text, px=34, wt=500, padx=26, h=66):
    f = font(wt, px); tw = int(f.getlength(text))
    im = Image.new("RGBA", (tw + 2 * padx + 4, h + 4), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([2, 2, tw + 2 * padx + 2, h + 2], 16, fill=CHIP_F + (255,), outline=CHIP_B + (255,), width=2)
    d.text((2 + padx, 2 + h / 2), text, font=f, fill=INK, anchor="lm")
    return im

def rough_line(x0, y0, x1, y1, seed, wob=5):
    rnd = random.Random(seed); n = 24
    pts = []
    for i in range(n + 1):
        t = i / n
        bow = math.sin(t * math.pi) * rnd.uniform(-1, 1) * 0 + math.sin(t * math.pi) * wob * 0.6
        pts.append((x0 + (x1 - x0) * t + rnd.uniform(-1.5, 1.5), y0 + (y1 - y0) * t + bow + rnd.uniform(-wob, wob) * 0.35))
    return pts

def draw_partial(d, pts, prog, color, width):
    if prog <= 0: return
    n = len(pts) - 1; m = prog * n; k = int(m)
    seg = pts[:k + 1]
    if k < n:
        a, b = pts[k], pts[k + 1]; f = m - k
        seg = seg + [(a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)]
    if len(seg) >= 2: d.line(seg, fill=color, width=width, joint="curve")

def paste(base, im, x, y, alpha=1.0, scale=1.0):
    if alpha <= 0: return
    if scale != 1.0:
        nw, nh = max(1, int(im.width * scale)), max(1, int(im.height * scale))
        x += (im.width - nw) / 2; y += (im.height - nh) / 2
        im = im.resize((nw, nh), Image.BILINEAR)
    if alpha < 1:
        im = im.copy(); a = im.getchannel("A").point(lambda v: int(v * alpha)); im.putalpha(a)
    base.alpha_composite(im, (int(round(x)), int(round(y))))

# ------------------------------------------------------------------ windows
def win_intro(t, fr):
    """Name card while she presents herself (tl 17.4 - 36.2)."""
    T_IN, T_OUT = 17.45, 35.9
    base = fr.convert("RGBA")
    a_in = clamp((t - T_IN) / 0.35); a_out = clamp((t - T_OUT) / 0.4)
    if a_in <= 0 or a_out >= 1: return fr
    lines = [(18.90, "Експертка з автоматизації та ШІ"), (22.45, "Блогерка"),
             (27.85, "YouTube: чат-боти · WayForPay · ШІ")]
    cw = 80 + max(chip(txt, 30, h=58).width for _, txt in lines)
    # card height grows smoothly
    hh = 150
    for s, _ in lines: hh += 72 * OUTQ((t - s) / 0.3)
    card = shadow_card(cw, int(hh))
    d = ImageDraw.Draw(card)
    p = 40
    d.text((p + 44, p + 30), "Рута", font=font(700, 92), fill=ACC)
    ul = rough_line(p + 44, p + 128, p + 44 + 230, p + 122, 7, 6)
    draw_partial(d, ul, OUTQ((t - 17.85) / 0.5), ACC, 6)
    for i, (s, txt) in enumerate(lines):
        k = OUTQ((t - s) / 0.3)
        if k <= 0: continue
        c = chip(txt, 30, h=58)
        paste(card, c, p + 40, p + 150 + 72 * i + (1 - k) * 18, k)
    x = W - 90 - cw - 40 + a_out * 60
    y = 300 - 40
    paste(base, card, x, y, (a_in if a_in < 1 else 1) * (1 - a_out), 0.94 + 0.06 * back((t - T_IN) / 0.35))
    return base.convert("RGB")

def half_left(fr, k):
    """Her video slides right by 480 px; white panel slides in from the left. k = 0..1"""
    sh = int(round(480 * k))
    out = Image.new("RGB", (W, H), (255, 255, 255))
    out.paste(fr, (sh, 0))
    base = out.convert("RGBA")
    pw = 960; px = -pw + int(round((pw) * k))
    # panel shadow
    sd = Image.new("L", (80, H), 0)
    g = np.linspace(60, 0, 80).astype(np.uint8)
    sd = Image.fromarray(np.tile(g, (H, 1)))
    base.paste((36, 25, 25, 255), (px + pw, 0), sd)
    ImageDraw.Draw(base).rectangle([px, 0, px + pw - 1, H], fill=(255, 255, 255, 255))
    return base, px

def win_plan(t, fr):
    """Lesson plan, half screen (tl 44.2 - 83.1)."""
    T_IN, T_OUT = 44.15, 82.75
    k = PANEL((t - T_IN) / 0.85) * (1 - PANEL((t - T_OUT) / 0.85))
    if k <= 0: return fr
    base, px = half_left(fr, k)
    d = ImageDraw.Draw(base)
    ox = px + 110
    c = chip("Урок 1", 32, 700)
    paste(base, c, ox, 120)
    d.text((ox, 210), "У цьому уроці", font=font(700, 80), fill=INK)
    items = [(44.45, "Підключаємо Instagram\nдо SendPulse", None),
             (58.30, "Перше ключове слово\nі тригери", None),
             (67.95, "Перший ланцюжок —\n3 варіанти", [(72.35, "Видача за ключовим словом"),
                                                       (75.75, "Гайд + перевірка підписки"),
                                                       (79.25, "Гайд + догрів")])]
    y = 360
    for i, (s, txt, subs) in enumerate(items):
        a = OUTQ((t - s) / 0.35)
        if a > 0:
            lay = Image.new("RGBA", (820, 150), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
            ld.ellipse([0, 4, 64, 68], fill=ACC)
            ld.text((32, 36), str(i + 1), font=font(700, 38), fill=(255, 255, 255), anchor="mm")
            ld.multiline_text((92, 0), txt, font=font(700, 44), fill=INK, spacing=8)
            paste(base, lay, ox, y + (1 - a) * 20, a)
            # current item: rough underline under its first line
            first = txt.split("\n")[0]
            lw = font(700, 44).getlength(first)
            ul = rough_line(ox + 92, y + 112, ox + 92 + lw, y + 108, 11 + i, 5)
            draw_partial(d, ul, OUTQ((t - s - 0.4) / 0.5), ACC + (255,), 5)
        y += 140
        if subs:
            for j, (s2, st) in enumerate(subs):
                a2 = OUTQ((t - s2) / 0.3)
                if a2 > 0: paste(base, chip(st, 32), ox + 92, y + 10 + 78 * j + (1 - a2) * 16, a2)
    return base.convert("RGB")

def win_pc(t, fr):
    """«краще з комп'ютера» card (tl 89.6 - 95.4)."""
    T_IN, T_OUT = 89.6, 95.2
    a_in = clamp((t - T_IN) / 0.35); a_out = clamp((t - T_OUT) / 0.35)
    if a_in <= 0 or a_out >= 1: return fr
    base = fr.convert("RGBA")
    txt = "Краще працювати з комп'ютера"
    f = font(700, 40); tw = int(f.getlength(txt))
    card = shadow_card(tw + 190, 120, 36)
    d = ImageDraw.Draw(card); p = 40
    # laptop icon
    d.rounded_rectangle([p + 36, p + 34, p + 104, p + 78], 6, outline=ACC, width=5)
    d.rounded_rectangle([p + 26, p + 82, p + 114, p + 90], 3, fill=ACC)
    d.text((p + 140, p + 60), txt, font=f, fill=INK, anchor="lm")
    paste(base, card, 90 - 40, 90 - 40 - (1 - OUTQ((t - T_IN) / 0.35)) * 20, a_in * (1 - a_out))
    return base.convert("RGB")

WINDOWS = {"intro": (17.3, 36.4, win_intro), "plan": (44.0, 83.7, win_plan), "pc": (89.5, 95.6, win_pc)}

def render(name):
    t0, t1, fn = WINDOWS[name]
    f0, f1 = int(round(t0 * FPS)), int(round(t1 * FPS))
    dec = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-ss", "%.4f" % (f0 / FPS), "-i", PLATE, "-frames:v", str(f1 - f0),
                            "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    enc = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, H),
                            "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-pix_fmt", "yuv420p",
                            os.path.join(OUT, "seg-%s.mp4" % name)], stdin=subprocess.PIPE)
    n = 0
    while True:
        b = dec.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        fr = Image.frombytes("RGB", (W, H), b)
        enc.stdin.write(fn((f0 + n) / FPS, fr).tobytes()); n += 1
    enc.stdin.close(); enc.wait(); dec.wait()
    json.dump({"start_frame": f0, "frames": n}, open(os.path.join(OUT, "seg-%s.json" % name), "w"))
    print(name, "frames", n, "from", f0)

if __name__ == "__main__":
    for nm in (ONLY or WINDOWS):
        render(nm)
