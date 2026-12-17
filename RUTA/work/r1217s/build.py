# -*- coding: utf-8 -*-
"""Batch 1217 no-speech reel (REEL-1217-SILENT), round 3. Pure ffmpeg + PIL/numpy, no hyperframes.

Ruta, Dec 17 20:11: no opening pull-out on this one; with no voice the body must be
way faster (click-click-click, skip anything that was explanation); the results are
benefits, not steps, so they are animated cards popping in, not numbered text.
  - hook: 2 s shocked reaction (20261217_143226 0.55-2.55), static camera (no zoom),
    Snapchat bar «ЧОМУ МЕНІ НІХТО ЦЕ НЕ ПОКАЗАВ??😭» over the reaction only
  - actions: 7 short screen bites at 1.2-2x, each with a short static numbered caption
  - results: 4 screen bites at 1.5x; benefit cards (white, rounded, Apple emoji) pop in
    one by one and stack up, the 5th lands on the last bite and they all hold
  - audio: SFX only (riser at the start, whoosh into the screen, click per action cut,
    mouse on the two real taps, culin when the analysis appears, pop per card), no music
    CUT_RAW=work/inbox-1217 SFX_LIB=/mnt/project-files/sfx-lib python3 work/r1217s/build.py
Writes reel-1217s/renders/REEL-1217-SILENT.mp4 and -PREVIEW-720p.mp4.
"""
import os, sys, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
B17 = os.path.join(ROOT, "work", "b1217")

RAW = os.environ.get("CUT_RAW", os.path.join(ROOT, "work", "inbox-1217"))
SFX = os.environ.get("SFX_LIB", os.path.join(ROOT, "assets", "sfx-lib"))
SCR = os.path.join(os.environ.get("CUT_SCRATCH", "/tmp/cutw"), "r1217s")
OUT = os.path.join(ROOT, "reel-1217s", "renders")
FPS, SR, W, H = 30, 48000, 1080, 1920
REACT, S = "20261217_143226", "20261217_143849"
BAR_TEXT = "ЧОМУ МЕНІ НІХТО ЦЕ НЕ ПОКАЗАВ??"

# (source, src_in, src_out, speed, kind, text, (start scale, end scale, focus x, focus y))
CLIPS = [
    (REACT, 0.55, 2.55, 1.0, "hook", None, None),
    (S, 0.90, 2.60, 1.6, "act", u"1. відкрий акаунт конкурента", (1.10, 1.20, 540, 950)),
    (S, 4.22, 5.60, 1.4, "act", u"2. скопіюй посилання", (1.15, 1.28, 480, 930)),
    (S, 17.02, 19.00, 1.8, "act", u"3. відкрий цей сайт", (1.12, 1.24, 560, 760)),
    (S, 21.20, 22.60, 1.3, "act", u"4. натисни «нік конкурента»", (1.12, 1.24, 560, 990)),
    (S, 47.45, 48.65, 1.2, "act", u"5. встав посилання", (1.12, 1.24, 600, 950)),
    (S, 53.85, 55.05, 1.2, "act", u"6. встав свій нік", (1.12, 1.24, 560, 1000)),
    (S, 56.75, 57.75, 1.0, "act", u"7. натисни «показати»", (1.12, 1.24, 600, 1100)),
    (S, 70.98, 74.38, 1.5, "res", None, (1.10, 1.20, 560, 900)),
    (S, 87.40, 89.45, 1.5, "res", None, (1.08, 1.18, 540, 1060)),
    (S, 102.77, 106.62, 1.5, "res", None, (1.10, 1.24, 600, 860)),
    (S, 110.06, 113.78, 1.5, "res", None, (1.10, 1.24, 600, 820)),
]
# benefit cards: (raw screen time it pops at, Apple emoji file, text)
CARDS = [
    (71.30, "1f4ca", u"повний аналіз конкурента"),
    (87.55, "1f3ac", u"кожен рілс розібраний на формат"),
    (102.95, "270d-fe0f", u"твоя версія кожного рілса"),
    (110.20, "1f3a5", u"поради для зйомки"),
    (111.40, "1f4ac", u"питання з коментарів"),
]
CX, CY = 540, 900
def run(*a):
    subprocess.run(list(a), check=True)


def cut():
    """speed-changed segments on the 1080x1920 plate; returns concat video + timeline."""
    os.makedirs(SCR, exist_ok=True)
    segs, tl, out = [], 0.0, []
    for i, (src, a, b, sp, kind, text, focus) in enumerate(CLIPS):
        n = int(round((b - a) / sp * FPS))
        p = os.path.join(SCR, "seg3_%02d_%s_%.2f_%.2f_%.2f.mp4" % (i, src[-6:], a, b, sp))
        if not os.path.exists(p):
            run("ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", "%.3f" % a, "-t", "%.3f" % (b - a + 0.5),
                "-i", os.path.join(RAW, src + ".mp4"), "-an",
                "-vf", "setpts=(PTS-STARTPTS)/%.4f,scale=1080:1920:flags=lanczos,fps=30" % sp,
                "-frames:v", str(n), "-c:v", "libx264", "-crf", "14", "-preset", "fast", "-pix_fmt", "yuv420p",
                "-r", "30", p + ".tmp.mp4")
            os.replace(p + ".tmp.mp4", p)
        segs.append(p)
        out.append({"src": src, "src_in": a, "src_out": b, "sp": sp, "kind": kind, "text": text, "focus": focus,
                    "tl": round(tl, 4), "dur": n / FPS, "n": n})
        tl += n / FPS
    lst = os.path.join(SCR, "list3.txt")
    open(lst, "w").write("".join("file '%s'\n" % s for s in segs))
    vcat = os.path.join(SCR, "video3.mp4")
    run("ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", vcat)
    return vcat, tl, out


def R(clips, raw):
    """raw screen-file second -> timeline second"""
    for c in clips[1:]:
        if c["src_in"] - 1e-3 <= raw <= c["src_out"] + 1e-3:
            return c["tl"] + (raw - c["src_in"]) / c["sp"]
    raise ValueError(raw)


def cam(s, px, py):
    x = min(0.0, max(W - W * s, CX - s * px))
    y = min(0.0, max(H - H * s, CY - s * py))
    return s, x, y


def p1io(u):  # GSAP power1.inOut
    u = min(1.0, max(0.0, u))
    return 2 * u * u if u < 0.5 else 1 - (-2 * u + 2) ** 2 / 2


def p2o(u):   # GSAP power2.out
    u = min(1.0, max(0.0, u))
    return 1 - (1 - u) ** 3


def lerp(a, b, e):
    return tuple(x + (y - x) * e for x, y in zip(a, b))


def camera(t, clips):
    """(scale, x, y) at timeline second t: hook static (no zoom on this reel), each screen
    bite lands slightly in and pushes smoothly onto what the pointer is on"""
    if t < clips[1]["tl"]:
        return 1.0, 0.0, 0.0
    for c in clips[1:][::-1]:
        if t >= c["tl"] - 1e-6:
            s0, s1, fx, fy = c["focus"]
            u = (t - c["tl"]) / c["dur"]
            return lerp(cam(s0, fx, fy), cam(s1, fx, fy), p1io(u))


def bar_png():
    """Snapchat caption: full-width translucent black strip, white Google Sans 500, Apple 😭."""
    bh, y0 = 92, int(H * 0.70) - 46
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([0, y0, W, y0 + bh], fill=(0, 0, 0, 150))
    font = ImageFont.truetype(os.path.join(ROOT, "assets", "fonts", "GoogleSans-500.ttf"), 44)
    emo = Image.open(os.path.join(ROOT, "work", "b1217", "apple-1f62d.png")).convert("RGBA").resize((54, 54), Image.LANCZOS)
    tw = d.textlength(BAR_TEXT, font=font)
    gap = 10
    x = (W - (tw + gap + emo.width)) / 2
    asc, desc = font.getmetrics()
    d.text((x, y0 + (bh - (asc + desc)) / 2 + 2), BAR_TEXT, font=font, fill=(255, 255, 255, 255))
    im.alpha_composite(emo, (int(x + tw + gap), y0 + (bh - emo.height) // 2))
    return im


STEP_Y = 1530           # text centre: above IG's bottom UI, below the screen content she points at
MAXW = 960
STEP_SIZE = 56


def step_png(text):
    """Static step line: white bold Google Sans, soft dark shadow; one size for every step
    (the largest that keeps the longest step <= 960 px)."""
    size = STEP_SIZE
    path = os.path.join(ROOT, "assets", "fonts", "GoogleSans-700.ttf")
    while True:
        font = ImageFont.truetype(path, size)
        tw = ImageDraw.Draw(Image.new("L", (1, 1))).textlength(text, font=font)
        if tw <= MAXW or size <= 36:
            break
        size -= 2
    asc, desc = font.getmetrics()
    x, y = (W - tw) / 2, STEP_Y - (asc + desc) / 2
    sh = Image.new("L", (W, H), 0)
    ImageDraw.Draw(sh).text((x, y + 3), text, font=font, fill=255, stroke_width=6, stroke_fill=255)
    sh = sh.filter(ImageFilter.GaussianBlur(10))
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    im.putalpha(sh.point(lambda v: int(v * 0.55)))
    ImageDraw.Draw(im).text((x, y), text, font=font, fill=(255, 255, 255, 255))
    return im, x, x + tw, size


CARD_W, CARD_H, CARD_GAP, CARD_Y0 = 860, 100, 14, 1060   # 5 cards: y 1060..1616 (above IG's bottom UI)
POP = 0.32                                                # pop-in length, s


def card_png(emoji, text):
    """white rounded benefit card with soft shadow, Apple emoji left, bold dark text"""
    pad = 30
    im = Image.new("RGBA", (CARD_W + 2 * pad, CARD_H + 2 * pad), (0, 0, 0, 0))
    sh = Image.new("L", im.size, 0)
    ImageDraw.Draw(sh).rounded_rectangle([pad, pad + 8, pad + CARD_W, pad + CARD_H + 8], 30, fill=110)
    im.putalpha(sh.filter(ImageFilter.GaussianBlur(14)))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([pad, pad, pad + CARD_W, pad + CARD_H], 30, fill=(255, 255, 255, 250))
    d.rounded_rectangle([pad + 22, pad + 18, pad + 22 + 64, pad + 18 + 64], 18, fill=(252, 231, 240, 255))
    em = Image.open(os.path.join(B17, emoji + ".png")).convert("RGBA").resize((48, 48), Image.LANCZOS)
    im.alpha_composite(em, (pad + 22 + 8, pad + 18 + 8))
    font = ImageFont.truetype(os.path.join(ROOT, "assets", "fonts", "GoogleSans-700.ttf"), 42)
    asc, desc = font.getmetrics()
    tx = pad + 22 + 64 + 26
    tw = d.textlength(text, font=font)
    assert tx + tw <= pad + CARD_W - 24, text
    d.text((tx, pad + (CARD_H - asc - desc) / 2 + 1), text, font=font, fill=(26, 22, 30, 255))
    return im, pad


def back_out(u, k=1.9):  # GSAP back.out
    u = min(1.0, max(0.0, u)) - 1
    return 1 + (k + 1) * u ** 3 + k * u ** 2


def render_video(vcat, clips, dur):
    """per-frame camera move (crop + resize), bar on the hook, static action captions,
    popping benefit cards; piped through ffmpeg"""
    bar = np.asarray(bar_png(), np.float32)
    ovl, rep = {}, []
    for c in clips:
        if c["kind"] == "act":
            im, x0, x1, sz = step_png(c["text"])
            ovl[c["text"]] = np.asarray(im, np.float32)
            rep.append((c["text"], x0, x1, sz))
    cards = []
    for i, (raw, emo, text) in enumerate(CARDS):
        im, pad = card_png(emo, text)
        cards.append((R(clips, raw), im, pad, CARD_Y0 + i * (CARD_H + CARD_GAP), text))
    t_res = [c for c in clips if c["kind"] == "res"][0]["tl"]
    n = int(round(dur * FPS))
    dec = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-i", vcat, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                           stdout=subprocess.PIPE)
    vout = os.path.join(SCR, "video3_cam.mp4")
    enc = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                            "-s", "%dx%d" % (W, H), "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "15",
                            "-preset", "fast", "-pix_fmt", "yuv420p", vout], stdin=subprocess.PIPE)
    fs = W * H * 3
    for f in range(n):
        buf = dec.stdout.read(fs)
        if len(buf) < fs:
            break
        t = f / FPS
        s, x, y = camera(t, clips)
        img = Image.frombuffer("RGB", (W, H), buf)
        if abs(s - 1) > 1e-4:
            box = (-x / s, -y / s, (W - x) / s, (H - y) / s)
            img = img.transform((W, H), Image.EXTENT, box, Image.BICUBIC)
        if t >= t_res:
            img = img.convert("RGBA")
            for t0, im, pad, cy, _ in cards:
                u = (t - t0) / POP
                if u < 0:
                    continue
                sc = 0.55 + 0.45 * back_out(u)
                al = min(1.0, max(0.0, u / 0.45))
                ci = im if abs(sc - 1) < 1e-3 else im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))),
                                                             Image.BICUBIC)
                if al < 1:
                    ci = ci.copy()
                    ci.putalpha(ci.getchannel("A").point(lambda v: int(v * al)))
                dy = int(24 * (1 - min(1.0, u)))
                img.alpha_composite(ci, (int(CX - ci.width / 2), int(cy + CARD_H / 2 - ci.height / 2 + dy)))
            enc.stdin.write(img.convert("RGB").tobytes())
            continue
        a = np.asarray(img, np.float32)
        c = [c for c in clips if t >= c["tl"] - 1e-6][-1]
        o = bar if c["kind"] == "hook" else ovl[c["text"]]
        al = o[..., 3:4] / 255.0
        a = a * (1 - al) + o[..., :3] * al
        enc.stdin.write(a.clip(0, 255).astype(np.uint8).tobytes())
    enc.stdin.close(); enc.wait(); dec.stdout.close(); dec.wait()
    return vout, rep, cards


def cues(clips, cards):
    t_scr = clips[1]["tl"]
    c = [(t_scr - 1.5, "metallic-riser.wav", 0),       # 1.5 s riser peaks on the cut into the screen
         (t_scr - 0.12, "swish-whoosh.wav", -3)]       # reaction -> screen
    c += [(k["tl"], "click.wav", -4) for k in clips[2:] if k["kind"] == "act"]   # each action cut
    c += [(R(clips, 22.10), "mouse.wav", -2), (R(clips, 57.20), "mouse.wav", -2)]  # the two real taps
    c += [(R(clips, 71.00), "culin.wav", -3)]          # analysis is there (success)
    c += [(t0, "pop.wav", -2) for t0, *_ in cards]     # every benefit card
    return sorted(c)


def mix(dur, cs):
    n = int(round(dur * SR))
    buf = np.zeros(n, np.float32)
    for at, f, g in cs:
        p = os.path.join(SCR, f + ".48k.f32")
        if not os.path.exists(p):
            run("ffmpeg", "-nostdin", "-v", "error", "-y", "-i", os.path.join(SFX, f), "-ac", "1", "-ar", str(SR),
                "-f", "f32le", p)
        x = np.fromfile(p, np.float32) * (10 ** (g / 20))
        i = int(at * SR)
        x = x[: max(0, n - i)]
        buf[i:i + len(x)] += x
    p = os.path.join(SCR, "sfx2.f32")
    buf.tofile(p)
    return p


def main():
    vcat, dur, clips = cut()
    vcam, rep, cards = render_video(vcat, clips, dur)
    cs = cues(clips, cards)
    sfx = mix(dur, cs)
    os.makedirs(OUT, exist_ok=True)
    full = os.path.join(OUT, "REEL-1217-SILENT.mp4")
    run("ffmpeg", "-nostdin", "-v", "error", "-y", "-i", vcam, "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", sfx,
        "-filter_complex", "[1:a]aformat=channel_layouts=stereo,alimiter=limit=0.84[a]",
        "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-r", "30",
        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", "%.3f" % dur,
        "-movflags", "+faststart", full)
    prev = os.path.join(OUT, "REEL-1217-SILENT-PREVIEW-720p.mp4")
    run("ffmpeg", "-nostdin", "-v", "error", "-y", "-i", full, "-vf", "scale=720:1280:flags=lanczos",
        "-c:v", "libx264", "-crf", "24", "-preset", "medium", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", prev)
    with open(os.path.join(HERE, "cut.txt"), "w", encoding="utf-8") as f:
        f.write("REEL-1217-SILENT round 3  %.2f s, %d frames\n\nCLIPS (timeline / src / speed / overlay)\n"
                % (dur, round(dur * FPS)))
        for c in clips:
            f.write("  %6.2f  %s %7.2f-%7.2f  x%.1f  %s\n" % (c["tl"], c["src"][-6:], c["src_in"], c["src_out"], c["sp"],
                    {"hook": "[Snapchat bar] reaction", "res": "[result: cards]"}.get(c["kind"], c["text"])))
        f.write("\nACTION TEXT (x0..x1 px, font size)\n")
        for tx, x0, x1, sz in rep:
            f.write("  %4.0f..%4.0f  %dpx  %s\n" % (x0, x1, sz, tx))
        f.write("\nCARDS (pop at, y)\n")
        for t0, _, _, cy, tx in cards:
            f.write("  %6.2f  y %d  %s\n" % (t0, cy, tx))
        f.write("\nSFX\n")
        for at, fn, g in cs:
            f.write("  %6.2f  %s %+d dB\n" % (at, fn, g))
    print(open(os.path.join(HERE, "cut.txt"), encoding="utf-8").read())


main()
