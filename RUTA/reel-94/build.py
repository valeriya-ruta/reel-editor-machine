# -*- coding: utf-8 -*-
"""Reel 94 — «Як підключити OpenRouter до Claude?». Posts 2026-12-18.
Raw work/inbox-1215/20261215_150222.mp4 (131 s), hand cut by work/r94/mkcut.py
to 43.3 s: hook to camera, then her laptop screen click by click with the red
toy-hand pointer, the CTA (recorded after «Погнали!») moved to the end.

The screen footage IS the content, so the main device is the camera: a smooth
push (back.out(1.2), tiny settle) onto whatever she is clicking, so the small
UI text reads on a phone. One hard punch-in only on «Погнали!» (accent).
key-mech on every click step. One behind-me word («OpenRouter», the cover),
one glass pill with the connector URL she pastes (read off her own screen,
raw 96.0 s), one meme after the last click, the CTA pill «Підпишись».

usage: python3 build.py   (then mattes.sh 94; sfx.py mix 94)
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gstyle import G, Words, load_caps  # noqa: E402

NN = "94"
DUR = 44.650           # (1340 plate frames - 0.5) / 30
g = G(dur=DUR, reel=NN)

FIX = {
    (u"із", 0.5): u"за",
    u"плайенс.": u"Plugins.",
    (u"Нази", 23.0): u"Натискаємо", (u"скайму", 23.6): None,
    (u"на", 32.4): u"натискаємо", (u"скайму,", 32.6): None, (u"ет.", 33.2): u"Add.",
    u"Ізмінюємо": u"Змінюємо", u"нит": u"Needs", (u"за", 38.9): u"approval", u"проволок.": None,
    (u"Не", 39.5): u"на", (u"завжди", 40.0): u"Always", u"залишайте!": u"allow.",
}
CAPS = load_caps(NN, FIX)
W = Words(CAPS)
S, E = W.s, W.e
CLIPS = json.load(open(os.path.join(ROOT, "work", "r" + NN, "cut.json"), encoding="utf-8"))["clips"]


def R(raw):
    """raw-file seconds -> reel seconds (the clip that holds that raw moment)"""
    for c in CLIPS:
        if c["src_in"] - 1e-3 <= raw <= c["src_in"] + c["dur"] + 1e-3:
            return round(c["tl"] + raw - c["src_in"], 3)
    raise ValueError(raw)


g.cta_start = S(u"Якщо", 42.51)
B, F, J, BLACKOUT = [], [], [], []


def js(s):
    J.append(s)


EXTRA = u'''
    .glass { position: absolute; border-radius: 36px;
             background: rgba(255,255,255,.62);
             -webkit-backdrop-filter: blur(22px) saturate(1.5); backdrop-filter: blur(22px) saturate(1.5);
             box-shadow: inset 0 1px 0 rgba(255,255,255,.85), inset 0 0 0 1px rgba(255,255,255,.45),
                         0 12px 36px rgba(36,25,25,.16); }
    .url { left: 0; right: 0; margin: auto; width: max-content; top: 330px; padding: 24px 36px;
           display: flex; align-items: center; gap: 18px; font-size: 44px; font-weight: 500; color: #241919;
           border-radius: 999px; }
    .url i { width: 22px; height: 22px; border-radius: 50%; background: #7A1424; display: block; flex: none; }
'''

# ---------------------------------------------------------------- camera
# One transform on her plate (+ the matte, so the cut-out stays on her):
# screen = s * p + (x, y), origin 0 0. A target point p of the source frame
# lands at (540, 900), clamped so the frame always covers the canvas.
CX, CY = 540, 900


def cam(s, px, py):
    x = min(0.0, max(1080 - 1080 * s, CX - s * px))
    y = min(0.0, max(1920 - 1920 * s, CY - s * py))
    return s, round(x, 1), round(y, 1)


def cset(t, s, px, py):
    s, x, y = cam(s, px, py)
    js(u'  tl.set(PUSH, {scale: %.3f, x: %s, y: %s}, %.3f);' % (s, x, y, t))


def czoom(t, s, px, py, d=0.7, ease="back.out(1.2)"):
    s, x, y = cam(s, px, py)
    js(u'  tl.to(PUSH, {scale: %.3f, x: %s, y: %s, duration: %.2f, ease: "%s"}, %.3f);' % (s, x, y, d, ease, t))


js(u'  gsap.set(PUSH, {transformOrigin: "0px 0px"});')
# hook: her to camera; one slow smooth push on «щоб ти»
cset(0.0, 1.0, 540, 900)
czoom(S(u"щоб ти", 3.66) - 0.1, 1.08, 540, 760, d=0.9, ease="power2.inOut")
# «Погнали!»: the one hard punch-in (accent)
cset(R(8.05), 1.22, 540, 700)
# each screen step: the cut lands a little in, then a smooth push onto what she clicks
STEPS = [  # (clip src_in, start framing, push at raw t, push framing)
    (21.85, (1.0, 540, 960), 23.15, (1.6, 500, 960)),       # address bar: openrouter.ai
    (28.30, (1.15, 500, 900), 29.6, (1.7, 520, 790)),        # Dashboard
    (32.75, (1.2, 800, 820), 33.0, (1.6, 800, 820)),         # account
    (35.75, (1.15, 540, 840), 36.85, (1.55, 540, 840)),      # Credits
    (44.85, (1.2, 640, 1000), 45.5, (1.55, 640, 1000)),      # the button, min $5
    (49.70, (1.1, 540, 950), 51.2, (1.5, 450, 970)),         # Claude -> Plugins
    (54.65, (1.2, 650, 1000), 55.15, (1.75, 650, 990)),      # Add
    (62.00, (1.2, 680, 1080), 63.1, (1.6, 760, 1060)),       # Add custom connector
    (80.15, (1.2, 520, 950), 80.7, (1.6, 480, 950)),         # paste the URL here
    (88.10, (1.45, 680, 1180), 88.2, (1.6, 700, 1200)),      # Continue
    (95.05, (1.3, 520, 900), 95.3, (1.6, 500, 890)),         # name: OpenRouter
    (103.15, (1.2, 530, 1000), 103.6, (1.6, 530, 1000)),     # authorization
    (114.30, (1.15, 540, 800), 115.6, (1.65, 640, 770)),     # Permissions tab
    (118.60, (1.2, 720, 1040), 119.0, (1.6, 760, 1040)),     # Needs approval
    (124.45, (1.3, 560, 1080), 124.7, (1.65, 560, 1070)),    # Always allow
]
for src, a, tz, b in STEPS:
    cset(R(src), *a)
    czoom(R(tz), *b)
czoom(R(96.85), 1.7, 560, 1045, d=0.6, ease="power2.inOut")       # ... and its Add button
czoom(R(125.85), 1.15, 600, 1150, d=0.8, ease="power2.inOut")      # pull out: every row is Always allow
# CTA: back to her, a slow smooth push
cset(R(9.40), 1.0, 540, 900)
czoom(R(9.40) + 0.4, 1.08, 540, 760, d=0.9, ease="power2.inOut")

# key-mech on every click step (CHECKLIST 13: no tonal ticks)
for w, near in [(u"openrouter.ai", 9.60), (u"дашборд.", 13.32), (u"акаунт.", 14.78), (u"Credits.", 16.41),
                (u"кнопку", 18.21), (u"Plugins.", 22.41), (u"Add.", 24.27), (u"Add", 26.03),
                (u"сюди.", 29.33), (u"Continue.", 29.66), (u"Add.", 33.20), (u"авторизацію.", 34.49),
                (u"permissions.", 37.25), (u"Needs", 38.66), (u"Always", 39.99)]:
    g.sfx("key-mech", S(w, near))
g.sfx("whoosh-short", R(21.85) - 0.15)       # hook -> screen

# 1 · BEHIND — «OpenRouter» (the subject, the cover frame) ---------------------
t_or, e_cl = S(u"OpenRouter", 2.51), E(u"Claude,", 3.22)
B.append(u'        <div id="bw1" class="big hid fit" data-layout-allow-occlusion style="top:420px; font-size:200px">OpenRouter</div>')
g.matte("b1", round(t_or - 0.45, 3), round(e_cl + 1.1 - (t_or - 0.45), 3))
js(u'  rise("#bw1", %.3f); sink("#bw1", %.3f);' % (t_or - 0.15, e_cl + 0.55))
g.sfx("whoosh-short", t_or - 0.15)
BLACKOUT.append((t_or - 0.03, E(u"OpenRouter", 2.51)))

# 2 · ABOVE — the link she pastes, as clean text (read off her own screen) ------
t_vst, t_cont = S(u"Вставляємо", 27.25), S(u"Continue.", 29.66)
F.append(u'        <div id="url" class="glass url hid"><i></i>https://mcp.openrouter.ai/mcp</div>')
js(u'  rise("#url", %.3f); sink("#url", %.3f);' % (S(u"посилання", 28.53) - 0.15, t_cont - 0.05))
g.sfx("pop", S(u"посилання", 28.53) - 0.15)

# 3 · meme — after the last click: every row on Always allow, done -------------
g.meme(F, J, "35", R(125.95), dur=1.05)

# 4 · CTA — «Підпишись» pill in the subtitle band --------------------------------
t_pid = S(u"підпишись.", 44.20)
F.append(u'''        <div id="ctp" class="pill hid" style="left:0; right:0; margin:auto; width:max-content; top:1404px;
             font-size:52px; padding:28px 60px">Підпишись</div>''')
js(u'  pop("#ctp", %.3f);' % (t_pid - 0.05))
g.sfx("pop", t_pid - 0.05)
BLACKOUT.append((t_pid - 0.05, DUR))

# captions + titles: never wider than 920 px (CHECKLIST 5) — shrink to fit
FIT = u'''
  (function () {
    var c = document.createElement("canvas").getContext("2d");
    document.querySelectorAll(".wc, .fit").forEach(function (el) {
      var cs = getComputedStyle(el), fs = parseFloat(cs.fontSize);
      c.font = cs.fontWeight + " " + fs + "px " + cs.fontFamily;
      var w = c.measureText(el.textContent).width + (parseFloat(cs.letterSpacing) || 0) * el.textContent.length;
      if (w > 920) el.style.fontSize = (fs * 920 / w).toFixed(1) + "px";
    });
  })();'''


def main():
    chunks = g.chunks(CAPS)
    doc = g.document(title=u"Reel 94 — OpenRouter до Claude", plate="assets/base.mp4",
                     behind="\n".join(B), front="\n".join(F),
                     js=FIT + "\n" + "\n".join(J), chunks=chunks, blackout=BLACKOUT,
                     extra_css=EXTRA, push=False)
    g.write(HERE, doc)
    print("index.html  %d caption chunks, %d sfx cues, %d mattes" % (len(chunks), len(g.cues), len(g.mattes)))


main()
