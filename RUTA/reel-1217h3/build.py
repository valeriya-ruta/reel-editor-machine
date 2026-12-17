# -*- coding: utf-8 -*-
"""Reel 1217-H3 — hook 1 of batch 1217: «Якщо ти СММ, яка веде б'юті-експертку,
то цей сайт змінить твоє життя.» + the competitor-analysis screen tutorial +
the «аналіз» CTA. Plate: work/r1217h3/mkcut.py (55.5 s, three raw files).

Ruta's specs (Dec 17, work/b1217/PLAN.md):
- title «сайт, що / врятує / СММ для бьюті», bold white sans, left-aligned in the
  wall space above her head, key word big (her sketch 3), ONLY for the hook ~2.8 s;
- subtitles = her own words, 2-3 at a time, plain white bold at the bottom,
  no word highlight, no plaque;
- CTA = static text «пиши в коментарі / АНАЛІЗ / щоб спробувати безкоштовно»
  for the whole CTA clip (replaces the subtitles there);
- opening sound = sfx-lib metallic-riser; sfx-lib per her usage notes;
- no background music (Ruta 11:59).
Camera: the screen footage is the content, so each screen clip lands slightly in
and pushes smoothly (power1.inOut) onto what she points at. No hard punch-ins.

usage: python3 build.py   (then sfx.py mix 1217h3; it needs the sfx-lib wavs in
       assets/sfx/: cp /mnt/project-files/sfx-lib/*.wav assets/sfx/  (or assets/sfx-lib from PR 39))
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gstyle import G, esc  # noqa: E402
sys.path.insert(0, os.path.join(ROOT, "work", "b1217"))
import body  # noqa: E402  shared body: SUBS, FOCUS, SFX_RAW (round 2)

NN = "1217h3"
CUT = json.load(open(os.path.join(ROOT, "work", "r" + NN, "cut.json"), encoding="utf-8"))
CLIPS = CUT["clips"]
DUR = 44.717           # (1342 plate frames - 0.5) / 30
g = G(dur=DUR, reel=NN)
J, F = [], []


def R(src, raw):
    """raw-file seconds of one source -> reel seconds"""
    for c in CLIPS:
        if c["source"].endswith(src) and c["speed"] == 1 and c["src_in"] - 1e-3 <= raw <= c["src_in"] + c["dur"] + 1e-3:
            return round(c["tl"] + raw - c["src_in"], 3)
    raise ValueError((src, raw))


def js(s):
    J.append(s)


# ---------------------------------------------------------------- subtitles
# (source, raw start, text); each chunk shows until the next one starts or its
# clip's speech ends (END), never across a cut into a different line's clip.
H, S, E = "143043", "143849", "144157"
SUBS = [
    (H, 15.32, u"якщо ти плануєш"), (H, 16.42, u"стати відомою"), (H, 17.10, u"у 2027 році"),
    (H, 18.30, u"і набрати тисячі"), (H, 19.12, u"підписників,"), (H, 20.00, u"то дивись"),
    (H, 20.66, u"це відео"), (H, 21.20, None),
] + body.SUBS
CAPS_HTML = []
for i, ((src, t, txt), (src2, t2, _)) in enumerate(zip(SUBS, SUBS[1:])):
    if txt is None:
        continue
    a, b = R(src, t), R(src2, t2)
    CAPS_HTML.append(u'        <div class="sub hid" id="s%d">%s</div>' % (i, esc(txt)))
    js(u'  tl.set("#s%d", {autoAlpha: 1}, %.3f); tl.set("#s%d", {autoAlpha: 0}, %.3f);' % (i, a, i, b - 0.02))

# ---------------------------------------------------------------- title (hook only)
T_OFF = 2.80
F.append(u'''        <div id="ttl">
          <div class="t1">хочеш набрати</div>
          <div class="t2">підписників?</div>
          <div class="t3">в 2027</div>
        </div>''')
js(u'  tl.to("#ttl", {autoAlpha: 0, duration: 0.18, ease: "power1.in"}, %.3f);' % T_OFF)

# ---------------------------------------------------------------- CTA (static)
t_cta = [c for c in CLIPS if c["source"].endswith(E)][0]["tl"]
F.append(u'''        <div id="cta" class="hid">
          <div class="c1">пиши в коментарі</div>
          <div class="c2">АНАЛІЗ</div>
          <div class="c3">щоб спробувати безкоштовно</div>
        </div>''')
js(u'  tl.set("#cta", {autoAlpha: 1}, %.3f);' % t_cta)

# ---------------------------------------------------------------- camera
CX, CY = 540, 900


def cam(s, px, py):
    x = min(0.0, max(1080 - 1080 * s, CX - s * px))
    y = min(0.0, max(1920 - 1920 * s, CY - s * py))
    return s, round(x, 1), round(y, 1)


js(u'  gsap.set(PUSH, {transformOrigin: "0px 0px"});')
# hook (round 2): opening pull-out 300% -> 100% on her face in the first 0.5 s,
# slow drift, then a smooth eased zoom-in on «тисячі підписників» (no jump cut)
FACE = (650, 800)
t_zoom = R(H, 18.76) - 0.08
t_scr0 = [c for c in CLIPS if c["source"].endswith(S)][0]["tl"]
js(u'  tl.set(PUSH, {scale: %.3f, x: %s, y: %s}, 0);' % cam(3.0, *FACE))
js(u'  tl.to(PUSH, {scale: %.3f, x: %s, y: %s, duration: 0.5, ease: "power2.out"}, 0);' % cam(1.0, *FACE))
js(u'  tl.to(PUSH, {scale: %.3f, x: %s, y: %s, duration: %.2f, ease: "none"}, 0.5);' % (cam(1.03, *FACE) + (t_zoom - 0.5,)))
js(u'  tl.to(PUSH, {scale: %.3f, x: %s, y: %s, duration: 0.7, ease: "power2.inOut"}, %.3f);' % (cam(1.32, *FACE) + (t_zoom,)))
js(u'  tl.to(PUSH, {scale: %.3f, x: %s, y: %s, duration: %.2f, ease: "none"}, %.3f);' % (cam(1.36, *FACE) + (t_scr0 - t_zoom - 0.7, t_zoom + 0.7)))
FOCUS = body.FOCUS
for c in CLIPS:
    if c["source"].endswith(S):
        s0, s1, fx, fy = FOCUS[c["src_in"]]
        a = cam(s0, fx, fy); b = cam(s1, fx, fy)
        js(u'  tl.set(PUSH, {scale: %.3f, x: %s, y: %s}, %.3f);' % (a + (c["tl"],)))
        js(u'  tl.to(PUSH, {scale: %.3f, x: %s, y: %s, duration: %.2f, ease: "power1.inOut"}, %.3f);'
           % (b + (c["dur"] - 0.05, c["tl"] + 0.02)))
js(u'  tl.set(PUSH, {scale: 1, x: 0, y: 0}, %.3f);' % t_cta)

# ---------------------------------------------------------------- sound (sfx-lib, Ruta's usage notes)
g.sfx("metallic-riser", 0.0, db=4)                       # the opening, her pick
t_scr = [c for c in CLIPS if c["source"].endswith(S)][0]["tl"]
g.sfx("swish-whoosh", t_scr - 0.12)                     # hook -> screen
for raw in body.SFX_RAW["mouse"]:
    g.sfx("mouse", R(S, raw))                           # «натискай … нік конкурента», «натискай сюди»
g.sfx("culin", R(S, body.SFX_RAW["culin"][0]), db=-4)   # the analysis is ready (success)
g.sfx("swish-whoosh", t_cta - 0.12)                     # screen -> her CTA
g.sfx("pop", t_cta + 0.02, db=-3)                       # CTA text appears

EXTRA = u'''
    .hid { visibility: hidden; opacity: 0; }
    #ttl { position: absolute; left: 80px; width: max-content; top: 226px; color: #fff; font-family: "Google Sans"; font-weight: 700;
           text-shadow: 0 2px 14px rgba(0,0,0,.30), 0 1px 3px rgba(0,0,0,.25); line-height: 1; letter-spacing: -0.01em; }
    #ttl .t1 { font-size: 92px; }
    #ttl .t2 { font-size: 150px; margin-top: -2px; letter-spacing: -0.02em; }
    #ttl .t3 { font-size: 84px; margin-top: 2px; text-align: right; }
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


def main():
    doc = g.document(title=u"Reel 1217-H3 — хочеш набрати підписників в 2027", plate="assets/base.mp4",
                     front="\n".join(F + CAPS_HTML), js="\n".join(J), chunks=(), extra_css=EXTRA, push=False)
    g.write(HERE, doc)
    print("index.html  %d subtitle chunks, %d sfx cues" % (len(CAPS_HTML), len(g.cues)))


main()
