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
# Ruta 12-23: no slides in the opening part, only animations over her video.
# Everything is a white card in the empty wall area on the RIGHT (she sits left of centre).
RX = W - 70          # right edge of cards

def ig_icon(d, x, y, s, col):
    d.rounded_rectangle([x, y, x + s, y + s], s * 0.3, outline=col, width=4)
    r = s * 0.24; c = x + s / 2
    d.ellipse([c - r, y + s / 2 - r, c + r, y + s / 2 + r], outline=col, width=4)
    d.ellipse([x + s * 0.72, y + s * 0.16, x + s * 0.84, y + s * 0.28], fill=col)

def th_icon(d, x, y, s, col):
    d.text((x + s / 2, y + s / 2 + 1), "@", font=font(700, int(s * 1.05)), fill=col, anchor="mm")

def yt_icon(d, x, y, s, col):
    d.rounded_rectangle([x, y + s * 0.15, x + s, y + s * 0.85], s * 0.22, fill=col)
    d.polygon([(x + s * 0.4, y + s * 0.33), (x + s * 0.4, y + s * 0.67), (x + s * 0.7, y + s * 0.5)], fill=(255, 255, 255))

def mark(d, x, y, kind):
    """28 px tick / cross in a circle"""
    if kind == "ok":
        d.ellipse([x, y, x + 34, y + 34], fill=ACC)
        d.line([(x + 9, y + 18), (x + 15, y + 24), (x + 26, y + 11)], fill=(255, 255, 255), width=4, joint="curve")
    elif kind == "no":
        d.ellipse([x, y, x + 34, y + 34], outline=CHIP_B, width=3)
        d.line([(x + 11, y + 11), (x + 23, y + 23)], fill=(150, 120, 120), width=4)
        d.line([(x + 23, y + 11), (x + 11, y + 23)], fill=(150, 120, 120), width=4)

ICONS = {"ig": ig_icon, "th": th_icon, "yt": yt_icon}
ROW_H = 64

def row_img(r, colw=None):
    """one row: optional icon/mark + text (bold part before '|' is accent)"""
    f = font(500, 34); fb = font(700, 34)
    if "cols" in r:
        im = Image.new("RGBA", (2 * colw, ROW_H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        return im, d
    txt = r["text"]; lead = r.get("lead")
    tw = int(f.getlength(txt)) + (int(fb.getlength(lead)) + 12 if lead else 0)
    off = 54 if (r.get("icon") or r.get("mark")) else 0
    im = Image.new("RGBA", (tw + off + 8, ROW_H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if r.get("icon"): ICONS[r["icon"]](d, 2, 13, 38, ACC)
    if r.get("mark"): mark(d, 2, 15, r["mark"])
    x = off
    if lead:
        d.text((x, ROW_H / 2), lead, font=fb, fill=ACC, anchor="lm"); x += int(fb.getlength(lead)) + 12
    d.text((x, ROW_H / 2), txt, font=f, fill=INK, anchor="lm")
    return im, d

def card_win(t, fr, title, rows, t_in, t_out, cols=None, title_px=64, ul=True, top=150):
    a_in = clamp((t - t_in) / 0.35); a_out = clamp((t - t_out) / 0.4)
    if a_in <= 0 or a_out >= 1: return fr
    base = fr.convert("RGBA")
    p, pad = 40, 44
    imgs = []
    colw = 0
    if cols:
        colw = 240
    for r in rows:
        if "cols" in r: imgs.append(None)
        else: imgs.append(row_img(r)[0])
    tw = font(700, title_px).getlength(title)
    cw = int(max([tw] + [im.width for im in imgs if im is not None] + [2 * colw + 200 if cols else 0])) + 2 * pad
    head = title_px + 40 + (60 if cols else 0)
    hh = head + 24
    for r in rows: hh += (ROW_H + 8) * OUTQ((t - r["t"]) / 0.3)
    card = shadow_card(cw, int(hh)); d = ImageDraw.Draw(card)
    d.text((p + pad, p + 26), title, font=font(700, title_px), fill=ACC if not cols else INK)
    if ul:
        u = rough_line(p + pad, p + 30 + title_px * 1.08, p + pad + min(tw, 420), p + 26 + title_px * 1.05, len(title), 5)
        draw_partial(d, u, OUTQ((t - t_in - 0.3) / 0.5), ACC, 5)
    if cols:
        cx = [p + pad + 200, p + pad + 200 + colw]
        for i, c in enumerate(cols):
            d.text((cx[i], p + 40 + title_px + 30), c, font=font(700, 36), fill=ACC, anchor="lm")
    y = p + head + 10
    for r, im in zip(rows, imgs):
        k = OUTQ((t - r["t"]) / 0.3)
        if k <= 0: continue
        if "cols" in r:
            ri = Image.new("RGBA", (cw, ROW_H), (0, 0, 0, 0)); rd = ImageDraw.Draw(ri)
            rd.text((pad, ROW_H / 2), r["label"], font=font(700, 30), fill=INK, anchor="lm")
            for i, (txt, mk) in enumerate(r["cols"]):
                if t < r.get("t2", r["t"]) and i == 1: continue
                x = pad + 200 + colw * i
                if mk: mark(rd, x, 15, mk); x += 46
                rd.text((x, ROW_H / 2), txt, font=font(500, 32), fill=INK, anchor="lm")
            rd.line([(pad, ROW_H - 2), (cw - pad, ROW_H - 2)], fill=(240, 228, 228), width=2)
            paste(card, ri, p, y + (1 - k) * 16, k)
        else:
            paste(card, im, p + pad, y + (1 - k) * 16, k)
        y += (ROW_H + 8) * min(1, k * 1.0)
    x = RX - cw - 40 + a_out * 60
    paste(base, card, x, top - 40, a_in * (1 - a_out), 0.94 + 0.06 * back((t - t_in) / 0.35))
    return base.convert("RGB")

H_IG = "@valeriya.ruta"
def win_intro(t, fr):
    return card_win(t, fr, "Рута", [
        {"t": 18.90, "text": "Експертка з автоматизації та ШІ"},
        {"t": 22.45, "text": H_IG, "icon": "ig"},
        {"t": 22.85, "text": H_IG, "icon": "th"},
        {"t": 27.85, "text": "чат-боти · WayForPay · ШІ", "icon": "yt"},
    ], 17.45, 35.9, title_px=92, top=230)

def win_plan(t, fr):
    return card_win(t, fr, "У цьому уроці", [
        {"t": 44.45, "text": "Підключаємо Instagram до SendPulse", "lead": "1"},
        {"t": 58.30, "text": "Перше ключове слово і тригери", "lead": "2"},
        {"t": 67.95, "text": "Перший ланцюжок — 3 варіанти", "lead": "3"},
        {"t": 72.35, "text": "видача за ключовим словом", "mark": "ok"},
        {"t": 75.75, "text": "гайд + перевірка підписки", "mark": "ok"},
        {"t": 79.25, "text": "гайд + догрів", "mark": "ok"},
    ], 44.15, 82.75, top=170)

def win_bot(t, fr):
    return card_win(t, fr, "Чат-бот в Instagram", [
        {"t": 104.5, "text": "відповідає за ключовими словами", "mark": "ok"},
        {"t": 106.7, "text": "надсилає людям гайди, посилання", "mark": "ok"},
        {"t": 108.9, "text": "безпечно", "mark": "ok"},
        {"t": 112.9, "text": "офіційний Meta API", "mark": "ok"},
    ], 98.8, 121.7, top=200)

def win_sp(t, fr):
    return card_win(t, fr, "SendPulse", [
        {"t": 129.7, "text": "українська платформа", "mark": "ok"},
        {"t": 133.4, "text": "працює понад 10 років", "mark": "ok"},
        {"t": 138.2, "text": "Instagram · Telegram · сайт", "mark": "ok"},
        {"t": 145.3, "text": "AI-агенти", "mark": "ok"},
        {"t": 147.9, "text": "сайти · email-розсилки", "mark": "ok"},
        {"t": 156.4, "text": "адекватна ціна", "mark": "ok"},
        {"t": 158.9, "text": "бонуси за моїм посиланням", "mark": "ok"},
    ], 122.6, 163.6, top=140)

def win_vs(t, fr):
    return card_win(t, fr, "SendPulse vs ManyChat", [
        {"t": 173.4, "t2": 176.5, "label": "Аудиторія", "cols": [("Україна", None), ("США", None)]},
        {"t": 180.6, "t2": 186.2, "label": "Email", "cols": [("є", "ok"), ("не точно", None)]},
        {"t": 182.2, "t2": 192.7, "label": "CRM, сайти", "cols": [("є", "ok"), ("немає", "no")]},
        {"t": 197.5, "t2": 209.4, "label": "Оплати", "cols": [("WayForPay", "ok"), ("лише Stripe", None)]},
        {"t": 230.4, "t2": 237.4, "label": "1 тригер", "cols": [("немає", "no"), ("є", "ok")]},
    ], 164.6, 245.4, cols=("SendPulse", "ManyChat"), title_px=56, top=150)
    # «1 тригер» = the trigger SendPulse still waits on Meta for (shown in the next lesson)

def win_both(t, fr):
    return card_win(t, fr, "Підключати до обох?", [
        {"t": 250.0, "text": "офіційно: не раджу", "mark": "no"},
        {"t": 259.6, "text": "Instagram легко блокує", "mark": "no"},
        {"t": 268.9, "text": "у мене: ManyChat = 1 тригер", "lead": "→"},
        {"t": 286.3, "text": "SendPulse = все інше", "lead": "→"},
        {"t": 290.4, "text": "різні ключові слова", "mark": "ok"},
        {"t": 301.4, "text": "«дивна активність» → вимикаю ManyChat", "lead": "!"},
    ], 246.0, 314.4, title_px=56, top=150)

def win_pc(t, fr):
    return card_win(t, fr, "Краще з комп'ютера", [], 89.6, 95.2, title_px=56, top=150)

WINDOWS = {"intro": (17.3, 36.4, win_intro), "plan": (44.0, 83.3, win_plan), "pc": (89.5, 95.7, win_pc),
           "bot": (98.7, 122.2, win_bot), "sp": (122.5, 164.1, win_sp), "vs": (164.5, 245.9, win_vs),
           "both": (245.9, 314.9, win_both)}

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
