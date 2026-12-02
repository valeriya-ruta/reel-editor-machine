# -*- coding: utf-8 -*-
"""Reel 93 — «Що АІ-монтаж досі робить погано і де я правлю руками?».
Posts Mon 14 Dec 2026. Batch 2026-12-02 (raw 20261202_125318), level: normal
(the locked look, reel-61 density). STYLE.md §00 + her review of reel 61.

Chain: behind «Що AI-монтаж робить погано?» (cover frame) -> card «1 · довгі
емоційні відео» -> HALF 1, the scheme: a 5-6 хв bar -> «3 хв?» (which thought?)
-> Claude's answer, two reels -> meme goat «ні бе ні ме» on «він не вгадає» ->
card «2 · купа помилок», a transcript whose stumbles are struck on «вирізати
окремі слова» -> shuffle of her filming rules (паузи, ціле речення) -> meme
«десь пройоб але де» on «той самий правильний момент» -> FULL: a timeline she
cuts by hand (platform-ad camera: blade on «обрізаю», the stumbles lift out on
«руками», gaps close on «як мені потрібно») -> HALF 2, the hand-off scheme:
нарізане відео -> Клод -> дорізає · анімації · субтитри · звук -> meme «батя, я
стараюсь» on «додаткова робота і час» -> pill «5-10 хв» -> glass chat with
Claude: ×300, «лиши цю думку…», «ні, з 0:42…» -> behind «найкраще» -> CTA pill
«Підпишись».

usage: python3 build.py   (then: sh work/b1021/mattes.sh 93; python3 tools/sfx.py mix 93)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gstyle import G, Words, load_caps, mark  # noqa: E402

NN = "93"
DUR = 85.150           # (2555 plate frames - 0.5) / 30, floored
g = G(dur=DUR, reel=NN)
g.PANEL_TOP = 740      # panel captions: glyphs end ≈ 835, her pushed hair at ≈ 890

FIX = {
    u"Негірш,": u"Найгірше,", u"яку саму": u"яку саме", u"й мене": u"йому", u"Оф": None,
    u"побог": u"от", u"Друге": u"Друге —", u"руками": u"руками —",
}
CAPS = load_caps(NN, FIX)
W = Words(CAPS)
S, E = W.s, W.e
g.cta_start = S(u"Якщо", 83.5)

B, P, F, C, J = [], [], [], [], []
BLACKOUT, PLACE, HALF = [], [], []


def js(s):
    J.append(s)


P.append(u'<svg class="sk" id="skP" data-layout-allow-occlusion width="1080" height="1240" viewBox="0 0 1080 1240"></svg>')
EXTRA = u"""
    /* the two problems: a small white card, a red number */
    .prob { left: 0; right: 0; margin: auto; width: max-content; top: 300px; padding: 22px 36px 24px;
            border-radius: 36px; }
    .prob .row { gap: 22px; }
    .prob .num { font-size: 72px; }
    .prob .tt { font-size: 46px; font-weight: 700; letter-spacing: -0.02em; color: #241919; }
    .tr { display: flex; gap: 12px; margin-top: 14px; font-size: 32px; font-weight: 500; color: #574142; }
    .tr span { position: relative; }
    .tr span i { position: absolute; left: -4px; right: -4px; top: 52%; height: 4px; border-radius: 2px;
                 background: #7A1424; transform-origin: 0 50%; transform: scaleX(0); }
    .shuf { top: 330px; }
"""

# 1 · BEHIND — the cover: «Що AI-монтаж робить погано?» -----------------------------
# Her head top on this clip ≈ y 645-665 (measured on the plate): two lines at 108 px,
# the last one ≈ 567-664, so her hair takes at most its bottom quarter.
B.append(u'        <div id="bw1" class="big hid" data-layout-allow-occlusion style="left:-30px; top:470px; font-size:108px">'
         u'Що AI-монтаж<br>робить погано?</div>')
g.matte("b1", 0.0, 4.2)
js(u'  rise("#bw1", %.3f); sink("#bw1", %.3f);' % (0.05, S(u"і ви", 3.9) - 0.1))
g.sfx("whoosh-short", 0.05)

# 2 · ABOVE — problem 1: «довгі емоційні відео» ------------------------------------
t_dovgi = S(u"довгі", 10.8)
h1a = S(u"І", 14.2) - 0.1
F.append(u'''        <div id="p1" class="card prob hid"><div class="row"><span class="num">1</span>
          <span class="tt">довгі емоційні відео</span></div></div>''')
js(u'  rise("#p1", %.3f); sink("#p1", %.3f);' % (t_dovgi - 0.05, h1a - 0.3))
g.sfx("pop", t_dovgi - 0.05)

# 3 · HALF 1 — the scheme: 5-6 хв -> 3 хв? -> Claude splits it into two reels -------
h1b = E(u"рілси.", 25.4) + 0.2
HALF.append((h1a, h1b))
t_56, t_tryoh, t_dumku, t_podil, t_na2 = S(u"5-6,", 15.4), S(u"трьох.", 17.2), S(u"яку саме", 19.2), S(u"поділити", 23.8), S(u"2", 24.8)
js(u'''
  sketch("L1", "skP"); box("L1", 90, 310, 900, 120, {seed: 3, fill: true});
  label("L1", 540, 388, "5-6 хв", {size: 60});
  draw("L1", %(l)s);
  sketch("a1", "skP"); arrow("a1", 380, 440, 290, 585, {seed: 5, bend: .12});
  box("a1", 90, 595, 420, 110, {seed: 7}); label("a1", 300, 668, "3 хв", {size: 56});
  draw("a1", %(a)s);
  sketch("q1", "skP"); label("q1", 600, 690, "?", {size: 130, color: "#7A1424"});
  draw("q1", %(q)s);
  erase("a1", %(x)s); erase("q1", %(x)s);
  sketch("r1", "skP"); arrow("r1", 380, 440, 290, 585, {seed: 9, bend: .12});
  box("r1", 90, 595, 400, 110, {seed: 11}); label("r1", 290, 668, "рілс 1", {size: 52});
  arrow("r1", 700, 440, 790, 585, {seed: 13, bend: -.12});
  box("r1", 590, 595, 400, 110, {seed: 15}); label("r1", 790, 668, "рілс 2", {size: 52});
  draw("r1", %(r)s, .35);
  erase("L1", %(e)s); erase("r1", %(e)s);
''' % {"l": "%.3f" % (t_56 - 0.35), "a": "%.3f" % (t_tryoh - 0.6), "q": "%.3f" % (t_dumku - 0.1),
       "x": "%.3f" % (t_podil - 0.35), "r": "%.3f" % (t_podil - 0.05), "e": "%.3f" % h1b})
g.sfx("whoosh-short", h1a); g.sfx("click-soft", t_56 - 0.35); g.sfx("click-soft", t_tryoh - 0.1)
g.sfx("click", t_dumku); g.sfx("pop", t_na2 - 0.1)

# 4 · MEME — the goat «Я бачу ти ні бе ні ме»: Claude can't guess -------------------
g.meme(F, J, "44", E(u"вгадає.", 29.1) + 0.1, dur=1.15)

# 5 · ABOVE — problem 2: «купа помилок», the stumbles struck on «вирізати слова» -----
t_druge, t_vyriz, e_slova = S(u"Друге —", 31.7), S(u"вирізати", 36.8), E(u"слова.", 38.2)
TR = [(u"я", True), (u"е-е", True), (u"я", False), (u"завжди", True), (u"завжди", False), (u"пояснюю", False)]
F.append(u'''        <div id="p2" class="card prob hid"><div class="row"><span class="num">2</span>
          <span class="tt">купа помилок</span></div>
          <div class="tr">%s</div></div>''' % u"".join(
    u'<span%s>%s%s</span>' % (u' class="x"' if x else u"", w, u"<i></i>" if x else u"") for w, x in TR))
js(u'''
  rise("#p2", %(a)s);
  tl.to("#p2 .tr span.x i", {scaleX: 1, duration: .25, ease: "power2.out", stagger: .18}, %(v)s);
  tl.to("#p2 .tr span.x", {opacity: .4, duration: .25, stagger: .18}, %(v)s + .1);
  sink("#p2", %(e)s);
''' % {"a": "%.3f" % (t_druge - 0.05), "v": "%.3f" % (t_vyriz - 0.05), "e": "%.3f" % (e_slova + 0.1)})
g.sfx("pop", t_druge - 0.05); g.sfx("click-soft", t_vyriz)

# 6 · ABOVE — shuffle: how she says to film (паузи, ціле речення) ---------------------
t_treba, t_povt, e_zag = S(u"треба", 40.8), S(u"повторювати", 42.1), E(u"заговорилась.", 43.7)
SH = [(u"pa", u"<i></i>робити паузи", t_treba - 0.05), (u"po", u"<i></i>повторювати ціле речення", t_povt - 0.05)]
for sid, html, _ in SH:
    F.append(u'        <div id="sh%s" class="shuf hid"><span class="chip">%s</span></div>' % (sid, html))
js(u'  shuffle([%s], [%s], %.3f);' % (", ".join('"#sh%s"' % s for s, _, _ in SH),
                                    ", ".join("%.3f" % t for _, _, t in SH), e_zag + 0.25))
for _, _, t in SH:
    g.sfx("pop", t)

# 7 · MEME — «десь пройоб але де»: Claude hunting for the right moment ---------------
g.meme(F, J, "33", E(u"момент.", 51.2) + 0.1, dur=1.15)

# 8 · FULL — she cuts the timeline by hand (platform-ad camera) ------------------------
# No screenshot from her: a plain, product-less editor timeline. The clip strip is
# five pieces; the two red-tinted ones are the stumbles. Window coordinates 800 x 540.
f0 = S(u"я", 53.5) - 0.15
f1 = E(u"потрібно.", 57.5) + 0.2
t_beru, t_obriz, t_ruk, t_yak = S(u"беру", 54.2), S(u"обрізаю", 55.2), S(u"руками —", 56.3), S(u"як", 57.1)
SEG = [("A", 40, 250, False), ("X1", 250, 330, True), ("B", 330, 520, False), ("X2", 520, 590, True), ("C", 590, 760, False)]


def wave(x0, x1, seed):
    out, x, k = [], 0, seed
    while x < x1 - x0 - 4:
        k = (k * 1103515245 + 12345) & 0x7fffffff
        h = 8 + (k >> 8) % 34
        out.append(u'<i style="left:%dpx;height:%dpx;top:%dpx"></i>' % (x, h, 25 - h // 2))
        x += 6
    return u"".join(out)


segs = []
for i, (sid, a, b, bad) in enumerate(SEG):
    segs.append(u'<div class="seg%s" id="sg%s" style="left:%dpx;width:%dpx"><div class="vt"></div>'
                u'<div class="wv">%s</div></div>' % (u" bad" if bad else u"", sid, a, b - a, wave(a, b, 7 + i * 31)))
ticks = u"".join(u'<div class="tk" style="left:%dpx"><span>%d:00</span></div>' % (40 + k * 120, k) for k in range(7))
C.append(u"""
        <div id="stage">
          <div id="win">
            <div class="ed-top"><b>Таймлайн</b><span class="ed-tool" id="blade">✂</span></div>
            <div class="ed-prev"><div class="ed-frame"><div class="ed-play"></div></div></div>
            <div class="ed-ruler">%(ticks)s</div>
            <div class="ed-lab" style="top:352px">V1</div><div class="ed-lab" style="top:426px">A1</div>
            <div class="ed-tracks">%(segs)s
              <div class="cutm" id="cm1" style="left:250px"></div><div class="cutm" id="cm2" style="left:330px"></div>
              <div class="cutm" id="cm3" style="left:520px"></div><div class="cutm" id="cm4" style="left:590px"></div>
            </div>
            <div id="ph"><i></i></div>
          </div>
        </div>""" % {"ticks": ticks, "segs": u"\n              ".join(segs)})
EXTRA += u"""
    #cover { background: radial-gradient(120% 80% at 50% 35%, #FFFFFF 0%, #F6EFEF 70%, #F1E7E7 100%); }
    #stage { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; perspective: 2200px; }
    #win { position: absolute; left: 0; top: 0; width: 800px; height: 540px; background: #FFFFFF;
           border-radius: 16px; font-family: "Google Sans", sans-serif; color: #241919; overflow: hidden;
           box-shadow: 0 2px 6px rgba(36,25,25,.10), 0 30px 80px rgba(36,25,25,.22);
           transform-origin: 0 0; will-change: transform; }
    #win > div { position: absolute; }
    .ed-top { left: 0; top: 0; width: 800px; height: 44px; border-bottom: 1px solid #EFE6E6;
              display: flex; align-items: center; padding: 0 20px; font-size: 15px; }
    .ed-tool { margin-left: auto; width: 30px; height: 30px; border-radius: 8px; background: #F4EEEE;
               color: #574142; font-size: 17px; line-height: 30px; text-align: center; }
    .ed-prev { left: 0; top: 44px; width: 800px; height: 250px; background: #F6F1F1; }
    .ed-frame { position: absolute; left: 340px; top: 18px; width: 120px; height: 214px; border-radius: 8px;
                background: linear-gradient(180deg, #8F7D78 0%, #5E4F4C 55%, #2E2524 100%); }
    .ed-play { position: absolute; left: 47px; top: 89px; width: 0; height: 0; border-style: solid;
               border-width: 18px 0 18px 30px; border-color: transparent transparent transparent rgba(255,255,255,.9); }
    .ed-ruler { left: 0; top: 304px; width: 800px; height: 30px; }
    .tk { position: absolute; top: 0; width: 1px; height: 10px; background: #BFAFAF; }
    .tk span { position: absolute; left: 4px; top: 8px; font-size: 11px; color: #8A7676; white-space: nowrap; }
    .ed-lab { left: 10px; font-size: 11px; font-weight: 700; color: #8A7676; }
    .ed-tracks { left: 0; top: 340px; width: 800px; height: 150px; }
    .seg { position: absolute; top: 0; height: 132px; }
    .seg .vt { position: absolute; left: 1px; right: 1px; top: 0; height: 64px; border-radius: 7px;
               background: repeating-linear-gradient(90deg, #E9DCDA 0 38px, #DCCAC7 38px 40px);
               border: 2px solid #FFFFFF; box-shadow: inset 0 0 0 1px #D5C3C0; }
    .seg .wv { position: absolute; left: 1px; right: 1px; top: 76px; height: 50px; border-radius: 7px;
               background: #F3ECEC; overflow: hidden; }
    .seg .wv i { position: absolute; width: 3px; border-radius: 2px; background: #9C8582; }
    .seg.bad .vt { background: repeating-linear-gradient(90deg, #EFC9CD 0 38px, #E4B4B9 38px 40px); }
    .seg.bad .wv i { background: #B0626C; }
    .cutm { position: absolute; top: -12px; width: 4px; margin-left: -2px; height: 156px; border-radius: 2px;
            background: #7A1424; transform-origin: 50% 0; transform: scaleY(0); }
    #ph { left: 40px; top: 330px; width: 2px; height: 170px; background: #241919; }
    #ph i { position: absolute; left: -7px; top: -6px; width: 16px; height: 12px; border-radius: 3px; background: #241919; }
"""


def cam(px, py, sc, cx=540, cy=760):
    # the window turns and scales about its own centre (400, 270): a point p of
    # it lands at O + s*(p - O) + (x, y); this puts p at (cx, cy)
    return (round(cx - 400 - sc * (px - 400), 1), round(cy - 270 - sc * (py - 270), 1))


WIDE = (1.25,) + cam(400, 270, 1.25)
TRK = (1.62,) + cam(400, 405, 1.62)       # the two tracks, cut to cut
js(u"""
  gsap.set("#win", {transformOrigin: "400px 270px"});
  gsap.set("#win", {x: %(wx)s, y: %(wy)s + 220, scale: %(ws)s * .86, rotationX: 24, rotationY: -20, rotationZ: 5});
  tl.to("#win", {x: %(wx)s, y: %(wy)s, scale: %(ws)s, rotationX: 9, rotationY: -12, rotationZ: 2, duration: 1.0, ease: "power3.out"}, %(f0)s + .1);
  tl.to("#win", {x: %(tx)s, y: %(ty)s, scale: %(ts)s, rotationX: 4, rotationY: 6, rotationZ: 0, duration: 1.0, ease: "power3.inOut"}, %(beru)s - .3);
  tl.fromTo("#ph", {x: 0}, X({x: 550, duration: 1.4, ease: "none"}), %(beru)s);
  tl.to("#blade", {backgroundColor: "#7A1424", color: "#FFFFFF", duration: .15}, %(obriz)s - .2);
  tl.to("#cm1, #cm2, #cm3, #cm4", {scaleY: 1, duration: .16, ease: "power2.out", stagger: .14}, %(obriz)s);
  tl.to("#sgX1, #sgX2", {y: -26, autoAlpha: 0, duration: .4, ease: "power2.in", stagger: .12}, %(ruk)s);
  tl.to("#cm1, #cm2, #cm3, #cm4", {autoAlpha: 0, duration: .2}, %(ruk)s + .2);
  tl.to("#ph", {autoAlpha: 0, duration: .2}, %(ruk)s);
  tl.to("#sgB", {x: -80, duration: .45, ease: "power3.inOut"}, %(yak)s - .2);
  tl.to("#sgC", {x: -150, duration: .45, ease: "power3.inOut"}, %(yak)s - .1);
  tl.to("#win", {x: %(wx)s, y: %(wy)s, scale: %(ws)s, rotationX: 10, rotationY: 14, rotationZ: -2, duration: 1.0, ease: "power3.inOut"}, %(yak)s + .35);
  full(%(f0)s, %(f1)s);
""" % {"wx": WIDE[1], "wy": WIDE[2], "ws": WIDE[0], "tx": TRK[1], "ty": TRK[2], "ts": TRK[0],
       "f0": "%.3f" % f0, "f1": "%.3f" % f1, "beru": "%.3f" % t_beru, "obriz": "%.3f" % t_obriz,
       "ruk": "%.3f" % t_ruk, "yak": "%.3f" % t_yak})
g.sfx("whoosh-short", f0); g.sfx("whoosh-short", t_beru - 0.3); g.sfx("click", t_obriz)
g.sfx("click-soft", t_obriz + 0.3); g.sfx("whoosh-short", t_yak - 0.2); g.sfx("whoosh-short", f1)

# 9 · HALF 2 — the hand-off: нарізане відео -> Клод -> what he does with it -------------
h2a = max(S(u"нарізану", 58.8) - 0.1, f1 + 0.75)
h2b = E(u"далі.", 63.9) + 0.25
HALF.append((h2a, h2b))
t_viddayu, t_dor, t_anim, t_sub, t_kor = S(u"віддаю", 59.7), S(u"дорізає", 60.6), S(u"робить анімацію,", 62.0), S(u"субтитри,", 62.6), S(u"корекцію", 63.0)
OUT = [(u"o1", 60, u"дорізає", t_dor), (u"o2", 285, u"анімації", t_anim + 0.25),
       (u"o3", 510, u"субтитри", t_sub), (u"o4", 735, u"звук", t_kor + 0.15)]
js(u'''
  sketch("v2", "skP"); box("v2", 60, 320, 430, 130, {seed: 3, fill: true});
  label("v2", 275, 400, "нарізане відео", {size: 46});
  draw("v2", %(v)s);
  sketch("k2", "skP"); box("k2", 710, 320, 290, 130, {seed: 7}); label("k2", 855, 403, "Клод", {size: 58});
  sketch("k3", "skP"); arrow("k3", 500, 385, 700, 385, {seed: 5, bend: -.12});
  draw("k3", %(v)s + .55); draw("k2", %(k)s);
  sketch("w2", "skP"); arrow("w2", 840, 462, 610, 588, {seed: 9, bend: .15});
  draw("w2", %(w)s);
''' % {"v": "%.3f" % (h2a + 0.3), "k": "%.3f" % (h2a + 0.95), "w": "%.3f" % (t_dor - 0.55)})
for oid, x, txt, t in OUT:
    js(u'  sketch("%s", "skP"); box("%s", %d, 600, 205, 100, {seed: %d}); label("%s", %d, 664, "%s", {size: 40}); draw("%s", %.3f, .3);'
       % (oid, oid, x, 11 + x % 17, oid, x + 102, txt, oid, t - 0.1))
    g.sfx("click-soft", t - 0.1)
js(u'  ' + u" ".join(u'erase("%s", %.3f);' % (n, h2b) for n in [u"v2", u"k2", u"k3", u"w2"] + [o[0] for o in OUT]))
g.sfx("whoosh-short", h2a)

# 10 · MEME — «батя, я стараюсь» on «це додаткова робота і час» --------------------------
g.meme(F, J, "39", E(u"час.", 66.4) + 0.1, dur=1.1, slot="l")

# 11 · ABOVE — the pill: cutting by hand is 5-10 хв ------------------------------------
t_pyat, e_hv = S(u"п'ять,", 69.0), E(u"хвилин.", 70.1)
F.append(u'        <div id="tm" class="pill light hid" style="left:0; right:0; margin:auto; width:max-content; top:340px; font-size:52px; padding:26px 52px">'
         u'<span class="num" style="font-size:60px">5–10</span> хв</div>')
js(u'  pop("#tm", %.3f); sink("#tm", %.3f);' % (t_pyat - 0.05, e_hv + 0.35))
g.sfx("pop", t_pyat - 0.05)

# 12 · ABOVE — a glass chat with Claude: ×300, which thought, which second ----------------
t_nizh, t_300, t_yaku, t_sek, e_slovo = S(u"ніж", 73.4), S(u"300", 73.9), S(u"яку думку", 75.6), S(u"секунді", 77.7), E(u"слово.", 79.2)
F.append(u'''
        <div id="ch" class="glass dm hid">
          <div class="hd">%s<span>Claude</span><em id="x300" class="hid">×300</em></div>
          <div class="rowr"><span class="bub me hid" id="ch1">Лиши цю думку, а ту виріж</span></div>
          <div class="rowr"><span class="bub me hid" id="ch2">Ні, з 0:42 — там я сказала правильно</span></div>
        </div>''' % mark("claude", 34))
EXTRA += u"""
    .glass { position: absolute; border-radius: 36px; background: rgba(255,255,255,.62);
             -webkit-backdrop-filter: blur(22px) saturate(1.5); backdrop-filter: blur(22px) saturate(1.5);
             box-shadow: inset 0 1px 0 rgba(255,255,255,.85), inset 0 0 0 1px rgba(255,255,255,.45),
                         0 12px 36px rgba(36,25,25,.16); }
    .dm { left: 130px; top: 300px; width: 820px; padding: 22px 26px 24px; }
    .dm .hd { display: flex; align-items: center; gap: 12px; font-size: 28px; font-weight: 500;
              color: #241919; margin-bottom: 14px; }
    .dm .hd .mark { color: #7A1424; }
    .dm .hd em { margin-left: auto; font-style: normal; font-weight: 700; font-size: 34px; color: #fff;
                 background: #7A1424; border-radius: 999px; padding: 4px 20px; }
    .bub { display: inline-block; border-radius: 26px; padding: 12px 22px; font-size: 31px;
           font-weight: 500; line-height: 1.25; }
    .bub.me { background: #7A1424; color: #fff; border-bottom-right-radius: 8px; }
    .rowr { display: flex; justify-content: flex-end; margin-top: 10px; }
"""
js(u'''
  rise("#ch", %.3f);
  pop("#x300", %.3f);
  pop("#ch1", %.3f);
  pop("#ch2", %.3f);
  sink("#ch", %.3f);
''' % (t_nizh - 0.1, t_300 - 0.05, t_yaku - 0.05, t_sek - 0.2, e_slovo + 0.2))
g.sfx("pop", t_nizh - 0.1); g.sfx("click", t_300 - 0.05); g.sfx("notification", t_yaku - 0.05); g.sfx("notification", t_sek - 0.2)

# 13 · BEHIND — «найкраще» -------------------------------------------------------------
t_nk, e_nk = S(u"найкраще,", 81.6), E(u"найкраще,", 81.6)
B.append(u'        <div id="bw2" class="big hid" data-layout-allow-occlusion style="top:470px; font-size:200px">найкраще</div>')
g.matte("b2", round(t_nk - 0.7, 3), round(E(u"блогом.", 82.9) - t_nk + 1.0, 3))
js(u'  rise("#bw2", %.3f); sink("#bw2", %.3f);' % (t_nk - 0.45, E(u"блогом.", 82.9) - 0.05))
g.sfx("whoosh-short", t_nk - 0.45)
BLACKOUT.append((t_nk - 0.03, e_nk))

# 14 · CTA — «Підпишись» pill in the subtitle band --------------------------------------
t_kor2 = S(u"корисно,", 84.0)
F.append(u'''        <div id="ctp" class="pill hid" style="left:0; right:0; margin:auto; width:max-content; top:1404px;
             font-size:46px; padding:28px 56px">Підпишись</div>''')
js(u'  pop("#ctp", %.3f);' % (t_kor2 - 0.05))
g.sfx("pop", t_kor2 - 0.05)
BLACKOUT.append((t_kor2 - 0.08, DUR))

# ---------------------------------------------------------------- half screens + their mattes
for i, (a, b) in enumerate(HALF):
    g.matte("half%d" % (i + 1), round(a - 0.1, 3), round(b - a + 1.2, 3))
    js("  half(%.3f, %.3f);" % (a, b))
    PLACE.append((a + 0.4, b + 0.2, "bottom", 860))


def main():
    chunks = g.chunks(CAPS, place=PLACE)
    doc = g.document(title=u"Reel 93 — що AI-монтаж робить погано", plate="assets/base.mp4",
                     behind="\n".join(B), panel="\n".join(P), front="\n".join(F), cover="\n".join(C),
                     js="\n".join(J), chunks=chunks, blackout=BLACKOUT, extra_css=EXTRA)
    g.write(HERE, doc)
    print("index.html  %d caption chunks, %d sfx cues, %d mattes, %d memes" % (len(chunks), len(g.cues), len(g.mattes), len(g.memes)))
    for c in CAPS:
        pass


if __name__ == "__main__":
    if "--words" in sys.argv:
        print(" ".join(u"%s/%.1f" % (c["w"], c["s"]) for c in CAPS))
    main()
