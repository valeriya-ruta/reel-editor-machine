# -*- coding: utf-8 -*-
"""Reel 88 — «Монтаж через CapCut чи в Claude». Posts Tue 8 Dec 2026.
Batch 2026-12-02 (raw 20261202_124006), level: normal (the locked look, reel-61
density). STYLE.md §00 + her review of reel 61; reel-85/build.py idioms.

Chain: behind «Claude + CapCut — правда?» (cover frame) -> meme «шо за хуйня» on
«Це скам! Це фігня.» -> her «я її зараз виведу на екран» left as her talking (no
product name invented) -> shuffle: офіційна інтеграція / конектор / MCP, each
struck -> HALF 1: CapCut and Клод both turn a video into код -> HALF 2: Клод
writes the code; the render on your computer struck; it goes into the CapCut
folder -> FULL: the CapCut folder, «drafts» lit, the code file lands in it, then
the CapCut editor with the video on its timeline -> the three нюанси, one card
each on «По-перше / По-друге / По-третє» -> meme «десь пройоб але де» on «не
зрозумієш, що зламалось» -> shuffle: пару анімацій / паузи / субтитри -> YouTube
card -> meme shrek on «скільки там правити в рілсі на півтори хвилини?» ->
behind «Оверкіл» -> CTA pills «Пиши «+»» then «Підпишись».

usage: python3 build.py   (then: sh work/b1021/mattes.sh 88; python3 tools/sfx.py mix 88)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gstyle import G, Words, load_caps, mark  # noqa: E402

NN = "88"
DUR = 142.383          # (4272 plate frames - 0.5) / 30, floored
g = G(dur=DUR, reel=NN)
g.PANEL_TOP = 730

FIX = {
    u"капкату": u"CapCut,", u"капкатом": u"CapCut", u"Капкаду.": u"CapCut,", u"капкаці": u"CapCut,",
    u"капкаті.": u"у CapCut.", u"скупи": u"з купою", u"Сускам!": u"це скам!",
    (u"Це", 12.2): u"Це", u"фірня.": u"фігня.", u"патці": u"папці",
    u"сподівайтесь,": u"сподіватися,", (u"А", 112.1): u"Але", u"let's": u"це", u"sit!": None,
    u"іголу": u"анімацію,", u"не шован": u"ну", (u"з", 126.5): None, u"птитри?": u"субтитри?",
    u"пише": u"пише", (u"пише", 138.0): u"пиши", u"відео.": u"відео.",
}
CAPS = load_caps(NN, FIX)
W = Words(CAPS)
S, E = W.s, W.e
g.cta_start = S(u"Якщо", 132.0)

B, P, F, C, J = [], [], [], [], []
BLACKOUT, PLACE, HALF = [], [], []


def js(s):
    J.append(s)


P.append(u'<svg class="sk" id="skP" data-layout-allow-occlusion width="1080" height="1240" viewBox="0 0 1080 1240"></svg>')
EXTRA = u"""
    .shuf .chip s { text-decoration: none; position: relative; }
    .shuf .chip s::after { content: ""; position: absolute; left: -6px; right: -6px; top: 52%; height: 5px;
                           border-radius: 3px; background: #7A1424; transform-origin: 0 50%; transform: scaleX(var(--k, 0)); }
    .shuf .chip { font-size: 46px; padding: 18px 32px; }
    .shuf .chip .mark { color: #241919; }
    .shuf .chip b { font-weight: 700; color: #7A1424; }
"""

# 1 · BEHIND — the cover: «Claude + CapCut — правда?» -------------------------------
B.append(u'        <div id="bw1" class="big hid" data-layout-allow-occlusion style="top:300px; font-size:104px; line-height:1.02">Claude + CapCut<br>— правда?</div>')
g.matte("b1", 0.0, 3.0)
js(u'  rise("#bw1", %.3f); sink("#bw1", %.3f);' % (0.15, S(u"монтувати", 5.10) - 0.6))
g.sfx("whoosh-short", 0.15)

# 2 · MEME — «шо за хуйня» on «Це скам! Це фігня.» -----------------------------------
g.meme(F, J, "63", E(u"фігня.", 12.54) + 0.05, dur=1.1)

# 2a · FULL — the fake «swarm» program itself (her ask, 2026-12-03): the real reel she
# found (instagram.com/reel/DfzgdWVzOpy, 12.0-17.2 s, cropped 1.5x onto the laptop so
# the coloured cursors read), full screen while she describes it; she stays in the
# lower-left corner as her own cut-out, still talking. Captions run on top.
s0 = S(u"І", 6.30) - 0.12
s1 = E(u"нарізають.", 10.30) + 0.25
g.mattes.append(
    u'      <video id="igclip" class="plate" src="assets/swarm-clip.mp4"\n'
    u'             data-start="%.3f" data-duration="%.3f" data-media-start="0"\n'
    u'             muted playsinline></video>' % (s0, s1 - s0))
g.matte("pip", round(s0, 3), round(s1 - s0, 3))
g.mattes[-1] = g.mattes[-1].replace(u'class="plate matte"', u'class="plate pip"')
EXTRA += u"""
    #igclip { opacity: 0; }
    .pip { opacity: 0;
           filter: drop-shadow(0 10px 28px rgba(0,0,0,.45)); }
    .proof { position: absolute; left: 0; right: 0; margin: auto; top: 880px; width: 860px;
             border-radius: 28px; background: #fff; padding: 10px;
             box-shadow: 0 1px 3px rgba(36,25,25,.12), 0 14px 40px rgba(36,25,25,.22); }
    .proof img { display: block; width: 100%; border-radius: 20px; }
"""
js(u'''
  tl.fromTo("#igclip", {opacity: 0, scale: 1.06}, X({opacity: 1, scale: 1, duration: .35, ease: "power2.out"}), %(a).3f);
  gsap.set("#matte-pip", {transformOrigin: "0%% 100%%", x: 24, y: -360, scale: .42});
  tl.fromTo("#matte-pip", {opacity: 0, y: -320}, X({opacity: 1, y: -360, duration: .4, ease: "back.out(1.4)"}), %(a).3f + .1);
  tl.to("#igclip", {opacity: 0, duration: .25, ease: "power1.in"}, %(b).3f - .25);
  tl.to("#matte-pip", {opacity: 0, duration: .2, ease: "power1.in"}, %(b).3f - .25);
''' % {"a": s0, "b": s1})
g.sfx("whoosh-short", s0)

# 2b · PROOF — its real name, her screenshot of the store page (her ask, 2026-12-03) --
p0 = S(u"виведу", 18.00) - 0.1
p1 = S(u"Але", 19.80) - 0.15
F.append(u'        <div id="proof" class="proof hid"><img src="assets/swarm-rebuild.jpg" alt=""></div>')
js(u'  pop("#proof", %.3f); sink("#proof", %.3f);' % (p0, p1))
g.sfx("pop", p0)

# 3 · SHUFFLE — what it is NOT: офіційна інтеграція / конектор / MCP, each struck ------
t_of, t_kon, t_mcp, t_tak = S(u"Офіційної", 22.10), S(u"конектора,", 25.76), S(u"MCP,", 26.80), E(u"такого.", 27.80)
SH1 = [(u"of", u"<s>офіційна інтеграція</s>", t_of - 0.05, E(u"немає.", 24.93) - 0.35),
       (u"ko", u"<s>конектор</s>", t_kon - 0.1, E(u"конектора,", 25.76)),
       (u"mc", u"<s>MCP</s>", t_mcp - 0.05, E(u"MCP,", 26.80) + 0.1)]
for sid, html, _, _ in SH1:
    F.append(u'        <div id="sh%s" class="shuf hid"><span class="chip">%s</span></div>' % (sid, html))
js(u'  shuffle([%s], [%s], %.3f);' % (", ".join('"#sh%s"' % s for s, _, _, _ in SH1),
                                    ", ".join("%.3f" % t for _, _, t, _ in SH1), t_tak + 0.25))
for sid, _, t, ts in SH1:
    js(u'  tl.fromTo("#sh%s s", {"--k": 0}, X({"--k": 1, duration: .3, ease: "power2.out"}), %.3f);' % (sid, ts))
    g.sfx("pop", t)

# 4 · HALF 1 — CapCut and Клод both keep a video as код -------------------------------
h1a = S(u"Коли", 30.67) - 0.2
h1b = E(u"рендерить.", 38.77) + 0.05
HALF.append((h1a, h1b))
t_cc, t_kod1, t_klod, t_cherez, t_rend = S(u"CapCut", 31.12), S(u"код.", 34.30), S(u"Клод", 34.70), S(u"через", 36.71), S(u"рендерить.", 38.77)
js(u'''
  sketch("a1", "skP"); box("a1", 60, 300, 330, 130, {seed: 3}); label("a1", 225, 384, "CapCut", {size: 58});
  draw("a1", %.3f);
  sketch("c1", "skP"); box("c1", 700, 400, 320, 150, {seed: 5, fill: true}); label("c1", 860, 494, "</> код", {size: 60});
  sketch("r1", "skP"); arrow("r1", 400, 370, 690, 450, {seed: 7, bend: -.08});
  draw("r1", %.3f, .4); draw("c1", %.3f);
  sketch("k1", "skP"); box("k1", 60, 540, 330, 130, {seed: 9}); label("k1", 225, 624, "Клод", {size: 62});
  draw("k1", %.3f);
  sketch("r2", "skP"); arrow("r2", 400, 600, 690, 520, {seed: 11, bend: .08});
  draw("r2", %.3f, .4);
  erase("a1", %.3f); erase("c1", %.3f); erase("r1", %.3f); erase("k1", %.3f); erase("r2", %.3f);
''' % (t_cc - 0.2, t_kod1 - 0.55, t_kod1 - 0.2, t_klod - 0.1, t_cherez - 0.2, h1b, h1b, h1b, h1b, h1b))
g.sfx("whoosh-short", h1a); g.sfx("click-soft", t_kod1); g.sfx("click-soft", t_cherez)

# 5 · HALF 2 — Клод writes the code; not rendered on your computer, into the CapCut folder
h2a = S(u"а", 42.92) - 0.25
h2b = E(u"CapCut,", 48.65) + 0.45
HALF.append((h2a, h2b))
t_zam, t_komp, t_zal, t_pap = S(u"замість", 43.60), S(u"комп'ютері,", 45.44), S(u"він заливає", 46.13), S(u"папку", 48.27)
js(u'''
  sketch("k2", "skP"); box("k2", 60, 420, 300, 140, {seed: 13, fill: true}); label("k2", 210, 508, "Клод", {size: 62});
  draw("k2", %.3f, .25);
  sketch("p2", "skP"); box("p2", 690, 300, 330, 130, {seed: 15}); label("p2", 855, 384, "твій комп", {size: 52});
  arrow("p2", 370, 450, 680, 370, {seed: 17, bend: -.06}); label("p2", 520, 372, "рендер", {size: 44});
  draw("p2", %.3f, .35);
  sketch("x2", "skP"); ln("x2", 440, 330, 620, 430, {stroke: "#7A1424", strokeWidth: 7, seed: 19});
  ln("x2", 440, 430, 620, 330, {stroke: "#7A1424", strokeWidth: 7, seed: 23});
  draw("x2", %.3f, .3);
  sketch("f2", "skP"); box("f2", 690, 540, 330, 140, {seed: 29, fill: true}); label("f2", 855, 628, "папка CapCut", {size: 48});
  arrow("f2", 370, 530, 680, 610, {seed: 31, bend: .06}); label("f2", 520, 642, "код", {size: 46, color: "#7A1424"});
  draw("f2", %.3f, .4);
  erase("k2", %.3f); erase("p2", %.3f); erase("x2", %.3f); erase("f2", %.3f);
''' % (h2a + 0.5, t_zam - 0.2, t_komp - 0.05, t_zal - 0.2, h2b, h2b, h2b, h2b))
g.sfx("whoosh-short", h2a); g.sfx("click", t_komp); g.sfx("click-soft", t_zal)

# 6 · FULL — the CapCut folder: «drafts» lit, the code lands, then the editor ----------
# No screenshot from her: a clean, plausible folder window and CapCut editor with only
# what she names (the CapCut folder, «drafts», the code file, the video in CapCut).
# Coordinates are the window's own pixels (800 x 540).
f0 = S(u"І", 53.13) - 0.2
f1 = E(u"редагувати.", 63.01) + 0.25
t_chern, t_drafts, t_tudy, t_zav, t_zyav, t_red = (S(u"чернетки,", 54.72), S(u"drafts,", 55.32), S(u"туди", 56.74),
                                                   S(u"завантажує", 57.28), S(u"з'являється", 60.47), S(u"редагувати.", 63.01))
FOLDER = u'<svg width="%d" height="%d" viewBox="0 0 48 40"><path d="M2 6a4 4 0 0 1 4-4h12l5 5h19a4 4 0 0 1 4 4v23a4 4 0 0 1-4 4H6a4 4 0 0 1-4-4z" fill="%s"/></svg>'
C.append(u"""
        <div id="stage">
          <div id="win">
            <div id="fs">
              <div class="fb-top"><i></i><i></i><i></i><span class="fb-path"><b>CapCut</b><span id="crumb"> › drafts</span></span></div>
              <div class="fb-side"><div class="fb-it on">%(f16)s CapCut</div></div>
              <div class="fb-main">
                <div id="g1" class="fb-grid">
                  <div class="fb-f" id="drafts">%(f90)s<span>drafts</span></div>
                </div>
                <div id="g2" class="fb-grid">
                  <div class="fb-file" id="code"><div class="fb-doc">&lt;/&gt;</div><span>draft_content.json</span></div>
                </div>
              </div>
            </div>
            <div id="ed">
              <div class="ed-top"><b>CapCut</b></div>
              <div class="ed-view"><div class="ed-frame"><div class="ed-play"></div></div></div>
              <div class="ed-tl">
                <div class="ed-tr"><span class="ed-c" style="left:20px;width:250px"></span><span class="ed-c" style="left:276px;width:180px"></span>
                  <span class="ed-c" style="left:462px;width:300px"></span></div>
                <div class="ed-tr t2"><span class="ed-c" style="left:20px;width:740px"></span></div>
                <div class="ed-tr t3"><span class="ed-c" style="left:60px;width:120px"></span><span class="ed-c" style="left:300px;width:140px"></span>
                  <span class="ed-c" style="left:560px;width:110px"></span></div>
                <div id="ph"></div>
              </div>
            </div>
          </div>
        </div>""" % {"f16": FOLDER % (18, 15, "#8E8A84"), "f90": FOLDER % (110, 92, "#7FA7E6")})
EXTRA += u"""
    #cover { background: radial-gradient(120% 80% at 50% 35%, #FFFFFF 0%, #F6EFEF 70%, #F1E7E7 100%); }
    #stage { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; perspective: 2200px; }
    #win { position: absolute; left: 0; top: 0; width: 800px; height: 540px; background: #FFFFFF;
           border-radius: 16px; font-family: "Google Sans", sans-serif; color: #1F1E1D; overflow: hidden;
           box-shadow: 0 2px 6px rgba(36,25,25,.10), 0 30px 80px rgba(36,25,25,.22);
           transform-origin: 0 0; will-change: transform; }
    #fs, #ed { position: absolute; left: 0; top: 0; width: 800px; height: 540px; }
    .fb-top { height: 48px; border-bottom: 1px solid #ECEAE6; display: flex; align-items: center; padding: 0 16px; gap: 8px; background: #F7F6F4; }
    .fb-top i { width: 12px; height: 12px; border-radius: 50%; background: #DAD7D2; }
    .fb-path { margin-left: 24px; font-size: 16px; color: #5E5D59; }
    .fb-path b { font-weight: 500; color: #1F1E1D; }
    #crumb { display: inline-block; vertical-align: top; white-space: nowrap; clip-path: inset(0 100% 0 0); }
    .fb-side { position: absolute; left: 0; top: 48px; width: 180px; height: 492px; background: #F7F6F4; border-right: 1px solid #ECEAE6; padding: 14px 10px; }
    .fb-it { display: flex; align-items: center; gap: 8px; font-size: 14px; padding: 8px 10px; border-radius: 8px; }
    .fb-it.on { background: #ECEAE6; font-weight: 500; }
    .fb-main { position: absolute; left: 180px; top: 48px; width: 620px; height: 492px; }
    .fb-grid { position: absolute; left: 40px; top: 40px; }
    .fb-f, .fb-file { display: flex; flex-direction: column; align-items: center; gap: 8px; width: 170px; padding: 14px 8px; border-radius: 14px; font-size: 16px; }
    .fb-f span, .fb-file span { padding: 2px 8px; border-radius: 6px; }
    #g2 { opacity: 0; visibility: hidden; }
    .fb-doc { width: 80px; height: 100px; border-radius: 8px; background: #fff; border: 2px solid #DAD7D2;
              display: flex; align-items: center; justify-content: center; font: 700 26px "Google Sans", monospace; color: #7A1424; }
    #ed { background: #161618; color: #fff; opacity: 0; visibility: hidden; }
    .ed-top { height: 44px; display: flex; align-items: center; padding: 0 18px; font-size: 16px; border-bottom: 1px solid #2A2A2E; }
    .ed-view { position: absolute; left: 0; top: 44px; width: 800px; height: 270px; display: flex; align-items: center; justify-content: center; }
    .ed-frame { width: 136px; height: 242px; border-radius: 6px; background: linear-gradient(160deg, #6B5550, #2E2626); position: relative; }
    .ed-play { position: absolute; left: 56px; top: 104px; width: 0; height: 0; border-left: 28px solid rgba(255,255,255,.85);
               border-top: 17px solid transparent; border-bottom: 17px solid transparent; }
    .ed-tl { position: absolute; left: 0; top: 314px; width: 800px; height: 226px; background: #1E1E21; border-top: 1px solid #2A2A2E; }
    .ed-tr { position: relative; height: 54px; margin-top: 14px; }
    .ed-c { position: absolute; top: 0; height: 54px; border-radius: 6px; background: #3D7E86; border: 2px solid #4E98A0; }
    .ed-tr.t2 .ed-c { background: #3A3A70; border-color: #5050A0; height: 34px; }
    .ed-tr.t3 .ed-c { background: #8A5A2E; border-color: #B07740; height: 34px; }
    #ph { position: absolute; left: 30px; top: 0; width: 3px; height: 226px; background: #fff; }
    #ph::before { content: ""; position: absolute; left: -7px; top: 0; width: 17px; height: 12px; border-radius: 3px; background: #fff; }
"""


def cam(px, py, sc, cx=540, cy=760):
    return (round(cx - 400 - sc * (px - 400), 1), round(cy - 270 - sc * (py - 270), 1))


WIDE = (1.25,) + cam(400, 270, 1.25)
DRF = (2.1,) + cam(310, 190, 2.1)       # the drafts folder
ED = (1.25,) + cam(400, 270, 1.25)
TL = (1.75,) + cam(400, 400, 1.75)      # the timeline
js(u"""
  gsap.set("#win", {transformOrigin: "400px 270px"});
  gsap.set("#win", {x: %(wx)s, y: %(wy)s + 220, scale: %(ws)s * .86, rotationX: 24, rotationY: -20, rotationZ: 5});
  tl.to("#win", {x: %(wx)s, y: %(wy)s, scale: %(ws)s, rotationX: 9, rotationY: -12, rotationZ: 2, duration: 1.2, ease: "power3.out"}, %(f0)s + .1);
  tl.to("#win", {x: %(dx)s, y: %(dy)s, scale: %(ds)s, rotationX: 3, rotationY: 6, rotationZ: 0, duration: 1.0, ease: "power3.inOut"}, %(chern)s - .4);
  tl.to("#drafts", {backgroundColor: "#E8EEF9", duration: .2}, %(drafts)s);
  tl.to("#drafts span", {backgroundColor: "#2C6BED", color: "#fff", duration: .2}, %(drafts)s);
  tl.to("#drafts", {scale: .95, duration: .1, yoyo: true, repeat: 1}, %(tudy)s - .1);
  tl.to("#g1", {autoAlpha: 0, duration: .2}, %(tudy)s + .1);
  tl.to("#crumb", {clipPath: "inset(0 0%% 0 0)", duration: .3, ease: "steps(8)"}, %(tudy)s + .1);
  tl.fromTo("#g2", {autoAlpha: 0, y: -60}, X({autoAlpha: 1, y: 0, duration: .5, ease: "back.out(1.6)"}), %(zav)s + .1);
  tl.to("#win", {x: %(ex)s, y: %(ey)s, scale: %(es)s, rotationX: 8, rotationY: -10, rotationZ: 1, duration: 1.0, ease: "power3.inOut"}, %(zyav)s - .9);
  tl.fromTo("#ed", {autoAlpha: 0}, X({autoAlpha: 1, duration: .35}), %(zyav)s - .3);
  tl.fromTo("#ed .ed-c", {scaleX: 0, transformOrigin: "0 50%%"}, X({scaleX: 1, duration: .45, stagger: .05, ease: "power2.out"}), %(zyav)s - .1);
  tl.to("#win", {x: %(tx)s, y: %(ty)s, scale: %(ts)s, rotationX: 3, rotationY: 5, rotationZ: 0, duration: 1.0, ease: "power3.inOut"}, %(zyav)s + .9);
  tl.to("#ph", {x: 420, duration: 2.2, ease: "none"}, %(zyav)s + .6);
  tl.to("#ed .ed-tr:first-child .ed-c:nth-child(2)", {borderColor: "#fff", backgroundColor: "#56A3AC", duration: .2}, %(red)s - .2);
  full(%(f0)s, %(f1)s);
""" % {"wx": WIDE[1], "wy": WIDE[2], "ws": WIDE[0], "dx": DRF[1], "dy": DRF[2], "ds": DRF[0],
       "ex": ED[1], "ey": ED[2], "es": ED[0], "tx": TL[1], "ty": TL[2], "ts": TL[0],
       "f0": "%.3f" % f0, "f1": "%.3f" % f1, "chern": "%.3f" % t_chern, "drafts": "%.3f" % t_drafts,
       "tudy": "%.3f" % t_tudy, "zav": "%.3f" % t_zav, "zyav": "%.3f" % t_zyav, "red": "%.3f" % t_red})
g.sfx("whoosh-short", f0); g.sfx("click", t_drafts); g.sfx("click-soft", t_tudy); g.sfx("pop", t_zav + 0.1)
g.sfx("whoosh-short", t_zyav - 0.3); g.sfx("click-soft", t_red - 0.2); g.sfx("whoosh-short", f1)

# 7 · THE THREE НЮАНСИ — one card each, on its «По-перше / По-друге / По-третє» --------
NU = [(u"n1", u"<b>1</b> Тільки з комп'ютера", S(u"По-перше,", 66.80), E(u"телефону.", 71.03) + 0.3),
      (u"n2", u"<b>2</b> Може відтворитись криво", S(u"По-друге,", 78.27), E(u"криво.", 84.42) + 0.2),
      (u"n3", u"<b>3</b> Немає сенсу для експертки", S(u"по-третє,", 92.22), E(u"експертки,", 96.88) + 0.1)]
for sid, html, t, end in NU:
    F.append(u'        <div id="sh%s" class="shuf hid"><span class="chip">%s</span></div>' % (sid, html))
    js(u'  shuffle(["#sh%s"], [%.3f], %.3f);' % (sid, t - 0.05, end))
    g.sfx("pop", t - 0.05)

# 8 · MEME — «десь пройоб але де» on «не зрозумієш, що зламалось» ---------------------
g.meme(F, J, "33", E(u"зламалось,", 87.00) + 0.05, dur=1.15)

# 9 · SHUFFLE — what an expert actually needs: анімації / паузи / субтитри -------------
t_par, t_vyr, t_post, t_subt = S(u"пару", 98.23), S(u"вирізати", 99.09), S(u"поставити", 99.87), E(u"субтитри.", 100.25)
SH2 = [(u"an", u"<i></i>пару анімацій", t_par - 0.05), (u"pa", u"<i></i>вирізати паузи", t_vyr - 0.05),
       (u"su", u"<i></i>субтитри", t_post)]
for sid, html, _ in SH2:
    F.append(u'        <div id="sh%s" class="shuf hid"><span class="chip">%s</span></div>' % (sid, html))
js(u'  shuffle([%s], [%s], %.3f);' % (", ".join('"#sh%s"' % s for s, _, _ in SH2),
                                    ", ".join("%.3f" % t for _, _, t in SH2), t_subt + 0.4))
for _, _, t in SH2:
    g.sfx("pop", t)

# 10 · YOUTUBE — «важкі відео на YouTube» ----------------------------------------------
t_yt = S(u"на YouTube,", 103.64)
F.append(u'        <div id="shyt" class="shuf hid"><span class="chip">%s важкі відео на YouTube</span></div>'
         % mark("youtube", 44).replace(u'class="mark"', u'class="mark" style="color:#C4302B"'))
js(u'  shuffle(["#shyt"], [%.3f], %.3f);' % (S(u"важкі", 102.92) - 0.05, E(u"бачення,", 104.98) + 0.3))
g.sfx("pop", S(u"важкі", 102.92) - 0.05)

# 11 · MEME — shrek side-look on «скільки там правити в рілсі на півтори хвилини?» ------
g.meme(F, J, "51", E(u"хвилини?", 124.66) + 0.05, dur=1.15)

# 12 · BEHIND — «оверкіл» ----------------------------------------------------------------
t_ov, e_ov = S(u"оверкіл.", 131.34), E(u"оверкіл.", 131.34)
B.append(u'        <div id="bw2" class="big hid" data-layout-allow-occlusion style="top:330px; font-size:190px">оверкіл</div>')
g.matte("b2", round(t_ov - 0.5, 3), 1.9)
js(u'  rise("#bw2", %.3f); sink("#bw2", %.3f);' % (t_ov - 0.35, S(u"Якщо", 132.0) - 0.3))
g.sfx("whoosh-short", t_ov - 0.35)
BLACKOUT.append((t_ov - 0.03, e_ov))

# 13 · CTA — «Пиши «+»», then «Підпишись» in the subtitle band ---------------------------
t_plus, t_pidp = S(u"пиши", 138.03), S(u"А", 140.77)
F.append(u'''        <div id="ctp1" class="pill hid" style="left:0; right:0; margin:auto; width:max-content; top:1404px;
             font-size:46px; padding:28px 56px">Пиши «+» — розкажу про консультацію</div>''')
F.append(u'''        <div id="ctp2" class="pill hid" style="left:0; right:0; margin:auto; width:max-content; top:1404px;
             font-size:46px; padding:28px 56px">Підпишись</div>''')
js(u'  pop("#ctp1", %.3f); out("#ctp1", %.3f); pop("#ctp2", %.3f);' % (t_plus - 0.1, t_pidp - 0.25, t_pidp))
g.sfx("pop", t_plus - 0.1); g.sfx("pop", t_pidp)
BLACKOUT.append((t_plus - 0.05, DUR))

# ---------------------------------------------------------------- half screens + their mattes
for i, (a, b) in enumerate(HALF):
    g.matte("half%d" % (i + 1), round(a - 0.1, 3), round(b - a + 1.2, 3))
    js("  half(%.3f, %.3f);" % (a, b))
    PLACE.append((a + 0.4, b + 0.2, "bottom", 850))


def main():
    chunks = g.chunks(CAPS, place=PLACE)
    doc = g.document(title=u"Reel 88 — Claude + CapCut", plate="assets/base.mp4",
                     behind="\n".join(B), panel="\n".join(P), front="\n".join(F), cover="\n".join(C),
                     js="\n".join(J), chunks=chunks, blackout=BLACKOUT, extra_css=EXTRA)
    g.write(HERE, doc)
    print("index.html  %d caption chunks, %d sfx cues, %d mattes, %d memes" % (len(chunks), len(g.cues), len(g.mattes), len(g.memes)))


main()
