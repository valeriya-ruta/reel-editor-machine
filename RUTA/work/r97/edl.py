# -*- coding: utf-8 -*-
"""Reel 97 EDL -> reel-97/assets/voice.mp4 + work/r97/captions.json + work/r97/timeline.json
usage: python3 work/r97/edl.py [plan|render]"""
import json, os, re, subprocess, sys, wave
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
W = os.path.join(ROOT, "work", "r97")
RAW = "/home/user/raw-1208"
SRC = RAW + "/20261208_224128.mp4"
KELLY = RAW + "/20261208_232002_1.mp4"
FPS = 30
CLIPS_DIR = os.path.join(os.environ.get("CUT_SCRATCH", ROOT + "/work/scratch"), "r97clips")

# ---------------------------------------------------------------- words
def load_uk():
    d = json.load(open(RAW + "/asr/20261208_224128.json"))
    return [dict(w=x["w"].strip(), s=x["s"], e=x["e"]) for s in d for x in s["w"]]
def load_en(path, off):
    d = json.load(open(path))
    return [dict(w=x["w"].strip(), s=x["s"] + off, e=x["e"] + off) for x in d["words"]]
UK = load_uk()
EN = load_en(W + "/en.json", 340.0)                      # 340..512
EN2 = [w for w in load_en(W + "/en2.json", 255.0) if w["s"] < 345]   # 255..345
EN_ALL = sorted(EN2 + [w for w in EN if w["s"] >= 345], key=lambda w: w["s"])
# whisper put the first "Hi," of the first call 11 s early; the energy run says 413.05
for w in EN_ALL:
    if w["w"].startswith("Hi") and 401 < w["s"] < 402:
        w["s"], w["e"] = 413.05, 413.35
    if w["w"].startswith("Hi") and 481 < w["s"] < 482:
        w["s"], w["e"] = 484.1, 484.4
    w["w"] = {"Rudamedia.": "Ruta Media.", "Brutomedia": "Ruta Media", "GoodBeautyChicago": "Good Beauty Chicago",
              "GoodBeautyChicago.": "Good Beauty Chicago.", "Chicago's": "Chicago's"}.get(w["w"], w["w"])
KEL = load_en(W + "/kelly.json", 0.0)
for w in KEL:                                            # her brief: «Sure, no problem»
    if w["w"].startswith("Okay"): w["w"] = "Sure,"
    elif w["w"] in ("at", "all."): w["w"] = None
    elif w["w"] == "Spa" and 7.0 < w["s"] < 7.25: w["w"] = None    # whisper doubled "Spa Spa's"

FIX_UK = {
    "обзиванювати": "обдзвонювати", "сірем": "CRM", "клоуд": "Клод", "кашку": "картку", "задачи": "задачі",
    "Qo": "Quo", "потрануватися,": "потренуватися,", "закриву": "закрию", "клада,": "Клода,",
    "кліентів": "клієнтів", "систему": "систему", "сетап,": "сетап,",
}
def clean(w):
    w = w.strip()
    w = re.sub(r"[,\.;:…]+$", "", w)
    return w

def words_in(lang, a, b, nofix=False):
    src = {"uk": UK, "en": EN_ALL, "ke": KEL}[lang]
    out, prev = [], None
    for x in src:
        if x["s"] < a - 0.03 or x["s"] >= b: continue
        w = x["w"]
        if w is None: continue
        if lang == "uk":
            w = FIX_UK.get(w, w)
        if lang == "uk" and w.startswith("-") and out:      # "CRM" "-система" -> one word
            out[-1]["w"] = clean(out[-1]["w"]) + clean(w); out[-1]["e"] = x["e"]; continue
        out.append(dict(w=w, s=x["s"], e=x["e"]))
    for o in out:
        w = clean(o["w"])
        if w.endswith("?") is False and o["w"].endswith("?"): w += "?"
        if o["w"].endswith("!"): w += "!"
        o["w"] = w
    return [o for o in out if o["w"]]

# ---------------------------------------------------------------- audio energy
def energy():
    w = wave.open(RAW + "/wav/20261208_224128.wav")
    a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float)
    h = 320
    m = len(a) // h
    db = 20 * np.log10(np.sqrt((a[:m * h].reshape(m, h) ** 2).mean(1)) + 1)
    return db
DB = energy()
TH = np.percentile(DB, 10) + 8.0
SP = DB > TH
def fr(t): return int(round(t / 0.02))

def snap_start(a):
    """speech onset at/after the silence that precedes a, minus 70 ms"""
    i = fr(a) + 3
    j = i
    while j > fr(a) - 18 and SP[j]: j -= 1          # walk back to silence
    k = j
    while k < len(SP) - 1 and not SP[k]: k += 1     # forward to onset
    if k > fr(a) + 8: k = fr(a)
    return max(0.0, k * 0.02 - 0.07)
def snap_end(b):
    i = fr(b) - 4
    for j in range(max(0, i), min(len(SP) - 3, fr(b) + 22)):
        if not SP[j] and not SP[j + 1] and not SP[j + 2]:
            return j * 0.02 + 0.06
    return b + 0.06

def split_gaps(a, b, gap=0.30, keep=0.10):
    """inner silences >= gap become hard cuts, leaving `keep` of air on each side"""
    segs, cur = [], a
    i, end = fr(a), fr(b)
    j = i
    while j < end:
        if not SP[j]:
            k = j
            while k < end and not SP[k]: k += 1
            if (k - j) * 0.02 >= gap and j * 0.02 > cur + 0.25:
                segs.append((cur, j * 0.02 + keep)); cur = k * 0.02 - keep
            j = k
        else:
            j += 1
    segs.append((cur, b))
    return segs

# ---------------------------------------------------------------- the cut
# (id, lang, first-word-start, last-word-end, zoom, flags)   zoom None = alternate 1.0 / 1.12
# flags: n = no gap split, s = still screen/CRM (no face crop), k = kelly file, h = hold the end (s)
EDL = [
 ("hook",  "uk", 0.82, 5.12, 1.0, ""),
 ("cold",  "uk", 12.77, 16.4, 1.18, ""),
 ("who",   "uk", 18.74, 22.95, None, ""),
 ("salon", "uk", 34.04, 36.9, None, ""),
 ("simply","uk", 41.66, 43.6, 1.26, ""),
 ("plan1", "uk", 45.06, 48.95, None, ""),
 ("plan2", "uk", 49.58, 54.4, None, ""),
 ("plan3", "uk", 57.14, 61.95, None, ""),
 ("plan4", "uk", 66.26, 70.9, None, ""),
 ("setup", "uk", 85.06, 87.3, None, ""),
 ("tech",  "uk", 89.66, 91.3, 1.28, ""),
 ("crm1",  "uk", 93.2, 95.5, 1.0, "ns"),
 ("crm2",  "uk", 113.04, 118.7, 1.0, "ns"),
 ("crm3",  "uk", 119.26, 121.5, 1.0, "ns"),
 ("crm4",  "uk", 121.62, 124.3, 1.0, "ns"),
 ("quo",   "uk", 137.92, 140.6, 1.0, "ns"),
 ("call",  "uk", 145.16, 148.95, 1.0, "ns"),
 ("scary", "uk", 152.74, 154.95, 1.2, ""),
 ("sleep", "uk", 160.60, 164.9, None, ""),
 ("nosnd1","uk", 168.97, 171.9, None, ""),
 ("nosnd2","uk", 172.21, 174.9, None, ""),
 ("ohgod", "uk", 175.41, 177.6, 1.3, ""),
 ("face",  "uk", 178.6, 180.4, 1.15, "r"),
 ("nobody","uk", 214.01, 216.0, None, ""),
 ("nothing","uk",220.99, 222.8, 1.26, ""),
 ("claude","uk", 228.69, 231.0, None, ""),
 ("door",  "uk", 236.01, 239.2, None, ""),
 ("cringe1","uk",245.45, 247.2, 1.3, ""),
 ("cringe2","uk",248.75, 250.7, 1.3, ""),
 ("both",  "uk", 259.95, 262.5, 1.18, ""),
 ("hiC",   "en", 264.0, 265.3, 1.0, ""),
 ("brit",  "uk", 275.29, 279.2, 1.3, ""),
 ("voice", "uk", 281.09, 285.0, None, ""),
 ("popular","uk",289.77, 294.5, None, ""),
 ("calm",  "uk", 301.91, 305.3, None, ""),
 ("serious2","uk",314.35, 315.8, 1.28, ""),
 ("pitch1","en", 364.86, 368.4, 1.15, ""),
 ("pitch2","en", 377.64, 380.2, None, ""),
 ("pitch3","en", 383.74, 385.8, None, ""),
 ("luck",  "uk", 398.57, 399.9, 1.26, ""),
 ("carla", "en", 413.05, 416.6, None, ""),
 ("vm1",   "en", 453.1, 455.6, 1.12, ""),
 ("vm2",   "en", 462.0, 463.4, None, ""),
 ("first", "uk", 469.59, 474.0, None, ""),
 ("next",  "uk", 478.85, 480.9, None, ""),
 ("ashley","en", 484.1, 485.6, 1.12, ""),
 ("have30b","en",490.9, 491.9, None, ""),
 ("fin1",  "uk", 492.19, 496.5, 1.12, ""),
 ("fin2",  "uk", 499.35, 507.9, None, ""),
 ("fin3",  "uk", 509.55, 511.6, 1.3, ""),
 ("CARD",  "card", 0, 1.6, 1.0, ""),
 ("kelly", "ke", 2.16, 12.9, 1.0, "nk"),
]
FACE = {"default": (0.56, 0.42)}
def face_for(a):
    if a < 92: return (0.50, 0.43)
    if a < 168: return (0.55, 0.43)
    return (0.62, 0.43)

def plan():
    out, t, z_alt = [], 0.0, 0
    for (cid, lang, wa, wb, z, fl) in EDL:
        if lang == "card":
            out.append(dict(id=cid, lang=lang, subs=[dict(a=0, b=wb, z=1.0, o0=t, d=wb)], words=[], fl=fl, t0=t, t1=t + wb))
            t += wb; continue
        if "k" in fl:
            subs_src = [(max(0, wa - 0.5), 16.43)]
        else:
            a = snap_start(wa); b = snap_end(wb)
            subs_src = [(a, b)] if "n" in fl else split_gaps(a, b)
        subs, t0 = [], t
        for (sa, sb) in subs_src:
            d = round((sb - sa) * FPS) / FPS
            if d < 0.2: continue
            if z is None:
                zz = 1.0 if z_alt % 2 == 0 else 1.12; z_alt += 1
            else:
                zz = z; z_alt = 0 if z == 1.0 else 1
            subs.append(dict(a=sa, b=sa + d, z=zz, o0=t, d=d)); t += d
        words = []
        if lang != "card":
            for x in words_in(lang, wa, wb):
                for si, sb in enumerate(subs):
                    if sb["a"] - (0.35 if si == 0 else 0.05) <= x["s"] < sb["b"] + 0.02:
                        s0 = sb["o0"] + max(0, x["s"] - sb["a"])
                        e0 = min(sb["o0"] + sb["d"], sb["o0"] + x["e"] - sb["a"])
                        words.append(dict(w=x["w"], s=round(s0, 3), e=round(max(e0, s0 + 0.12), 3)))
                        break
        out.append(dict(id=cid, lang=lang, subs=subs, words=words, fl=fl, t0=t0, t1=t))
    return out, t

def vf(sub, fl, lang, a):
    z = sub["z"]
    fx, fy = face_for(a)
    if "s" in fl or z == 1.0:
        f = "scale=1080:1920"
    else:
        cw, ch = 1080 / z, 1920 / z
        cx = min(max(fx * 1080 - cw / 2, 0), 1080 - cw); cy = min(max(fy * 1920 - ch / 2, 0), 1920 - ch)
        f = "crop=%.2f:%.2f:%.2f:%.2f,scale=1080:1920:flags=lanczos" % (cw, ch, cx, cy)
    return f + ",fps=30,format=yuv420p"

def render(pl, blurs):
    os.makedirs(CLIPS_DIR, exist_ok=True)
    files = []
    n = 0
    for c in pl:
        for sub in c["subs"]:
            p = os.path.join(CLIPS_DIR, "c%03d.mkv" % n); n += 1
            files.append(p)
            d = sub["d"]
            if os.environ.get("REDO") and c["id"] not in os.environ["REDO"].split(",") and os.path.exists(p):
                continue
            if c["lang"] == "card":     # held still of the Kelly start, silent; the HTML card covers it
                cmd = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", "1.6", "-i", KELLY, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
                       "-frames:v", str(int(round(d * FPS))), "-vf", "tpad=stop_mode=clone:stop=100,fps=30,format=yuv420p",
                       "-t", "%.3f" % d, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "16", "-preset", "veryfast", "-g", "30", "-c:a", "pcm_s16le", p]
            else:
                src = KELLY if "k" in c["fl"] else SRC
                filt = vf(sub, c["fl"], c["lang"], sub["a"])
                if c["id"] in blurs:
                    filt = filt + "," + blurs[c["id"]](sub)
                af = "aresample=48000,afade=t=in:d=0.012,afade=t=out:st=%.3f:d=0.02" % (d - 0.02)
                cmd = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", "%.3f" % sub["a"], "-i", src, "-t", "%.3f" % d,
                       "-vf", filt, "-af", af, "-c:v", "libx264", "-crf", "16", "-preset", "veryfast", "-g", "30", "-pix_fmt", "yuv420p",
                       "-ac", "2", "-c:a", "pcm_s16le", p]
            subprocess.run(cmd, check=True)
    lst = os.path.join(CLIPS_DIR, "list.txt")
    open(lst, "w").write("".join("file '%s'\n" % f for f in files))
    cat = os.path.join(CLIPS_DIR, "cat.mkv")
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", cat], check=True)
    out = os.path.join(ROOT, "reel-97", "assets", "voice.mp4")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", cat, "-c:v", "libx264", "-crf", "17", "-preset", "fast",
                    "-pix_fmt", "yuv420p", "-r", "30", "-g", "30", "-keyint_min", "30", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], check=True)

def blur_box(x, y, w, h, x2=None, y2=None, s=22):
    """a time-varying blur box over the clip (x,y at the start -> x2,y2 at the end)"""
    def f(sub):
        x1, y1 = (x2 if x2 is not None else x), (y2 if y2 is not None else y)
        d = sub["d"]
        ex = "%d+(%d)*t/%.3f" % (x, x1 - x, d); ey = "%d+(%d)*t/%.3f" % (y, y1 - y, d)
        return ("split[bA][bB];[bB]crop=%d:%d:'%s':'%s',gblur=sigma=%d,format=yuv420p[bC];[bA][bC]overlay='%s':'%s'" % (w, h, ex, ey, s, ex, ey))
    return f

BLURS = {}
if os.path.exists(W + "/blurs.py"):
    exec(open(W + "/blurs.py").read())

if __name__ == "__main__":
    pl, total = plan()
    caps = [w for c in pl for w in c["words"]]
    json.dump({"words": caps}, open(W + "/captions.json", "w"), ensure_ascii=False, indent=0)
    json.dump(dict(total=total, clips=[dict(id=c["id"], t0=round(c["t0"], 3), t1=round(c["t1"], 3), subs=[[round(s["a"], 2), round(s["b"], 2), s["z"]] for s in c["subs"]]) for c in pl]),
              open(W + "/timeline.json", "w"), indent=0)
    print("total %.2fs, %d subclips, %d words" % (total, sum(len(c["subs"]) for c in pl), len(caps)))
    for c in pl: print("%6.2f %-8s %s" % (c["t0"], c["id"], " ".join(x["w"] for x in c["words"])[:90]))
    if len(sys.argv) > 1 and sys.argv[1] == "render":
        render(pl, BLURS)
