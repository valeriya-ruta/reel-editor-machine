# -*- coding: utf-8 -*-
"""Round 3 of the batch-1217 hook reels (H1, H2, H3): ONE cutter and ONE builder,
the reels differ only in the HOOKS entry below.

    CUT_SCRATCH=/tmp/cutw python3 work/b1217/hookreel.py cut 1217h1
    python3 work/b1217/hookreel.py build 1217h1      (then tools/sfx.py mix 1217h1)

Ruta's round-3 notes (Dec 17 13:11 UTC) and how each is met here:
- key-phrase zoom goes STRAIGHT in: transform origin pinned on her eyes, so the
  eyeline stays put and nothing drifts left/right; a slight back.out settle only.
- the opening is a transition-style punch that happens WHILE she talks: the hook
  is cut to start on her first sound (0.06 s pre-roll) and the frame spins/zooms
  in from blur + flash and lands in 0.45 s, under her first words.
- titles (3b): Google Sans 700 + ProductSans Black key word, stacked by glyph ink with a
  14 px gap (her "weird gap" was the empty font box above lowercase letters).
- CTA = her last take, which includes «і це безкоштовно» once (body.CTA3).
- body: speech-only pieces (body.BODY3); hook + body at 1.1x (body.SPEED), CTA at 1x
  (round 3b: "dont speed up the CTA").
"""
import json
import os
import subprocess
import sys
import wave

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))          # RUTA/
sys.path.insert(0, HERE)
import body  # noqa: E402

HOOK = "20261217_143043"
FPS, SR = 30, 48000
SP = body.SPEED

# raw hook window = her first sound - 0.06 s .. last sound + 0.08 s (10 ms envelope)
# subs: (raw start, text) from faster-whisper large-v3 word times; None = end
HOOKS = {
    "1217h1": dict(
        hook=(1.58, 5.97), zoom=4.44, zoom_what=u"змінить твоє життя",
        title=(u"сайт, що", u"врятує", u"СММ для бьюті"), layout="stack", sizes=(88, 270, 92), bottom=530,
        subs=[(1.58, u"якщо ти СММ,"), (2.36, u"яка веде"), (2.78, u"б'юті-експертку,"),
              (3.66, u"то цей сайт"), (4.44, u"змінить твоє життя"), (5.92, None)]),
    "1217h2": dict(
        hook=(8.52, 12.97), zoom=9.96, zoom_what=u"дуже дорогу",
        title=(u"кращий", u"друг", u"СММ"), layout="stack", sizes=(100, 320, 120), bottom=545,
        subs=[(8.52, u"цей сайт"), (9.22, u"зробить з тебе"), (9.96, u"дуже дорогу"),
              (11.08, u"і затребовану"), (11.78, u"СММ-спеціалістку"), (12.92, None)]),
    "1217h3": dict(
        hook=(15.68, 21.24), zoom=18.76, zoom_what=u"тисячі підписників",
        title=(u"хочеш набрати", u"підписників?", u"в 2027"), layout="stack", sizes=(86, 150, 120), bottom=530,
        subs=[(15.68, u"якщо ти плануєш"), (16.44, u"стати відомою"), (17.10, u"у 2027 році"),
              (18.34, u"і набрати тисячі"), (19.38, u"підписників,"), (20.00, u"то дивись"),
              (20.70, u"це відео"), (21.20, None)]),
}


# (ascent, descent, font-box ascent, left bearing) per 1 px of font size, ink of the exact string
TITLE_METRICS = {
    u"сайт, що": (63 / 88., 14 / 88., 85 / 88., -3 / 88.),
    u"врятує": (139.22 / 270., 59.06 / 270., 259 / 270., -12.66 / 270.),
    u"СММ для бьюті": (68 / 92., 14 / 92., 89 / 92., -4 / 92.),
    u"кращий": (72 / 100., 22 / 100., 97 / 100., -6 / 100.),
    u"друг": (185.63 / 360., 78.75 / 360., 346 / 360., -5.63 / 360.),
    u"СММ": (96 / 130., 3 / 130., 126 / 130., -5 / 130.),
    u"хочеш набрати": (62 / 86., 19 / 86., 83 / 86., 0.),
    u"підписників?": (123 / 168., 26 / 168., 161 / 168., -9 / 168.),
    u"в 2027": (88 / 120., 2 / 120., 116 / 120., -7 / 120.),
}


def pieces(nn):
    """[(source, in, out, kind, parent)] at 1x, in reel order"""
    a, b = HOOKS[nn]["hook"]
    out = [(HOOK, a, b, "hook", a)]
    for parent, ps in body.BODY3:
        for (x, y) in ps:
            out.append((body.SCREEN, x, y, "screen", parent))
    s, x, y = body.CTA3
    out.append((s, x, y, "cta", x))
    return out


# ================================================================ cut
def cut(nn):
    raw = os.environ.get("CUT_RAW", os.path.join(ROOT, "work", "inbox-1217"))
    scr = os.path.join(os.environ.get("CUT_SCRATCH", "/tmp/cutw"), "r" + nn)
    os.makedirs(scr, exist_ok=True)
    audio = {}
    for stem in (HOOK, body.SCREEN, body.END):
        wav = os.path.join(scr, stem + ".wav")
        if not os.path.exists(wav):
            subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", os.path.join(raw, stem + ".mp4"), "-vn",
                            "-ac", "2", "-ar", str(SR), "-c:a", "pcm_s16le", wav], check=True)
        with wave.open(wav) as f:
            audio[stem] = np.frombuffer(f.readframes(f.getnframes()), np.int16).reshape(-1, 2).astype(np.float32)
    clips, segs, parts, groups = [], [], [], []
    tl = 0.0
    fade = int(0.010 * SR)
    for i, (stem, a, b, kind, parent) in enumerate(pieces(nn)):
        n = int(round((b - a) * FPS))
        p = os.path.join(scr, "seg_%02d_%s_%.3f_%d.mp4" % (i, stem[-6:], a, n))
        if not os.path.exists(p):
            subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", "%.4f" % a, "-i", os.path.join(raw, stem + ".mp4"),
                            "-an", "-vf", "scale=1080:1920:flags=lanczos,fps=30", "-frames:v", str(n), "-c:v", "libx264",
                            "-crf", "15", "-preset", "fast", "-pix_fmt", "yuv420p", "-r", "30", p + ".tmp.mp4"], check=True)
            os.replace(p + ".tmp.mp4", p)
        segs.append(p)
        m = int(round(n / FPS * SR))
        a0 = int(round(a * SR))
        seg = audio[stem][a0:a0 + m].copy()
        if len(seg) < m:
            seg = np.vstack([seg, np.zeros((m - len(seg), 2), np.float32)])
        r = np.linspace(0, 1, fade)[:, None]
        seg[:fade] *= r
        seg[-fade:] *= r[::-1]
        parts.append(seg)
        groups.append((stem, parent))
        clips.append({"tl1x": round(tl, 4), "tl": round(tl / SP, 4), "source": stem, "src_in": a, "src_out": b,
                      "kind": kind, "parent": parent, "dur1x": round(n / FPS, 4), "dur": round(n / FPS / SP, 4)})
        tl += n / FPS
    # hook + body play at SP; the CTA stays at her natural speed (Ruta, round 3b)
    nm = len(segs) - 1
    lst = os.path.join(scr, "list.txt")
    open(lst, "w").write("".join("file '%s'\n" % s for s in segs[:nm]))
    vcat = os.path.join(scr, "video.mp4")
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", vcat],
                   check=True)

    # level her voice per original clip (CHECKLIST #20): loud-30 % RMS matched to the median
    def act(x):
        f = int(0.02 * SR)
        k = len(x) // f
        rr = np.sqrt((x[:k * f].reshape(k, f, 2) ** 2).mean(axis=(1, 2)))
        rr = np.sort(rr)[::-1]
        return float(rr[:max(1, int(len(rr) * 0.3))].mean()) + 1e-9
    gl = {}
    for x, gk in zip(parts, groups):
        gl.setdefault(gk, []).append(x)
    lv = {gk: act(np.vstack(xs)) for gk, xs in gl.items()}
    tgt = float(np.median(list(lv.values())))
    lev = [x * min(4.0, tgt / lv[gk]) for x, gk in zip(parts, groups)]

    def wav(path, arr):
        with wave.open(path, "w") as f:
            f.setnchannels(2)
            f.setsampwidth(2)
            f.setframerate(SR)
            f.writeframes(np.clip(arr, -32768, 32767).astype(np.int16).tobytes())
    wm, wc = os.path.join(scr, "voice_main.wav"), os.path.join(scr, "voice_cta.wav")
    wav(wm, np.vstack(lev[:nm]))
    wav(wc, lev[nm])
    # main part sped up first, so the CTA lands on a whole frame
    fast = os.path.join(scr, "main_fast.mp4")
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", vcat, "-i", wm, "-filter_complex",
                    "[0:v]setpts=PTS/%.4f,fps=30[v];[1:a]atempo=%.4f,aresample=48000[a]" % (SP, SP),
                    "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "15", "-preset", "fast", "-pix_fmt", "yuv420p",
                    "-c:a", "pcm_s16le", fast.replace(".mp4", ".mkv")], check=True)
    fast = fast.replace(".mp4", ".mkv")
    fm = int(subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v", "-show_entries",
                             "stream=nb_read_packets", "-of", "csv=p=0", fast], capture_output=True, text=True).stdout.strip())
    out = os.path.join(ROOT, "reel-" + nn, "assets", "voice.mp4")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    nc = int(round(clips[nm]["dur1x"] * FPS))
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", fast, "-i", segs[nm], "-i", wc, "-filter_complex",
                    "[0:v]trim=end_frame=%d,setpts=PTS-STARTPTS[v0];[1:v]setpts=PTS-STARTPTS[v1];[v0][v1]concat=n=2:v=1:a=0[v];"
                    "[0:a]atrim=end=%.6f,asetpts=PTS-STARTPTS[a0];[a0][2:a]concat=n=2:v=0:a=1,"
                    "loudnorm=I=-15:TP=-1.5:LRA=9,aresample=48000[a]" % (fm, fm / FPS),
                    "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "15", "-preset", "fast", "-pix_fmt", "yuv420p",
                    "-r", "30", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], check=True)
    for c in clips[:nm]:
        c["speed"] = SP
    clips[nm].update(speed=1.0, tl=round(fm / FPS, 4), dur=clips[nm]["dur1x"])
    fr = int(subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v", "-show_entries",
                             "stream=nb_read_packets", "-of", "csv=p=0", out], capture_output=True, text=True).stdout.strip())
    wdir = os.path.join(ROOT, "work", "r" + nn)
    os.makedirs(wdir, exist_ok=True)
    json.dump({"speed": SP, "cta_speed": 1.0, "frames": fr, "duration": round((fr - 0.5) / FPS, 3), "clips": clips},
              open(os.path.join(wdir, "cut.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    with open(os.path.join(wdir, "cut.txt"), "w", encoding="utf-8") as f:
        f.write("plate %d frames = %.2f s at %.1fx, %d pieces (work/b1217/hookreel.py)\n\n" % (fr, fr / FPS, SP, len(clips)))
        for c in clips:
            f.write("  %6.2f  %-6s %s %7.2f-%7.2f  %5.2fs\n" % (c["tl"], c["kind"], c["source"][-6:], c["src_in"],
                                                             c["src_out"], c["dur"]))
    print("PLATE FRAMES %d  DUR = %.3f" % (fr, (fr - 0.5) / FPS))


# ================================================================ build
def build(nn):
    sys.path.insert(0, os.path.join(ROOT, "tools"))
    from gstyle import G, esc  # noqa: E402
    cfg = HOOKS[nn]
    here = os.path.join(ROOT, "reel-" + nn)
    cut_ = json.load(open(os.path.join(ROOT, "work", "r" + nn, "cut.json"), encoding="utf-8"))
    clips = cut_["clips"]
    DUR = cut_["duration"]
    g = G(dur=DUR, reel=nn)
    J, F = [], []
    js = J.append

    def R(src, raw):
        """raw seconds of one source -> reel seconds; a time in a cut pause snaps to the next piece"""
        cs = [c for c in clips if c["source"].endswith(src)]
        for c in cs:
            if c["src_in"] - 1e-3 <= raw <= c["src_out"] + 1e-3:
                return round(c["tl"] + (raw - c["src_in"]) / c.get("speed", SP), 3)
        nxt = [c for c in cs if c["src_in"] > raw]
        if nxt:
            return nxt[0]["tl"]
        c = cs[-1]
        return round(c["tl"] + c["dur"], 3)

    # ------------------------------------------------ subtitles (2-3 words, bottom)
    H, S = HOOK[-6:], body.SCREEN[-6:]
    subs = [(H, t, x) for t, x in cfg["subs"]] + list(body.SUBS)
    caps = []
    for i, ((src, t, txt), (src2, t2, _)) in enumerate(zip(subs, subs[1:])):
        if txt is None:
            continue
        a, b = R(src, t), R(src2, t2)
        if b - a < 0.12:
            continue
        caps.append(u'        <div class="sub hid" id="s%d">%s</div>' % (i, esc(txt)))
        js(u'  tl.set("#s%d", {autoAlpha: 1}, %.3f); tl.set("#s%d", {autoAlpha: 0}, %.3f);' % (i, a, i, b - 0.02))

    # ------------------------------------------------ title (hook only)
    # round 3b: Google Sans 700 lines + ProductSans Black key word (her "normal google sans
    # extra black"). Lines are placed by their INK, not their font boxes: a lowercase word's
    # font box has ~45 % empty space above the x-height, which was the "weird gap".
    # Ink-to-ink gap GAP px; ink left edges aligned at X0. Metrics: canvas measureText in
    # Chromium on these exact strings (per 1 px of font size).
    GAP, X0 = 14, 70
    y = None
    rows = []
    for k, (txt, size) in enumerate(zip(cfg["title"], cfg["sizes"])):
        fam = "PSB" if k == 1 else "GS"
        asc, desc, fa, left = [v * size for v in TITLE_METRICS[txt]]
        fd = (0.252 if fam == "PSB" else 0.284) * size   # font-box descent (line box = fa + fd)
        rows.append((k, txt, fam, size, asc, desc, fa, left, fd))
    total = sum(r[4] + r[5] for r in rows) + GAP * (len(rows) - 1)
    y = cfg["bottom"] - total
    lines = []
    for k, txt, fam, size, asc, desc, fa, left, fd in rows:
        top = y - (fa - asc)
        lines.append(u'          <div class="tl t%d" style="top:%.1fpx; left:%.1fpx; font-size:%dpx; line-height:%.1fpx">%s</div>'
                     % (k + 1, top, X0 + left, size, fa + fd, esc(txt)))
        y += asc + desc + GAP
    F.append(u'        <div id="ttl">\n%s\n        </div>' % u"\n".join(lines))
    T_IN, T_OFF = 0.30, 2.80
    js(u'  tl.fromTo("#ttl .tl", {autoAlpha: 0, y: 46, scale: 1.08}, {autoAlpha: 1, y: 0, scale: 1, duration: 0.34, '
       u'ease: "power3.out", stagger: 0.07, transformOrigin: "0%% 100%%"}, %.3f);' % T_IN)
    js(u'  tl.to("#ttl", {autoAlpha: 0, y: -24, duration: 0.2, ease: "power2.in"}, %.3f);' % T_OFF)

    # ------------------------------------------------ CTA (static text)
    t_cta = [c for c in clips if c["kind"] == "cta"][0]["tl"]
    F.append(u'''        <div id="cta" class="hid">
          <div class="c1">пиши в коментарі</div>
          <div class="c2">АНАЛІЗ</div>
          <div class="c3">щоб спробувати безкоштовно</div>
        </div>''')
    js(u'  tl.set("#cta", {autoAlpha: 1}, %.3f);' % t_cta)

    # ------------------------------------------------ camera
    # hook: transform origin pinned on her eyes -> every zoom is straight in, eyeline fixed
    EYES = (600, 810)
    F.append(u'        <div id="flash"></div>')
    js(u'  gsap.set(PUSH, {transformOrigin: "%dpx %dpx"});' % EYES)
    # opening punch: spin-zoom in from blur + flash, lands in 0.6 s under her first words
    js(u'  tl.set(PUSH, {scale: 2.1, rotation: -12, filter: "blur(22px) brightness(1.5)"}, 0);')
    js(u'  tl.to(PUSH, {scale: 1, duration: 0.62, ease: "power3.out"}, 0);')
    js(u'  tl.to(PUSH, {rotation: 0, duration: 0.5, ease: "power3.out"}, 0);')
    js(u'  tl.to(PUSH, {filter: "blur(0px) brightness(1)", duration: 0.42, ease: "power2.out"}, 0);')
    js(u'  tl.fromTo("#flash", {opacity: 0.6}, {opacity: 0, duration: 0.3, ease: "power2.out"}, 0);')
    js(u'  tl.set(PUSH, {filter: "none"}, 0.43);')
    # key phrase: smooth straight zoom-in, slight settle (back.out), held to the cut
    t_zoom = R(H, cfg["zoom"]) - 0.06
    hook_end = [c for c in clips if c["kind"] == "hook"][0]
    t_scr0 = hook_end["tl"] + hook_end["dur"]
    js(u'  tl.to(PUSH, {scale: 1.24, duration: 0.55, ease: "back.out(1.3)"}, %.3f);' % t_zoom)
    if t_scr0 - t_zoom - 0.55 > 0.1:
        js(u'  tl.to(PUSH, {scale: 1.27, duration: %.3f, ease: "none"}, %.3f);' % (t_scr0 - t_zoom - 0.55, t_zoom + 0.55))

    # screen pieces: the round-2 push per original clip, spread over its pieces
    CX, CY = 540, 900

    def cam(s, px, py):
        x = min(0.0, max(1080 - 1080 * s, CX - s * px))
        y = min(0.0, max(1920 - 1920 * s, CY - s * py))
        return s, round(x, 1), round(y, 1)
    js(u'  tl.set(PUSH, {transformOrigin: "0px 0px", scale: 1, x: 0, y: 0}, %.3f);' % t_scr0)
    scr = [c for c in clips if c["kind"] == "screen"]
    for parent in sorted(set(c["parent"] for c in scr)):
        ps = [c for c in scr if c["parent"] == parent]
        s0, s1, fx, fy = body.FOCUS[parent]
        tot = sum(c["dur"] for c in ps)
        done = 0.0
        for c in ps:
            sa = s0 + (s1 - s0) * done / tot
            done += c["dur"]
            sb = s0 + (s1 - s0) * done / tot
            js(u'  tl.set(PUSH, {scale: %.3f, x: %s, y: %s}, %.3f);' % (cam(sa, fx, fy) + (c["tl"],)))
            js(u'  tl.to(PUSH, {scale: %.3f, x: %s, y: %s, duration: %.3f, ease: "none"}, %.3f);'
               % (cam(sb, fx, fy) + (max(0.05, c["dur"] - 0.03), c["tl"] + 0.01)))
    js(u'  tl.set(PUSH, {scale: 1, x: 0, y: 0}, %.3f);' % t_cta)

    # ------------------------------------------------ sound (sfx-lib)
    g.sfx("metallic-riser", 0.0, db=4)
    g.sfx("swish-whoosh", t_scr0 - 0.12)
    for raw in body.SFX_RAW["mouse"]:
        g.sfx("mouse", R(S, raw))
    g.sfx("culin", R(S, body.SFX_RAW["culin"][0]), db=-4)
    g.sfx("swish-whoosh", t_cta - 0.12)
    g.sfx("pop", t_cta + 0.02, db=-3)

    extra = u'''
    .hid { visibility: hidden; opacity: 0; }
    #flash { position: absolute; inset: 0; background: #fff; opacity: 0; pointer-events: none; }
    #ttl { position: absolute; left: 0; top: 0; width: 1080px; height: 700px; color: #fff;
           text-shadow: 0 4px 22px rgba(0,0,0,.30), 0 1px 3px rgba(0,0,0,.22); }
    #ttl .tl { position: absolute; white-space: nowrap; font-family: "Google Sans"; font-weight: 700;
               letter-spacing: 0; }
    #ttl .t2 { font-family: "ProductSans"; font-weight: 900; }
    .sub { position: absolute; left: 60px; right: 60px; top: 1410px; text-align: center; color: #fff;
           font-family: "Google Sans"; font-weight: 700; font-size: 64px; line-height: 1.1;
           text-shadow: 0 2px 12px rgba(0,0,0,.55), 0 1px 3px rgba(0,0,0,.45); }
    #cta { position: absolute; left: 40px; right: 40px; top: 1360px; text-align: center; color: #fff;
           font-family: "Google Sans"; font-weight: 700; line-height: 1.05;
           text-shadow: 0 2px 14px rgba(0,0,0,.45), 0 1px 3px rgba(0,0,0,.40); }
    #cta .c1 { font-size: 58px; }
    #cta .c2 { font-size: 150px; letter-spacing: 0.01em; margin: 4px 0 6px; }
    #cta .c3 { font-size: 56px; }
'''
    doc = g.document(title=u"Reel %s — %s" % (nn.upper(), u" ".join(cfg["title"])), plate="assets/base.mp4",
                     front="\n".join(F + caps), js="\n".join(J), chunks=(), extra_css=extra, push=False)
    g.write(here, doc)
    print("%s: DUR %.3f, %d subtitle chunks, %d sfx cues, zoom at %.2f (%s), screen from %.2f, CTA at %.2f"
          % (nn, DUR, len(caps), len(g.cues), t_zoom, cfg["zoom_what"], t_scr0, t_cta))


if __name__ == "__main__":
    {"cut": cut, "build": build}[sys.argv[1]](sys.argv[2])
