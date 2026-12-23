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

def card_win(t, base, title, rows, t_in, t_out, cols=None, title_px=64, ul=True, top=150):
    """draws the card into the LEFT half panel (Ruta 12-23: text never over her; she sits in the right half)"""
    a_in = clamp((t - t_in) / 0.35); a_out = clamp((t - t_out) / 0.4)
    if a_in <= 0 or a_out >= 1: return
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
    x = PANEL_X + max(30, (PW - cw) / 2) - 40 - a_out * 40
    paste(base, card, x, top - 40, a_in * (1 - a_out), 0.94 + 0.06 * back((t - t_in) / 0.35))

H_IG = "@valeriya.ruta"
def c_intro(t, fr):
    card_win(t, fr, "Рута", [
        {"t": 18.90, "text": "Експертка з автоматизації та ШІ"},
        {"t": 22.45, "text": H_IG, "icon": "ig"},
        {"t": 22.85, "text": H_IG, "icon": "th"},
        {"t": 27.85, "text": "чат-боти · WayForPay · ШІ", "icon": "yt"},
    ], 17.45, 35.9, title_px=92, top=230)

def c_plan(t, fr):
    card_win(t, fr, "У цьому уроці", [
        {"t": 44.45, "text": "Підключаємо Instagram до SendPulse", "lead": "1"},
        {"t": 58.30, "text": "Перше ключове слово і тригери", "lead": "2"},
        {"t": 67.95, "text": "Перший ланцюжок — 3 варіанти", "lead": "3"},
        {"t": 72.35, "text": "видача за ключовим словом", "mark": "ok"},
        {"t": 75.75, "text": "гайд + перевірка підписки", "mark": "ok"},
        {"t": 79.25, "text": "гайд + догрів", "mark": "ok"},
    ], 44.15, 82.75, top=170)

def c_bot(t, fr):
    card_win(t, fr, "Чат-бот в Instagram", [
        {"t": 104.5, "text": "відповідає за ключовими словами", "mark": "ok"},
        {"t": 106.7, "text": "надсилає людям гайди, посилання", "mark": "ok"},
        {"t": 108.9, "text": "безпечно", "mark": "ok"},
        {"t": 112.9, "text": "офіційний Meta API", "mark": "ok"},
    ], 98.8, 121.7, top=200)

def c_sp(t, fr):
    card_win(t, fr, "SendPulse", [
        {"t": 129.7, "text": "українська платформа", "mark": "ok"},
        {"t": 133.4, "text": "працює понад 10 років", "mark": "ok"},
        {"t": 138.2, "text": "Instagram · Telegram · сайт", "mark": "ok"},
        {"t": 145.3, "text": "AI-агенти", "mark": "ok"},
        {"t": 147.9, "text": "сайти · email-розсилки", "mark": "ok"},
        {"t": 156.4, "text": "адекватна ціна", "mark": "ok"},
        {"t": 158.9, "text": "бонуси за моїм посиланням", "mark": "ok"},
    ], 122.6, 163.6, top=140)

def c_vs(t, fr):
    card_win(t, fr, "SendPulse vs ManyChat", [
        {"t": 173.4, "t2": 176.5, "label": "Аудиторія", "cols": [("Україна", None), ("США", None)]},
        {"t": 180.6, "t2": 186.2, "label": "Email", "cols": [("є", "ok"), ("не точно", None)]},
        {"t": 182.2, "t2": 192.7, "label": "CRM, сайти", "cols": [("є", "ok"), ("немає", "no")]},
        {"t": 197.5, "t2": 209.4, "label": "Оплати", "cols": [("WayForPay", "ok"), ("лише Stripe", None)]},
        {"t": 230.4, "t2": 237.4, "label": "1 тригер", "cols": [("немає", "no"), ("є", "ok")]},
    ], 164.6, 245.4, cols=("SendPulse", "ManyChat"), title_px=56, top=150)
    # «1 тригер» = the trigger SendPulse still waits on Meta for (shown in the next lesson)

def c_both(t, fr):
    card_win(t, fr, "Підключати до обох?", [
        {"t": 250.0, "text": "офіційно: не раджу", "mark": "no"},
        {"t": 259.6, "text": "Instagram легко блокує", "mark": "no"},
        {"t": 268.9, "text": "у мене: ManyChat = 1 тригер", "lead": "→"},
        {"t": 286.3, "text": "SendPulse = все інше", "lead": "→"},
        {"t": 290.4, "text": "різні ключові слова", "mark": "ok"},
        {"t": 301.4, "text": "«дивна активність» → вимикаю ManyChat", "lead": "!"},
    ], 246.0, 314.4, title_px=56, top=150)

def c_pc(t, fr):
    card_win(t, fr, "Краще з комп'ютера", [], 89.6, 95.2, title_px=56, top=150)

PANEL_X = 0
PW, SHIFT = 810, 645      # Ruta's sketch 12-23: text panel ~42 % wide, her head at ~79 % of the width
def half_left(fr, k):
    """her whole video slides right by SHIFT; white text panel slides in from the left. k = 0..1"""
    sh = int(round(SHIFT * k))
    out = Image.new("RGB", (W, H), (255, 255, 255))
    out.paste(fr, (sh, 0))
    base = out.convert("RGBA")
    px = -PW + int(round(PW * k))
    g = np.linspace(55, 0, 60).astype(np.uint8)
    base.paste((36, 25, 25, 255), (px + PW, 0), Image.fromarray(np.tile(g, (H, 1))))
    ImageDraw.Draw(base).rectangle([px, 0, px + PW - 1, H], fill=(255, 255, 255, 255))
    return base, px
# half-screen spans: white panel in the left half, her whole video slides right 480 px
SPANS = [(17.45, 35.9, [c_intro]), (44.15, 82.75, [c_plan]), (89.6, 95.2, [c_pc]),
         (98.8, 314.4, [c_bot, c_sp, c_vs, c_both])]
def make_win(t0, t1, cards):
    def fn(t, fr):
        global PANEL_X
        k = PANEL((t - t0 + 0.3) / 0.85) * (1 - PANEL((t - t1 - 0.1) / 0.85))
        if k <= 0: return fr
        base, PANEL_X = half_left(fr, k)
        for c in cards: c(t, base)
        return base.convert("RGB")
    return fn
WINDOWS = {}
for i, (a, b, cs) in enumerate(SPANS):
    WINDOWS["half%d" % i] = (a - 0.4, b + 1.1, make_win(a, b, cs))


# ------------------------------------------------------------------ screenshots
# Ruta's layout: screenshot full screen, she sits in a circle on the LEFT (head + most of her hands).
SHOTS = os.path.join(HERE, "shots")
SA = (560, 60, 1860, 1020)               # screenshot area
CIRC = (270, 770, 235)                   # circle centre x, y, radius in the frame
SRC_C = (905, 600, 480)                  # circle in the source frame: centre x, y, radius
_img = {}
def shot(name):
    """(native image, empty card with shadow, card x, card y, fit scale, content x, content y, w, h)"""
    if name not in _img:
        im = Image.open(os.path.join(SHOTS, name)).convert("RGB")
        aw, ah = SA[2] - SA[0], SA[3] - SA[1]
        sc = min(aw / im.width, ah / im.height, 2.0)
        w, h = int(im.width * sc), int(im.height * sc)
        x, y = SA[0] + (aw - w) // 2, SA[1] + (ah - h) // 2
        card = shadow_card(w + 4, h + 4, 22)
        ImageDraw.Draw(card).rounded_rectangle([40, 40, 40 + w + 4, 40 + h + 4], 22, outline=(232, 222, 222), width=2)
        m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], 20, fill=255)
        _img[name] = (im, card, m, x - 42, y - 42, sc, x, y, w, h)
    return _img[name]

def view_at(t, zooms, iw, ih):
    """zooms: [(t, cx, cy, z)] keyframes in native px; returns (vx, vy, vw, vh) eased between them"""
    cur = (iw / 2, ih / 2, 1.0)
    for (zt, cx, cy, z) in zooms:
        k = PANEL((t - zt) / 0.8)
        if k <= 0: break
        cur = tuple(a + (b - a) * k for a, b in zip(cur, (cx, cy, z)))
    cx, cy, z = cur
    vw, vh = iw / z, ih / z
    vx = min(max(0, cx - vw / 2), iw - vw); vy = min(max(0, cy - vh / 2), ih - vh)
    return vx, vy, vw, vh

def rough_rect(x0, y0, x1, y1, seed, pad=10):
    rnd = random.Random(seed); x0 -= pad; y0 -= pad; x1 += pad; y1 += pad
    j = lambda: rnd.uniform(-4, 4)
    pts = [(x0 + j(), y0 + j()), (x1 + j(), y0 + j()), (x1 + j(), y1 + j()), (x0 + j(), y1 + j()), (x0 + 14 + j(), y0 - 3 + j())]
    out = []
    for a, b in zip(pts, pts[1:]):
        for i in range(12):
            t = i / 12
            out.append((a[0] + (b[0] - a[0]) * t + rnd.uniform(-1.2, 1.2), a[1] + (b[1] - a[1]) * t + rnd.uniform(-1.2, 1.2)))
    out.append(pts[-1])
    return out

def rough_ellipse(x0, y0, x1, y1, seed, pad=14):
    rnd = random.Random(seed); cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    rx, ry = (x1 - x0) / 2 + pad, (y1 - y0) / 2 + pad
    n = 60; out = []
    for i in range(n + 6):
        a = -2.3 + 2 * math.pi * i / n; f = 1 + 0.03 * math.sin(i * 0.4) + rnd.uniform(-0.01, 0.01)
        out.append((cx + rx * f * math.cos(a), cy + ry * f * math.sin(a)))
    return out

# (t0, t1, image, [(t, kind, x0, y0, x1, y1)])  coords in the screenshot's own pixels
SEQ = [
    (331.7, 381.0, "ig-login.png", [(337.4, "ell", 300, 172, 472, 216), (377.5, "box", 199, 267, 576, 380),
                                    (379.0, "box", 198, 456, 576, 501)], []),
    (381.0, 391.9, "sp-ref.png", [(385.0, "line", 524, 146, 760, 146), (388.5, "box", 524, 278, 634, 316)], [(381.6, 800, 190, 1.9)]),
    (391.9, 404.5, "sp-home.png", [(401.6, "box", 1320, 283, 1776, 508)], [(400.6, 1450, 420, 1.9)]),
    (404.5, 424.3, "chatbots.png", [(405.6, "box", 430, 13, 567, 69)], [(404.5, 640, 260, 2.0), (410.4, 1075, 571, 1.0)]),
    (424.3, 435.0, "buttons.png", [(427.4, "box", 323, 126, 600, 180), (432.6, "box", 616, 126, 821, 180)], []),
    (435.0, 453.1, "channels.png", [(440.2, "box", 21, 176, 452, 790), (451.6, "box", 24, 410, 450, 488)], []),
    (453.1, 509.1, "ig-card.png", [(455.9, "box", 55, 312, 577, 379), (461.0, "line", 55, 438, 890, 438),
                                   (476.3, "ell", 55, 402, 372, 436), (493.4, "line", 55, 446, 372, 446)], []),
    (509.1, 540.6, "allow.png", [(531.8, "line", 56, 360, 220, 360), (535.4, "box", 56, 497, 754, 559)], []),
    (546.0, 590.2, "bot-page.png", [(551.6, "box", 473, 138, 1199, 189), (552.3, "ell", 356, 137, 445, 227),
                                    (569.6, "box", 356, 590, 775, 648), (572.8, "box", 356, 590, 775, 1140),
                                    (577.0, "ell", 848, 459, 902, 491)],
                                   [(547.8, 800, 320, 1.7), (568.3, 640, 700, 1.6), (575.3, 820, 600, 1.6)]),
    (590.2, 594.3, "std-reply.png", [(591.4, "ell", 64, 46, 124, 82)], []),
    (594.3, 620.6, "bot-page.png", [(595.0, "box", 356, 718, 775, 838), (603.0, "box", 356, 590, 775, 648)],
                                   [(594.3, 640, 720, 1.6)]),
]
S_IN, S_OUT = SEQ[0][0], SEQ[-1][1]
_cm = {}
def circle_mask(r):
    if r not in _cm:
        big = Image.new("L", (4 * r, 4 * r), 0); ImageDraw.Draw(big).ellipse([0, 0, 4 * r - 1, 4 * r - 1], fill=255)
        _cm[r] = big.resize((2 * r, 2 * r), Image.LANCZOS)
    return _cm[r]

def win_screens(t, fr):
    k = PANEL((t - S_IN) / 0.7) * (1 - PANEL((t - (S_OUT - 0.7)) / 0.7))
    if k <= 0: return fr
    base = fr.convert("RGBA")
    # white ground slides up from the bottom over her (STYLE full screen)
    gy = int(H * (1 - k))
    ImageDraw.Draw(base).rectangle([0, gy, W, H], fill=(255, 255, 255, 255))
    # screenshot(s): crossfade 0.35 s between shots
    for i, (a, b, nm, marks, zooms) in enumerate(SEQ):
        if not (a - 0.35 <= t < b): continue
        al = 1.0 if i == 0 else clamp((t - (a - 0.35)) / 0.35)
        im, card, m, cx, cy, sc, ox, oy, w, h = shot(nm)
        sy = gy if k < 1 else 0
        vx, vy, vw, vh = view_at(t, zooms, im.width, im.height)
        content = im.crop((int(vx), int(vy), int(vx + vw), int(vy + vh))).resize((w, h), Image.BILINEAR)
        cd = card.copy(); cd.paste(content, (42, 42), m)
        sz = 1 if i == 0 else 0.97 + 0.03 * OUTQ((t - a + 0.35) / 0.5)
        paste(base, cd, cx, cy + sy, al, sz)
        if al >= 1 or i == 0:
            d = ImageDraw.Draw(base)
            f = w / vw     # native px -> frame px under the current zoom
            zs = max([zt for (zt, *_r) in zooms if zt <= t], default=-1)
            for (mt, kind, x0, y0, x1, y1) in marks:
                if mt < zs: continue      # a new zoom clears the older marks
                pr = OUTQ((t - mt) / (0.55 if kind != "line" else 0.4))
                if pr <= 0: continue
                X0, Y0 = ox + (x0 - vx) * f, oy + (y0 - vy) * f + sy
                X1, Y1 = ox + (x1 - vx) * f, oy + (y1 - vy) * f + sy
                sd = int(mt * 10)
                if kind == "box": pts = rough_rect(X0, Y0, X1, Y1, sd)
                elif kind == "ell": pts = rough_ellipse(X0, Y0, X1, Y1, sd)
                else: pts = rough_line(X0, Y0 + 6, X1, Y1 + 4, sd, 5)
                # keep marks inside the card
                pts = [(min(max(p[0], ox - 14), ox + w + 14), min(max(p[1], oy + sy - 14), oy + sy + h + 14)) for p in pts]
                draw_partial(d, pts, pr, ACC + (255,), 6)
    # referral link card above her circle while she says to sign up through her link
    rk = OUTQ((t - 384.8) / 0.35) * (1 - clamp((t - 392.6) / 0.35))
    if rk > 0:
        f1, f2 = font(500, 26), font(700, 30)
        txt = "sendpulse.ua/page/8701626"
        cw = int(f2.getlength(txt)) + 60
        cd = shadow_card(cw, 112, 26); dd = ImageDraw.Draw(cd)
        dd.text((70, 58), "Реєстрація за моїм посиланням", font=f1, fill=INK)
        dd.text((70, 96), txt, font=f2, fill=ACC)
        paste(base, cd, 40 - 40 + 6, 380 - 40 + (1 - rk) * 16, rk)
    # her circle (pops in after the ground is up)
    c = back((t - S_IN - 0.45) / 0.45) * (1 - OUTQ((t - (S_OUT - 0.9)) / 0.35))
    if c > 0.01:
        sx, sy2, sr = SRC_C
        r = max(4, int(CIRCLE_R * c))
        src = fr.crop((sx - sr, sy2 - sr, sx + sr, sy2 + sr)).resize((2 * r, 2 * r), Image.BILINEAR)
        ring = Image.new("RGBA", (2 * r + 40, 2 * r + 40), (0, 0, 0, 0))
        sh = Image.new("L", ring.size, 0); ImageDraw.Draw(sh).ellipse([20, 28, 20 + 2 * r, 28 + 2 * r], fill=60)
        sh = sh.filter(ImageFilter.GaussianBlur(10))
        ring.paste((36, 25, 25, 255), (0, 0), sh)
        ImageDraw.Draw(ring).ellipse([12, 12, 28 + 2 * r, 28 + 2 * r], fill=(255, 255, 255, 255))
        ring.paste(src, (20, 20), circle_mask(r))
        base.alpha_composite(ring, (CIRC[0] - r - 20, CIRC[1] - r - 20))
    return base.convert("RGB")
CIRCLE_R = CIRC[2]
WINDOWS["screens"] = (S_IN - 0.1, S_OUT + 0.2, win_screens)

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
