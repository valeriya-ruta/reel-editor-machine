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

# Rework v2 (Ruta, Dec 22): explanations as designed cards, and no waiting —
# each beat is a short click then straight to the result.
# (clip, in, out, speed, card)  card = index into CARDS starting a new card, None = keep; "click" adds a mouse SFX
SEGS = [
    ("B", 84.0, 90.0, 2.4, 0, False),     # reveal: strand with labelled layers
    ("B", 110.0, 118.0, 3.0, None, False),  # dye particles going in
    ("A", 10.6, 11.0, 1.0, 1, True),      # click in «Готові сцени»
    ("B", 15.5, 17.5, 2.0, None, False),  # фолікул і шкіра
    ("B", 24.0, 26.0, 2.0, None, False),  # уся довжина
    ("B", 54.5, 56.5, 2.0, None, False),  # бази 1-10
    ("B", 64.0, 66.0, 2.0, None, False),  # волосина
    ("A", 11.0, 12.3, 1.6, 2, True),      # healthy strand
    ("A", 13.1, 14.3, 1.0, None, False),  # -> damaged strand
    ("A", 16.85, 17.35, 1.0, 3, True),    # click on the base swatches
    ("B", 31.0, 33.3, 2.0, None, False),  # brown -> lightened
    ("B", 50.8, 53.0, 1.6, None, False),  # roots coloured copper
    ("A", 22.6, 23.0, 1.0, 4, True),      # click «Зелений екран»
    ("A", 24.2, 26.0, 1.0, None, False),  # green background
    ("A", 28.85, 29.3, 1.0, 5, True),     # click 16:9
    ("A", 29.8, 33.0, 1.8, None, False),  # wide, then 4:5
    ("A", 36.2, 36.9, 1.0, 6, True),     # click «Відео MP4»
    ("A", 37.4, 38.9, 1.0, None, False),  # finished video
]
# (badge, title, subtitle); facts taken from the app's own UI labels
CARDS = [
    ("3D", "Студія волосся 3D", "кутикула, кортекс і медула в 3D"),
    ("1", "Готові сцени", "волосина, фолікул,\nуся довжина, бази 1–10"),
    ("2", "Пошкодження", "від здорової до сильно пошкодженої"),
    ("3", "Колір", "натуральна база, освітлення, відтінки"),
    ("4", "Фон", "темний, бежевий, білий,\nзелений екран"),
    ("5", "Формат", "9:16, 4:5, 1:1, 16:9 і фото 4K"),
    ("6", "Рух камери", "оберт, наближення і готове відео MP4"),
]
GRADE = {"A": "eq=saturation=1.08", "B": "eq=brightness=0.04:gamma=1.12:saturation=1.1"}
CARD_Y = 1350  # on the laptop bezel below the screen (Ruta, Dec 22); results stay clear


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


def card_png(path, badge, title, sub):
    """Explanation card (STYLE §5a): blush-white squircle-ish card, one dark-red badge,
    ink title + graphite subtitle, soft two-layer shadow. Drawn at 2x then downsampled."""
    S = 2
    ft = ImageFont.truetype(f"{FONTS}/GoogleSans-700.ttf", 60 * S)
    fs = ImageFont.truetype(f"{FONTS}/GoogleSans-500.ttf", 38 * S)
    fb = ImageFont.truetype(f"{FONTS}/GoogleSans-700.ttf", (50 if len(badge) == 1 else 40) * S)
    d0 = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    CW, PAD, BD = 920 * S, 36 * S, 112 * S
    tx = PAD + BD + 30 * S
    maxw = CW - tx - PAD
    words, sub_lines = sub.split(), [sub]
    if "\n" in sub:  # hand-set break
        sub_lines = sub.split("\n")
    elif d0.textlength(sub, font=fs) > maxw:
        best = None
        for i in range(1, len(words)):
            a, b = " ".join(words[:i]), " ".join(words[i:])
            m = max(d0.textlength(a, font=fs), d0.textlength(b, font=fs))
            if best is None or m < best[0]:
                best = (m, [a, b])
        sub_lines = best[1]
    th, sh_ = 72 * S, 48 * S
    ch = max(PAD * 2 + th + sh_ * len(sub_lines), PAD * 2 + BD)
    x0, y0 = (W * S - CW) // 2, CARD_Y * S
    im = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
    # shadow: tight contact + wide ambient (doubled alphas, over footage)
    shadow = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle((x0, y0 + 24 * S, x0 + CW, y0 + ch + 24 * S), 52 * S, fill=(26, 20, 30, 120))
    shadow = shadow.resize((W // 4, H // 4)).filter(ImageFilter.GaussianBlur(10)).resize(im.size)
    im = Image.alpha_composite(im, shadow)
    # card ground: 115-degree white -> blush gradient, clipped to the rounded shape
    grad = Image.new("RGBA", (CW, ch))
    gp = grad.load()
    for yy in range(0, ch, 2):
        for xx in range(0, CW, 8):
            k = (xx / CW * 0.6 + yy / ch * 0.4)
            c = (255 - int(2 * k), 255 - int(14 * k), 255 - int(11 * k), 255)
            for dx in range(8):
                for dy in range(2):
                    if xx + dx < CW and yy + dy < ch:
                        gp[xx + dx, yy + dy] = c
    mask = Image.new("L", (CW, ch), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, CW - 1, ch - 1), 52 * S, fill=255)
    im.paste(grad, (x0, y0), mask)
    d = ImageDraw.Draw(im)
    # specular rim on the top edge only
    d.rounded_rectangle((x0 + 2, y0 + 2, x0 + CW - 2, y0 + ch - 2), 50 * S, outline=(255, 255, 255, 235), width=3 * S)
    # badge
    by = y0 + (ch - BD) // 2
    d.ellipse((x0 + PAD, by, x0 + PAD + BD, by + BD), fill=(122, 20, 36, 255))
    bb = d.textbbox((0, 0), badge, font=fb)
    d.text((x0 + PAD + (BD - (bb[2] - bb[0])) / 2 - bb[0], by + (BD - (bb[3] - bb[1])) / 2 - bb[1]), badge,
           font=fb, fill=(255, 255, 255, 255))
    # text block, vertically centred
    block = th + sh_ * len(sub_lines)
    ty = y0 + (ch - block) // 2 - 6 * S
    d.text((x0 + tx, ty), title, font=ft, fill=(23, 20, 28, 255))
    for i, ln in enumerate(sub_lines):
        d.text((x0 + tx, ty + th + 4 * S + i * sh_), ln, font=fs, fill=(86, 72, 80, 255))
    im.resize((W, H), Image.LANCZOS).save(path)


# 1) cut + speed each segment to an intermediate
parts, t, cards, clicks = [], 0.0, [], []
hook_d = HOOK_OUT - HOOK_IN if HOOK else 0.0
if HOOK:
    p = f"{OUT}/seg_hook.mp4"
    run(["ffmpeg", "-v", "error", "-y", "-ss", str(HOOK_IN), "-to", str(HOOK_OUT), "-i", HOOK,
         "-vf", f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},format=yuv420p",
         "-an", "-c:v", "libx264", "-crf", "16", "-preset", "fast", p])
    parts.append(p)
    t = hook_d
cut_times = []
for i, (c, a, b, sp, card, click) in enumerate(SEGS):
    src = f"{RAW}/{'a' if c == 'A' else 'b'}.mp4"
    p = f"{OUT}/seg{i}.mp4"
    run(["ffmpeg", "-v", "error", "-y", "-ss", str(a), "-to", str(b), "-i", src,
         "-vf", f"scale={W}:{H},{GRADE[c]},setpts=(PTS-STARTPTS)/{sp},fps={FPS},format=yuv420p",
         "-an", "-c:v", "libx264", "-crf", "16", "-preset", "fast", p])
    parts.append(p)
    if card is not None:
        cards.append([t, None, card])
    if click:
        clicks.append(t + 0.08)
    cut_times.append(t)
    t += (b - a) / sp
TOTAL = t
for k in range(len(cards)):
    cards[k][1] = cards[k + 1][0] if k + 1 < len(cards) else TOTAL
with open(f"{OUT}/list.txt", "w") as fh:
    fh.writelines(f"file '{p}'\n" for p in parts)
run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{OUT}/list.txt",
     "-c", "copy", f"{OUT}/plate.mp4"])

# 2) overlays: hook caption (her words) + one card per beat, rising in on its first frame
ov = []  # (png, start, end, slide)
if HOOK:
    text_png(f"{OUT}/hookcap.png", "я просто в ахуї")
    ov.append((f"{OUT}/hookcap.png", 0.0, hook_d, False))
for a, b, k in cards:
    pth = f"{OUT}/card{k}.png"
    card_png(pth, *CARDS[k])
    ov.append((pth, a, b, True))

# 3) sfx: whoosh into the reveal and into each beat, pop as each card lands, mouse on each click
sfx = [("swish-whoosh.wav", max(hook_d - 0.2, 0), 0.8)]
for a, b, k in cards:
    if k:
        sfx.append(("swish-whoosh.wav", max(a - 0.18, 0), 0.45))
    sfx.append(("pop.wav", a + 0.12, 0.5))
for c in clicks:
    sfx.append(("mouse.wav", c, 0.9))

inputs = ["-i", f"{OUT}/plate.mp4"]
for p, a, b, _ in ov:
    inputs += ["-loop", "1", "-t", f"{TOTAL:.3f}", "-i", p]
for s, at, g in sfx:
    inputs += ["-i", f"{SFX}/{s}"]
if HOOK:  # her voice from the hook clip, with tiny fades at the cut
    inputs += ["-ss", str(HOOK_IN), "-t", f"{hook_d:.3f}", "-i", HOOK]
fc, last = [], "0:v"
for k, (p, a, b, slide) in enumerate(ov):
    fc.append(f"[{k+1}:v]format=rgba,fade=t=in:st={a:.3f}:d=0.18:alpha=1,fade=t=out:st={max(b-0.12,a):.3f}:d=0.12:alpha=1[o{k}]")
    # ease-out rise of 46 px over 0.28 s
    y = f"'if(lt(t,{a+0.28:.3f}),46*pow(1-(t-{a:.3f})/0.28,3),0)'" if slide else "0"
    fc.append(f"[{last}][o{k}]overlay=0:{y}:enable='between(t,{a:.3f},{b:.3f})'[v{k}]")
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
fc.append(f"[sil]{''.join(amix)}amix=inputs={len(amix)+1}:normalize=0:duration=first,alimiter=limit=0.95[aout]")
if os.environ.get("CARDS_ONLY"):
    raise SystemExit(0)
run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(fc),
     "-map", f"[{last}]", "-map", "[aout]", "-t", f"{TOTAL:.3f}",
     "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-r", str(FPS),
     "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", f"{OUT}/REEL-1222.mp4"])
json.dump({"total": TOTAL, "cards": cards, "clicks": clicks, "cuts": cut_times, "sfx": sfx},
          open(f"{OUT}/timeline.json", "w"), ensure_ascii=False, indent=1)
print("TOTAL", round(TOTAL, 2))
