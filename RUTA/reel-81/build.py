# -*- coding: utf-8 -*-
"""Reel 81 — «Usage у Claude» (a ~14 s reminder: check Usage, the resets doubled your limit).
Posts Sun 13 Dec 2026. Batch 2026-12-02 (raw 20261202_122053), level: normal, but short and
simple (orchestrator: "keep it short and simple").

Chain: behind «Перевір свій Usage» (cover frame) -> her pointing up lands on a Claude Usage
card: the weekly-limit bar empties on «оновлення» («Reset») -> meme «НІХУЯ СОБІ» on «вдвічі
більше Клода» -> CTA pill «Перевір свій Usage» in the subtitle band.

usage: python3 build.py   (then: sh work/b1021/mattes.sh 81; python3 tools/sfx.py mix 81)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gstyle import G, Words, load_caps, mark  # noqa: E402

NN = "81"
DUR = 13.750           # (413 plate frames - 0.5) / 30, floored
g = G(dur=DUR, reel=NN)

FIX = {
    u"легіне": u"лагідне", u"юзич": u"Usage", u"різи.": u"resets.",
    u"теж": u"тижневого", u"найвого": None,
}
CAPS = load_caps(NN, FIX)
W = Words(CAPS)
S, E = W.s, W.e
g.cta_start = S(u"тому обов'язково", 12.61)

B, P, F, C, J = [], [], [], [], []
BLACKOUT, PLACE = [], []


def js(s):
    J.append(s)


EXTRA = u""

# 1 · BEHIND — «Перевір свій Usage», the cover frame ---------------------------------
B.append(u'        <div id="bw1" class="big hid" data-layout-allow-occlusion style="top:410px; font-size:140px">Перевір свій<br>Usage</div>')
g.matte("b1", 0.0, 2.6)
js(u'  rise("#bw1", %.3f); sink("#bw1", %.3f);' % (0.12, S(u"Клоді", 2.81) - 0.2))
g.sfx("whoosh-short", 0.12)
BLACKOUT.append((S(u"Usage", 1.93) - 0.03, E(u"Usage", 1.93)))

# 2 · ABOVE — a Claude Usage card: the weekly limit resets on «оновлення» -------------
# No screenshot from her: a clean, plausible card with only the words she says (Usage,
# the weekly limit, reset). No numbers.
c0 = S(u"Це", 5.44) - 0.1
c1 = E(u"ліміту.", 7.88) + 0.25
t_onov = S(u"оновлення", 5.96)
F.append(u'''        <div id="uc" class="card hid" style="left:0; right:0; margin:auto; width:640px; top:318px; padding:30px 36px">
          <div class="uh">%s<span>Usage</span></div>
          <div class="ur"><b>Тижневий ліміт</b><em id="rs">Reset</em></div>
          <div class="ub"><u id="bar"></u></div>
        </div>''' % mark("claude", 34))
EXTRA += u"""
    #uc .uh { display: flex; align-items: center; gap: 14px; font-size: 40px; font-weight: 700; margin-bottom: 22px; }
    #uc .uh .mark { color: #D97757; }
    #uc .ur { display: flex; justify-content: space-between; align-items: center; font-size: 32px; margin-bottom: 16px; }
    #uc .ur b { font-weight: 500; color: #241919; }
    #uc .ur em { font-style: normal; font-size: 28px; font-weight: 500; color: #fff; background: #7A1424;
                 border-radius: 999px; padding: 6px 20px; opacity: 0; }
    #uc .ub { height: 26px; border-radius: 13px; background: #F1E7E7; overflow: hidden; }
    #uc .ub u { display: block; height: 26px; width: 92%; border-radius: 13px; background: #7A1424; }
"""
js(u'  pop("#uc", %.3f);' % c0)
js(u'  tl.to("#bar", {width: "3%%", duration: .7, ease: "power3.inOut"}, %.3f);' % (t_onov - 0.05))
js(u'  tl.fromTo("#rs", {opacity: 0, scale: .6}, X({opacity: 1, scale: 1, duration: .45, ease: POP}), %.3f);' % (t_onov + 0.45))
js(u'  out("#uc", %.3f);' % c1)
g.sfx("pop", c0); g.sfx("whoosh-short", t_onov - 0.05); g.sfx("ping", t_onov + 0.45)

# 3 · MEME — «НІХУЯ СОБІ» on «вдвічі більше Клода» -------------------------------------
g.meme(F, J, "30", E(u"Клода", 10.79) + 0.08, dur=1.1)

# 4 · CTA — «Перевір свій Usage» pill in the subtitle band ------------------------------
t_cta = S(u"тому обов'язково", 12.61)
F.append(u'''        <div id="ctp" class="pill hid" style="left:0; right:0; margin:auto; width:max-content; top:1404px;
             font-size:46px; padding:28px 56px">%s Перевір свій Usage</div>''' % mark("claude", 40))
EXTRA += u"\n    #ctp .mark { color: #fff; }\n"
js(u'  pop("#ctp", %.3f);' % (t_cta - 0.05))
g.sfx("pop", t_cta - 0.05)
BLACKOUT.append((t_cta - 0.08, DUR))


def main():
    chunks = g.chunks(CAPS, place=PLACE)
    doc = g.document(title=u"Reel 81 — Usage у Claude", plate="assets/base.mp4",
                     behind="\n".join(B), panel="\n".join(P), front="\n".join(F), cover="\n".join(C),
                     js="\n".join(J), chunks=chunks, blackout=BLACKOUT, extra_css=EXTRA)
    g.write(HERE, doc)
    print("index.html  %d caption chunks, %d sfx cues, %d mattes, %d memes" % (len(chunks), len(g.cues), len(g.mattes), len(g.memes)))


main()
