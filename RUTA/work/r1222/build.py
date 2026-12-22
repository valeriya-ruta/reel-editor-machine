"""Reel 1222 «Студія волосся 3D»: studio reveal (end of the long clip) + settings clicks.

Raw clips (Drive folder 1OlsTGi9HKdvc3t0pkSpf-vUK0FHuEL0A), both silent laptop recordings:
  A = 20261222_144657 (39 s, clicking the settings panels)
  B = 20261222_144434 (128 s, 3D model views; the reveal comes from its last part)
Optional HOOK clip («я просто в ахуї») is prepended when HOOK= env points at it;
without it the line goes on screen as a title over the reveal.

Usage: RAW=/tmp/r1222/raw FONTS=/tmp/r1222/fonts OUT=/tmp/r1222/out python3 build.py
No music (Ruta adds audio in IG); SFX from RUTA/assets/sfx-lib or /mnt/project-files/sfx-lib.
"""
import os, subprocess, json
from PIL import Image, ImageDraw, ImageFont, ImageFilter

RAW = os.environ.get("RAW", "/tmp/r1222/raw")
FONTS = os.environ.get("FONTS", "/tmp/r1222/fonts")
OUT = os.environ.get("OUT", "/tmp/r1222/out")
SFX = os.environ.get("SFX", "/mnt/project-files/sfx-lib")
HOOK = os.environ.get("HOOK")  # path to the «я просто в ахуї» clip, or unset
HOOK_IN, HOOK_OUT = [float(x) for x in os.environ.get("HOOK_RANGE", "0,2.5").split(",")]
os.makedirs(OUT, exist_ok=True)
W, H, FPS = 1080, 1920, 30

# (clip, in, out, speed, caption)  caption None = keep previous
SEGS = [
    ("B", 84.0, 89.0, 2.0, "це студія волосся в 3D"),
    ("B", 99.0, 105.0, 2.0, None),
    ("B", 110.0, 119.0, 2.25, "видно, як барвник заходить у волосину"),
    ("A", 8.0, 11.0, 1.3, "готові сцени в один клік"),
    ("A", 11.0, 14.5, 1.3, "від здорової до сильно пошкодженої"),
    ("A", 16.0, 18.5, 1.25, "кольори, тон, меланін"),
    ("A", 20.5, 25.5, 1.4, "фон: темний, бежевий, зелений екран"),
    ("A", 27.5, 31.5, 1.6, "будь-який формат: 9:16, 4:5, 1:1"),
    ("A", 32.0, 38.9, 1.6, "рух камери і готове відео"),
]
GRADE = {"A": "eq=saturation=1.08", "B": "eq=brightness=0.04:gamma=1.12:saturation=1.1"}


def run(cmd):
    subprocess.run(cmd, check=True)


def text_png(path, text, size=66, y=1430, maxw=920):
    """White bold caption with soft shadow; wraps to 2 lines if wider than maxw."""
    f = ImageFont.truetype(f"{FONTS}/GoogleSans-700.ttf", size)
    d0 = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    words, lines = text.split(), []
    if d0.textlength(text, font=f) <= maxw:
        lines = [text]
    else:  # most balanced 2-line split
        best = None
        for i in range(1, len(words)):
            a, b = " ".join(words[:i]), " ".join(words[i:])
            m = max(d0.textlength(a, font=f), d0.textlength(b, font=f))
            if best is None or m < best[0]:
                best = (m, [a, b])
        lines = best[1]
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    lh = int(size * 1.18)
    for i, ln in enumerate(lines):
        tw = d0.textlength(ln, font=f)
        x, yy = (W - tw) / 2, y + i * lh
        ImageDraw.Draw(sh).text((x, yy + 4), ln, font=f, fill=(0, 0, 0, 200))
        ImageDraw.Draw(im).text((x, yy), ln, font=f, fill=(255, 255, 255, 255))
    sh = sh.filter(ImageFilter.GaussianBlur(7))
    Image.alpha_composite(sh, im).save(path)


def title_png(path, lines, size=150, top=150):
    """Cover-style title: big bold white sans, tight spacing, top band, centered."""
    f = ImageFont.truetype(f"{FONTS}/GoogleSans-700.ttf", size)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    y = top
    for ln in lines:
        x0, y0, x1, y1 = d.textbbox((0, 0), ln, font=f)
        x = (W - (x1 - x0)) / 2 - x0
        ImageDraw.Draw(sh).text((x, y + 6), ln, font=f, fill=(0, 0, 0, 170))
        d.text((x, y), ln, font=f, fill=(255, 255, 255, 255))
        y += int(size * 0.98)
    sh = sh.filter(ImageFilter.GaussianBlur(14))
    Image.alpha_composite(sh, im).save(path)


# 1) cut + speed each segment to an intermediate
parts, t, caps, cuts = [], 0.0, [], []
if HOOK:
    p = f"{OUT}/seg_hook.mp4"
    run(["ffmpeg", "-v", "error", "-y", "-ss", str(HOOK_IN), "-to", str(HOOK_OUT), "-i", HOOK,
         "-vf", f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},format=yuv420p",
         "-an", "-c:v", "libx264", "-crf", "16", "-preset", "fast", p])
    parts.append(p)
    caps.append([0.0, None, "я просто в ахуї"])  # her own words, as said
    t += HOOK_OUT - HOOK_IN
    cuts.append(t)
for i, (c, a, b, sp, cap) in enumerate(SEGS):
    src = f"{RAW}/{'a' if c == 'A' else 'b'}.mp4"
    p = f"{OUT}/seg{i}.mp4"
    run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-to", str(b), "-i", src,
         "-vf", f"scale={W}:{H},{GRADE[c]},setpts=(PTS-STARTPTS)/{sp},fps={FPS},format=yuv420p",
         "-an", "-c:v", "libx264", "-crf", "16", "-preset", "fast", p])
    d = (b - a) / sp
    if cap:
        caps.append([t, None, cap])
    t += d
    cuts.append(t)
TOTAL = t
for k in range(len(caps)):
    caps[k][1] = caps[k + 1][0] if k + 1 < len(caps) else TOTAL
parts += [f"{OUT}/seg{i}.mp4" for i in range(len(SEGS))]
with open(f"{OUT}/list.txt", "w") as fh:
    fh.writelines(f"file '{p}'\n" for p in parts)
run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{OUT}/list.txt",
     "-c", "copy", f"{OUT}/plate.mp4"])

# 2) overlays
ov = []
for k, (a, b, cap) in enumerate(caps):
    pth = f"{OUT}/cap{k}.png"
    text_png(pth, cap)
    ov.append((pth, a, b))
if not HOOK:
    title_png(f"{OUT}/title.png", ["я просто", "в ахуї"])
    ov.insert(0, (f"{OUT}/title.png", 0.0, 2.6))
    # the first caption waits until the title is gone
    ov[1] = (ov[1][0], 2.6, ov[1][2])

# 3) sfx: riser into the start, whoosh on the reveal->clicks cut, mouse clicks on each click caption
rev_end = (HOOK_OUT - HOOK_IN if HOOK else 0) + sum((b - a) / sp for c, a, b, sp, _ in SEGS if c == "B")
hook_d = HOOK_OUT - HOOK_IN if HOOK else 0
sfx = [("swish-whoosh.wav", max(hook_d - 0.2, 0), 0.9)]
sfx.append(("swish-whoosh.wav", max(rev_end - 0.25, 0), 0.8))
for a, b, cap in caps:
    if a >= rev_end - 0.01:
        sfx.append(("mouse.wav", a + 0.05, 0.9))

inputs = ["-i", f"{OUT}/plate.mp4"]
for p, a, b in ov:
    inputs += ["-loop", "1", "-t", f"{TOTAL:.3f}", "-i", p]
for s, at, g in sfx:
    inputs += ["-i", f"{SFX}/{s}"]
if HOOK:  # her voice from the hook clip, with tiny fades at the cut
    inputs += ["-ss", str(HOOK_IN), "-t", f"{hook_d:.3f}", "-i", HOOK]
fc, last = [], "0:v"
for k, (p, a, b) in enumerate(ov):
    fc.append(f"[{k+1}:v]format=rgba,fade=t=in:st={a:.3f}:d=0.12:alpha=1,fade=t=out:st={max(b-0.1,a):.3f}:d=0.1:alpha=1[o{k}]")
    fc.append(f"[{last}][o{k}]overlay=0:0:enable='between(t,{a:.3f},{b:.3f})'[v{k}]")
    last = f"v{k}"
n0 = 1 + len(ov)
amix = []
for j, (s, at, g) in enumerate(sfx):
    ms = int(at * 1000)
    fc.append(f"[{n0+j}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={g},adelay={ms}|{ms}[s{j}]")
    amix.append(f"[s{j}]")
if HOOK:
    nh = n0 + len(sfx)
    fc.append(f"[{nh}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume=7dB,afade=t=in:d=0.03,"
              f"afade=t=out:st={hook_d-0.08:.3f}:d=0.08[hv]")
    amix.append("[hv]")
fc.append(f"anullsrc=r=48000:cl=stereo,atrim=0:{TOTAL:.3f}[sil]")
fc.append(f"[sil]{''.join(amix)}amix=inputs={len(amix)+1}:normalize=0:duration=first[aout]")
run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(fc),
     "-map", f"[{last}]", "-map", "[aout]", "-t", f"{TOTAL:.3f}",
     "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-r", str(FPS),
     "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", f"{OUT}/REEL-1222.mp4"])
json.dump({"total": TOTAL, "caps": caps, "overlays": ov, "sfx": sfx}, open(f"{OUT}/timeline.json", "w"),
          ensure_ascii=False, indent=1)
print("TOTAL", round(TOTAL, 2))
