# -*- coding: utf-8 -*-
"""Batch 1217 no-speech reel (REEL-1217-SILENT). Pure ffmpeg + PIL, no hyperframes:
2 s shocked reaction (20261217_143226) -> screen tutorial (20261217_143849) with dead air
cut and her voiceover removed. Snapchat-style bar «ЧОМУ МЕНІ НІХТО ЦЕ НЕ ПОКАЗАВ??😭»
(Apple emoji) over the whole reel. Audio = SFX only (sfx-lib), metallic riser opening.
No «аналіз» end clip (Ruta 12-17).
    CUT_RAW=work/inbox-1217 SFX_LIB=/mnt/project-files/sfx-lib python3 work/r1217s/build.py
Writes reel-1217s/renders/REEL-1217-SILENT.mp4 and -PREVIEW-720p.mp4.
"""
import os, subprocess, json
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
RAW = os.environ.get("CUT_RAW", os.path.join(ROOT, "work", "inbox-1217"))
SFX = os.environ.get("SFX_LIB", os.path.join(ROOT, "assets", "sfx-lib"))
SCR = os.path.join(os.environ.get("CUT_SCRATCH", "/tmp/cutw"), "r1217s")
OUT = os.path.join(ROOT, "reel-1217s", "renders")
FPS, SR = 30, 48000
REACT = os.path.join(RAW, "20261217_143226.mp4")
SCREEN = os.path.join(RAW, "20261217_143849.mp4")

# (file, src_in, src_out, speed, what). Raw-file seconds.
CLIPS = [
    (REACT, 0.55, 2.55, 1.0, "reaction: eyes wide -> hand over mouth -> mouth open"),
    (SCREEN, 0.00, 2.60, 1.0, "competitor's IG profile, pointer taps it"),
    (SCREEN, 4.30, 6.30, 1.0, "pointer on the URL bar (copy link)"),
    (SCREEN, 9.50, 10.50, 1.0, "new tab"),
    (SCREEN, 12.40, 14.20, 1.0, "typing the site URL"),
    (SCREEN, 16.60, 19.40, 1.0, "RUTA competitor-analysis page (URL visible)"),
    (SCREEN, 20.60, 23.30, 1.0, "pointer on «Ввести конкурента»"),
    (SCREEN, 27.00, 28.20, 1.0, "the form opens"),
    (SCREEN, 31.10, 33.60, 1.0, "pointer: paste competitor link here"),
    (SCREEN, 47.00, 50.00, 1.0, "competitor link pasted, pointer at «А твій?»"),
    (SCREEN, 53.80, 55.00, 1.0, "own link filled"),
    (SCREEN, 56.40, 58.40, 1.0, "pointer taps «Показати топ рілси»"),
    (SCREEN, 60.00, 70.00, 4.0, "loading 8% -> 62%, 4x"),
    (SCREEN, 70.00, 75.00, 1.0, "full analysis, pointer"),
    (SCREEN, 85.00, 89.60, 1.0, "best reels grid"),
    (SCREEN, 96.40, 99.40, 1.0, "one reel broken down into its format"),
    (SCREEN, 101.80, 106.00, 1.0, "pointer taps «Написати мою версію»"),
    (SCREEN, 110.30, 113.80, 1.0, "tips for filming + comment questions"),
]
BAR_TEXT = "ЧОМУ МЕНІ НІХТО ЦЕ НЕ ПОКАЗАВ??"


def run(*a):
    subprocess.run(list(a), check=True)


def cut():
    os.makedirs(SCR, exist_ok=True)
    segs, tl, starts = [], 0.0, []
    for i, (src, a, b, sp, what) in enumerate(CLIPS):
        n = int(round((b - a) / sp * FPS))
        p = os.path.join(SCR, "seg_%02d_%.2f_%.2f_%g.mp4" % (i, a, b, sp))
        if not os.path.exists(p):
            vf = "setpts=PTS/%g," % sp if sp != 1 else ""
            vf += "scale=1080:1920:flags=lanczos,fps=30"
            run("ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", "%.3f" % a, "-t", "%.3f" % (b - a + 0.5), "-i", src,
                "-an", "-vf", vf, "-frames:v", str(n), "-c:v", "libx264", "-crf", "15", "-preset", "fast",
                "-pix_fmt", "yuv420p", "-r", "30", p + ".tmp.mp4")
            os.replace(p + ".tmp.mp4", p)
        segs.append(p)
        starts.append((round(tl, 3), what))
        tl += n / FPS
    lst = os.path.join(SCR, "list.txt")
    open(lst, "w").write("".join("file '%s'\n" % s for s in segs))
    vcat = os.path.join(SCR, "video.mp4")
    run("ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", vcat)
    return vcat, tl, starts


def bar_png():
    """Snapchat caption: full-width translucent black strip, white Google Sans 500, Apple 😭."""
    W, H = 1080, 1920
    bh, y0 = 92, int(H * 0.70) - 46
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([0, y0, W, y0 + bh], fill=(0, 0, 0, 150))
    font = ImageFont.truetype(os.path.join(ROOT, "assets", "fonts", "GoogleSans-500.ttf"), 44)
    emo = Image.open(os.path.join(ROOT, "work", "b1217", "apple-1f62d.png")).convert("RGBA").resize((54, 54), Image.LANCZOS)
    tw = d.textlength(BAR_TEXT, font=font)
    gap = 10
    total = tw + gap + emo.width
    x = (W - total) / 2
    asc, desc = font.getmetrics()
    ty = y0 + (bh - (asc + desc)) / 2 + 2
    d.text((x, ty), BAR_TEXT, font=font, fill=(255, 255, 255, 255))
    im.alpha_composite(emo, (int(x + tw + gap), y0 + (bh - emo.height) // 2))
    p = os.path.join(SCR, "bar.png")
    im.save(p)
    return p, x, x + total


# SFX cues (timeline seconds, file, gain dB). Timeline starts: see cut.txt.
def cues(starts):
    t = [s for s, _ in starts]
    c = [(0.50, "metallic-riser.wav", 0)]          # riser peaks on the cut into the screen (t=2.0)
    c += [(t[1] + 0.0, "swish-whoosh.wav", -3)]     # reaction -> screen
    c += [(t[1] + 1.1, "click.wav", -2)]            # pointer tap on the profile
    c += [(t[2] + 0.9, "mouse.wav", -2)]            # copy link
    c += [(t[3] + 0.0, "swish-whoosh.wav", -6)]     # new tab
    c += [(t[4] + 0.1, "typing-keyboard.wav", -6)]  # URL typed
    c += [(t[5] + 0.0, "pop.wav", -3)]              # site appears
    c += [(t[6] + 1.0, "click.wav", -2)]            # «Ввести конкурента»
    c += [(t[7] + 0.0, "camera.wav", -4)]           # form appears
    c += [(t[8] + 0.6, "click.wav", -2)]            # «сюди»
    c += [(t[9] + 0.0, "typing-keyboard.wav", -6)]  # link pasted
    c += [(t[10] + 0.0, "pop.wav", -3)]             # own link filled
    c += [(t[11] + 1.0, "mouse.wav", 0)]            # «Показати топ рілси»
    c += [(t[12] + 0.0, "glitch.wav", -10)]         # loading fast-forward
    c += [(t[13] + 0.0, "culin.wav", -2)]           # analysis done = success
    c += [(t[14] + 0.0, "swish-whoosh.wav", -5)]    # reels grid
    c += [(t[15] + 0.0, "pop.wav", -3)]             # one reel's breakdown
    c += [(t[16] + 1.2, "click.wav", -2)]           # «Написати мою версію»
    c += [(t[17] + 0.0, "camera.wav", -4)]          # tips + comments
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
        if i >= n:
            continue
        x = x[: n - i]
        buf[i:i + len(x)] += x
    p = os.path.join(SCR, "sfx.f32")
    buf.tofile(p)
    return p


def main():
    vcat, dur, starts = cut()
    bar, bx0, bx1 = bar_png()
    cs = cues(starts)
    sfx = mix(dur, cs)
    os.makedirs(OUT, exist_ok=True)
    full = os.path.join(OUT, "REEL-1217-SILENT.mp4")
    run("ffmpeg", "-nostdin", "-v", "error", "-y", "-i", vcat, "-loop", "1", "-i", bar,
        "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", sfx,
        "-filter_complex", "[0:v][1:v]overlay=0:0:shortest=1,format=yuv420p[v];[2:a]aformat=channel_layouts=stereo,alimiter=limit=0.84[a]",
        "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-r", "30",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", "%.3f" % dur, "-movflags", "+faststart", full)
    prev = os.path.join(OUT, "REEL-1217-SILENT-PREVIEW-720p.mp4")
    run("ffmpeg", "-nostdin", "-v", "error", "-y", "-i", full, "-vf", "scale=720:1280:flags=lanczos",
        "-c:v", "libx264", "-crf", "24", "-preset", "medium", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", prev)
    with open(os.path.join(HERE, "cut.txt"), "w", encoding="utf-8") as f:
        f.write("REEL-1217-SILENT  %.2f s, %d frames, bar text x %.0f..%.0f\n\nCLIPS (timeline / what)\n" %
                (dur, round(dur * FPS), bx0, bx1))
        for (s, w), c in zip(starts, CLIPS):
            f.write("  %6.2f  src %7.2f-%7.2f x%g  %s\n" % (s, c[1], c[2], c[3], w))
        f.write("\nSFX\n")
        for at, fn, g in cs:
            f.write("  %6.2f  %s %+d dB\n" % (at, fn, g))
    print(open(os.path.join(HERE, "cut.txt")).read())


main()
