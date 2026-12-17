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
- titles: tight condensed stack (Fira Sans Extra Condensed Black + Google Sans),
  leading ~0.75, inspired by her sketches + the IG reference, not a copy of either.
- CTA = her last take, which includes «і це безкоштовно» once (body.CTA3).
- body: speech-only pieces (body.BODY3), whole plate at 1.1x (body.SPEED).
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
        title=(u"сайт, що", u"врятує", u"СММ для бьюті"), layout="stack",
        subs=[(1.58, u"якщо ти СММ,"), (2.36, u"яка веде"), (2.78, u"б'юті-експертку,"),
              (3.66, u"то цей сайт"), (4.44, u"змінить твоє життя"), (5.92, None)]),
    "1217h2": dict(
        hook=(8.52, 12.97), zoom=9.96, zoom_what=u"дуже дорогу",
        title=(u"кращий", u"друг", u"СММ"), layout="side",
        subs=[(8.52, u"цей сайт"), (9.22, u"зробить з тебе"), (9.96, u"дуже дорогу"),
              (11.08, u"і затребовану"), (11.78, u"СММ-спеціалістку"), (12.92, None)]),
    "1217h3": dict(
        hook=(15.68, 21.24), zoom=18.76, zoom_what=u"тисячі підписників",
        title=(u"хочеш набрати", u"підписників?", u"в 2027"), layout="stack",
        subs=[(15.68, u"якщо ти плануєш"), (16.44, u"стати відомою"), (17.10, u"у 2027 році"),
              (18.34, u"і набрати тисячі"), (19.38, u"підписників,"), (20.00, u"то дивись"),
              (20.70, u"це відео"), (21.20, None)]),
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
    lst = os.path.join(scr, "list.txt")
    open(lst, "w").write("".join("file '%s'\n" % s for s in segs))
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
    vo = np.vstack([x * min(4.0, tgt / lv[gk]) for x, gk in zip(parts, groups)])
    ow = os.path.join(scr, "voice.wav")
    with wave.open(ow, "w") as f:
        f.setnchannels(2)
        f.setsampwidth(2)
        f.setframerate(SR)
        f.writeframes(np.clip(vo, -32768, 32767).astype(np.int16).tobytes())
    out = os.path.join(ROOT, "reel-" + nn, "assets", "voice.mp4")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", vcat, "-i", ow, "-filter_complex",
                    "[0:v]setpts=PTS/%.4f,fps=30[v];[1:a]atempo=%.4f,loudnorm=I=-15:TP=-1.5:LRA=9,aresample=48000[a]" % (SP, SP),
                    "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "15", "-preset", "fast", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], check=True)
    fr = int(subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v", "-show_entries",
                             "stream=nb_read_packets", "-of", "csv=p=0", out], capture_output=True, text=True).stdout.strip())
    wdir = os.path.join(ROOT, "work", "r" + nn)
    os.makedirs(wdir, exist_ok=True)
    json.dump({"speed": SP, "frames": fr, "duration": round((fr - 0.5) / FPS, 3), "clips": clips},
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
                return round(c["tl"] + (raw - c["src_in"]) / SP, 3)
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
    t1, t2, t3 = cfg["title"]
    if cfg["layout"] == "side":
        F.append(u'''        <div id="ttl" class="r%s">
          <div class="t1 tl">%s</div>
          <div class="row"><div class="t2 tl">%s</div><div class="t3 tl">%s</div></div>
        </div>''' % (nn, esc(t1), esc(t2), esc(t3)))
    else:
        F.append(u'''        <div id="ttl" class="r%s">
          <div class="t1 tl">%s</div>
          <div class="t2 tl">%s</div>
          <div class="t3 tl">%s</div>
        </div>''' % (nn, esc(t1), esc(t2), esc(t3)))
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
    @font-face { font-family: "FXC"; font-weight: 900; font-display: block;
                 src: url("assets/fonts/FiraSansExtraCondensed-Black.ttf") format("truetype"); }
    @font-face { font-family: "FXCI"; font-weight: 900; font-display: block;
                 src: url("assets/fonts/FiraSansExtraCondensed-BlackItalic.ttf") format("truetype"); }
    .hid { visibility: hidden; opacity: 0; }
    #flash { position: absolute; inset: 0; background: #fff; opacity: 0; pointer-events: none; }
    #ttl { position: absolute; left: 70px; bottom: 1395px; width: max-content; color: #fff;
           text-shadow: 0 4px 22px rgba(0,0,0,.30), 0 1px 3px rgba(0,0,0,.22); }
    #ttl div { white-space: nowrap; }
    #ttl .t1 { font-family: "Google Sans"; font-weight: 700; font-size: 86px; letter-spacing: -0.025em;
               line-height: 1; margin-left: 6px; }
    #ttl .t2 { font-family: "FXC"; font-size: 290px; letter-spacing: -0.02em; line-height: .74; margin-top: -2px; }
    #ttl .t3 { font-family: "FXCI"; font-size: 124px; letter-spacing: -0.01em; line-height: .8; margin-top: -6px;
               margin-left: 4px; }
    #ttl .row { display: flex; align-items: baseline; gap: 22px; }
    #ttl.r1217h2 .t1 { font-size: 96px; }
    #ttl.r1217h2 .t2 { font-size: 368px; }
    #ttl.r1217h2 .t3 { font-size: 150px; margin: 0; }
    #ttl.r1217h3 .t2 { font-size: 190px; margin-top: 22px; }
    #ttl.r1217h3 .t3 { font-size: 150px; margin-top: -2px; }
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
