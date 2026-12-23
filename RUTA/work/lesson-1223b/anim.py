"""Chatbot lesson 2 («Тригери»): screenshot beats + animations over the clean cut.

    python3 anim.py CLEAN.mp4 OUT.mp4            full render (video only + clean audio)
    python3 anim.py CLEAN.mp4 /tmp/snap --at 20,55,200   stills (jpg) at clean-cut times

Layouts (Ruta, Dec 23):
  half  white panel on the left with the screenshot, her video slides right
  full  screenshot full screen, her in a circle on the left (head + most of hands)
  video her video, with glass cards / chips over it where they carry information
Look: white + #7A1424, Google Sans, calm hand-drawn boxes and underlines
(STYLE.md §00, reel 41 / 61 reviews). Times are clean-cut seconds (cues.py).
"""
import math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from cues import cue

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "..", "..", "assets", "fonts")
W, H, FPS = 1920, 1080, 30
PRIMARY = (122, 20, 36)
INK = (36, 25, 25)
INK2 = (87, 65, 66)
BLUSH = (255, 240, 240)
OUTLINE = (222, 191, 191)
BG = (250, 245, 245)


def font(w, size):
    return ImageFont.truetype(os.path.join(FONTS, f"GoogleSans-{w}.ttf"), size)


EMOJI = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109)


def emoji(ch, h):
    im = Image.new("RGBA", (160, 160), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((10, 10), ch, font=EMOJI, embedded_color=True)
    im = im.crop(im.getbbox())
    return im.resize((round(im.width * h / im.height), h), Image.LANCZOS)


# ---------------------------------------------------------------- easing
def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x


def ease(x):  # ~ cubic-bezier(.65,0,.25,1)
    x = clamp(x)
    return 4 * x ** 3 if x < .5 else 1 - (-2 * x + 2) ** 3 / 2


def ease_out(x):
    x = clamp(x)
    return 1 - (1 - x) ** 3


def back_out(x):  # pop, ~ cubic-bezier(.34,1.56,.64,1)
    x = clamp(x)
    c1 = 1.70158 * 1.1
    return 1 + (c1 + 1) * (x - 1) ** 3 + c1 * (x - 1) ** 2


# ---------------------------------------------------------------- drawing helpers
def rounded_mask(w, h, r, ss=3):
    m = Image.new("L", (w * ss, h * ss), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, w * ss - 1, h * ss - 1), r * ss, fill=255)
    return m.resize((w, h), Image.LANCZOS)


def shadow(w, h, r, blur=26, alpha=46, spread=0, dy=10):
    pad = blur * 3
    im = Image.new("RGBA", (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle((pad - spread, pad - spread + dy, pad + w + spread, pad + h + spread + dy),
                                         r, fill=(36, 25, 25, alpha))
    return im.filter(ImageFilter.GaussianBlur(blur)), pad


def card(w, h, r=36, fill=(255, 255, 255, 250)):
    """Glass-ish white card with a hairline rim and a soft cast. Returns (img, pad)."""
    sh, pad = shadow(w, h, r)
    im = sh.copy()
    body = Image.new("RGBA", (w, h), fill)
    # 3 % gradient so it is never a flat fill
    g = np.linspace(0, 1, w)[None, :] * 0.6 + np.linspace(0, 1, h)[:, None] * 0.4
    a = np.array(body)
    a[..., :3] = (a[..., :3] - (g[..., None] * 8)).clip(0, 255)
    body = Image.fromarray(a)
    im.paste(body, (pad, pad), rounded_mask(w, h, r))
    ImageDraw.Draw(im).rounded_rectangle((pad, pad, pad + w - 1, pad + h - 1), r, outline=(255, 255, 255, 255), width=2)
    return im, pad


def text_w(f, s):
    return f.getlength(s)


def chip(text, f=None, fill=BLUSH, fg=PRIMARY, border=OUTLINE, padx=26, h=64, emo=None):
    f = f or font(500, 34)
    tw = text_w(f, text)
    ew = 0
    if emo:
        e = emoji(emo, 40)
        ew = e.width + (10 if text else 0)
    w = int(tw + ew + 2 * padx)
    ss = 3
    im = Image.new("RGBA", (w * ss, h * ss), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w * ss - 1, h * ss - 1), h * ss // 2 if h < 80 else 24 * ss, fill=fill + (255,),
                        outline=border + (255,), width=2 * ss)
    im = im.resize((w, h), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    d.text((padx, h / 2), text, font=f, fill=fg, anchor="lm")
    if emo:
        im.alpha_composite(e, (int(padx + tw + (10 if text else 0)), (h - e.height) // 2))
    return im


def pill(text, size=34, fill=PRIMARY, fg=(255, 255, 255), h=60, padx=24):
    return chip(text, font(700, size), fill=fill, fg=fg, border=fill, h=h, padx=padx)


# ---------------------------------------------------------------- hand-drawn marks
def _noise(n, seed, amp):
    rng = np.random.default_rng(seed)
    k = rng.normal(0, 1, 6)
    t = np.linspace(0, 1, n)
    return amp * (k[0] * np.sin(2 * math.pi * (t * 1.3 + k[1])) + k[2] * np.sin(2 * math.pi * (t * 2.7 + k[3])) * .5)


def rough_box(x0, y0, x1, y1, pad=10, r=18, seed=1):
    x0, y0, x1, y1 = x0 - pad, y0 - pad, x1 + pad, y1 + pad
    r = min(r, (x1 - x0) / 2, (y1 - y0) / 2)
    pts = []
    def arc(cx, cy, a0, a1):
        for a in np.linspace(a0, a1, 8):
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    # start a little past the top-left corner, go clockwise, overshoot at the end
    pts.append((x0 + r, y0)); pts.append((x1 - r, y0)); arc(x1 - r, y0 + r, -math.pi / 2, 0)
    pts.append((x1, y1 - r)); arc(x1 - r, y1 - r, 0, math.pi / 2)
    pts.append((x0 + r, y1)); arc(x0 + r, y1 - r, math.pi / 2, math.pi)
    pts.append((x0, y0 + r)); arc(x0 + r, y0 + r, math.pi, 1.5 * math.pi)
    pts.append((x0 + r + 0.12 * (x1 - x0), y0 - 3))
    return _resample(pts, seed, amp=1.6)


def rough_line(x0, y0, x1, y1, seed=1, sag=4):
    pts = [(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t + sag * math.sin(math.pi * t)) for t in np.linspace(0, 1, 12)]
    return _resample(pts, seed, amp=1.2)


def _resample(pts, seed, amp):
    p = np.array(pts, float)
    seg = np.hypot(*np.diff(p, axis=0).T)
    s = np.concatenate([[0], np.cumsum(seg)])
    n = max(24, int(s[-1] / 6))
    u = np.linspace(0, s[-1], n)
    q = np.stack([np.interp(u, s, p[:, 0]), np.interp(u, s, p[:, 1])], 1)
    # offset along the normal by smooth noise (calm, roughness ~1)
    d = np.gradient(q, axis=0)
    nrm = np.stack([-d[:, 1], d[:, 0]], 1)
    nrm /= np.linalg.norm(nrm, axis=1, keepdims=True) + 1e-9
    q += nrm * _noise(n, seed, amp)[:, None]
    return q


class Mark:
    """kind: box | under | strike. Coordinates in screenshot pixels."""
    def __init__(self, kind, rect, t_on, t_off=1e9, dur=0.65, seed=None, pad=10):
        self.kind, self.rect, self.t_on, self.t_off, self.dur = kind, rect, t_on, t_off, dur
        x0, y0, x1, y1 = rect
        sd = seed if seed is not None else int(x0 * 7 + y0 * 13) % 997
        if kind == "box":
            self.paths = [rough_box(x0, y0, x1, y1, pad=pad, seed=sd), rough_box(x0, y0, x1, y1, pad=pad + 2, seed=sd + 5)]
        elif kind == "under":
            y = y1 + 6
            self.paths = [rough_line(x0 - 4, y, x1 + 6, y + 2, seed=sd), rough_line(x0 + 4, y + 4, x1 - 2, y + 5, seed=sd + 3)]
        else:  # strike
            y = (y0 + y1) / 2 + 2
            self.paths = [rough_line(x0 - 6, y, x1 + 8, y - 2, seed=sd, sag=-2)]

    def state(self, t):
        if t < self.t_on or t > self.t_off + 0.3:
            return None
        p = clamp((t - self.t_on) / self.dur)
        fade = 1 - clamp((t - self.t_off) / 0.3)
        return round(p, 2), round(fade, 2)

    def draw(self, d, tf, st, scale):
        p, fade = st
        col = PRIMARY + (int(255 * fade),)
        n_paths = len(self.paths)
        for i, path in enumerate(self.paths):
            # second stroke starts a bit later (multi-stroke)
            pi = clamp((p - 0.25 * i) / (1 - 0.25 * i)) if n_paths > 1 else p
            if pi <= 0:
                continue
            k = max(2, int(len(path) * ease_out(pi)))
            pts = [tf(x, y) for x, y in path[:k]]
            wdt = max(3, round((5 if i == 0 else 3) * scale))
            d.line(pts, fill=col, width=wdt, joint="curve")
            r = wdt / 2
            for x, y in (pts[0], pts[-1]):
                d.ellipse((x - r, y - r, x + r, y + r), fill=col)


# ---------------------------------------------------------------- screenshot views
class Shot:
    PAD = 900

    def __init__(self, path, paint=()):
        im = Image.open(path).convert("RGBA")
        base = Image.new("RGBA", im.size, (255, 255, 255, 255))
        base.alpha_composite(im)
        im = base.convert("RGB")
        d = ImageDraw.Draw(im)
        for box, col in paint:
            d.rectangle(box, fill=col)
        edge = tuple(int(v) for v in np.median(np.concatenate([np.array(im)[0], np.array(im)[-1]]), axis=0))
        self.size = im.size
        self.img = Image.new("RGB", (im.width + 2 * self.PAD, im.height + 2 * self.PAD), edge)
        self.img.paste(im, (self.PAD, self.PAD))


class ShotView:
    """A screenshot seen through a camera. keys: [(t, (cx, cy, w))], each move eases over 0.9 s."""
    def __init__(self, shot, keys, marks=(), move=0.9):
        self.shot, self.keys, self.marks, self.move = shot, keys, list(marks), move
        self.cache = {}

    def rect(self, t):
        k = self.keys
        cur = k[0][1]
        for i in range(1, len(k)):
            t0, r1 = k[i]
            if t < t0:
                break
            e = ease((t - t0) / self.move)
            prev = cur
            cur = tuple(a + (b - a) * e for a, b in zip(prev, r1))
            if e < 1:
                return cur
        return cur

    def render(self, t, vw, vh):
        cx, cy, w = self.rect(t)
        h = w * vh / vw
        sts = tuple(m.state(t) for m in self.marks)
        key = (vw, round(cx, 1), round(cy, 1), round(w, 1), sts)
        if key in self.cache:
            return self.cache[key]
        P = Shot.PAD
        x0, y0 = cx - w / 2, cy - h / 2
        im = self.shot.img.resize((vw, vh), Image.BILINEAR, box=(x0 + P, y0 + P, x0 + w + P, y0 + h + P)).convert("RGBA")
        sc = vw / w
        if any(sts):
            ss = 2
            lay = Image.new("RGBA", (vw * ss, vh * ss), (0, 0, 0, 0))
            d = ImageDraw.Draw(lay)
            tf = lambda x, y: ((x - x0) * sc * ss, (y - y0) * sc * ss)
            for m, st in zip(self.marks, sts):
                if st:
                    m.draw(d, tf, st, max(1.0, sc) * ss)
            im.alpha_composite(lay.resize((vw, vh), Image.LANCZOS))
        if len(self.cache) > 400:
            self.cache.clear()
        self.cache[key] = im
        return im


class Diagram:
    """Elements: (t_on, kind, data). kind 'img' = RGBA at (x, y) popping in; 'arrow' = rough line drawn on."""
    def __init__(self, els, bg=(255, 255, 255)):
        self.els, self.bg = els, bg
        self.cache = {}

    def render(self, t, vw, vh):
        sts = tuple(round(clamp((t - e[0]) / (0.55 if e[1] == "img" else 0.6)), 2) if t >= e[0] else 0 for e in self.els)
        key = (vw, vh, sts)
        if key in self.cache:
            return self.cache[key]
        im = Image.new("RGBA", (vw, vh), self.bg + (255,))
        ss = 2
        lay = None
        for e, p in zip(self.els, sts):
            if p <= 0:
                continue
            if e[1] == "img":
                src, x, y = e[2]
                s = 0.86 + 0.14 * back_out(p)
                a = clamp(p * 2.2)
                sp = src
                if s != 1:
                    sp = src.resize((max(1, round(src.width * s)), max(1, round(src.height * s))), Image.BILINEAR)
                if a < 1:
                    sp = sp.copy()
                    sp.putalpha(sp.getchannel("A").point(lambda v: int(v * a)))
                im.alpha_composite(sp, (int(x + (src.width - sp.width) / 2), int(y + (src.height - sp.height) / 2)))
            else:
                if lay is None:
                    lay = Image.new("RGBA", (vw * ss, vh * ss), (0, 0, 0, 0))
                d = ImageDraw.Draw(lay)
                path = e[2]
                k = max(2, int(len(path) * ease_out(p)))
                pts = [(x * ss, y * ss) for x, y in path[:k]]
                col = e[3] if len(e) > 3 else INK
                d.line(pts, fill=col, width=5 * ss, joint="curve")
                if p >= 1:  # arrowhead
                    (xa, ya), (xb, yb) = path[-4], path[-1]
                    ang = math.atan2(yb - ya, xb - xa)
                    for da in (2.6, -2.6):
                        d.line([(xb * ss, yb * ss), ((xb + 26 * math.cos(ang + da)) * ss, (yb + 26 * math.sin(ang + da)) * ss)],
                               fill=col, width=5 * ss)
        if lay is not None:
            im.alpha_composite(lay.resize((vw, vh), Image.LANCZOS))
        if len(self.cache) > 300:
            self.cache.clear()
        self.cache[key] = im
        return im


# ---------------------------------------------------------------- layouts
HALF_W = 800          # ~42 % of the frame (her sketch)
HALF_VIEW = (36, 40, 728, 1000)
HALF_SHIFT = 620      # her head lands at ~79 % of the width
FULL_VIEW = (560, 60, 1300, 960)
CIRCLE_C, CIRCLE_D = (290, 790), 440
# her: sits about x 900, head top ~y 110; a 960 px square holds head + most of the hands
CIRCLE_SRC = (900 - 480, 1080 - 960, 900 + 480, 1080)

_masks = {}


def mask(w, h, r):
    k = (w, h, r)
    if k not in _masks:
        _masks[k] = rounded_mask(w, h, r)
    return _masks[k]


def circle_assets():
    D = CIRCLE_D
    m = Image.new("L", (D * 3, D * 3), 0)
    ImageDraw.Draw(m).ellipse((0, 0, D * 3 - 1, D * 3 - 1), fill=255)
    m = m.resize((D, D), Image.LANCZOS)
    ring_d = D + 20
    ring = Image.new("RGBA", (ring_d + 120, ring_d + 120), (0, 0, 0, 0))
    ImageDraw.Draw(ring).ellipse((60, 72, 60 + ring_d, 72 + ring_d), fill=(36, 25, 25, 60))
    ring = ring.filter(ImageFilter.GaussianBlur(22))
    r2 = Image.new("RGBA", (ring_d * 3, ring_d * 3), (0, 0, 0, 0))
    ImageDraw.Draw(r2).ellipse((0, 0, ring_d * 3 - 1, ring_d * 3 - 1), fill=(255, 255, 255, 255))
    ring.alpha_composite(r2.resize((ring_d, ring_d), Image.LANCZOS), (60, 60))
    return m, ring


CMASK, CRING = circle_assets()


def full_bg(label):
    bg = Image.new("RGB", (W, H), BG)
    a = np.array(bg).astype(np.int16)
    g = np.linspace(0, 1, W)[None, :, None] * 6
    bg = Image.fromarray((a - g).clip(0, 255).astype(np.uint8)).convert("RGBA")
    x, y, vw, vh = FULL_VIEW
    sh, pad = shadow(vw, vh, 28, blur=30, alpha=40)
    bg.alpha_composite(sh, (x - pad, y - pad))
    d = ImageDraw.Draw(bg)
    d.text((70, 92), "УРОК 2 · ТРИГЕРИ", font=font(700, 26), fill=INK2)
    yy = 136
    for line in label.split("\n"):
        d.text((70, yy), line, font=font(700, 50), fill=PRIMARY)
        yy += 62
    cx, cy = CIRCLE_C
    bg.alpha_composite(CRING, (cx - CRING.width // 2, cy - CRING.height // 2 - 6))
    return bg


def half_bg():
    bg = Image.new("RGBA", (HALF_W + 80, H), (0, 0, 0, 0))
    sh = Image.new("RGBA", (HALF_W + 80, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle((0, -40, HALF_W, H + 40), fill=(36, 25, 25, 70))
    bg.alpha_composite(sh.filter(ImageFilter.GaussianBlur(24)))
    ImageDraw.Draw(bg).rectangle((0, 0, HALF_W - 1, H), fill=(255, 255, 255, 255))
    x, y, vw, vh = HALF_VIEW
    s2, pad = shadow(vw, vh, 26, blur=18, alpha=30, dy=6)
    bg.alpha_composite(s2, (x - pad, y - pad))
    return bg


HALF_BG = half_bg()


class Scene:
    """layout 'half' or 'full'; parts [(t_start, content)] cross-fade 0.4 s at each start."""
    def __init__(self, layout, t0, t1, parts, label=""):
        self.layout, self.t0, self.t1, self.parts = layout, t0, t1, parts
        self.bg = full_bg(label) if layout == "full" else HALF_BG

    def progress(self, t):
        return min(ease((t - self.t0) / 0.85), ease((self.t1 - t) / 0.85))

    def content(self, t, vw, vh):
        cur = self.parts[0][1].render(t, vw, vh)
        for i in range(1, len(self.parts)):
            ts, c = self.parts[i]
            if t < ts:
                break
            nxt = c.render(t, vw, vh)
            a = clamp((t - ts) / 0.4)
            cur = nxt if a >= 1 else Image.blend(cur, nxt, ease(a))
        return cur


def compose(frame, t, scene):
    """frame: HxWx3 uint8 of her video. Returns HxWx3 uint8."""
    p = scene.progress(t)
    if p <= 0:
        return frame
    if scene.layout == "half":
        x, y, vw, vh = HALF_VIEW
        panel = scene.bg.copy()
        panel.paste(scene.content(t, vw, vh), (x, y), mask(vw, vh, 26))
        s = int(round(HALF_SHIFT * p))
        out = np.empty_like(frame)
        out[:, s:] = frame[:, :W - s]
        out[:, :s] = 255
        img = Image.fromarray(out)
        px = int(round(-HALF_W * (1 - p)))
        img.paste(panel, (px, 0), panel)
        return np.asarray(img)
    x, y, vw, vh = FULL_VIEW
    lay = scene.bg.copy()
    lay.paste(scene.content(t, vw, vh), (x, y), mask(vw, vh, 28))
    src = Image.fromarray(frame).resize((CIRCLE_D, CIRCLE_D), Image.BILINEAR, box=CIRCLE_SRC)
    cx, cy = CIRCLE_C
    lay.paste(src, (cx - CIRCLE_D // 2, cy - CIRCLE_D // 2), CMASK)
    img = Image.fromarray(frame)
    off = int(round(H * (1 - p)))
    img.paste(lay.convert("RGB"), (0, off))
    return np.asarray(img)


# ---------------------------------------------------------------- overlays on her video
class Sticker:
    """An RGBA element over her video: pops in at t0, fades out at t1."""
    def __init__(self, img, x, y, t0, t1):
        self.img, self.x, self.y, self.t0, self.t1 = img, x, y, t0, t1

    def draw(self, base, t):
        if t < self.t0 or t > self.t1:
            return
        p = clamp((t - self.t0) / 0.55)
        q = clamp((self.t1 - t) / 0.3)
        a = min(clamp(p * 2.2), q)
        s = 0.86 + 0.14 * back_out(p)
        im = self.img
        if s < 0.999 or s > 1.001:
            im = im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.BILINEAR)
        if a < 1:
            im = im.copy()
            im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
        base.alpha_composite(im, (int(self.x + (self.img.width - im.width) / 2), int(self.y + (self.img.height - im.height) / 2)))


PANELS = []


def list_card(title, items, t_title, sub=None, t_end=None, line=70, **_):
    """Text for a moment: goes on the half-screen panel (Ruta, Dec 23: never over her face
    or hands; her video shifts right, text in the left part). items: [(t, RGBA row)]."""
    els = []
    y = 56
    if sub:
        im = Image.new("RGBA", (600, 40), (0, 0, 0, 0))
        ImageDraw.Draw(im).text((0, 20), sub, font=font(700, 28), fill=INK2, anchor="lm")
        els.append((t_title, "img", (im, 44, y)))
        y += 48
    size = 60
    while max(font(700, size).getlength(l) for l in title.split("\n")) > 650:
        size -= 2
    tf = font(700, size)
    for ln in title.split("\n"):
        im = Image.new("RGBA", (int(tf.getlength(ln)) + 10, 80), (0, 0, 0, 0))
        ImageDraw.Draw(im).text((0, 40), ln, font=tf, fill=PRIMARY, anchor="lm")
        els.append((t_title, "img", (im, 44, y)))
        y += 76
    y += 30
    step = int(line * 1.3)
    for t, row in items:
        els.append((t, "img", (row, 44, y + (step - row.height) // 2)))
        y += step
    PANELS.append(Scene("half", t_title, t_end, [(t_title, Diagram(els))]))
    return []


def row_text(s, size=36, col=INK, bullet=True, w=None):
    f = font(500, size)
    tw = int(f.getlength(s)) + (34 if bullet else 0) + 4
    im = Image.new("RGBA", (tw, int(size * 1.5)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x = 0
    if bullet:
        d.ellipse((4, im.height / 2 - 7, 18, im.height / 2 + 7), fill=PRIMARY)
        x = 34
    d.text((x, im.height / 2), s, font=f, fill=col, anchor="lm")
    return im


def hstack(ims, gap=14, arrow=False):
    aw = 54 if arrow else 0
    w = sum(i.width for i in ims) + gap * (len(ims) - 1) + aw * (len(ims) - 1)
    h = max(i.height for i in ims)
    out = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    x = 0
    for k, i in enumerate(ims):
        out.alpha_composite(i, (x, (h - i.height) // 2))
        x += i.width + gap
        if arrow and k < len(ims) - 1:
            d = ImageDraw.Draw(out)
            y = h // 2
            d.line((x, y, x + aw - 18, y), fill=INK, width=4)
            d.polygon([(x + aw - 8, y), (x + aw - 22, y - 9), (x + aw - 22, y + 9)], fill=INK)
            x += aw + gap
    return out


# ---------------------------------------------------------------- the lesson
def build():
    D = lambda n: os.path.join(HERE, "shots", f"s{n:02d}.png")
    # s01: hide the other bots in the sidebar (Тест Рути … techcare) and the blurred plan line
    s01 = Shot(D(1), paint=[((20, 440, 322, 700), (255, 255, 255)), ((20, 965, 322, 1000), (255, 255, 255))])
    s02, s03, s04, s05, s06, s07, s08, s09 = (Shot(D(n)) for n in (3, 4, 5, 6, 7, 8, 9, 10))
    s11 = Shot(D(11))
    scenes, stickers = [], []

    # 0:00 lesson title + her questions, over her video
    q = [(cue("що це таке"), "Що таке тригери?"), (cue("які взагалі"), "Які бувають варіанти?"),
         (cue("що ми з ними"), "Що з ними робити?"), (cue("де взагалі шукати"), "Де їх шукати й створювати?")]
    stickers += list_card("Тригери", [(t, row_text(s)) for t, s in q], 0.5, sub="УРОК 2", t_end=cue("панель ліворуч") - 1.4)

    # 0:12 sidebar → «Створити новий тригер» → the trigger types panel
    t0 = cue("панель ліворуч") - 1.2
    sv = ShotView(s01, [(t0, (566, 700, 620)), (cue("синя кнопка"), (566, 560, 540))],
                  [Mark("box", (356, 590, 775, 1140), cue("панель ліворуч"), cue("синя кнопка")),
                   Mark("box", (356, 512, 775, 566), cue("синя кнопка") + 0.2)])
    tv = ShotView(s02, [(0, (340, 470, 640))])
    scenes.append(Scene("half", t0, cue("ключові слова", 29) - 1.5, [(t0, sv), (cue("ось така панелька"), tv)]))

    # 0:31 what a trigger is, over her video
    t = cue("ключові слова", 29)
    stickers += list_card("Тригер", [
        (t + 0.3, row_text("те, що запускає чат-бот", bullet=False, col=INK2)),
        (cue("ключове слово", 38), chip("ключове слово")),
        (cue("якась дія"), chip("якась дія")),
        (cue("що завгодно"), chip("що завгодно"))], t, t_end=cue("список який") - 0.6, line=80)

    # 0:43 the trigger list SendPulse gives
    t0 = cue("список який")
    wide, left = (625, 496, 1251), (340, 430, 860)
    i1, i2, i3 = (40, 94, 640, 228), (40, 235, 640, 342), (40, 349, 640, 456)
    lv = ShotView(s02, [(t0, wide), (cue("перше") - 0.6, left)],
                  [Mark("box", i1, cue("перше"), cue("наступне") - 0.2),
                   Mark("under", (420, 112, 560, 132), cue("друге"), cue("наступне") - 0.2, seed=4),
                   Mark("under", (127, 138, 206, 158), cue("друге") + 0.45, cue("наступне") - 0.2, seed=9),
                   Mark("box", i2, cue("наступне"))])
    scenes.append(Scene("full", t0, cue("ось тут у нас є вибір") - 0.2, [(t0, lv)], label="Які бувають\nтригери"))

    # 1:31 «Відповідати на коментарі»: any post / selected post
    t0 = cue("ось тут у нас є вибір")
    v4 = ShotView(s04, [(0, (346, 330, 620))], [Mark("box", (47, 240, 646, 331), cue("така панелька"))])
    v5 = ShotView(s05, [(0, (333, 230, 650))], [Mark("box", (34, 192, 632, 236), cue("для будь", 99), cue("для вибраної", 100)),
                                                Mark("box", (34, 237, 632, 282), cue("для вибраної", 100))])
    scenes.append(Scene("half", t0, cue("для будь", 104) - 0.1, [(t0, v4), (cue("два варіанти"), v5)]))

    # 1:52 «сосіска» on any post, over her video
    t = cue("сосіска", 108)
    stickers += list_card("Для будь-якої публікації", [
        (t, hstack([pill("сосіска"), row_text("працює на всіх рілсах", bullet=False)])),
        (cue("майбутнє") - 1.6, row_text("і вже опублікованих, і майбутніх", bullet=False, col=INK2))],
        t - 0.4, w=760, t_end=cue("майбутнє") + 2.6)

    # 2:26 selected post → the post picker
    t0 = cue("для вибраної", 145) - 0.4
    v6 = ShotView(s06, [(0, (330, 470, 620))], [Mark("box", (44, 189, 643, 244), t0 + 0.6, cue("декілька")),
                                                Mark("box", (44, 268, 618, 826), cue("декілька"))])
    scenes.append(Scene("half", t0, cue("що ж тоді") - 0.2, [(t0, v6)]))

    # 2:59 how to test 3 reels: list → selected post → reel → keyword field
    t0 = cue("для цього")
    a = ShotView(s02, [(0, (340, 300, 640))], [Mark("box", i2, t0 + 0.9)])
    b = ShotView(s05, [(0, (333, 230, 650))], [Mark("box", (34, 237, 632, 282), cue("для вибраної", 185) + 0.3)])
    c = ShotView(s06, [(0, (330, 470, 620))], [Mark("box", (44, 268, 224, 500), cue("один рілс", 187) + 0.2)])
    d7 = ShotView(s07, [(0, (343, 190, 640))], [Mark("box", (40, 120, 638, 218), cue("знизу") + 0.2)])
    # then the scheme: 3 reels → 3 identical triggers
    els = []
    title = Image.new("RGBA", (800, 70), (0, 0, 0, 0))
    ImageDraw.Draw(title).text((0, 35), "Який рілс працює краще?", font=font(700, 44), fill=PRIMARY, anchor="lm")
    els.append((cue("повторюєш") - 0.4, "img", (title, 44, 40)))
    pains = [cue("повторюєш") - 0.2, cue("другий"), cue("третій")]
    for k, tk in enumerate(pains):
        y = 150 + k * 250
        rc, pad = card(180, 200, r=28, fill=(255, 240, 240, 255))
        dd = ImageDraw.Draw(rc)
        dd.text((pad + 90, pad + 80), f"Рілс {k + 1}", font=font(700, 36), fill=PRIMARY, anchor="mm")
        dd.text((pad + 90, pad + 130), f"біль {k + 1}", font=font(500, 30), fill=INK2, anchor="mm")
        els.append((tk, "img", (rc, 30 - pad, y - pad)))
        tc, pad = card(400, 200, r=28)
        dd = ImageDraw.Draw(tc)
        dd.text((pad + 30, pad + 34), "КОМЕНТАР ДО ПУБЛІКАЦІЇ", font=font(700, 22), fill=INK2)
        dd.text((pad + 30, pad + 72), f"вибрана: рілс {k + 1}", font=font(500, 32), fill=INK)
        tc.alpha_composite(pill("сосіска", size=30, h=52), (pad + 30, pad + 122))
        els.append((tk + 1.3, "arrow", rough_line(222, y + 100, 300, y + 100, seed=k + 2, sag=-6)))
        els.append((tk + 1.6, "img", (tc, 306 - pad, y - pad)))
    foot = Image.new("RGBA", (820, 60), (0, 0, 0, 0))
    ImageDraw.Draw(foot).text((0, 30), "3 однакові тригери → видно різницю", font=font(700, 31), fill=INK, anchor="lm")
    els.append((cue("різницю") - 1.6, "img", (foot, 44, 900)))
    scheme = Diagram(els)
    scenes.append(Scene("half", t0, cue("наступний тригер") - 0.3,
                        [(t0, a), (cue("для вибраної", 185), b), (cue("один рілс", 187), c), (cue("знизу"), d7),
                         (cue("повторюєш") - 0.5, scheme)]))

    # 3:56 live comments
    t0 = cue("наступний тригер")
    lv2 = ShotView(s02, [(0, left)], [Mark("box", i3, t0 + 0.9)])
    scenes.append(Scene("full", t0, cue("коли люди") - 0.2, [(t0, lv2)], label="Коментар\nу прямому ефірі"))
    t = cue("коли люди")
    stickers += list_card("Коментар в ефірі", [
        (t + 0.6, row_text("в ефірі відповіді немає", col=INK2)),
        (cue("дірект", 258), hstack([row_text("ланцюжок приходить", bullet=True), pill("у дірект")]))],
        t, w=700, t_end=cue("три тригери", 264) - 0.5)

    # 4:26 three we skip + «Підписка на профіль · незабаром»
    t0 = cue("три тригери", 264)
    lv3 = ShotView(s02, [(0, (340, 640, 860))],
                   [Mark("strike", (127, 480, 313, 502), cue("подія automation")),
                    Mark("strike", (127, 595, 363, 617), cue("подія пікселя")),
                    Mark("strike", (127, 708, 330, 730), cue("регулярний")),
                    Mark("box", (40, 808, 640, 914), cue("останній")),
                    Mark("under", (352, 818, 445, 836), cue("підписка", 282) + 0.6, seed=7)])
    scenes.append(Scene("full", t0, cue("розумієте") - 0.4, [(t0, lv3)], label="Що нам\nне потрібно"))

    # 5:38 keyword in Direct: the field and «містить / збігається з»
    t0 = cue("що ж у нас ще")
    v3 = ShotView(s03, [(0, (338, 400, 620))], [Mark("box", (38, 301, 637, 401), cue("віконечко") - 0.4, cue("вхідне")),
                                                Mark("under", (38, 262, 385, 288), cue("вхідне"))])
    v8 = ShotView(s08, [(0, (380, 260, 640))], [Mark("box", (140, 92, 345, 132), cue("збігається", 354) + 0.4, cue("містить", 360)),
                                                Mark("box", (140, 146, 345, 186), cue("містить", 360))])
    els = []
    kw = hstack([row_text("ключове слово", bullet=False, col=INK2), pill("урок")])
    els.append((cue("тобто якщо я оберу"), "img", (kw, 44, 60)))
    bub = chip("а ти дивилася цей урок?", font(500, 34), fill=(239, 239, 242), fg=INK, border=(239, 239, 242), h=84, padx=34)
    lab = Image.new("RGBA", (400, 50), (0, 0, 0, 0))
    ImageDraw.Draw(lab).text((0, 25), "пише людина:", font=font(500, 30), fill=INK2, anchor="lm")
    els.append((cue("а ти дивилася") - 0.6, "img", (lab, 44, 200)))
    els.append((cue("а ти дивилася"), "img", (bub, 44, 256)))
    for k, (name, ok, tk) in enumerate([("Містить", True, cue("спрацює", 374) - 0.3), ("Збігається з", False, cue("збігається", 376))]):
        y = 430 + k * 210
        rc, pad = card(640, 160, r=30, fill=(255, 255, 255, 255) if ok else (255, 245, 245, 255))
        dd = ImageDraw.Draw(rc)
        dd.text((pad + 36, pad + 80), name, font=font(700, 44), fill=INK, anchor="lm")
        col = (30, 120, 70) if ok else PRIMARY
        dd.text((pad + 560, pad + 80), "спрацює" if ok else "не спрацює", font=font(700, 36), fill=col, anchor="rm")
        ix, iy = pad + 602, pad + 80
        if ok:
            dd.line([(ix - 16, iy), (ix - 5, iy + 12), (ix + 17, iy - 14)], fill=col, width=7, joint="curve")
        else:
            dd.line([(ix - 13, iy - 13), (ix + 13, iy + 13)], fill=col, width=7)
            dd.line([(ix - 13, iy + 13), (ix + 13, iy - 13)], fill=col, width=7)
        els.append((tk, "img", (rc, 44 - pad, y - pad)))
    ex = Diagram(els)
    scenes.append(Scene("half", t0, cue("скажу чесно") - 0.2, [(t0, v3), (cue("збігається", 354), v8), (cue("тобто якщо я оберу"), ex)]))

    # 6:41 the keyword field: case does not matter
    t0 = cue("далі в самій")
    v3b = ShotView(s03, [(0, (338, 400, 620))], [Mark("box", (38, 301, 637, 401), t0 + 0.6, cue("великою") - 0.3),
                                                 Mark("under", (38, 468, 323, 490), cue("великою"))])
    scenes.append(Scene("half", t0, cue("важливо подумати") - 0.3, [(t0, v3b)]))

    # 6:55 typos people make, over her video
    t = cue("важливо подумати")
    stickers += list_card("Подумай про помилки", [
        (cue("о і а"), hstack([chip("о / а"), chip("и / і")])),
        (cue("з і с"), hstack([chip("з / с"), chip("ц"), chip("н / к")]))], t, w=640, t_end=cue("є ще один") - 0.6, line=84)
    t = cue("англійськими")
    stickers += list_card("Пишуть по-різному", [
        (t + 0.4, hstack([pill("RUTA"), row_text("чи", bullet=False, col=INK2), chip("Рута")])),
        (cue("тому потрібно", 476), row_text("врахуй інші мови й варіанти", col=INK2))],
        t - 0.3, w=640, t_end=488.6, line=84)

    # 8:09 words, emoji, word + emoji; no phrases
    t = cue("тут ми також")
    stickers += list_card("Що можна писати", [
        (t + 0.3, chip("слово")),
        (cue("емоції"), hstack([chip("", emo="🔥"), chip("Ура", emo="🔥")])),
        (cue("декілька слів"), chip("цілу фразу — краще ні", fg=INK2))], t, w=640, t_end=cue("головне правило") - 0.5, line=84)

    # 8:28 the main keyword rule
    t = cue("головне правило")
    stickers += list_card("Головне правило", [
        (cue("простим"), hstack([row_text("просте й у тему"), pill("урок")])),
        (cue("запам"), hstack([row_text("запам’ятовується"), pill("сосіска")])),
        (cue("ще прикольний"), hstack([row_text("назва продукту"), pill("Інстакодекс")])),
        (cue("рута", 560), hstack([row_text("моє:", bullet=False, col=INK2), pill("рута")]))],
        t, w=720, t_end=cue("далі в налаштуваннях") - 0.5, line=84)

    # 9:35 antispam: ignore repeats for 5 minutes
    t0 = cue("далі в налаштуваннях")
    v3c = ShotView(s03, [(0, (338, 470, 620))], [Mark("box", (38, 516, 465, 544), t0 + 0.7),
                                                 Mark("box", (67, 561, 309, 617), cue("ігнор"))])
    scenes.append(Scene("half", t0, cue("такі самі") - 0.3, [(t0, v3c)]))

    # 10:18 comment trigger: public reply under the post
    t0 = cue("коментар до публікації", 617)
    v4b = ShotView(s04, [(0, (346, 560, 900))], [Mark("box", (47, 646, 648, 705), cue("публічну"))])
    v9 = ShotView(s09, [(0, (370, 250, 700))], [Mark("box", (588, 50, 648, 80), cue("увімкнути") + 0.3, pad=8),
                                                Mark("box", (38, 185, 637, 285), cue("увімкнути") + 1.4)])
    scenes.append(Scene("full", t0, cue("зазвичай пишу") - 0.3, [(t0, v4b), (cue("увімкнути") - 0.2, v9)],
                        label="Публічна відповідь\nна коментар"))

    # 11:05 a reply with a question gets a conversation going
    t = cue("зазвичай пишу")
    c1 = chip("Надіслала в дірект, отримала?", font(500, 32), fill=(255, 255, 255), fg=INK, h=70, emo="💌")
    c2 = chip("Так, отримала, дякую!", font(500, 32), fill=(239, 239, 242), fg=INK, border=(239, 239, 242), h=70)
    stickers += list_card("Відповідь з питанням", [(cue("наприклад", 668), c1), (cue("так отримала"), c2),
                                                   (cue("instagram бачить") , row_text("Instagram бачить діалог", col=INK2))],
                          t + 0.2, w=700, t_end=cue("після того") - 0.5, line=88)

    # 11:28 «Створити умову»
    t0 = cue("після того")
    v9b = ShotView(s09, [(0, (340, 330, 620))], [Mark("box", (38, 444, 253, 498), cue("створити умову") - 0.2)])
    scenes.append(Scene("half", t0, cue("отут", 690) + 1.2, [(t0, v9b)]))

    # 11:41 the finished trigger card
    t0 = cue("ось так", 698) - 0.3
    wide = (870, 560, 1360)
    top = (800, 420, 1150)
    nums = (1200, 230, 1000)
    v11 = ShotView(s11, [(t0, wide), (cue("зверху", 700) + 0.2, top), (cue("ланцюжок і", 715) - 0.6, wide),
                         (cue("відправлено", 719) - 0.4, nums), (cue("три різні", 742), wide)],
                   [Mark("box", (348, 66, 590, 88), cue("тип тригеру", 700), cue("ланцюжок і", 715)),
                    Mark("box", (348, 104, 438, 130), cue("ключове слово", 707), cue("ланцюжок і", 715)),
                    Mark("under", (348, 146, 524, 166), cue("редагувати тригер"), cue("ланцюжок і", 715)),
                    Mark("box", (1197, 212, 1482, 266), cue("редагувати ланцюжок"), cue("відправлено", 719) - 0.4),
                    Mark("box", (1380, 66, 1472, 132), cue("залучення", 723.8)),
                    Mark("box", (1150, 66, 1268, 132), cue("відправлено", 730))])
    scenes.append(Scene("full", t0, cue("тому з тригерами") - 0.1, [(t0, v11)], label="Готовий\nтригер"))

    # 12:30 outro
    t = cue("ланцюжка", 750)
    stickers += list_card("Далі", [(t + 0.2, row_text("налаштування ланцюжка")), (cue("три різні", 752), row_text("3 різні варіанти"))],
                          t - 0.6, w=600, t_end=758.0)
    scenes = sorted(scenes + PANELS, key=lambda s: s.t0)
    merged = [scenes[0]]
    for sc in scenes[1:]:
        m = merged[-1]
        if sc.layout == m.layout == "half" and sc.t0 - m.t1 < 1.6:
            merged[-1] = Scene("half", m.t0, sc.t1, m.parts + sc.parts)
        else:
            merged.append(sc)
    return merged, stickers


def frame_at(t, scenes, stickers, frame):
    sc = next((s for s in scenes if s.t0 <= t <= s.t1), None)
    if sc is not None and sc.progress(t) > 0:
        frame = compose(frame, t, sc)
    act = [s for s in stickers if s.t0 <= t <= s.t1]
    if act and (sc is None or sc.progress(t) < 1):
        base = Image.fromarray(frame).convert("RGBA")
        for s in act:
            s.draw(base, t)
        frame = np.asarray(base.convert("RGB"))
    return frame


def main():
    src, out = sys.argv[1], sys.argv[2]
    scenes, stickers = build()
    for a, b in zip(scenes, scenes[1:]):
        assert a.t1 <= b.t0 + 0.01, (a.t0, a.t1, b.t0)
    if "--at" in sys.argv:
        os.makedirs(out, exist_ok=True)
        for t in map(float, sys.argv[sys.argv.index("--at") + 1].split(",")):
            raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", src, "-frames:v", "1",
                                  "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
            fr = np.frombuffer(raw, np.uint8).reshape(H, W, 3)
            Image.fromarray(frame_at(t, scenes, stickers, fr)).save(f"{out}/t{t:07.2f}.jpg", quality=88)
        return
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                           stdout=subprocess.PIPE, bufsize=W * H * 3 * 2)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                            "-r", str(FPS), "-i", "-", "-i", src, "-map", "0:v", "-map", "1:a", "-c:a", "copy",
                            "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p",
                            "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    n = 0
    while True:
        raw = dec.stdout.read(W * H * 3)
        if len(raw) < W * H * 3:
            break
        t = n / FPS
        fr = np.frombuffer(raw, np.uint8).reshape(H, W, 3)
        enc.stdin.write(np.ascontiguousarray(frame_at(t, scenes, stickers, fr)).tobytes())
        n += 1
        if n % 900 == 0:
            print(f"{t:7.1f}s", flush=True)
    enc.stdin.close()
    enc.wait()
    dec.wait()
    print("frames", n)


if __name__ == "__main__":
    main()
