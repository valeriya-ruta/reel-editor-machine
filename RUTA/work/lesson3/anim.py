"""Chatbot lesson 3 («Ланцюжки»): screenshot beats + animations over the clean cut.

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
HALF_W = 810          # Ruta, Dec 23: text panel ~42 % of the frame
HALF_VIEW = (40, 40, 730, 1000)
HALF_SHIFT = 620      # her video moves right so her head sits at ~79 % of the width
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
    d.text((70, 92), "УРОК 3 · ЛАНЦЮЖКИ", font=font(700, 26), fill=INK2)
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

    no_in = no_out = False

    def progress(self, t):
        a = 1.0 if self.no_in else ease((t - self.t0) / 0.85)
        b = 1.0 if self.no_out else ease((self.t1 - t) / 0.85)
        return min(a, b)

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


class CardPanel:
    """Title + rows that pop in one by one, drawn on the white half-screen panel."""
    def __init__(self, title, items, sub=None, line=70):
        self.title, self.items, self.sub, self.line = title, items, sub, int(line * 1.2)
        self.cache = {}

    def render(self, t, vw, vh):
        sts = tuple(round(clamp((t - tk) / 0.55), 2) if t >= tk else 0 for tk, _ in self.items)
        key = (vw, vh, sts)
        if key in self.cache:
            return self.cache[key]
        im = Image.new("RGBA", (vw, vh), (255, 255, 255, 255))
        d = ImageDraw.Draw(im)
        tf = font(700, 60)
        lines, words = [], self.title.split()
        for w_ in words:  # wrap the title to the panel
            if lines and tf.getlength(lines[-1] + " " + w_) < vw - 100:
                lines[-1] += " " + w_
            else:
                lines.append(w_)
        block = (44 if self.sub else 0) + 76 * len(lines) + 24 + self.line * len(self.items)
        x, y = 50, max(70, (vh - block) // 2 - 40)
        if self.sub:
            d.text((x, y), self.sub, font=font(700, 28), fill=INK2)
            y += 44
        for ln in lines:
            d.text((x, y), ln, font=tf, fill=PRIMARY)
            y += 76
        y += 24
        for (tk, row), p in zip(self.items, sts):
            if p > 0:
                r = row
                if r.width > vw - 2 * x:
                    k = (vw - 2 * x) / r.width
                    r = r.resize((int(r.width * k), int(r.height * k)), Image.LANCZOS)
                sc = 0.86 + 0.14 * back_out(p)
                a = clamp(p * 2.2)
                rp = r.resize((max(1, round(r.width * sc)), max(1, round(r.height * sc))), Image.BILINEAR) if sc != 1 else r
                if a < 1:
                    rp = rp.copy()
                    rp.putalpha(rp.getchannel("A").point(lambda v: int(v * a)))
                im.alpha_composite(rp, (int(x + (r.width - rp.width) / 2 * 0), int(y + (self.line - r.height) / 2 + (r.height - rp.height) / 2)))
            y += self.line
        if len(self.cache) > 200:
            self.cache.clear()
        self.cache[key] = im
        return im


class PhoneView:
    """RUTA app screen in a phone on a soft blush panel with a label pill on top (the look of her RUTA ad)."""
    def __init__(self, path, label, num=None):
        self.path, self.label, self.num = path, label, num
        self.cache = None

    def render(self, t, vw, vh):
        if self.cache is not None and self.cache.size == (vw, vh):
            return self.cache
        g = np.linspace(0, 1, vh)[:, None, None]
        top, bot = np.array([255, 246, 246]), np.array([246, 214, 220])
        bg = (top * (1 - g) + bot * g).repeat(vw, 1).astype(np.uint8)
        im = Image.fromarray(bg).convert("RGBA")
        lab = pill(self.label, size=34, h=64) if self.num is None else hstack([pill(str(self.num), size=30, h=54, padx=18), chip(self.label, font(700, 34), fill=(255, 255, 255), fg=INK, h=64)], gap=10)
        im.alpha_composite(lab, ((vw - lab.width) // 2, 50))
        sh_h = vh - 190
        scr = Image.open(self.path).convert("RGB")
        sw = int(sh_h * scr.width / scr.height)
        scr = scr.resize((sw, sh_h), Image.LANCZOS)
        bz = 14
        pw, ph = sw + 2 * bz, sh_h + 2 * bz
        x, y = (vw - pw) // 2, 150
        sh, pad = shadow(pw, ph, 60, blur=24, alpha=60)
        im.alpha_composite(sh, (x - pad, y - pad))
        body = Image.new("RGBA", (pw, ph), (24, 20, 22, 255))
        im.paste(body, (x, y), rounded_mask(pw, ph, 60))
        im.paste(scr, (x + bz, y + bz), rounded_mask(sw, sh_h, 48))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((x + pw // 2 - 44, y + bz + 6, x + pw // 2 + 44, y + bz + 28), 11, fill=(24, 20, 22, 255))
        self.cache = im
        return im


def list_card(title, items, t_title, x=70, y=70, w=640, sub=None, t_end=None, pad_y=34, line=70):
    """Text card → a half-screen scene (white panel left, her video shifted right). x/y/w kept for old calls."""
    return Scene("half", t_title, t_end, [(t_title, CardPanel(title, items, sub, line))])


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
    w = sum(i.width for i in ims) + gap * (len(ims) - 1) + (aw + gap if arrow else 0) * (len(ims) - 1)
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
    S = lambda name: Shot(os.path.join(HERE, "shots", name))
    triggers = S("s01-triggers-chains.png")      # bot page, «Тригери | Ланцюжки», other bots blurred
    card_sos = S("b2-2-4e802e67.png")            # «сосіска» trigger card + its chain + «Редагувати ланцюжок»
    canvas = S("b2-3-da8c0f5a.png")              # chain editor: left panel, blocks, pause
    msg = S("b2-4-b97cbde5.png")                 # open message block
    addm = S("b2-5-9d3464f6.png")                # «Додати…» menu
    wait = S("b2-6-d862dce3.png")                # «Чекати відповідь підписника» settings
    filt = S("b3-7-9d0d5f49.png")                # filter settings
    filtl = S("b3-8-7f39a1ae.png")               # filter condition list
    pinm = S("b3-9-1a414484.png")                # «Продовжити» pulled out + block menu
    dellink = S("b3-10-b41bf433.png")            # selected link + «Видалити»
    save = S("b4-11-271da5ec.png")               # save menu
    valid = S("b4-12-5377fe30.png")              # «Валідувати як» list
    newvar = S("b5-13-c5e52d8e.png")             # «Створити змінну» dialog
    pause = S("b5-14-31ac892c.png")              # pause settings
    two = S("b5-15-b7f1b175.png")                # two texts + typing indicator
    scenes, stickers = [], []
    B = lambda *a, **k: Mark("box", *a, **k)
    U = lambda *a, **k: Mark("under", *a, **k)
    X = lambda *a, **k: Mark("strike", *a, **k)

    # 0:00 lesson title over her video
    scenes.append(list_card("Ланцюжки", [(cue("налаштування"), row_text("налаштовуємо ланцюжок")),
                                       (cue("тригер", 8), row_text("тригер лише запускає його", col=INK2))],
                          0.4, sub="УРОК 3", w=700, t_end=cue("ланцюжки", 15) - 1.6))

    # 0:18 «Ланцюжки» tab → (scroll) the trigger card → «Редагувати ланцюжок»
    t0 = cue("ланцюжки", 15) - 1.2
    v1 = ShotView(triggers, [(t0, (1080, 600, 1900)), (cue("ланцюжки", 15) - 0.4, (760, 560, 1100))],
                  [B((567, 435, 775, 488), cue("ланцюжки", 15) + 0.2)])
    v2 = ShotView(card_sos, [(0, (790, 520, 1500)), (cue("редагувати ланцюжок", 35) - 0.5, (1050, 330, 1000)),
                             (cue("шаблон", 40) - 0.6, (790, 540, 1500))],
                  [B((260, 60, 600, 170), cue("тільки що", 33)),
                   B((1200, 212, 1482, 266), cue("редагувати ланцюжок", 35), cue("шаблон", 40) - 0.6),
                   B((300, 300, 1500, 1040), cue("шаблон", 40), pad=4)])
    scenes.append(Scene("full", t0, cue("насправді я працюю", 55) - 0.3,
                        [(t0, v1), (cue("спуститись", 30), v2)], label="Де знайти\nланцюжок"))

    # 1:07 four blocks, two types
    t0 = cue("отже що ми тут", 60) - 0.3
    wide = (1080, 560, 2000)
    v = ShotView(canvas, [(t0, wide), (cue("тип фільтр", 75) - 0.5, (850, 330, 820)), (cue("що ж це", 90), wide)],
                 [B((238, 213, 572, 432), cue("тип повідомлення", 65), cue("тип фільтр", 75)),
                  B((1107, 213, 1442, 448), cue("тип повідомлення", 65) + 0.4, cue("тип фільтр", 75)),
                  B((743, 564, 1078, 899), cue("тип повідомлення", 65) + 0.8, cue("тип фільтр", 75)),
                  B((672, 213, 1006, 416), cue("тип фільтр", 75), cue("підписався на сторінку", 80) - 0.2),
                  U((684, 280, 960, 330), cue("підписався на сторінку", 80), cue("що ж це", 90) - 0.3),
                  B((684, 351, 996, 396), cue("знизу", 85), cue("що ж це", 90) - 0.3),
                  B((960, 268, 994, 304), cue("зелену", 88), cue("що ж це", 90) - 0.3, pad=8),
                  B((960, 351, 994, 387), cue("червону", 88), cue("що ж це", 90) - 0.3, pad=8)])
    scenes.append(Scene("full", t0, cue("давайте натиснемо", 95) - 1.0,
                        [(t0, v)], label="4 блоки,\n2 типи"))

    # 1:41 inside a message: text, button, «Додати…» menu, indicator, card, quick reply
    t0 = cue("давайте натиснемо", 95) - 0.4
    vm = ShotView(msg, [(0, (395, 400, 760))],
                  [B((108, 90, 730, 212), cue("наш текст", 100)),
                   B((108, 215, 730, 297), cue("наша кнопка", 100)),
                   B((108, 392, 222, 422), cue("маленьке", 105), pad=8)])
    va = ShotView(addm, [(0, (350, 300, 690))],
                  [B((62, 100, 188, 197), cue("текст картинка", 108), pad=6, dur=0.4),
                   B((202, 100, 328, 197), cue("текст картинка", 108) + 0.6, pad=6, dur=0.4),
                   B((342, 100, 468, 197), cue("файл", 110), pad=6, dur=0.4),
                   B((62, 212, 188, 310), cue("картка", 110), pad=6, dur=0.4),
                   B((202, 212, 328, 310), cue("аудіо", 112), pad=6, dur=0.4),
                   B((342, 212, 468, 310), cue("відео", 112), pad=6, dur=0.4),
                   B((62, 325, 188, 425), cue("індикатор", 112), pad=6, dur=0.4),
                   B((202, 325, 328, 425), cue("товар", 112), pad=6, dur=0.4),
                   X((210, 395, 322, 415), cue("викидаємо", 120)),
                   B((62, 325, 188, 425), cue("індикатор", 125), pad=12),
                   B((62, 212, 188, 310), cue("і картка", 135), pad=12)])
    vq = ShotView(msg, [(0, (395, 400, 760))],
                  [B((516, 388, 730, 430), cue("швидку відповідь", 160), pad=8),
                   X((530, 398, 716, 418), cue("ніколи", 160) + 1.0)])
    scenes.append(Scene("half", t0, cue("пропускаємо це", 190) + 0.6,
                        [(t0, vm), (cue("текст картинка", 108) - 0.9, va),
                         (cue("швидку відповідь", 160) - 0.6, vq)]))

    # 3:17 «Чекати відповідь підписника»: validation, wrong-input message, variable, timeout
    t0 = cue("чекати відповідь", 195) - 0.4
    wv = (338, 390, 676)
    w1 = ShotView(wait, [(0, wv)],
                  [B((62, 65, 610, 97), cue("чекати відповідь", 195) + 0.2, cue("якщо ми натискаємо", 220)),
                   B((40, 40, 635, 740), cue("якщо ми натискаємо", 220) + 0.3, cue("валідувати як", 230) - 0.3, pad=2),
                   B((62, 120, 605, 213), cue("валідувати як", 230))])
    w2 = ShotView(valid, [(0, (430, 470, 640))],
                  [B((163, 250, 700, 292), cue("тут у нас є рядок", 260), cue("число", 260) - 0.1, pad=4, dur=0.45),
                   B((163, 295, 700, 337), cue("число", 260), cue("дата", 270) - 0.1, pad=4, dur=0.45),
                   B((163, 340, 700, 425), cue("дата", 270), cue("час", 275) - 0.1, pad=4, dur=0.45),
                   B((163, 428, 700, 468), cue("час", 275), cue("пропускаємо", 275) - 1.2, pad=4, dur=0.45),
                   X((175, 578, 330, 582), cue("пропускаємо", 275) - 0.6),
                   X((175, 622, 365, 626), cue("пропускаємо", 275) - 0.3),
                   B((163, 648, 700, 690), cue("зображення", 280), cue("рядок для", 285) - 0.2, pad=4, dur=0.45),
                   B((163, 250, 700, 292), cue("рядок для", 285), pad=8),
                   B((163, 470, 700, 512), cue("власної пошти", 285), pad=8),
                   B((163, 514, 700, 556), cue("телефон для", 285), pad=8)])
    w3 = ShotView(wait, [(0, wv)],
                  [B((62, 240, 605, 400), cue("напише неправильно", 295)),
                   B((62, 425, 605, 517), cue("зберегти в", 305), cue("створити зміну", 320) - 0.5)])
    w4 = ShotView(newvar, [(0, (330, 250, 640))],
                  [B((62, 190, 602, 246), cue("тут ми пишемо", 325)),
                   B((62, 270, 281, 325), cue("тут ми пишемо", 325) + 9.0)])
    w5 = ShotView(wait, [(0, wv)],
                  [B((62, 543, 605, 635), cue("очікувати відповідь", 355))])
    scenes.append(Scene("half", t0, cue("абсолютно не потрібно", 380) + 1.0,
                        [(t0, w1), (cue("тут у нас є рядок", 260) - 0.4, w2), (cue("напише неправильно", 295) - 0.8, w3),
                         (cue("створити зміну", 320) - 0.3, w4), (cue("очікувати відповідь", 355) - 0.8, w5)]))

    # 6:26 what you'll actually use, over her video
    t = cue("те що тобі", 380)
    scenes.append(list_card("Що тобі знадобиться", [
        (cue("текст кнопка", 380), hstack([chip("текст"), chip("кнопка")])),
        (cue("додати якусь", 385), hstack([chip("картинка"), chip("картка"), chip("файл")]))],
        t, w=700, t_end=cue("тут також можна", 395) - 0.3, line=84))

    # 6:37 two texts with a typing indicator between them
    t0 = cue("тут також можна", 395)
    v = ShotView(two, [(0, (380, 470, 720))],
                 [B((78, 85, 673, 200), cue("два", 395) + 0.2),
                  B((78, 585, 673, 695), cue("в одному", 400) + 1.0),
                  B((78, 410, 673, 545), cue("індикатор", 410))])
    scenes.append(Scene("half", t0, cue("далі подивимося", 420) - 0.3, [(t0, v)]))

    # 7:07 the filter: condition, «Так», apply; green / red pins
    t0 = cue("далі подивимося", 420)
    f1 = ShotView(filt, [(0, (360, 470, 700))],
                  [B((60, 102, 420, 155), cue("у нас є перше", 425))])
    f2 = ShotView(filtl, [(0, (350, 470, 700))],
                  [B((47, 440, 483, 493), cue("підписався на сторінку", 430))])
    f3 = ShotView(filt, [(0, (360, 470, 700))],
                  [B((264, 102, 420, 155), cue("обрати так", 430) + 0.3),
                   B((60, 980, 234, 1034), cue("застосувати", 435))])
    f4 = ShotView(canvas, [(0, (860, 540, 880))],
                  [B((960, 268, 994, 304), cue("зелененьку", 440), pad=8),
                   B((1107, 213, 1442, 448), cue("зелену пімку", 440) + 0.8, pad=6),
                   B((960, 351, 994, 387), cue("червону пімку", 450), pad=8),
                   B((743, 564, 1078, 899), cue("червону пімку", 450) + 0.9, pad=6)])
    scenes.append(Scene("half", t0, cue("на цьому етапі", 465) - 0.4,
                        [(t0, f1), (cue("підписався на сторінку", 430) - 0.4, f2), (cue("обрати так", 430) - 0.2, f3),
                         (cue("зелененьку", 440) - 0.8, f4)]))

    # 7:51 comment trigger → the first message must be a message with a button
    t = cue("на цьому етапі", 465)
    scenes.append(list_card("Важлива деталь", [
        (cue("ключове слово під", 475), hstack([row_text("тригер:", bullet=False, col=INK2), pill("ключове слово під рілсом", size=30)])),
        (cue("не може бути фільтром", 480), row_text("1-ше повідомлення — тільки з кнопкою"))],
        t, w=860, t_end=cue("ось це наше перше", 495) - 0.3, line=84))

    # 8:20 with a subscription check: «Далі» → filter → lead-magnet button
    t0 = cue("ось це наше перше", 495)
    flow = (790, 600, 1500)
    v = ShotView(card_sos, [(t0, (480, 430, 700)), (cue("з посиланням", 505) - 0.4, (1340, 440, 700)),
                            (cue("тобто якщо ти хочеш", 510), flow)],
                 [B((315, 305, 650, 570), t0 + 0.3, cue("далі і веде", 500)),
                  B((340, 455, 625, 492), cue("далі і веде", 500), cue("з посиланням", 505)),
                  B((1205, 430, 1495, 475), cue("з посиланням", 505), cue("тобто якщо ти хочеш", 510)),
                  B((340, 375, 630, 445), cue("привіт", 520)),
                  B((340, 455, 625, 492), cue("наша кнопка далі", 530)),
                  B((750, 305, 1085, 553), cue("перевіримо", 535)),
                  B((1183, 305, 1500, 420), cue("наступне твоє", 540)),
                  B((1205, 430, 1495, 475), cue("в цій кнопці", 550))])
    scenes.append(Scene("full", t0, cue("або ми не робимо", 555) - 0.2, [(t0, v)], label="З перевіркою\nпідписки"))

    # 9:17 without the check: delete the link, edit the message, link button
    t0 = cue("або ми не робимо", 555)
    d1 = ShotView(dellink, [(t0, (820, 400, 1640)), (cue("наводимо", 570) - 0.2, (880, 330, 1000))],
                  [B((830, 360, 1050, 550), cue("наводимо", 570) + 0.6),
                   B((1157, 80, 1298, 133), cue("видалити", 575), pad=8)])
    d2 = ShotView(msg, [(0, (395, 330, 760))],
                  [B((108, 90, 730, 212), cue("в це повідомлення", 585)),
                   X((140, 238, 300, 242), cue("поточну кнопку", 590) + 0.3),
                   B((108, 215, 730, 297), cue("іншу з посиланням", 590))])
    scenes.append(Scene("full", t0, cue("що ще ми можемо", 600) - 0.4,
                        [(t0, d1), (cue("в це повідомлення", 585) - 0.6, d2)], label="Без перевірки\nпідписки"))

    # 10:14 the left panel
    t0 = cue("що ще ми можемо", 600)
    v = ShotView(canvas, [(0, (540, 620, 1110))], [B((0, 103, 124, 1142), cue("ліву панель", 610), pad=4)])
    scenes.append(Scene("full", t0, cue("давайте уявимо", 620) - 0.3, [(t0, v)], label="Блоки\nліворуч"))

    # 10:25 the plan: keyword → check → lead magnet → 1 h → offer a call
    t = cue("давайте уявимо", 620)
    scenes.append(list_card("Наш ланцюжок", [
        (cue("через годину", 625) - 3.0, hstack([chip("ключове слово"), chip("перевірка")], arrow=True)),
        (cue("через годину", 625) - 1.8, hstack([chip("лід-магніт"), chip("пауза 1 год")], arrow=True)),
        (cue("через годину", 625) + 0.8, chip("«записатися на дзвінок?»")),
        (cue("блок паузи", 635), hstack([row_text("потрібно:", bullet=False, col=INK2), pill("Пауза"), pill("Повідомлення")]))],
        t, w=1000, t_end=cue("шукаємо", 645) - 0.3, line=84))

    # 10:50 the blocks one by one
    t0 = cue("шукаємо", 645) - 0.2
    rows = [(108, 200, "з повідомленнями", 650), (221, 313, "ланцюжок запускає", 650), (346, 437, "дія додає", 655),
            (470, 556, "у нас є фільтр", 660), (589, 675, "у нас є пауза", 665), (707, 799, "її агент", 665)]
    marks = [B((4, y0, 120, y1), cue(p, a) - 0.4, cue("а от пауза", 680) - 0.3, pad=4) for y0, y1, p, a in rows]
    marks.append(B((4, 589, 120, 675), cue("а от пауза", 680), pad=8))
    v = ShotView(canvas, [(0, (330, 460, 660))], marks)
    scenes.append(Scene("half", t0, cue("перший варіант", 690) - 0.3, [(t0, v)]))

    # 11:33 adding a pause: drag «Продовжити» → menu → Пауза; or drag from the panel
    t0 = cue("перший варіант", 690)
    p1 = ShotView(pinm, [(t0, (360, 260, 560)), (cue("витягуємо", 705), (580, 410, 1000))],
                  [B((390, 330, 535, 362), cue("пімку продовжити", 690)),
                   B((187, 260, 520, 362), cue("дві пімки", 695), cue("дві пімки", 695) + 5.0),
                   B((680, 162, 966, 660), cue("маленьке повідомлення", 710), cue("обираємо паузу", 715) - 0.2, pad=6),
                   B((700, 392, 950, 430), cue("обираємо паузу", 715), pad=6)])
    p2 = ShotView(canvas, [(0, (900, 640, 1700))],
                  [B((4, 589, 120, 675), cue("зажати", 720), pad=6),
                   B((1315, 621, 1652, 756), cue("створюється наш блок", 725))])
    scenes.append(Scene("full", t0, cue("два типи", 735) - 2.6,
                        [(t0, p1), (cue("другий варіант", 720), p2)], label="Додаємо\nпаузу"))

    # 12:15 pause settings
    t0 = cue("два типи", 735) - 2.3
    v = ShotView(pause, [(0, (430, 290, 700))],
                 [B((130, 92, 435, 116), cue("два типи", 735), cue("період часу", 735) - 0.1, pad=8),
                  B((130, 128, 290, 155), cue("період часу", 735), pad=6),
                  B((130, 212, 372, 266), cue("період часу", 735) + 1.4, pad=6),
                  B((130, 168, 245, 195), cue("до часу", 740), pad=6),
                  B((130, 342, 348, 370), cue("продовжити ланцюжок", 755) + 1.2, cue("тут ми обираємо завжди", 760), pad=6),
                  B((130, 382, 242, 410), cue("тут ми обираємо завжди", 760), pad=6),
                  U((160, 418, 736, 432), cue("але я завжди", 775) + 1.0)])
    scenes.append(Scene("half", t0, cue("після того як ми підключили", 785) - 0.3, [(t0, v)]))

    # 13:13 after the pause: the next message
    t0 = cue("після того як ми підключили", 785)
    v = ShotView(canvas, [(0, (1180, 600, 1300))],
                 [B((1315, 621, 1652, 756), t0 + 0.4),
                  B((1630, 620, 1675, 660), cue("або ми беремо", 795), pad=8),
                  B((4, 108, 120, 200), cue("в лівій панелі", 800), pad=6)])
    scenes.append(Scene("full", t0, cue("коли ми задоволені", 815) - 0.3, [(t0, v)], label="Після паузи —\nповідомлення"))

    # 13:40 save and exit
    t0 = cue("коли ми задоволені", 815)
    v = ShotView(save, [(0, (440, 140, 440))],
                 [B((412, 18, 618, 76), cue("зберегти зверху", 820), pad=6),
                  B((572, 18, 618, 76), cue("стрілочку", 825), pad=10),
                  B((292, 155, 612, 200), cue("зберегти та вийти", 825), pad=6)])
    scenes.append(Scene("half", t0, cue("в принципі", 835) - 0.2, [(t0, v)]))

    # 14:02 recap
    t = cue("я вас ввітаю", 840)
    scenes.append(list_card("Ви вже вмієте", [
        (cue("підключати інстаграм", 840), row_text("підключати Instagram до чат-бота")),
        (cue("нові тригери", 845), row_text("створювати й обирати тригери")),
        (cue("нові ланцюжки", 850), row_text("створювати ланцюжки"))],
        t - 0.3, w=760, t_end=cue("ці ключові слова", 855) - 0.2))

    # 14:47 her story → the system
    t = cue("нуль переглядів", 880) - 4.0
    scenes.append(list_card("Мій Instagram раніше", [
        (cue("нуль переглядів", 880), row_text("майже 0 переглядів")),
        (cue("нуль переглядів", 880) + 1.6, row_text("постила хаотично"))],
        t, w=640, t_end=cue("я створила систему", 890) - 0.2))
    t = cue("я створила систему", 890)
    scenes.append(list_card("Моя система", [
        (cue("два рази", 895), hstack([pill("2 рази на день"), row_text("вже 3 місяці", bullet=False)])),
        (cue("тисячу", 905) - 0.4, row_text("+1 000 підписників органічно")),
        (cue("запитів", 910), row_text("купа запитів у дірект")),
        (cue("три тисячі", 915), row_text("і це лише 3 000 підписників", col=INK2))],
        t, w=760, t_end=cue("двох частин", 930) - 0.6))
    t = cue("двох частин", 930)
    scenes.append(list_card("Частина 1 · Claude", [
        (cue("аналізує", 935), chip("аналізує мій контент")),
        (cue("нові ідеї", 940), chip("дає нові ідеї")),
        (cue("монтує мої", 942), pill("монтує мої рілси")),
        (cue("дала", 970), hstack([chip("дала відео"), pill("отримала рілс")], arrow=True))],
        t, w=760, t_end=cue("друга частина", 980) - 0.3, line=84))
    # 16:27 part 2 = the RUTA app: real current app screens in a phone, like her RUTA ad
    A = lambda n: os.path.join(HERE, "app", n + ".jpg")
    t0 = cue("друга частина", 980)
    scenes.append(Scene("half", t0, cue("дарую", 1020) - 0.4, [
        (t0, PhoneView(A("60-app-phone-03-create-menu"), "Частина 2 · застосунок RUTA")),
        (cue("сценарій", 985), PhoneView(A("68-app-phone-10-reel-editor-from-braindump"), "Сценарій рілса", 1)),
        (cue("каруселей", 985), PhoneView(A("77-app-phone-18-carousel-editor-ai-models"), "Карусель з дизайном", 2)),
        (cue("трец", 985), PhoneView(A("60-app-phone-03-create-menu"), "Threads", 3)),
        (cue("сторітели", 990), PhoneView(A("98-app-phone-25-stories-editor"), "Сторіс-сторітелінг", 4)),
        (cue("одного", 995), PhoneView(A("63-app-phone-06-braindump-full"), "1 голосове → 4 типи контенту")),
        (cue("навчається", 1005), PhoneView(A("102-app-phone-28-insights"), "Вчиться на аналітиці"))]))
    t = cue("дарую", 1020)
    scenes.append(list_card("Подарунок", [
        (t + 0.4, pill("14 днів безкоштовно")),
        (cue("запостите", 1032), row_text("5 постів за 14 днів")),
        (cue("один місяць", 1035), hstack([row_text("→", bullet=False), pill("+1 місяць безкоштовно")]))],
        t - 0.3, w=760, t_end=cue("топ", 1040) + 1.2, line=84))
    t = cue("топ", 1040) + 1.8
    scenes.append(list_card("Підписуйтесь", [
        (cue("підпишіться", 1050) + 0.3, hstack([row_text("Instagram", bullet=False, col=INK2), pill("@valeriya.ruta")])),
        (cue("підпишіться", 1050) + 1.2, hstack([row_text("Threads", bullet=False, col=INK2), pill("@valeriya.ruta")])),
        (cue("дірект", 1065) - 0.3, row_text("питання — пишіть у дірект"))],
        t, sub="ПОСИЛАННЯ ПІД УРОКОМ", w=700, t_end=cue("сподіваюся", 1070) - 0.2, line=84))
    # same layout back to back with a short gap: keep the panel up, just change the picture
    merged = [scenes[0]]
    for sc in scenes[1:]:
        a = merged[-1]
        if sc.layout == a.layout == "half" and sc.t0 - a.t1 < 3.0:
            merged[-1] = Scene("half", a.t0, sc.t1, a.parts + sc.parts)
        else:
            merged.append(sc)
    for a, b in zip(merged, merged[1:]):  # full → full back to back: no slide out and in
        if a.layout == b.layout and b.t0 - a.t1 < 0.6:
            a.no_out = b.no_in = True
            b.t0 = a.t1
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
    # --range F0 F1: render frames [F0, F1) only, video only (for parallel chunks; join with concat)
    f0, f1 = 0, None
    if "--range" in sys.argv:
        i = sys.argv.index("--range")
        f0, f1 = int(sys.argv[i + 1]), int(sys.argv[i + 2])
    rng = ["-ss", f"{f0 / FPS:.4f}"] + (["-frames:v", str(f1 - f0)] if f1 else [])
    dec = subprocess.Popen(["ffmpeg", "-v", "error"] + rng[:2] + ["-i", src] + rng[2:] +
                           ["-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE, bufsize=W * H * 3 * 2)
    aud = ["-an"] if f1 else ["-i", src, "-map", "0:v", "-map", "1:a", "-c:a", "copy"]
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                            "-r", str(FPS), "-i", "-"] + aud +
                           ["-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p",
                            "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    n = f0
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
        if f1 and n >= f1:
            break
    enc.stdin.close()
    enc.wait()
    dec.wait()
    print("frames", n - f0)


if __name__ == "__main__":
    main()
