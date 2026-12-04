# -*- coding: utf-8 -*-
"""Reel 91 — «Мій додаток нарешті в плюсі». Posts Sat 12 Dec 2026.
Batch 2026-12-02 (raw 20261202_124927), level: LESS (her call) — behind-me words,
two graphic moments (her real Ruta-app stats screenshots), two memes; her own
cuts and punch-ins carry the pacing.

Chain: behind «Мій додаток / вийшов у плюс» (cover frame) -> her cuts -> meme
«я перезвоню» when people just switch the trial off -> her cuts (Supabase,
the big problem) -> behind «OpenRouter» on «через OpenRouter» -> meme «я дебільна
дебілка» on «я якось пропустила цей момент» -> her cuts (Anthropic, Whisper) ->
FULL: her real stats screenshot in a card, slow zoom to «Платять 13» on «підняла
оплати», pan to «38 з 106» on «вас там більше ста» -> her money screenshot, slow
zoom to the circled «+$10.85» on «вийшов у плюс аж на цілих 10 доларів» -> CTA
pill «Пиши «Рута» в коментарях».

usage: python3 build.py   (then: sh work/b1021/mattes.sh 91; python3 tools/sfx.py mix 91)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gstyle import G, Words, load_caps  # noqa: E402

NN = "91"
DUR = 102.683          # (3081 plate frames - 0.5) / 30, floored
g = G(dur=DUR, reel=NN)

FIX = {
    u"вистані": u"останньому", u"Супабейс": u"Supabase", u"Далел": u"додаток",
    u"Кожну": u"кожну", u"виявляйте!": u"виявляється,", u"«Корусела»": u"каруселей",
    u"знесла": u"знизила", u"у вас": u"вас", (u"100", 88.8): u"ста", u"трайл": u"тріал",
    (u"людей", 89.0): u"людей,", (u"20", 56.9): u"20,",
}
CAPS = load_caps(NN, FIX)
W = Words(CAPS)
S, E = W.s, W.e
g.cta_start = S(u"Як,", 97.5)

B, P, F, C, J = [], [], [], [], []
BLACKOUT = []


def js(s):
    J.append(s)


EXTRA = u""

# 1 · BEHIND — the cover: «Мій додаток / вийшов у плюс» ------------------------------
# Her head top on this punch-in ≈ y 460: two lines at 108 px from y 290 end ≈ 485,
# so her hair takes the bottom quarter of «вийшов у плюс» and no more.
t_cov_out = S(u"доларів", 3.1) - 0.1
B.append(u'        <div id="bw1" class="big" data-layout-allow-occlusion style="top:290px; font-size:108px">Мій додаток<br>вийшов у плюс</div>')
g.matte("b1", 0.0, t_cov_out + 0.5)
js(u'  sink("#bw1", %.3f);' % t_cov_out)

# 2 · MEME — «я перезвоню»: after 14 free days, many just switch the trial off ---------
t_zrob = E(u"зробив.", 22.6)
g.meme(F, J, "32", t_zrob + 0.08, dur=1.15)

# 3 · BEHIND — «OpenRouter» (all the ideas went through it, on Gemini) -------------------
t_or, t_gem_e = S(u"OpenRouter,", 51.1), E(u"Gemini,", 52.9)
B.append(u'        <div id="bw2" class="big hid" data-layout-allow-occlusion style="top:400px; font-size:160px">OpenRouter</div>')
g.matte("b2", t_or - 0.35, t_gem_e - t_or + 0.9)
js(u'  rise("#bw2", %.3f); sink("#bw2", %.3f);' % (t_or - 0.25, t_gem_e + 0.1))
g.sfx("whoosh-short", t_or - 0.25)
BLACKOUT.append((t_or - 0.03, E(u"OpenRouter,", 51.1)))

# 4 · MEME — «я дебільна дебілка» on «і я якось пропустила цей момент» -----------------
t_mom = E(u"момент,", 54.9)
g.meme(F, J, "58", t_mom + 0.08, dur=1.15)

# 5 · FULL — her two real screenshots from the Ruta app, a phone-like frame, a slow camera --
# Proof is a screenshot (STYLE §4a): the images are hers, untouched, circles included.
# The frame (white rim, 3D tilt on entry) stays put above the caption band (y 290-1350);
# the image moves inside it, so a zoom never runs under the captions.
f0 = S(u"трохи", 84.8) - 0.15
t_opl, t_bil = S(u"оплати,", 85.7), S(u"більше", 88.2)
t_dod, t_plus, t_10 = S(u"І", 91.0), S(u"плюс", 92.1), S(u"10", 93.1)
f1 = E(u"доларів.", 93.4) + 0.45
IW, IH = 832, 1032                 # the frame's inner window (860 x 1060 minus a 14 px rim)
C.append(u"""
        <div id="stage">
          <div id="fa" class="frm"><img id="ia" src="assets/shots/stats.jpg"></div>
          <div id="fb" class="frm"><img id="ib" src="assets/shots/money.jpg"></div>
        </div>""")
EXTRA += u"""
    #cover { overflow: hidden; background: radial-gradient(120% 80% at 50% 35%, #FFFFFF 0%, #F6EFEF 70%, #F1E7E7 100%); }
    #stage { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; perspective: 2400px; }
    .frm { position: absolute; left: 110px; top: 290px; width: 860px; height: 1060px; overflow: hidden;
           border: 14px solid #FFFFFF; border-radius: 56px; background: #F8F8F8; will-change: transform;
           box-shadow: 0 2px 6px rgba(36,25,25,.10), 0 30px 80px rgba(36,25,25,.22); }
    .frm img { position: absolute; left: 0; top: 0; width: 1080px; transform-origin: 0 0; will-change: transform; }
"""


def view(px, py, s, ih):
    """image transform that puts native pixel (px, py) at the window centre at scale s;
    (None, None) = the whole image, fitted"""
    if px is None:
        s = IW / 1080.0
        return (0, round((IH - ih * s) / 2.0, 1), round(s, 4))
    return (round(IW / 2.0 - s * px, 1), round(IH / 2.0 - s * py, 1), s)


AFIT, A13, A38 = view(None, None, 0, 1059), view(280, 760, 1.3, 1059), view(300, 290, 1.3, 1059)
BFIT, BP = view(None, None, 0, 1070), view(790, 770, 1.35, 1070)
V = {"f0": f0, "opl": t_opl, "bil": t_bil, "dod": t_dod, "plus": t_plus}
V = dict((k, "%.3f" % v) for k, v in V.items())
for nm, z in (("af", AFIT), ("a13", A13), ("a38", A38), ("bf", BFIT), ("bp", BP)):
    V[nm + "x"], V[nm + "y"], V[nm + "s"] = z
js(u"""
  gsap.set("#ia", {x: %(afx)s, y: %(afy)s, scale: %(afs)s});
  gsap.set("#ib", {x: %(bfx)s, y: %(bfy)s, scale: %(bfs)s});
  gsap.set("#fa", {transformOrigin: "50%% 50%%", y: 260, scale: .86, rotationX: 22, rotationY: -16, rotationZ: 4});
  gsap.set("#fb", {transformOrigin: "50%% 50%%", x: 900, rotationY: -30, rotationZ: -3, autoAlpha: 0});
  tl.to("#fa", {y: 0, scale: 1, rotationX: 0, rotationY: 0, rotationZ: 0, duration: 1.2, ease: "power3.out"}, %(f0)s + .1);
  tl.to("#ia", {x: %(a13x)s, y: %(a13y)s, scale: %(a13s)s, duration: 1.8, ease: "power2.inOut"}, %(opl)s - .5);
  tl.to("#ia", {x: %(a38x)s, y: %(a38y)s, scale: %(a38s)s, duration: 1.4, ease: "power2.inOut"}, %(bil)s - .7);
  tl.to("#ia", {x: %(a38x)s - 15, y: %(a38y)s - 15, scale: %(a38s)s * 1.05, duration: 1.8, ease: "none"}, %(bil)s + .7);
  tl.to("#fa", {x: -900, rotationY: 30, rotationZ: 3, autoAlpha: 0, duration: .6, ease: "power2.in"}, %(dod)s - .25);
  tl.to("#fb", {x: 0, rotationY: 0, rotationZ: 0, autoAlpha: 1, duration: .8, ease: "power3.out"}, %(dod)s - .1);
  tl.to("#ib", {x: %(bpx)s, y: %(bpy)s, scale: %(bps)s, duration: 1.4, ease: "power2.inOut"}, %(plus)s - .2);
  tl.to("#ib", {x: %(bpx)s - 20, y: %(bpy)s - 20, scale: %(bps)s * 1.05, duration: 1.0, ease: "none"}, %(plus)s + 1.2);
""" % V)
js(u"  full(%.3f, %.3f);" % (f0, f1))
g.sfx("whoosh-short", f0); g.sfx("whoosh-short", t_dod - 0.25); g.sfx("kaching", t_10)
g.sfx("whoosh-short", f1)

# 6 · CTA — «Пиши «Рута» в коментарях» pill in the subtitle band -------------------------
t_pyshy = S(u"то пиши", 99.4)
F.append(u'''        <div id="ctp" class="pill hid" style="left:0; right:0; margin:auto; width:max-content; top:1404px;
             font-size:46px; padding:28px 56px">Пиши «Рута» в коментарях</div>''')
js(u'  pop("#ctp", %.3f);' % (t_pyshy - 0.1))
g.sfx("pop", t_pyshy - 0.1)
BLACKOUT.append((t_pyshy - 0.05, DUR))


def main():
    chunks = g.chunks(CAPS)
    doc = g.document(title=u"Reel 91 — мій додаток у плюсі", plate="assets/base.mp4",
                     behind="\n".join(B), panel="", front="\n".join(F), cover="\n".join(C),
                     js="\n".join(J), chunks=chunks, blackout=BLACKOUT, extra_css=EXTRA)
    g.write(HERE, doc)
    print("index.html  %d caption chunks, %d sfx cues, %d mattes, %d memes" % (len(chunks), len(g.cues), len(g.mattes), len(g.memes)))


main()
