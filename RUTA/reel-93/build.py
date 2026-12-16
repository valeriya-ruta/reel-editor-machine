# -*- coding: utf-8 -*-
"""Reel 93 — «Чим чистіше твоє сире відео…». Batch 2026-12-15 (raw 20261215_133640).
STYLE.md §00 + her review of reel 61: natural editing, few graphics, reel-61's skeleton.

Chain: behind «сире відео» (the cover) -> FULL 1 Claude's Usage page in 3D, the session bar
fills on «з'їдає» -> rule 1 card -> FULL 2 a teleprompter phone, her script scrolling ->
meme 60 (overthinking how to film) -> behind «суфлер» -> meme 50 (smug: you'd never guess) ->
a like card on «лайк» / rule 2 card -> HALF the scheme: sentence swapped whole (easy) vs
cutting word by word (hard) -> rule 3 card / a waveform whose gaps open on «паузу» ->
shuffle of the result (спокійне, чітке / 2–3 хвилини / просто / дешево / швидко) ->
CTA pill «Підписуйся» in the subtitle band.

usage: python3 build.py   (then: sfx mix, mattes, check, render — see BUILD-BRIEF.md)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gstyle import G, Words, load_caps, mark  # noqa: E402

NN = "93"
DUR = 63.050           # (1892 plate frames - 0.5) / 30
g = G(dur=DUR, reel=NN)
g.PANEL_TOP = 790
PANEL_BOTTOM = 908

FIX = {
    u"юзачок.": u"юзеджу.", u"По": u"По-перше,", u"Перше": None, u"це не": u"ти не",
    u"не здагадалась": u"не здогадалась.", u"здогадалось...": u"здогадалась —",
    u"згадалось,": u"здогадалась —", u"повторіть": u"повторюй", (u"на", 47.5): u"не",
    u"робив": u"Роби", u"абзацем": u"абзацами", u"2": u"дві-три", u"3": None,
    u"державо": u"дешево", u"розкаже)": u"розкаже!",
}
CAPS = load_caps(NN, FIX)
W = Words(CAPS)
S, E = W.s, W.e
g.cta_start = S(u"І", 59.63)

B, P, F, C, J = [], [], [], [], []
BLACKOUT, PLACE, HALF = [], [], []


def js(s):
    J.append(s)


P.append(u'<svg class="sk" id="skP" data-layout-allow-occlusion width="1080" height="1240" viewBox="0 0 1080 1240"></svg>')

EXTRA = u'''
    #cover { background: radial-gradient(120% 80% at 50% 35%, #FFFFFF 0%, #F6EFEF 70%, #F1E7E7 100%); }
    .stage { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; perspective: 2200px; }
    .shuf .chip { font-size: 46px; }
    .shuf .chip b { display: inline-flex; width: 52px; height: 52px; border-radius: 50%; background: #7A1424;
                    color: #fff; font-weight: 700; font-size: 32px; align-items: center; justify-content: center; }
    .shuf .chip.lk svg { width: 54px; height: 54px; }
'''

# 1 · BEHIND — «сире відео», the cover frame ------------------------------------
e_vid = E(u"відео,", 1.86)
B.append(u'        <div id="bw1" class="big" data-layout-allow-occlusion style="top:415px; font-size:180px">сире відео</div>')
g.matte("b1", 0.0, 3.9)
js(u'  sink("#bw1", %.3f);' % (S(u"швидше", 3.46) + 0.1))
BLACKOUT.append((S(u"сире", 1.46) - 0.03, e_vid))

# 2 · FULL 1 — Claude's Usage page: the session bar is eaten on «з'їдає» ------------
f0 = S(u"важливо,", 5.37) - 0.2
f1 = E(u"юзеджу.", 7.67) + 0.2
NAV = [u"General", u"Account", u"Privacy", u"Billing", u"Usage", u"Capabilities", u"Connectors", u"Claude Code"]
nav = u"".join(u'<div class="u-nav%s" style="top:%dpx">%s</div>' % (u" on" if n == u"Usage" else u"", 72 + 34 * i, n)
               for i, n in enumerate(NAV))
C.append(u"""
        <div id="stage1" class="stage">
          <div id="win1" class="win" style="width:800px;height:500px">
            <div class="u-hd"><span class="u-mk">%s</span>Settings</div>
            %s
            <div class="u-h" style="left:220px;top:70px">Plan usage limits</div>
            <div class="u-l" style="left:220px;top:112px">Current session</div>
            <div class="u-bar" id="ub1" style="left:220px;top:138px"><i id="uf1"></i></div>
            <div class="u-h" style="left:220px;top:196px">Weekly limits</div>
            <div class="u-l" style="left:220px;top:236px">All models</div>
            <div class="u-bar" style="left:220px;top:262px"><i id="uf2" style="width:22%%"></i></div>
            <div class="u-l" style="left:220px;top:306px">Opus</div>
            <div class="u-bar" style="left:220px;top:332px"><i style="width:9%%"></i></div>
          </div>
        </div>""" % (mark("claude", 22), nav))
EXTRA += u"""
    .win { position: absolute; left: 0; top: 0; background: #fff; border-radius: 16px;
           font-family: "Google Sans", sans-serif; color: #1f1f1f; transform-origin: 0 0; will-change: transform;
           box-shadow: 0 2px 6px rgba(36,25,25,.10), 0 30px 80px rgba(36,25,25,.22); overflow: hidden; }
    .win > div { position: absolute; }
    .u-hd { left: 0; top: 0; width: 800px; height: 48px; border-bottom: 1px solid #EEE9E4; display: flex;
            align-items: center; gap: 10px; padding-left: 20px; font-size: 16px; font-weight: 700; }
    .u-mk { color: #D97757; display: inline-flex; }
    .u-nav { left: 14px; width: 170px; height: 28px; line-height: 28px; padding-left: 12px; border-radius: 8px;
             font-size: 13px; color: #5f5f5f; }
    .u-nav.on { background: #F2EFEA; color: #1f1f1f; font-weight: 700; }
    .u-h { font-size: 17px; font-weight: 700; }
    .u-l { font-size: 13px; color: #3c3c3c; }
    .u-bar { width: 520px; height: 12px; border-radius: 6px; background: #ECE8E3; overflow: hidden; }
    .u-bar i { display: block; height: 100%; width: 12%; border-radius: 6px; background: #8A8580; }
"""


def cam(px, py, sc, ox, oy, cx=540, cy=760):
    # the window turns and scales about its centre (ox, oy): point p lands at O + s*(p-O) + (x,y)
    return (round(cx - ox - sc * (px - ox), 1), round(cy - oy - sc * (py - oy), 1))


U_O = (400, 250)
UW = (1.22,) + cam(400, 250, 1.22, *U_O)
UB = (1.75,) + cam(470, 170, 1.75, *U_O)
t_mont, t_zid, t_bag, t_yuz = S(u"монтаж", 6.17), S(u"з'їдає", 6.51), S(u"багато", 7.37), S(u"юзеджу.", 7.67)
js(u"""
  gsap.set("#win1", {transformOrigin: "400px 250px"});
  gsap.set("#win1", {x: %(wx)s, y: %(wy)s + 220, scale: %(ws)s * .86, rotationX: 24, rotationY: -20, rotationZ: 5});
  tl.to("#win1", {x: %(wx)s, y: %(wy)s, scale: %(ws)s, rotationX: 9, rotationY: -12, rotationZ: 2, duration: .75, ease: "power3.out"}, %(f0).3f + .12);
  tl.to("#win1", {x: %(bx)s, y: %(by)s, scale: %(bs)s, rotationX: 3, rotationY: 6, rotationZ: 0, duration: 1.0, ease: "power3.inOut"}, %(mont).3f);
  tl.to("#uf1", {width: "96%%", duration: 1.1, ease: "power2.in"}, %(zid).3f);
  tl.to("#uf1", {backgroundColor: "#7A1424", duration: .4}, %(bag).3f);
  tl.to("#uf2", {width: "64%%", backgroundColor: "#7A1424", duration: .8, ease: "power2.in"}, %(bag).3f);
  full(%(f0).3f, %(f1).3f);
""" % {"wx": UW[1], "wy": UW[2], "ws": UW[0], "bx": UB[1], "by": UB[2], "bs": UB[0],
       "f0": f0, "f1": f1, "mont": max(t_mont - 0.5, f0 + 0.9), "zid": t_zid, "bag": t_bag})
g.sfx("whoosh-short", f0); g.sfx("whoosh-short", t_mont - 0.5); g.sfx("click-soft", t_zid); g.sfx("whoosh-short", f1)

# 3 · rule 1 card -> FULL 2 the teleprompter -------------------------------------
t_p1 = S(u"По-перше,", 14.5)
f2 = S(u"просто", 16.57) - 0.15
f3 = E(u"помилок,", 19.43) + 0.25
F.append(u'        <div id="r1" class="shuf hid"><span class="chip"><b>1</b>не вигадуй велосипед</span></div>')
js(u'  shuffle(["#r1"], [%.3f], %.3f);' % (t_p1 - 0.05, f2 + 0.1))
g.sfx("pop", t_p1)

TP = [u"Чим чистіше твоє сире відео,", u"тим дешевше і швидше", u"його змонтує Клод.", u"А це важливо, тому що",
      u"монтаж з'їдає дуже", u"багато юзеджу.", u"Тому ось декілька правил,", u"які варто врахувати",
      u"ще до зйомки.", u"Перше — не вигадуй", u"велосипед, просто", u"читай суфлера."]
C.append(u"""
        <div id="stage2" class="stage" style="visibility:hidden">
          <div id="ph" class="win" style="width:420px;height:860px;border-radius:56px;background:#141011;border:10px solid #2a2324">
            <div class="tp-cam"></div><div class="tp-rec"><i></i>REC</div>
            <div class="tp-win"><div id="tpx" class="tp-txt" data-layout-allow-occlusion data-layout-allow-overflow data-layout-allow-overlap>%s</div></div>
            <div class="tp-band"></div>
          </div>
        </div>""" % u"".join(u"<p>%s</p>" % l for l in TP))
EXTRA += u"""
    .tp-cam { left: 180px; top: 16px; width: 40px; height: 12px; border-radius: 6px; background: #000; }
    .tp-rec { right: 26px; top: 40px; font-size: 16px; font-weight: 700; color: #fff; display: flex; gap: 8px; align-items: center; }
    .tp-rec i { width: 14px; height: 14px; border-radius: 50%; background: #E2333D; display: block; }
    .tp-win { left: 0; top: 80px; width: 400px; height: 680px; overflow: hidden; }
    .tp-txt { position: absolute; left: 24px; right: 24px; top: 0; color: #fff; font-size: 33px; font-weight: 700;
              line-height: 1.32; text-align: center; }
    .tp-txt p { margin: 0 0 6px; }
    .tp-band { left: 0; top: 330px; width: 400px; height: 104px; border-top: 2px solid rgba(255,255,255,.25);
               border-bottom: 2px solid rgba(255,255,255,.25); background: rgba(255,255,255,.06); }
"""
P_O = (210, 430)
PW = (1.25,) + cam(210, 430, 1.25, *P_O, cy=820)
PZ = (1.75,) + cam(210, 380, 1.75, *P_O, cy=800)
t_chyt, t_narob = S(u"читай", 17.04), S(u"наробиш", 18.71)
js(u"""
  tl.set("#stage1", {autoAlpha: 0}, %(f2).3f); tl.set("#stage2", {autoAlpha: 1}, %(f2).3f);
  gsap.set("#ph", {transformOrigin: "210px 430px"});
  gsap.set("#ph", {x: %(wx)s, y: %(wy)s + 260, scale: %(ws)s * .86, rotationX: 22, rotationY: 22, rotationZ: -6});
  tl.to("#ph", {x: %(wx)s, y: %(wy)s, scale: %(ws)s, rotationX: 8, rotationY: 14, rotationZ: -2, duration: .7, ease: "power3.out"}, %(f2).3f + .12);
  tl.fromTo("#tpx", {y: 160}, {y: -560, duration: %(scroll).3f, ease: "none"}, %(f2).3f);
  tl.to("#ph", {x: %(zx)s, y: %(zy)s, scale: %(zs)s, rotationX: 2, rotationY: -6, rotationZ: 0, duration: 1.0, ease: "power3.inOut"}, %(chyt).3f);
  tl.to("#ph", {x: %(wx)s, y: %(wy)s, scale: %(ws)s, rotationX: 8, rotationY: -14, rotationZ: 2, duration: 1.0, ease: "power3.inOut"}, %(narob).3f);
  full(%(f2).3f, %(f3).3f);
""" % {"wx": PW[1], "wy": PW[2], "ws": PW[0], "zx": PZ[1], "zy": PZ[2], "zs": PZ[0], "f2": f2,
       "scroll": f3 - f2 + 0.9, "chyt": max(t_chyt - 0.3, f2 + 0.83), "narob": t_narob, "f3": f3})
BLACKOUT.append((f2 + 0.3, f3 + 0.4))   # her words are on the teleprompter; ink captions would sit on the phone
g.sfx("whoosh-short", f2); g.sfx("whoosh-short", t_chyt - 0.3); g.sfx("whoosh-short", f3)

# 4 · meme 60 — overthinking how to film -----------------------------------------
g.meme(F, J, "60", E(u"зняти,", 21.52) + 0.1, dur=1.2)

# 5 · BEHIND — «суфлер» -------------------------------------------------------------
t_sf, e_sf = S(u"з суфлера.", 29.79), E(u"з суфлера.", 29.79)
B.append(u'        <div id="bw2" class="big hid" data-layout-allow-occlusion style="top:400px; font-size:220px">суфлер</div>')
g.matte("b2", round(t_sf - 0.6, 3), round(e_sf - t_sf + 1.3, 3))
js(u'  rise("#bw2", %.3f); sink("#bw2", %.3f);' % (t_sf - 0.35, e_sf + 0.35))
g.sfx("whoosh-short", t_sf - 0.35)
BLACKOUT.append((t_sf - 0.03, e_sf))

# 6 · meme 50 — smug: you'd never have guessed ------------------------------------
g.meme(F, J, "50", E(u"не здогадалась.", 31.93) + 0.05, dur=1.1)

# 7 · like card -> rule 2 card (one slot) ---------------------------------------------
t_lk1, t_lk2 = S(u"лайк,", 34.19), S(u"лайк.", 35.51)
t_p2 = S(u"Друге", 35.87)
k0 = S(u"повтори", 39.47) - 0.15
HEART = (u'<svg viewBox="0 0 24 24"><path fill="#7A1424" d="M12 21.35l-1.45-1.32C5.4 15.36 2 12.28 2 8.5 '
         u'2 5.42 4.42 3 7.5 3c1.74 0 3.41.81 4.5 2.09C13.09 3.81 14.76 3 16.5 3 19.58 3 22 5.42 22 8.5c0 '
         u'3.78-3.4 6.86-8.55 11.54L12 21.35z"/></svg>')
F.append(u'        <div id="lk" class="shuf hid"><span class="chip lk">%s</span></div>' % HEART)
F.append(u'        <div id="r2" class="shuf hid"><span class="chip"><b>2</b>помилилась — повтори все речення</span></div>')
js(u'  shuffle(["#lk", "#r2"], [%.3f, %.3f], %.3f);' % (t_lk1 - 0.1, t_p2 - 0.1, k0 + 0.1))
js(u'  tl.to("#lk .chip", {keyframes: {scale: [1, 1.25, 1]}, duration: .4, ease: "power2.out"}, %.3f);' % t_lk2)
g.sfx("pop", t_lk1); g.sfx("pop", t_lk2); g.sfx("pop", t_p2)

# 8 · HALF — the scheme: swap a whole sentence (easy) vs cut word by word (hard) ---
k1 = E(u"легко.", 45.71) + 0.3
HALF.append((k0, k1))
t_nul, t_klod, t_vyriz = S(u"нуля.", 41.24), S(u"Клоду", 41.67), S(u"вирізати", 42.66)
t_slov, t_zamin, t_inshe, t_legko = S(u"словах,", 43.26), S(u"замінити", 43.94), S(u"інше", 45.32), S(u"легко.", 45.71)
js(u'''
  sketch("s1", "skP"); box("s1", 90, 340, 360, 120, {seed: 3});
  label("s1", 270, 413, "речення", {size: 54});
  draw("s1", %(a).3f);
  sketch("s2", "skP"); arrow("s2", 460, 400, 610, 400, {seed: 5, bend: -.18, strokeWidth: 5});
  box("s2", 620, 340, 370, 120, {seed: 7, fill: true}); label("s2", 805, 413, "з нуля", {size: 54});
  draw("s2", %(nul).3f - .5);
  sketch("s3", "skP");
  box("s3", 90, 600, 150, 90, {seed: 11}); box("s3", 270, 600, 150, 90, {seed: 12});
  box("s3", 450, 600, 150, 90, {seed: 13}); box("s3", 630, 600, 150, 90, {seed: 14});
  box("s3", 810, 600, 170, 90, {seed: 15});
  draw("s3", %(klod).3f, .12);
  sketch("s4", "skP");
  ln("s4", 255, 580, 255, 710, {stroke: "#7A1424", strokeWidth: 6, seed: 21});
  ln("s4", 435, 580, 435, 710, {stroke: "#7A1424", strokeWidth: 6, seed: 22});
  ln("s4", 615, 580, 615, 710, {stroke: "#7A1424", strokeWidth: 6, seed: 23});
  ln("s4", 795, 580, 795, 710, {stroke: "#7A1424", strokeWidth: 6, seed: 24});
  draw("s4", %(vyr).3f, .15);
  sketch("s5", "skP"); label("s5", 540, 752, "по словах — важко", {size: 50, color: "#7A1424"});
  draw("s5", %(slov).3f);
  sketch("s6", "skP"); ell("s6", 805, 400, 430, 180, {seed: 19, stroke: "#7A1424", strokeWidth: 6, fill: false});
  label("s6", 805, 540, "легко", {size: 50, color: "#7A1424"});
  draw("s6", %(legko).3f - .35, .4);
  erase("s1", %(k1).3f); erase("s2", %(k1).3f); erase("s3", %(k1).3f); erase("s4", %(k1).3f); erase("s5", %(k1).3f); erase("s6", %(k1).3f);
''' % {"a": k0 + 0.6, "nul": t_nul, "klod": t_klod, "vyr": t_vyriz, "slov": t_slov + 0.1,
       "legko": t_legko, "k1": k1})
js(u'  tl.to("#sk-s2", {keyframes: {scale: [1, 1.04, 1]}, transformOrigin: "805px 400px", duration: .5}, %.3f);' % t_zamin)
g.sfx("whoosh-short", k0); g.sfx("click-soft", t_nul); g.sfx("click", t_vyriz); g.sfx("click-soft", t_zamin)
g.sfx("pop", t_legko)

# 9 · rule 3 card -> a waveform: the gaps open on «паузу» ----------------------------
t_p3, t_roby, t_pauz = S(u"Третє", 47.10), S(u"Роби", 48.12), S(u"паузу", 48.60)
t_perekh = S(u"переходи.", 51.97)
w_end = E(u"переходи.", 51.97) + 0.35
F.append(u'        <div id="r3" class="shuf hid"><span class="chip"><b>3</b>не тараторь</span></div>')
import random
rnd = random.Random(93)
grp = []
for gi in range(3):
    bars = u"".join(u'<i style="height:%dpx"></i>' % rnd.randint(18, 92) for _ in range(11))
    grp.append(u'<div class="wg" id="wg%d">%s</div>' % (gi, bars))
F.append(u'''        <div id="wv" class="shuf hid"><div class="wave">%s
          <div class="gap" id="gp0" style="left:262px"></div><div class="gap" id="gp1" style="left:512px"></div></div></div>''' % u"".join(grp))
EXTRA += u"""
    .wave { position: relative; width: 760px; height: 140px; border-radius: 36px; background: #fff;
            box-shadow: 0 1px 3px rgba(36,25,25,.10), 0 10px 30px rgba(36,25,25,.14); }
    .wg { position: absolute; top: 0; height: 140px; display: flex; align-items: center; gap: 8px; }
    .wg i { display: block; width: 12px; border-radius: 6px; background: #574142; }
    #wg0 { left: 70px; } #wg1 { left: 290px; } #wg2 { left: 510px; }
    .gap { position: absolute; top: 26px; width: 4px; height: 88px; border-radius: 2px; background: #7A1424;
           opacity: 0; }
"""
js(u'  shuffle(["#r3", "#wv"], [%.3f, %.3f], %.3f);' % (t_p3 - 0.1, t_roby - 0.1, w_end))
js(u'''  gsap.set("#wg0", {x: 40}); gsap.set("#wg2", {x: -40});
  tl.to("#wg0", {x: -14, duration: .6, ease: "power3.inOut"}, %(p).3f);
  tl.to("#wg2", {x: 14, duration: .6, ease: "power3.inOut"}, %(p).3f);
  tl.to(["#gp0", "#gp1"], {opacity: 1, duration: .3}, %(p).3f + .45);
  tl.to(["#gp0", "#gp1"], {keyframes: {scaleY: [1, 1.25, 1]}, duration: .5}, %(k).3f);
''' % {"p": t_pauz, "k": t_perekh})
g.sfx("pop", t_p3); g.sfx("pop", t_roby); g.sfx("click-soft", t_pauz)

# 10 · shuffle — the result -----------------------------------------------------------
SH = [(u"спокійне, чітке відео", S(u"спокійне,", 54.11) - 0.1), (u"2–3 хвилини", S(u"дві-три", 55.71) - 0.1),
      (u"просто", S(u"просто,", 57.82) - 0.1), (u"дешево", S(u"дешево", 58.44) - 0.1),
      (u"швидко", S(u"швидко.", 58.98) - 0.1)]
for i, (txt, _) in enumerate(SH):
    F.append(u'        <div id="rs%d" class="shuf hid"><span class="chip%s"><i></i>%s</span></div>'
             % (i, u" on" if i >= 2 else u"", txt))
EXTRA += u"    .shuf .chip.on { background: #7A1424; border-color: #7A1424; color: #fff; }\n"
js(u'  shuffle([%s], [%s], %.3f);' % (", ".join('"#rs%d"' % i for i in range(len(SH))),
                                     ", ".join("%.3f" % t for _, t in SH), E(u"швидко.", 58.98) + 0.45))
for _, t in SH:
    g.sfx("pop", t)

# 11 · CTA — the pill in the subtitle band ---------------------------------------------
t_pid = S(u"підпишись,", 60.28)
F.append(u'''        <div id="ctp" class="pill hid" style="left:0; right:0; margin:auto; width:max-content; top:1404px;
             font-size:46px; padding:28px 56px">Підписуйся</div>''')
js(u'  pop("#ctp", %.3f);' % (t_pid - 0.1))
g.sfx("pop", t_pid)
BLACKOUT.append((t_pid - 0.05, DUR))

# ---------------------------------------------------------------- half screens + their mattes
for i, (a, b) in enumerate(HALF):
    g.matte("half%d" % (i + 1), round(a - 0.1, 3), round(b - a + 1.2, 3))
    js("  half(%.3f, %.3f);" % (a, b))
    PLACE.append((a + 0.4, b + 0.2, "bottom", PANEL_BOTTOM))


def main():
    chunks = g.chunks(CAPS, place=PLACE)
    doc = g.document(title=u"Reel 93 — чисте сире відео", plate="assets/base.mp4",
                     behind="\n".join(B), panel="\n".join(P), front="\n".join(F), cover="\n".join(C),
                     js="\n".join(J), chunks=chunks, blackout=BLACKOUT, extra_css=EXTRA)
    g.write(HERE, doc)
    print("index.html  %d caption chunks, %d sfx cues, %d mattes" % (len(chunks), len(g.cues), len(g.mattes)))


main()
