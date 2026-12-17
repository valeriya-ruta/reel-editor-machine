# -*- coding: utf-8 -*-
"""Batch 1217 no-speech reel (REEL-1217-SILENT), round 2. Pure ffmpeg + PIL/numpy, no hyperframes.

Ruta, Dec 17 19:31: same exact body as the hook reels after tightening, Snapchat bar only
over the reaction hook, then a simple static numbered step text at the bottom (no
animation), one step at a time.
  - hook: 2 s shocked reaction (20261217_143226 0.55-2.55), 0.5 s 300%->100% pull-out
    on her face (like the hook reels), Snapchat bar «ЧОМУ МЕНІ НІХТО ЦЕ НЕ ПОКАЗАВ??😭»
  - body: work/b1217/body.py BODY (14 screen clips, 1x) with the same FOCUS pushes
    (power1.inOut), voiceover removed
  - text: STEPS below, white bold, static per clip, bottom
  - audio: SFX only (metallic riser opening + body's whoosh/mouse/culin), no CTA clip, no music
    CUT_RAW=work/inbox-1217 SFX_LIB=/mnt/project-files/sfx-lib python3 work/r1217s/build.py
Writes reel-1217s/renders/REEL-1217-SILENT.mp4 and -PREVIEW-720p.mp4.
"""
import os, sys, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "work", "b1217"))
import body  # noqa: E402  shared tightened body (BODY, FOCUS, SFX_RAW)

RAW = os.environ.get("CUT_RAW", os.path.join(ROOT, "work", "inbox-1217"))
SFX = os.environ.get("SFX_LIB", os.path.join(ROOT, "assets", "sfx-lib"))
SCR = os.path.join(os.environ.get("CUT_SCRATCH", "/tmp/cutw"), "r1217s")
OUT = os.path.join(ROOT, "reel-1217s", "renders")
FPS, SR, W, H = 30, 48000, 1080, 1920
REACT = "20261217_143226"
HOOK = (REACT, 0.55, 2.55, 1, "reaction: eyes wide -> hand over mouth -> mouth open")
CLIPS = [HOOK] + list(body.BODY)
BAR_TEXT = "ЧОМУ МЕНІ НІХТО ЦЕ НЕ ПОКАЗАВ??"

# body clip src_in -> step text (from what her voiceover says in that clip)
STEPS = {
    0.78: u"1. відкрий акаунт конкурента",
    4.22: u"2. скопіюй посилання",
    17.02: u"3. відкрий цей сайт",
    20.72: u"4. натисни «нік конкурента»",
    34.06: u"5. встав посилання конкурента",
    50.18: u"6. сюди — нік клієнтки",
    56.70: u"7. натисни сюди",
    70.98: u"8. отримай повний аналіз",
    76.85: u"8. отримай повний аналіз",
    80.80: u"8. отримай повний аналіз",
    87.40: u"9. кожен рілс розібрано на формат",
    97.40: u"9. кожен рілс розібрано на формат",
    102.77: u"10. напиши свою версію",
    110.06: u"11. + поради для зйомки",
}
FACE = (650, 800)        # hook pull-out focus, same as the hook reels
CX, CY = 540, 900


def run(*a):
    subprocess.run(list(a), check=True)


def cut():
    """1x segments, no rescale beyond the 1080x1920 plate; returns concat video + timeline."""
    os.makedirs(SCR, exist_ok=True)
    segs, tl, out = [], 0.0, []
    for i, (src, a, b, sp, what) in enumerate(CLIPS):
        n = int(round((b - a) * FPS))
        p = os.path.join(SCR, "seg2_%02d_%s_%.2f_%.2f.mp4" % (i, src[-6:], a, b))
        if not os.path.exists(p):
            run("ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", "%.3f" % a, "-t", "%.3f" % (b - a + 0.5),
                "-i", os.path.join(RAW, src + ".mp4"), "-an", "-vf", "scale=1080:1920:flags=lanczos,fps=30",
                "-frames:v", str(n), "-c:v", "libx264", "-crf", "14", "-preset", "fast", "-pix_fmt", "yuv420p",
                "-r", "30", p + ".tmp.mp4")
            os.replace(p + ".tmp.mp4", p)
        segs.append(p)
        out.append({"src": src, "src_in": a, "src_out": b, "tl": round(tl, 4), "dur": n / FPS, "n": n, "what": what})
        tl += n / FPS
    lst = os.path.join(SCR, "list2.txt")
    open(lst, "w").write("".join("file '%s'\n" % s for s in segs))
    vcat = os.path.join(SCR, "video2.mp4")
    run("ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", vcat)
    return vcat, tl, out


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
    """(scale, x, y) at timeline second t — same moves as the hook reels' GSAP timeline"""
    c = clips[0]
    if t < clips[1]["tl"]:                       # reaction hook: pull-out 3.0 -> 1.0, then slow drift
        if t < 0.5:
            return lerp(cam(3.0, *FACE), cam(1.0, *FACE), p2o(t / 0.5))
        return lerp(cam(1.0, *FACE), cam(1.04, *FACE), (t - 0.5) / (c["dur"] - 0.5))
    for c in clips[1:][::-1]:
        if t >= c["tl"] - 1e-6:
            s0, s1, fx, fy = body.FOCUS[c["src_in"]]
            u = (t - c["tl"] - 0.02) / (c["dur"] - 0.05)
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


def render_video(vcat, clips, dur):
    """per-frame camera move (crop + resize) and static overlays; piped through ffmpeg"""
    bar = np.asarray(bar_png(), np.float32)
    ovl, rep = {}, []
    for c in clips[1:]:
        tx = STEPS[c["src_in"]]
        if tx not in ovl:
            im, x0, x1, sz = step_png(tx)
            ovl[tx] = np.asarray(im, np.float32)
            rep.append((tx, x0, x1, sz))
    n = int(round(dur * FPS))
    dec = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-i", vcat, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                           stdout=subprocess.PIPE)
    vout = os.path.join(SCR, "video2_cam.mp4")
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
        a = np.asarray(img, np.float32)
        if t < clips[1]["tl"]:
            o = bar
        else:
            c = [c for c in clips[1:] if t >= c["tl"] - 1e-6][-1]
            o = ovl[STEPS[c["src_in"]]]
        al = o[..., 3:4] / 255.0
        a = a * (1 - al) + o[..., :3] * al
        enc.stdin.write(a.clip(0, 255).astype(np.uint8).tobytes())
    enc.stdin.close(); enc.wait(); dec.stdout.close(); dec.wait()
    return vout, rep


def cues(clips):
    def R(raw):
        for c in clips[1:]:
            if c["src_in"] - 1e-3 <= raw <= c["src_out"] + 1e-3:
                return c["tl"] + raw - c["src_in"]
        raise ValueError(raw)
    t_scr = clips[1]["tl"]
    c = [(0.50, "metallic-riser.wav", 0),          # riser peaks on the cut into the screen
         (t_scr - 0.12, "swish-whoosh.wav", -3)]   # reaction -> screen (as in the hook reels)
    c += [(R(r), "mouse.wav", -2) for r in body.SFX_RAW["mouse"]]   # «нік конкурента», «натискай сюди»
    c += [(R(body.SFX_RAW["culin"][0]), "culin.wav", -2)]           # analysis ready (success)
    return c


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
    vcam, rep = render_video(vcat, clips, dur)
    cs = cues(clips)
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
        f.write("REEL-1217-SILENT round 2  %.2f s, %d frames\n\nCLIPS (timeline / src / step text)\n"
                % (dur, round(dur * FPS)))
        for c in clips:
            f.write("  %6.2f  %s %7.2f-%7.2f  %s\n" % (c["tl"], c["src"][-6:], c["src_in"], c["src_out"],
                                                    STEPS.get(c["src_in"], "[Snapchat bar] " + c["what"])
                                                    if c["src"] != REACT else "[Snapchat bar] " + c["what"]))
        f.write("\nSTEP TEXT (x0..x1 px, font size)\n")
        for tx, x0, x1, sz in rep:
            f.write("  %4.0f..%4.0f  %dpx  %s\n" % (x0, x1, sz, tx))
        f.write("\nSFX\n")
        for at, fn, g in cs:
            f.write("  %6.2f  %s %+d dB\n" % (at, fn, g))
    print(open(os.path.join(HERE, "cut.txt"), encoding="utf-8").read())


main()
