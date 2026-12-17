# -*- coding: utf-8 -*-
"""Reel 1217-H3 — hook 3 of batch 1217: «Якщо ти плануєш стати відомою у 2027
році і набрати тисячі підписників, то дивись це відео.» (Ruta: «тисячі») + the competitor-analysis screen tutorial +
the «аналіз» CTA. Same body/CTA/SFX as 1217-H1 (only hook + title differ).
Plate: work/r1217h3/mkcut.py (56.6 s, three raw files).

Ruta's specs (Dec 17, work/b1217/PLAN.md):
- title «хочеш набрати / підписників? / в 2027», bold white sans, left-aligned in the
  wall space above her head, key word big, «в 2027» right-aligned under it (her sketch 2), ONLY for the hook ~2.8 s;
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

NN = "1217h3"
CUT = json.load(open(os.path.join(ROOT, "work", "r" + NN, "cut.json"), encoding="utf-8"))
CLIPS = CUT["clips"]
DUR = 56.650           # (1700 plate frames - 0.5) / 30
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
    (S, 1.10, u"відкрий сторінку"), (S, 2.08, u"свого конкурента"), (S, 3.25, None),
    (S, 4.35, u"скопіюй посилання"), (S, 5.90, None),
    (S, 9.38, u"відкрий нову вкладку"), (S, 10.95, None),
    (S, 17.10, u"і зайди"), (S, 17.66, u"на ось цей сайт"), (S, 19.20, None),
    (S, 20.65, u"тепер натискай"), (S, 21.98, u"«нік конкурента»"), (S, 23.00, None),
    (S, 34.15, u"сюди встав посилання"), (S, 35.40, u"на конкурента"), (S, 36.30, None),
    (S, 47.55, u"а сюди"), (S, 48.70, u"нік клієнтки"), (S, 52.60, None),
    (S, 56.80, u"натискай сюди"), (S, 58.15, None),
    (S, 71.10, u"і ти отримуєш"), (S, 72.06, u"повний аналіз"), (S, 73.20, u"цього конкурента,"), (S, 74.25, None),
    (S, 76.62, u"який розбирає"), (S, 77.98, u"формат найкращих"), (S, 79.40, u"рілсів"), (S, 79.95, None),
    (S, 81.10, u"пояснює, що"), (S, 82.16, u"взяти саме тобі"), (S, 83.45, None),
    (S, 87.50, u"і кожен"), (S, 88.40, u"з цих рілсів"), (S, 89.40, None),
    (S, 97.50, u"розбирається"), (S, 98.48, u"на формат,"), (S, 99.35, None),
    (S, 102.87, u"з чого ти"), (S, 103.50, u"можеш написати"), (S, 104.28, u"свою версію"),
    (S, 105.50, u"під свій акаунт"), (S, 106.55, None),
    (S, 109.80, u"ідеї, відео,"), (S, 110.98, u"поради для зйомки"), (S, 112.22, u"та питання"),
    (S, 112.86, u"в коментарях"), (S, 113.70, None),
]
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
# hook: one slow, smooth push on her (no hard zoom)
s, x, y = cam(1.0, 540, 900)
js(u'  tl.set(PUSH, {scale: 1, x: 0, y: 0}, 0);')
s, x, y = cam(1.06, 540, 820)
js(u'  tl.to(PUSH, {scale: %.3f, x: %s, y: %s, duration: 5.9, ease: "power1.inOut"}, 0.1);' % (s, x, y))
FOCUS = {  # screen clip src_in -> (start scale, end scale, focus x, focus y)  in plate px
    1.00: (1.10, 1.22, 540, 950), 4.25: (1.15, 1.32, 480, 930), 9.25: (1.12, 1.28, 420, 880),
    17.00: (1.12, 1.28, 560, 760), 20.45: (1.12, 1.28, 560, 990), 33.95: (1.12, 1.26, 600, 950),
    47.50: (1.10, 1.24, 560, 950), 56.60: (1.12, 1.28, 600, 1100), 58.20: (1.10, 1.14, 540, 900),
    70.90: (1.10, 1.20, 560, 900), 76.45: (1.12, 1.26, 600, 780), 80.95: (1.12, 1.26, 560, 800),
    87.30: (1.08, 1.18, 540, 1060), 96.50: (1.10, 1.24, 600, 900), 102.70: (1.10, 1.24, 600, 860),
    109.00: (1.10, 1.24, 600, 820),
}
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
g.sfx("mouse", R(S, 22.10))                             # «натискай … нік конкурента»
g.sfx("mouse", R(S, 57.20))                             # «натискай сюди»
g.sfx("culin", R(S, 72.10), db=-4)                      # the analysis is ready (success)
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
