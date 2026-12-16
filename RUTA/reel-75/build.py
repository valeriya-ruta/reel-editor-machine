# -*- coding: utf-8 -*-
"""Reel 75 — «Навіщо платити за Higgsfield…» (Higgsfield vs OpenRouter).
Raw 20261215_125704. Built on reel-61's skeleton (BUILD-BRIEF, STYLE §00 + her
review of 61).

Chain: behind «Higgsfield» (cover) -> meme 07 side-eye on «кілька картинок?» ->
FULL 1 the OpenRouter model page: Nano Banana, zoom to «$0.04 / image» on
«4 центи», «< 2 ₴» on «гривні» -> behind «OpenRouter» -> shuffle of the models
she names -> HALF 1 the scheme: $5 on the balance -> 4¢ per picture, «$15–20 /
місяць» struck on «наперед» -> FULL 2 Claude with the OpenRouter connector: it
writes the prompt, generates the picture, a second model next to it, the better
one ringed on «краще» -> her own coffee cup on «каву» (nothing painted) -> meme 14
on «дорожчі за картинки» -> HALF 2 the same scheme: a few photos = cents,
the subscription struck on «Higgsfield» -> CTA pill «Підпишись».

usage: python3 build.py   (then mattes.sh 75; tools/sfx.py mix 75)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gstyle import G, Words, load_caps, mark  # noqa: E402

NN = "75"
DUR = 50.783           # (1524 plate frames - 0.5) / 30
g = G(dur=DUR, reel=NN)
g.PANEL_TOP = 640      # her head top is high on this plate (≈ y 440 -> 790 pushed)

FIX = {
    u"Хіксвілл,": u"Higgsfield,", u"Хік": u"Higgsfield!", u"Сьоз.": None,
    u"що реалію": u"що реально", u"промв": u"промпт", u"каву))": u"каву",
    (u"хочеш,", 48.4): u"хочеш",
}
CAPS = load_caps(NN, FIX)
W = Words(CAPS)
S, E = W.s, W.e
g.cta_start = S(u"Підпишись,", 47.63)

B, P, F, C, J = [], [], [], [], []
BLACKOUT, PLACE, HALF = [], [], []


def js(s):
    J.append(s)


P.append(u'<svg class="sk" id="skP" data-layout-allow-occlusion width="1080" height="1240" viewBox="0 0 1080 1240"></svg>')

EXTRA = u'''
    #cover { background: radial-gradient(120% 80% at 50% 35%, #FFFFFF 0%, #F6EFEF 70%, #F1E7E7 100%); }
    #stage { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; perspective: 2200px; }
    .win { position: absolute; left: 0; top: 0; width: 600px; height: 680px; background: #fff;
           border-radius: 22px; overflow: hidden; font-family: "Google Sans", sans-serif; color: #1f1f1f;
           box-shadow: 0 2px 6px rgba(36,25,25,.10), 0 30px 80px rgba(36,25,25,.22); will-change: transform; }
    .win > div { position: absolute; }
    .win .bar { left: 0; top: 0; width: 600px; height: 64px; border-bottom: 1px solid #EEE; display: flex;
                align-items: center; gap: 10px; padding: 0 22px; font-size: 21px; font-weight: 700; }
    .win .bar .mark { width: 28px; height: 28px; color: #1f1f1f; }
    .win .bar .nav { margin-left: auto; display: flex; gap: 18px; font-size: 16px; font-weight: 500; color: #6b6b6b; }
    /* OpenRouter model page */
    .or-crumb { left: 24px; top: 78px; line-height: 1.2; font-size: 14px; color: #8a8a8a; }
    .or-t { left: 24px; top: 108px; font-size: 30px; line-height: 1.1; font-weight: 700; }
    .or-id { left: 24px; top: 154px; font-size: 15px; color: #6b6b6b; font-family: monospace; }
    .or-img { left: 24px; top: 186px; width: 552px; height: 300px; border-radius: 16px; overflow: hidden; }
    .or-price { left: 24px; top: 508px; width: 552px; height: 140px; border-radius: 16px; border: 2px solid #ECECEC;
                padding: 18px 22px; }
    .or-price .l { font-size: 16px; color: #6b6b6b; font-weight: 500; }
    .or-price .v { margin-top: 10px; font-size: 54px; font-weight: 700; letter-spacing: -.02em; }
    .or-price .v small { font-size: 22px; color: #6b6b6b; font-weight: 500; letter-spacing: 0; }
    .uah { position: absolute; right: 22px; top: 44px; background: #7A1424; color: #fff; border-radius: 30px;
           padding: 12px 22px; font-size: 30px; font-weight: 700; }
    /* a generated picture: a cup of coffee on a windowsill (pure CSS) */
    .img { position: relative; width: 100%; height: 100%;
           background: linear-gradient(160deg, #F6E3CF 0%, #E9C3A0 55%, #B98263 100%); }
    .img::before { content: ""; position: absolute; left: 8%; top: 6%; width: 38%; height: 58%; border-radius: 8px;
                   background: linear-gradient(180deg, rgba(255,255,255,.75), rgba(255,255,255,.25)); }
    .img .sill { position: absolute; left: 0; right: 0; bottom: 0; height: 26%; background: #8E5B42; }
    .img .cup { position: absolute; left: 50%; bottom: 18%; width: 26%; height: 34%; margin-left: -13%;
                background: #FFFFFF; border-radius: 6% 6% 38% 38%; box-shadow: 0 6px 14px rgba(60,30,20,.25); }
    .img .cup::before { content: ""; position: absolute; left: 6%; right: 6%; top: 4%; height: 16%;
                        border-radius: 50%; background: #5B3524; }
    .img .cup::after { content: ""; position: absolute; right: -24%; top: 24%; width: 30%; height: 34%;
                       border: 7px solid #FFFFFF; border-left: none; border-radius: 0 50% 50% 0; }
    .img .steam { position: absolute; left: 47%; bottom: 56%; width: 6%; height: 18%; border-radius: 50%;
                  border-left: 4px solid rgba(255,255,255,.8); }
    .img.b { background: linear-gradient(160deg, #EDE6E0 0%, #CDBBAE 55%, #7E6559 100%); }
    .img.b .sill { background: #5E4A40; } .img.b .cup { border-radius: 4px 4px 30% 30%; width: 30%; margin-left: -15%; }
    /* Claude chat */
    .conn { position: absolute; right: 20px; top: 14px; display: flex; align-items: center; gap: 10px;
            font-size: 15px; font-weight: 500; color: #3c3c3c; background: #F4F4F4; border-radius: 18px; padding: 6px 12px; }
    .conn em { width: 34px; height: 20px; border-radius: 10px; background: #C4C4C4; position: relative; display: block; }
    .conn em u { position: absolute; left: 2px; top: 2px; width: 16px; height: 16px; border-radius: 50%; background: #fff; }
    .msg-u { right: 22px; top: 86px; max-width: 420px; background: #F1ECE7; border-radius: 18px; padding: 12px 18px;
             font-size: 19px; line-height: 1.35; }
    .msg-c { left: 24px; top: 158px; font-size: 18px; color: #3c3c3c; }
    .prompt { left: 24px; top: 190px; width: 552px; height: 104px; border-radius: 12px; background: #F7F7F7;
              border: 1px solid #E6E6E6; padding: 12px 16px; font-family: monospace; font-size: 16px; line-height: 1.45;
              color: #2b2b2b; overflow: hidden; }
    .prompt b { color: #7A1424; font-weight: 700; font-family: "Google Sans", sans-serif; font-size: 13px;
                letter-spacing: .05em; display: block; margin-bottom: 4px; }
    .tool { left: 24px; top: 306px; font-size: 15px; color: #6b6b6b; }
    .tile { top: 336px; width: 266px; height: 300px; border-radius: 14px; overflow: hidden; background: #fff;
            border: 1px solid #E6E6E6; }
    .tile .img { height: 252px; }
    .tile .cap { position: absolute; left: 0; right: 0; bottom: 0; height: 48px; line-height: 48px; padding: 0 14px;
                 font-size: 17px; font-weight: 700; }
    .tile .ok { position: absolute; right: 12px; top: 12px; width: 40px; height: 40px; border-radius: 50%;
                background: #7A1424; color: #fff; font-size: 26px; line-height: 40px; text-align: center; font-weight: 700; }
    .shuf { top: 300px; }
    .shuf .chip .mark { width: 40px; height: 40px; color: #7A1424; }
'''

# 1 · BEHIND — «Higgsfield» (the cover frame) ----------------------------------
t_hf, e_hf = S(u"Higgsfield,", 2.99), E(u"Higgsfield,", 2.99)
B.append(u'        <div id="bw1" class="big hid" data-layout-allow-occlusion style="top:285px; font-size:180px">Higgsfield</div>')
g.matte("b1", 0.1, 4.0)
js(u'  rise("#bw1", 0.150); sink("#bw1", 3.850);')
g.sfx("whoosh-short", 0.15)
BLACKOUT.append((t_hf - 0.03, e_hf))

# meme 07 — side-eye: $15–20 a month for a few pictures?
g.meme(F, J, "07", E(u"картинок?", 4.53) + 0.0, dur=0.9)

# 2 · FULL 1 — OpenRouter's Nano Banana page; the price -------------------------
f0 = S(u"картинка", 6.42) - 0.45
t_4, t_hrn = S(u"4", 7.82), S(u"2", 9.68)
f1 = E(u"гривні!", 9.84) + 0.1
C.append(u"""
        <div id="stage">
          <div id="orw" class="win">
            <div class="bar">%(or)s OpenRouter<div class="nav"><span>Models</span><span>Chat</span><span>Rankings</span></div></div>
            <div class="or-crumb">Models / google</div>
            <div class="or-t">Google: Nano Banana</div>
            <div class="or-id">google/gemini-2.5-flash-image</div>
            <div class="or-img"><div class="img"><div class="sill"></div><div class="steam"></div><div class="cup"></div></div></div>
            <div id="orp" class="or-price"><div class="l">Price per image</div>
              <div class="v">$0.04 <small>/ image</small></div><div id="uah" class="uah hid">&lt; 2 ₴</div></div>
          </div>
          <div id="clw" class="win" style="visibility:hidden">
            <div class="bar">%(cl)s Claude<div id="conn" class="conn">%(or_s)s OpenRouter <em><u></u></em></div></div>
            <div class="msg-u">Згенеруй картинку: кава на підвіконні</div>
            <div class="msg-c hid" id="w2c">Пишу промпт і генерую:</div>
            <div class="prompt hid" id="w2p"><b>PROMPT</b><span id="w2t">cup of coffee on a sunny windowsill, soft morning light, film photo</span></div>
            <div class="tool hid" id="w2o">OpenRouter · Nano Banana</div>
            <div class="tile hid" id="t1" style="left:24px"><div class="img"><div class="sill"></div><div class="steam"></div><div class="cup"></div></div>
              <div class="cap">Nano Banana</div><div class="ok hid" id="t1k">✓</div></div>
            <div class="tile hid" id="t2" style="left:310px"><div class="img b"><div class="sill"></div><div class="steam"></div><div class="cup"></div></div>
              <div class="cap">ChatGPT</div></div>
          </div>
        </div>""" % {"or": mark("openrouter", 28), "cl": mark("claude", 28), "or_s": mark("openrouter", 18)})


def cam(px, py, sc, cx=540, cy=760):
    """the window scales about its centre (300, 340): window point p lands at (cx, cy)"""
    return (round(cx - 300 - sc * (px - 300), 1), round(cy - 340 - sc * (py - 340), 1))


def at(sc, px=300, py=340, cy=760):
    x, y = cam(px, py, sc, cy=cy)
    return "x: %s, y: %s, scale: %s" % (x, y, sc)


WIDE = at(1.45)
js(u"""
  gsap.set("#orw", {transformOrigin: "300px 340px"}); gsap.set("#clw", {transformOrigin: "300px 340px"});
  gsap.set("#orw", {%(wide)s, rotationX: 24, rotationY: -20, rotationZ: 5});
  gsap.set("#orw", {y: "+=220", scale: 1.45 * .86});
  tl.to("#orw", {%(wide)s, rotationX: 9, rotationY: -12, rotationZ: 2, duration: 1.3, ease: "power3.out"}, %(f0).3f + .15);
  tl.to("#orw", {%(price)s, rotationX: 3, rotationY: 6, rotationZ: 0, duration: 1.1, ease: "power3.inOut"}, %(t4).3f - .7);
  tl.fromTo("#orp", {borderColor: "#ECECEC"}, X({borderColor: "#7A1424", duration: .3}), %(t4).3f);
  pop("#uah", %(hrn).3f - .1);
  full(%(f0).3f, %(f1).3f);
""" % {"wide": WIDE, "price": at(1.7, 300, 470, cy=800), "f0": f0, "f1": f1, "t4": t_4, "hrn": t_hrn})
g.sfx("whoosh-short", f0); g.sfx("whoosh-short", t_4 - 0.7); g.sfx("kaching", t_4)
g.sfx("pop", t_hrn - 0.1); g.sfx("whoosh-short", f1)

# 3 · BEHIND — «OpenRouter» -----------------------------------------------------
t_or = S(u"OpenRouter", 10.43)
B.append(u'        <div id="bw2" class="big hid" data-layout-allow-occlusion style="top:285px; font-size:170px">OpenRouter</div>')
g.matte("b2", 10.4, 3.8)
js(u'  rise("#bw2", %.3f); sink("#bw2", %.3f);' % (t_or + 0.35, S(u"одразу:", 13.52) + 0.3))
g.sfx("whoosh-short", t_or + 0.35)

# 4 · SHUFFLE — the models she names ---------------------------------------------
SH = [(mark("claude", 40) + u"Claude", S(u"Claude,", 14.10)), (mark("openai", 40) + u"ChatGPT", S(u"ChatGPT,", 14.61)),
      (mark("googlegemini", 40) + u"Nano Banana", S(u"Nano", 15.20)), (mark("kling", 40) + u"Kling", S(u"Kling,", 16.04)),
      (u"<i></i>Seedance", S(u"Seedance", 16.46)), (u"<i></i>+ ще мільйон інших", S(u"мільйон", 17.47))]
for i, (txt, _) in enumerate(SH):
    F.append(u'        <div id="sa%d" class="shuf hid"><span class="chip">%s</span></div>' % (i, txt))
e_sh = E(u"інших.", 18.07) + 0.1
js(u'  shuffle([%s], [%s], %.3f);' % (", ".join('"#sa%d"' % i for i in range(len(SH))),
                                     ", ".join("%.3f" % (t - 0.1) for _, t in SH), e_sh))
for _, t in SH:
    g.sfx("pop", t - 0.1, db=-3)
BLACKOUT.append((SH[0][1] - 0.1, e_sh))

# 5 · HALF 1 — $5 on the balance, 4¢ per picture, not a month up front ------------
k0 = S(u"Ти", 18.36) - 0.05
k1 = E(u"наперед.", 24.32) + 0.05
HALF.append((k0, k1))
t_5, t_pl, t_te, t_zg = S(u"5", 19.86), S(u"платиш", 21.08), S(u"те,", 22.12), S(u"згенерувала,", 22.86)
t_ane, t_nap = S(u"а не", 23.58), S(u"наперед.", 24.32)
js(u'''
  sketch("h1", "skP"); box("h1", 90, 310, 220, 130, {seed: 3, fill: true}); label("h1", 200, 395, "$5", {size: 70});
  draw("h1", %.3f);
  sketch("h2", "skP"); arrow("h2", 320, 375, 455, 375, {seed: 5, bend: -.15});
  draw("h2", %.3f);
  sketch("h3", "skP"); box("h3", 470, 320, 130, 110, {seed: 7}); label("h3", 535, 392, "4¢", {size: 54}); draw("h3", %.3f);
  sketch("h4", "skP"); box("h4", 625, 320, 130, 110, {seed: 9}); label("h4", 690, 392, "4¢", {size: 54}); draw("h4", %.3f);
  sketch("h5", "skP"); box("h5", 780, 320, 130, 110, {seed: 11}); label("h5", 845, 392, "4¢", {size: 54}); draw("h5", %.3f);
  sketch("h6", "skP"); box("h6", 290, 475, 500, 105, {seed: 13}); label("h6", 540, 545, "$15–20 / місяць", {size: 52});
  draw("h6", %.3f);
  sketch("h7", "skP"); ln("h7", 300, 470, 780, 585, {stroke: "#7A1424", strokeWidth: 7, seed: 15});
  ln("h7", 300, 585, 780, 470, {stroke: "#7A1424", strokeWidth: 7, seed: 17}); draw("h7", %.3f, .3);
  ["h1","h2","h3","h4","h5","h6","h7"].forEach(function (n) { erase(n, %.3f); });
''' % (t_5 - 0.4, t_pl - 0.4, t_pl, t_te, t_zg, t_ane - 0.2, t_nap - 0.05, k1))
g.sfx("whoosh-short", k0); g.sfx("click-soft", t_5); g.sfx("click-soft", t_pl); g.sfx("click-soft", t_te)
g.sfx("click-soft", t_zg); g.sfx("click", t_nap)

# 6 · FULL 2 — Claude + the OpenRouter connector -----------------------------------
q0 = S(u"підключила", 25.10) - 0.45
t_orc, t_pyshe, t_gen = S(u"OpenRouter", 25.52), S(u"пише", 27.60), S(u"генерує", 28.66)
t_kilka, t_krasche = S(u"кілька", 30.82), S(u"краще", 33.08)
q1 = E(u"запиту", 33.90)
js(u"""
  tl.set("#orw", {autoAlpha: 0}, %(q0).3f); tl.set("#clw", {visibility: "visible", autoAlpha: 1}, %(q0).3f);
  gsap.set("#clw", {%(top)s, rotationX: 22, rotationY: 20, rotationZ: -5});
  gsap.set("#clw", {y: "+=220", scale: 1.75 * .86});
  tl.to("#clw", {%(top)s, rotationX: 6, rotationY: 8, rotationZ: -1, duration: 1.2, ease: "power3.out"}, %(q0).3f + .15);
  tl.to("#conn em", {backgroundColor: "#7A1424", duration: .2}, %(orc).3f + .1);
  tl.to("#conn em u", {x: 14, duration: .3, ease: "back.out(2)"}, %(orc).3f + .1);
  tl.to("#clw", {%(prm)s, rotationX: 3, rotationY: -6, rotationZ: 0, duration: 1.1, ease: "power3.inOut"}, %(pyshe).3f - .9);
  fadein("#w2c", %(pyshe).3f - .4, .3); fadein("#w2p", %(pyshe).3f - .1, .3);
  tl.fromTo("#w2t", {clipPath: "inset(0 100%% 0 0)"}, X({clipPath: "inset(0 0%% 0 0)", duration: .9, ease: "steps(18)"}), %(pyshe).3f);
  fadein("#w2o", %(gen).3f - .3, .3);
  tl.to("#clw", {%(img)s, rotationX: 4, rotationY: 6, duration: 1.0, ease: "power3.inOut"}, %(gen).3f - .5);
  pop("#t1", %(gen).3f);
  tl.to("#clw", {%(wide)s, rotationX: 9, rotationY: -12, rotationZ: 2, duration: 1.2, ease: "power3.inOut"}, %(kilka).3f - .6);
  pop("#t2", %(kilka).3f + .2);
  tl.to("#t1", {boxShadow: "0 0 0 6px #7A1424", duration: .3}, %(krasche).3f);
  pop("#t1k", %(krasche).3f);
  full(%(q0).3f, %(q1).3f);
""" % {"wide": WIDE, "top": at(1.75, 300, 160, cy=700), "prm": at(1.75, 300, 250, cy=700),
       "img": at(1.75, 300, 430, cy=800), "q0": q0, "q1": q1, "orc": t_orc, "pyshe": t_pyshe,
       "gen": t_gen, "kilka": t_kilka, "krasche": t_krasche})
g.sfx("whoosh-short", q0); g.sfx("click", t_orc + 0.1); g.sfx("typing", t_pyshe)
g.sfx("pop", t_gen); g.sfx("whoosh-short", t_kilka - 0.6); g.sfx("pop", t_kilka + 0.2)
g.sfx("click-soft", t_krasche); g.sfx("whoosh-short", q1)

# meme 14 — shocked cat: videos cost a lot more ------------------------------------
g.meme(F, J, "14", E(u"картинки", 40.0) + 0.1, dur=1.1)

# 7 · HALF 2 — a few photos = cents; the whole subscription struck -----------------
m0 = S(u"кілька", 42.24) - 0.55
m1 = E(u"Higgsfield!", 47.10) + 0.05
HALF.append((m0, m1))
t_fot, t_desh, t_pid, t_hf2 = S(u"фоток", 42.60), S(u"дешевше,", 44.30), S(u"цілу", 46.12), S(u"Higgsfield!", 47.10)
js(u'''
  sketch("m1", "skP"); box("m1", 150, 320, 130, 110, {seed: 21}); label("m1", 215, 392, "4¢", {size: 54}); draw("m1", %.3f);
  sketch("m2", "skP"); box("m2", 305, 320, 130, 110, {seed: 23}); label("m2", 370, 392, "4¢", {size: 54}); draw("m2", %.3f);
  sketch("m3", "skP"); box("m3", 460, 320, 130, 110, {seed: 25}); label("m3", 525, 392, "4¢", {size: 54}); draw("m3", %.3f);
  sketch("m4", "skP"); label("m4", 820, 392, "= центи", {size: 60, color: "#7A1424"});
  ell("m4", 370, 375, 560, 170, {seed: 27, stroke: "#7A1424", strokeWidth: 6, fill: false}); draw("m4", %.3f, .5);
  sketch("m5", "skP"); box("m5", 290, 475, 500, 105, {seed: 29}); label("m5", 540, 545, "$15–20 / місяць", {size: 52});
  draw("m5", %.3f);
  sketch("m6", "skP"); ln("m6", 300, 470, 780, 585, {stroke: "#7A1424", strokeWidth: 7, seed: 31});
  ln("m6", 300, 585, 780, 470, {stroke: "#7A1424", strokeWidth: 7, seed: 33}); draw("m6", %.3f, .3);
  ["m1","m2","m3","m4","m5","m6"].forEach(function (n) { erase(n, %.3f); });
''' % (m0 + 0.55, m0 + 0.75, t_fot, t_desh - 0.1, t_pid - 0.2, t_hf2 - 0.05, m1))
g.sfx("whoosh-short", m0); g.sfx("click-soft", t_fot); g.sfx("click-soft", t_desh); g.sfx("click", t_hf2)

# 8 · CTA — the pill in the subtitle band ------------------------------------------
t_cta = g.cta_start
F.append(u'''        <div id="ctp" class="pill hid" style="left:0; right:0; margin:auto; width:max-content; top:1404px;
             font-size:42px; padding:28px 52px">Підпишись — покажу налаштування</div>''')
js(u'  pop("#ctp", %.3f);' % (t_cta - 0.05))
g.sfx("pop", t_cta)
BLACKOUT.append((t_cta - 0.05, DUR))

# ---------------------------------------------------------------- half screens + their mattes
for i, (a, b) in enumerate(HALF):
    g.matte("half%d" % (i + 1), round(a - 0.1, 3), round(b - a + 1.2, 3))
    js("  half(%.3f, %.3f);" % (a, b))
    PLACE.append((a + 0.4, b + 0.2, "bottom", 758))


def main():
    chunks = g.chunks(CAPS, place=PLACE)
    doc = g.document(title=u"Reel 75 — Навіщо платити за Higgsfield", plate="assets/base.mp4",
                     behind="\n".join(B), panel="\n".join(P), front="\n".join(F), cover="\n".join(C),
                     js="\n".join(J), chunks=chunks, blackout=BLACKOUT, extra_css=EXTRA)
    g.write(HERE, doc)
    print("index.html  %d caption chunks, %d sfx cues, %d mattes" % (len(chunks), len(g.cues), len(g.mattes)))
    if "-v" in sys.argv:
        print(" ".join(u"%s/%.1f" % (c["w"], c["s"]) for c in CAPS))


main()
