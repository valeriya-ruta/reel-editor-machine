# -*- coding: utf-8 -*-
"""Light edit of a raw take: keep the good spans, one-word captions, a few memes.

For when she asks for "just cut it down + subtitles + maybe a meme, barely any
animation" on raw phone takes (2026-11-30, reels 73-75). No hyperframes, no
matte: ffmpeg + PIL only, so a 1-minute reel renders in a couple of minutes.

    python3 tools/quickcut.py work/r73/edit.json reel-73/renders/REEL-73.mp4

edit.json:
  {"source": "<raw mp4>", "words": "work/r73/words.json",
   "keep": [[s, e], ...],              # source seconds, in order
   "fix": {"asr word": "SCRIPT WORD"}, # spelling, single- or multi-word keys
   "drop_words": [12.34, ...],         # source start times of words to hide
   "memes": [{"num": "42", "at": 31.2, "dur": 1.2, "slot": "c"}],  # at = source s
   "punch": [[s, e], ...]}             # source spans shown at 1.12x (the only "animation")

Captions are STYLE.md §2b: one word at a time, UPPERCASE, Product Sans Black
90 px, flat white, centred on y=1472, on the dark underlay plaque.
"""
import json, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CAPS = os.path.join(ROOT, "assets", "captions")
FONT = ImageFont.truetype(os.path.join(CAPS, "ProductSans-Black.woff"), 90)
PLAQUE = os.path.join(CAPS, "underlay.png")
CY, MAXW, TRACK = 1472, 1000, -0.015
FPS = 30
SLOTS = {"c": (180, 330, 720, 900, -2.5), "l": (100, 400, 400, 500, -4.0), "r": (500, 560, 400, 500, 3.0)}

cfg = json.load(open(sys.argv[1], encoding="utf-8"))
out = sys.argv[2]
os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
tmp = tempfile.mkdtemp(prefix="quickcut-")
keep = cfg["keep"]
if not cfg.get("snap", True):
    keep = [k[:2] for k in keep]

# ---- words -> output timeline -------------------------------------------
W = []
for w in json.load(open(cfg["words"], encoding="utf-8"))["words"]:
    t = w["w"].strip().lstrip("-")
    if not t:
        continue
    if W and t[:1] in "'’%":
        W[-1]["w"] += t; W[-1]["e"] = w["e"]; continue
    W.append({"w": t, "s": w["s"], "e": w["e"]})
for k, v in sorted(cfg.get("fix", {}).items(), key=lambda kv: -len(kv[0].split())):
    ks = k.split(); n = len(ks); i = 0; R = []
    while i < len(W):
        if [x["w"] for x in W[i:i + n]] == ks:
            R.append({"w": v, "s": W[i]["s"], "e": W[i + n - 1]["e"]}); i += n
        else:
            R.append(W[i]); i += 1
    W = R
# snap every keep boundary to the quietest 30 ms between the neighbouring words
# (whisper's word ends run early or late by up to ~0.3 s; a cut on a word clips it)
if cfg.get("snap", True):
    import numpy as np
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", cfg["source"], "-f", "s16le", "-ac", "1", "-ar", "16000", "-"],
                         capture_output=True, check=True).stdout
    A = np.frombuffer(pcm, np.int16).astype(np.float32)
    def rms(t):
        i = int(t * 16000); seg = A[max(0, i - 240):i + 240]
        return float(np.sqrt((seg ** 2).mean())) if len(seg) else 0.0
    def quiet(a, b):
        if b - a < 0.03: return (a + b) / 2
        ts = [a + k * 0.01 for k in range(int((b - a) / 0.01) + 1)]
        return min(ts, key=rms)
    starts = sorted(w["s"] for w in W)
    K = []
    for kp in keep:
        s0, e0 = kp[0], kp[1]
        if len(kp) > 2:                  # [s, e, "x"]: hand-set, don't snap
            K.append([s0, e0]); continue
        inside = [w for w in W if s0 <= (w["s"] + w["e"]) / 2 <= e0]
        fs, lw = inside[0], inside[-1]
        prev = max([w["e"] for w in W if w["s"] < fs["s"]] or [0.0])
        nxt = min([x for x in starts if x > lw["s"]] or [lw["e"] + 0.5])
        a = quiet(max(prev - 0.1, fs["s"] - 0.35), fs["s"]) if fs["s"] - prev > 0.04 else fs["s"] - 0.02
        b = quiet(lw["s"] + 0.6 * (lw["e"] - lw["s"]), max(lw["s"] + 0.65 * (lw["e"] - lw["s"]), min(nxt - 0.01, lw["e"] + 0.45)))
        K.append([round(max(0.0, a - 0.03), 3), round(b + 0.03, 3)])
        print("SNAP %.2f-%.2f -> %.2f-%.2f" % (s0, e0, K[-1][0], K[-1][1]))
    keep = K
drop = set(round(x, 2) for x in cfg.get("drop_words", []))


def tmap(t):
    """source time -> output time, or None if t is cut out."""
    acc = 0.0
    for s, e in keep:
        if s <= t <= e:
            return acc + t - s
        acc += e - s
    return None


DUR = sum(e - s for s, e in keep)
NF = int(round(DUR * FPS))
DUR = NF / FPS
cap = []
for w in W:
    mid = (w["s"] + w["e"]) / 2
    if round(w["s"], 2) in drop or tmap(mid) is None:
        continue
    seg = next((s, e) for s, e in keep if s <= mid <= e)
    s = tmap(max(w["s"], seg[0])); e = tmap(min(w["e"], seg[1]))
    cap.append([w["w"].upper(), s, e])
for i in range(len(cap)):              # hold a word until the next, clamp the superimpose
    nxt = cap[i + 1][1] if i + 1 < len(cap) else DUR
    cap[i][2] = max(cap[i][2], min(cap[i][2] + 0.4, nxt - 0.085)) if nxt - cap[i][2] > 0.085 else nxt - 0.085


def word_png(txt, p):
    sz = 90
    f = FONT
    wid = lambda f, sz: sum(f.getlength(c) + TRACK * sz for c in txt) - TRACK * sz
    while wid(f, sz) > MAXW and sz > 50:
        sz -= 4; f = ImageFont.truetype(os.path.join(CAPS, "ProductSans-Black.woff"), sz)
    im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x = 540 - wid(f, sz) / 2
    for g in txt:
        d.text((x, CY), g, font=f, fill=(255, 255, 255, 255), anchor="lm"); x += f.getlength(g) + TRACK * sz
    im.save(p)


blank = os.path.join(tmp, "blank.png"); Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)).save(blank)


def ffconcat(events, name):
    """events: [(png, start, end)] non-overlapping, output seconds -> one overlay stream."""
    L = ["ffconcat version 1.0"]; t = 0.0
    for p, s, e in sorted(events, key=lambda x: x[1]):
        s = round(s * FPS) / FPS; e = round(e * FPS) / FPS
        if s > t:
            L += ["file '%s'" % blank, "duration %.4f" % (s - t)]
        if e > max(s, t):
            L += ["file '%s'" % p, "duration %.4f" % (e - max(s, t))]; t = e
    if t < DUR:
        L += ["file '%s'" % blank, "duration %.4f" % (DUR - t)]
    L += ["file '%s'" % blank]
    path = os.path.join(tmp, name + ".txt"); open(path, "w").write("\n".join(L) + "\n")
    return path


ev = []
for k, (t, s, e) in enumerate(cap):
    p = os.path.join(tmp, "w%04d.png" % k); word_png(t, p); ev.append((p, s, e))
    print("%6.2f-%6.2f  %s" % (s, e, t))
caps_list = ffconcat(ev, "caps")

# ---- memes: a quick pop in (3 frames scale-up), hold, quick out ----------
mev = []
for j, m in enumerate(cfg.get("memes", [])):
    import glob
    src = [f for f in glob.glob(os.path.join(ROOT, "assets", "memes", "%s-*.*" % m["num"])) if not f.endswith(".md")][0]
    x, y, bw, bh, tilt = SLOTS[m.get("slot", "c")]
    t0 = tmap(m["at"]); dur = m.get("dur", 1.2)
    assert t0 is not None, "meme %s at a cut-out time" % m["num"]
    img = Image.open(src).convert("RGB")
    img = ImageOps.contain(img, (bw - 20, bh - 20))
    img = ImageOps.expand(img, 10, fill="white").convert("RGBA")
    steps = [0.80, 0.93, 1.02, 1.0]
    for i, sc in enumerate(steps + ["out"]):
        fr = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
        s_ = 0.96 if sc == "out" else sc
        im = img.resize((max(1, int(img.width * s_)), max(1, int(img.height * s_))))
        im = im.rotate(tilt - (5 * (1 - s_) if sc != "out" else 0), expand=True, resample=Image.BICUBIC)
        if sc == "out":
            a = im.split()[3].point(lambda v: v // 2); im.putalpha(a)
        cx, cy = x + bw / 2, y + bh / 2
        fr.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))
        p = os.path.join(tmp, "m%d_%d.png" % (j, i)); fr.save(p)
        if sc == "out":
            mev.append((p, t0 + dur - 2 / FPS, t0 + dur))
        elif sc == 1.0:
            mev.append((p, t0 + 3 / FPS, t0 + dur - 2 / FPS))
        else:
            mev.append((p, t0 + i / FPS, t0 + (i + 1) / FPS))
    print("MEME %s at %.2f (src %.2f)" % (m["num"], t0, m["at"]))
# ---- cover title: white Product Sans Black on a #7A1424 card, top of frame, first ~1.5 s
if cfg.get("title"):
    tsz = 78; tf = ImageFont.truetype(os.path.join(CAPS, "ProductSans-Black.woff"), tsz)
    tw = lambda t: sum(tf.getlength(c) + TRACK * tsz for c in t) - TRACK * tsz
    lines, cur = [], ""
    if "\n" in cfg["title"]:                       # hand-set line breaks win
        lines = cfg["title"].split("\n")
        while max(tw(l) for l in lines) > 940 and tsz > 56:
            tsz -= 4; tf = ImageFont.truetype(os.path.join(CAPS, "ProductSans-Black.woff"), tsz)
    for wd in ([] if lines else cfg["title"].split()):
        if cur and tw(cur + " " + wd) > 860: lines.append(cur); cur = wd
        else: cur = (cur + " " + wd).strip()
    if cur: lines.append(cur)
    lh = int(tsz * 1.12); pw, ph = int(max(tw(l) for l in lines)) + 96, lh * len(lines) + 70
    card = Image.new("RGBA", (pw, ph), (0, 0, 0, 0)); d = ImageDraw.Draw(card)
    d.rounded_rectangle((0, 0, pw - 1, ph - 1), radius=36, fill=(0x7A, 0x14, 0x24, 255))
    for i, l in enumerate(lines):
        x = pw / 2 - tw(l) / 2; y = 35 + lh * i + lh / 2
        for g in l:
            d.text((x, y), g, font=tf, fill=(255, 255, 255, 255), anchor="lm"); x += tf.getlength(g) + TRACK * tsz
    TOP = cfg.get("title_y", 230)
    tdur = cfg.get("title_dur", 1.6)
    for i, a in enumerate([1.0, 0.6, 0.25]):         # hold, then a 3-frame fade
        fr = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); c = card.copy()
        if a < 1: c.putalpha(c.split()[3].point(lambda v, a=a: int(v * a)))
        fr.alpha_composite(c, (540 - pw // 2, TOP)); pth = os.path.join(tmp, "title%d.png" % i); fr.save(pth)
        if i == 0: mev.append((pth, 0.0, tdur - 2 / FPS))
        else: mev.append((pth, tdur - (3 - i) / FPS, tdur - (2 - i) / FPS))
    print("TITLE", lines)
meme_list = ffconcat(mev, "memes")

# ---- plate: trims + per-span framing + audio micro-fades -------------------
punch = cfg.get("punch", [])
pieces = []
for s, e in keep:                      # split keeps at punch boundaries
    cuts = sorted(set([s, e] + [b for p in punch for b in p if s < b < e]))
    for a, b in zip(cuts, cuts[1:]):
        z = any(p[0] <= (a + b) / 2 <= p[1] for p in punch)
        pieces.append((a, b, z))
# each piece its own encode (a single graph with many trims of one input
# buffers decoded frames and was OOM-killed), then a concat demuxer
plist = []
for k, (a, b, z) in enumerate(pieces):
    zf = "scale=1210:2150,crop=1080:1920," if z else ""
    fd = min(0.012, (b - a) / 4)
    pp = os.path.join(tmp, "p%03d.mkv" % k)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "%.4f" % a, "-i", cfg["source"], "-t", "%.4f" % (b - a),
                    "-vf", "scale=1080:1920,%sfps=%d,setsar=1" % (zf, FPS),
                    "-af", "afade=t=in:d=%.3f,afade=t=out:st=%.4f:d=%.3f,aresample=48000" % (fd, b - a - fd, fd),
                    "-c:v", "libx264", "-crf", "14", "-preset", "veryfast", "-pix_fmt", "yuv420p",
                    "-c:a", "pcm_s16le", pp], check=True)
    plist.append("file '%s'" % pp)
plate_list = os.path.join(tmp, "plate.txt"); open(plate_list, "w").write("\n".join(plist) + "\n")
fc = ["[0:a]apad=pad_dur=0.3[araw]", "[0:v]setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=0.3[b]"]
fc.append("[araw]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]")
fc.append("[1:v]scale=1040:450,format=rgba,fade=in:st=0:d=0.4:alpha=1[u]")
fc.append("[b][u]overlay=20:1247:shortest=1[b1]")
fc.append("[2:v]fps=%d,format=rgba[cv]" % FPS)
fc.append("[b1][cv]overlay=0:0:eof_action=pass[b2]")
fc.append("[3:v]fps=%d,format=rgba[mv]" % FPS)
fc.append("[b2][mv]overlay=0:0:eof_action=pass,format=yuv420p[vout]")
args = ["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", plate_list,
        "-loop", "1", "-framerate", str(FPS), "-t", "%.4f" % DUR, "-i", PLAQUE,
        "-f", "concat", "-safe", "0", "-i", caps_list,
        "-f", "concat", "-safe", "0", "-i", meme_list,
        "-filter_complex", ";".join(fc), "-map", "[vout]", "-map", "[a]",
        "-frames:v", str(NF), "-t", "%.4f" % DUR, "-r", str(FPS),
        "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out]
subprocess.run(args, check=True)
print("OUT %s  %.2fs  %d frames" % (out, DUR, NF))
