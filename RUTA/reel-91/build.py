# -*- coding: utf-8 -*-
"""Reel 91 — «Чи працює все це в ChatGPT?». Batch 2026-12-15 (raw 20261215_133501).
STYLE.md §00 + her review of reel 61; skeleton from reel-61/build.py.

Chain: behind «ChatGPT» (cover) -> glass card ChatGPT = Claude -> meme 60 on
«Трошки анатомії» -> HALF: the scheme, монтаж з ШІ = [правила / інструкції /
інструменти] + [модель] -> FULL: that left box becomes ONE file, the camera pulls
back and copies of it fly into ChatGPT / Claude / Gemini, each gets a tick on
«змонтує» -> behind «Opus» -> meme 39 on «працьовитіші» -> CTA: Claude vs ChatGPT
card + «Напиши в коментарі» pill, which turns into «Підпишись».

usage: python3 build.py   (then: sh work/b1021/mattes.sh 91; python3 tools/sfx.py mix 91)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gstyle import G, Words, load_caps, mark  # noqa: E402

NN = "91"
DUR = 39.083           # (1173 plate frames - 0.5) / 30
g = G(dur=DUR, reel=NN)
g.PANEL_TOP = 760      # panel captions: bottom ≈ 878, her pushed hair at ≈ 920

FIX = {
    u"клоді": u"Клоді.", u"Метаж": u"Монтаж", u"интелекту": u"інтелекту", u"часів.": u"частин.",
    u"передовіряють": u"перетворюють", u"серевідею": u"сире відео", u"вже": u"же",
    (u"на", 19.1): u"дати", (u"ті", 19.4): None, u"АІ": u"AI", u"шо))": u"що,",
    u"Прямо!": u"прямо", u"От": u"от", u"клод": u"Клод", u"чатgpt)": u"ChatGPT.",
    u"коментарі": u"коментарі,", u"підпишись": u"підпишись!",
}
CAPS = load_caps(NN, FIX)
W = Words(CAPS)
S, E = W.s, W.e

B, P, F, C, J = [], [], [], [], []
BLACKOUT, PLACE, HALF = [], [], []
g.cta_start = S(u"До", 33.20)


def js(s):
    J.append(s)


P.append(u'<svg class="sk" id="skP" data-layout-allow-occlusion width="1080" height="1240" viewBox="0 0 1080 1240"></svg>')

EXTRA = u'''
    .vs { left: 0; right: 0; margin: auto; width: max-content; top: 330px; padding: 26px 40px;
          display: flex; align-items: center; gap: 26px; font-size: 44px; font-weight: 700; color: #241919; }
    .vs .m { display: flex; align-items: center; gap: 16px; }
    .vs .m .mark { color: #7A1424; }
    .vs .eq { font-size: 54px; color: #7A1424; font-weight: 500; }
    .vsw { background: #fff; border-radius: 40px;
           box-shadow: 0 1px 3px rgba(36,25,25,.10), 0 10px 30px rgba(36,25,25,.14); }
'''

# 1 · BEHIND — «ChatGPT», the hook and the cover frame ---------------------------------
t_gpt, e_gpt = S(u"ChatGPT,", 2.49), E(u"ChatGPT,", 2.49)
t_prac = S(u"працювати", 3.57)
B.append(u'        <div id="bw1" class="big hid" data-layout-allow-occlusion style="top:430px; font-size:210px">ChatGPT</div>')
g.matte("b1", 0.0, 3.6)
js(u'  tl.set("#bw1", {autoAlpha: 1}, 0); sink("#bw1", %.3f);' % (t_prac - 0.15))
BLACKOUT.append((t_gpt - 0.03, e_gpt))

# 2 · ABOVE — glass card: ChatGPT = Claude («так само, як і в Клоді») ---------------------
t_tak, t_klodi = S(u"так", 4.17), S(u"Клоді.", 5.37)
F.append(u'''
        <div id="eq1" class="glass vs hid">
          <span class="m">%s ChatGPT</span><span class="eq">=</span>
          <span class="m hid" id="eq1c">%s Claude</span>
        </div>''' % (mark("openai", 56), mark("claude", 56)))
js(u'  rise("#eq1", %.3f); pop("#eq1c", %.3f); sink("#eq1", %.3f);' % (t_tak - 0.1, t_klodi - 0.1, S(u"Трошки", 5.77) + 0.45))
g.sfx("pop", t_tak - 0.1); g.sfx("click-soft", t_klodi - 0.1)

# 3 · MEME — «Трошки анатомії» -> the conspiracy board (over-explaining) ---------------------
g.meme(F, J, "60", E(u"анатомії:", 6.32) + 0.1, dur=1.1)

# 4 · HALF — the scheme: монтаж з ШІ = набір правил + модель ---------------------------------
k0 = E(u"анатомії:", 6.32) + 1.22
k1 = S(u"Тобто", 16.83) + 0.25          # the full screen rises over it from Тобто - 0.1
HALF.append((k0, k1))
t_chast, t_nabir = S(u"частин.", 9.06), S(u"набір", 9.98)
t_pr, t_ins, t_inst = S(u"правил", 10.34), S(u"інструкцій", 10.86), S(u"інструментів,", 11.58)
t_kanh, t_mod = S(u"канхфєтку,", 13.60), S(u"модель,", 14.71)
js(u'''
  sketch("h0", "skP"); label("h0", 540, 360, "монтаж з ШІ =", {size: 64});
  draw("h0", %.3f);
  sketch("h1", "skP"); box("h1", 80, 420, 500, 300, {seed: 3, fill: true});
  draw("h1", %.3f);
  sketch("h1a", "skP"); label("h1a", 330, 505, "правила", {size: 54}); draw("h1a", %.3f);
  sketch("h1b", "skP"); label("h1b", 330, 590, "інструкції", {size: 54}); draw("h1b", %.3f);
  sketch("h1c", "skP"); label("h1c", 330, 675, "інструменти", {size: 54}); draw("h1c", %.3f);
  sketch("h2", "skP"); label("h2", 650, 600, "+", {size: 96, color: "#7A1424"});
  box("h2", 720, 490, 280, 170, {seed: 9}); label("h2", 860, 590, "модель", {size: 56});
  draw("h2", %.3f);
''' % (k0 + 0.5, t_nabir - 0.25, t_pr, t_ins, t_inst, t_mod - 0.3))
g.sfx("whoosh-short", k0); g.sfx("click-soft", t_nabir); g.sfx("click-soft", t_mod)

# 5 · FULL — one file, any model: the camera pulls back, copies fly into each ----------------
f0 = S(u"Тобто", 16.83) - 0.1
f1 = E(u"змонтує!", 21.66) + 0.15
t_fail, t_bud, t_zmon = S(u"файл,", 18.66), S(u"будь-якій", 19.84), S(u"змонтує!", 21.66)
MODELS = [("openai", "ChatGPT"), ("claude", "Claude"), ("googlegemini", "Gemini")]
cards = []
for i, (slug, name) in enumerate(MODELS):
    x = 20 + i * 300
    cards.append(u'''
            <div class="mc hid" id="mc%d" style="left:%dpx;top:560px">%s<b>%s</b>
              <span class="tick hid" id="tk%d"></span><span class="dc hid" id="dc%d"></span></div>''' % (i, x, mark(slug, 92), name, i, i))
C.append(u"""
        <div id="stage">
          <div id="win">
            <div id="file">
              <div class="fh"><span class="ic"></span>файл</div>
              <div class="fr"><i></i>правила</div>
              <div class="fr"><i></i>інструкції</div>
              <div class="fr"><i></i>інструменти</div>
            </div>%s
            <div class="fly" id="fl0"></div><div class="fly" id="fl1"></div><div class="fly" id="fl2"></div>
          </div>
        </div>""" % "".join(cards))
EXTRA += u"""
    #cover { background: radial-gradient(120% 80% at 50% 35%, #FFFFFF 0%, #F6EFEF 70%, #F1E7E7 100%); }
    #stage { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; perspective: 2200px; }
    #win { position: absolute; left: 0; top: 0; width: 900px; height: 820px;
           transform-origin: 0 0; will-change: transform; font-family: "Google Sans", sans-serif; }
    #win > div { position: absolute; }
    #file { left: 210px; top: 20px; width: 480px; height: 400px; background: #fff; border-radius: 32px;
            box-shadow: 0 2px 6px rgba(36,25,25,.10), 0 30px 80px rgba(36,25,25,.20); padding: 34px 40px; }
    #file .fh { display: flex; align-items: center; gap: 18px; font-size: 40px; font-weight: 700; color: #241919;
                padding-bottom: 22px; margin-bottom: 18px; border-bottom: 2px solid #F1E7E7; }
    .ic { width: 46px; height: 58px; border-radius: 8px 22px 8px 8px; background: #7A1424; display: inline-block; flex: none; }
    #file .fr { display: flex; align-items: center; gap: 18px; font-size: 38px; font-weight: 500; color: #574142;
                padding: 14px 0; }
    #file .fr i { width: 16px; height: 16px; border-radius: 50%; background: #7A1424; flex: none; }
    .mc { width: 260px; height: 240px; background: #fff; border-radius: 32px; display: flex; flex-direction: column;
          align-items: center; justify-content: center; gap: 20px; color: #7A1424;
          box-shadow: 0 1px 3px rgba(36,25,25,.10), 0 16px 40px rgba(36,25,25,.14); }
    .mc b { font-size: 38px; font-weight: 700; color: #241919; }
    .mc .tick { position: absolute; right: -14px; top: -14px; width: 64px; height: 64px; border-radius: 50%;
                background: #7A1424; box-shadow: 0 6px 16px rgba(122,20,36,.3); }
    .mc .tick::after { content: ""; position: absolute; left: 22px; top: 11px; width: 14px; height: 28px;
                       border: solid #fff; border-width: 0 6px 6px 0; transform: rotate(45deg); }
    .mc .dc { position: absolute; left: -12px; top: -16px; width: 40px; height: 50px; border-radius: 6px 18px 6px 6px;
              background: #7A1424; }
    .fly { left: 430px; top: 200px; width: 40px; height: 50px; border-radius: 6px 18px 6px 6px; background: #7A1424;
           opacity: 0; visibility: hidden; }
"""


def cam(px, py, sc, cx=540, cy=800):
    # the window scales about its own centre (450, 410): a point p of it lands at O + s*(p - O) + (x, y)
    return (round(cx - 450 - sc * (px - 450), 1), round(cy - 410 - sc * (py - 410), 1))


FILE = (1.55,) + cam(450, 220, 1.55)
WIDE = (1.08,) + cam(450, 410, 1.08)
js(u"""
  gsap.set("#win", {transformOrigin: "450px 410px"});
  gsap.set("#win", {x: %(fx)s, y: %(fy)s + 260, scale: %(fs)s * .86, rotationX: 22, rotationY: -18, rotationZ: 4});
  tl.to("#win", {x: %(fx)s, y: %(fy)s, scale: %(fs)s, rotationX: 8, rotationY: -10, rotationZ: 2, duration: 1.2, ease: "power3.out"}, %(f0)s + .1);
  tl.to("#win", {rotationX: 5, rotationY: -5, rotationZ: 1, duration: 1.6, ease: "sine.inOut"}, %(f0)s + 1.3);
  tl.to("#win", {x: %(wx)s, y: %(wy)s, scale: %(ws)s, rotationX: 6, rotationY: 9, rotationZ: -1, duration: 1.2, ease: "power3.inOut"}, %(bud)s - .55);
""" % {"fx": FILE[1], "fy": FILE[2], "fs": FILE[0], "wx": WIDE[1], "wy": WIDE[2], "ws": WIDE[0],
       "f0": "%.3f" % f0, "bud": "%.3f" % t_bud})
for i in range(3):
    t = t_bud + 0.05 + i * 0.22
    js(u'  tl.fromTo("#mc%d", {autoAlpha: 0, y: 60, scale: .9}, X({autoAlpha: 1, y: 0, scale: 1, duration: .55, ease: POP}), %.3f);' % (i, t - 0.35))
    # a copy of the file leaves the file and lands on the card's corner
    js(u'  tl.fromTo("#fl%d", {autoAlpha: 1, x: 0, y: 0, scale: 1.4}, X({x: %d, y: %d, scale: 1, duration: .6, ease: "power2.inOut"}), %.3f);'
       % (i, 20 + i * 300 - 12 - 430, 560 - 16 - 200, t + 0.25))
    js(u'  tl.set("#fl%d", {autoAlpha: 0}, %.3f); tl.set("#dc%d", {autoAlpha: 1}, %.3f);' % (i, t + 0.85, i, t + 0.85))
    js(u'  pop("#tk%d", %.3f);' % (i, t_zmon - 0.05 + i * 0.12))
js(u"  full(%.3f, %.3f);" % (f0, f1))
g.sfx("whoosh-short", f0); g.sfx("whoosh-short", t_bud - 0.55); g.sfx("pop", t_bud + 0.3)
g.sfx("click", t_zmon); g.sfx("whoosh-short", f1)

# 6 · BEHIND — «Opus» ------------------------------------------------------------------------
t_op, e_op = S(u"Опус", 23.64), E(u"Опус", 23.64)
B.append(u'        <div id="bw2" class="big hid" data-layout-allow-occlusion style="top:430px; font-size:240px">Opus</div>')
g.matte("b2", round(t_op - 0.6, 3), 3.0)
js(u'  rise("#bw2", %.3f); sink("#bw2", %.3f);' % (t_op - 0.35, S(u"взагалі", 25.34) + 0.1))
g.sfx("whoosh-short", t_op - 0.35)
BLACKOUT.append((t_op - 0.03, e_op))

# 7 · MEME — «працьовитіші» -> «батя, я стараюсь» ------------------------------------------------
g.meme(F, J, "39", E(u"працьовитіші,", 28.40) + 0.1, dur=1.0)

# 8 · CTA — «напиши в коментарі» pill; Claude vs ChatGPT; «підпишись» ---------------------------
t_nap, t_por, t_i = S(u"напиши", 33.68), S(u"порівняти", 34.84), S(u"І", 37.67)
t_pid = S(u"підпишись!", 38.42)
F.append(u'''
        <div id="vs" class="vs vsw hid" style="position:absolute">
          <span class="m">%s Claude</span><span class="eq">vs</span><span class="m">%s ChatGPT</span>
        </div>''' % (mark("claude", 56), mark("openai", 56)))
F.append(u'''        <div id="ctp" class="pill hid" style="left:0; right:0; margin:auto; width:max-content; top:1404px;
             font-size:46px; padding:28px 56px">Напиши в коментарі</div>''')
F.append(u'''        <div id="ctp2" class="pill hid" style="left:0; right:0; margin:auto; width:max-content; top:1404px;
             font-size:46px; padding:28px 56px">Підпишись</div>''')
js(u'  pop("#ctp", %.3f); rise("#vs", %.3f); sink("#vs", %.3f);' % (t_nap - 0.1, t_por - 0.1, t_i - 0.1))
js(u'  out("#ctp", %.3f); pop("#ctp2", %.3f);' % (t_i - 0.15, t_pid - 0.25))
g.sfx("pop", t_nap - 0.1); g.sfx("pop", t_por - 0.1); g.sfx("pop", t_pid - 0.25)
BLACKOUT.append((t_nap - 0.05, DUR))

# ---------------------------------------------------------------- half screens + their mattes
for i, (a, b) in enumerate(HALF):
    # the cover rises over the panel before it leaves: her cut-out is needed only until then
    g.matte("half%d" % (i + 1), round(a - 0.1, 3), round(min(b, f0 + 0.9) - a + 0.2, 3))
    js("  half(%.3f, %.3f);" % (a, b))
    PLACE.append((a + 0.4, b + 0.2, "bottom", 1920 - 760 - 118))


def main():
    chunks = g.chunks(CAPS, place=PLACE)
    doc = g.document(title=u"Reel 91 — чи працює все це в ChatGPT", plate="assets/base.mp4",
                     behind="\n".join(B), panel="\n".join(P), front="\n".join(F), cover="\n".join(C),
                     js="\n".join(J), chunks=chunks, blackout=BLACKOUT, extra_css=EXTRA)
    g.write(HERE, doc)
    print("index.html  %d caption chunks, %d sfx cues, %d mattes" % (len(chunks), len(g.cues), len(g.mattes)))
    print(" ".join(u"%s/%.2f" % (c["w"], c["s"]) for c in CAPS))


main()
