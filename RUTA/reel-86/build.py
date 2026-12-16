# -*- coding: utf-8 -*-
"""Reel 86 — «Чи потрібні скіли, якщо Opus 5.5 такий розумний?». Batch 2026-12-15
(raw 20261215_130909). STYLE.md §00 + her review of reel 61; skeleton from reel-61.

Chain: behind «Opus 5.5» (cover) -> glass TikTok comment (the quote) -> meme 63 on «фігня»
-> glass «Claude Opus 5.5» pill -> meme 51 on «так багато розповідаю» -> HALF 1 scheme
код -> рендер -> відео -> behind «HyperFrames» literally on «вирізати мене, щоб поставити
щось за фоном» -> meme 60 on «велосипед» -> glass repo card «hyperframes · GitHub» (Code on
«взяти») -> FULL the file, a platform-ad sequence: 1 основа (the same repo card), 2 як
виглядає рілс (4 rows tick on her words), 3 дизайн (шрифти / кольори / стиль анімації) ->
HALF 2 scheme HyperFrames = камера, Opus = монтажер -> CTA pill «Підпишись».

Her head is high on this plate (top ≈ y 400-460): no room above her, so the glass cards
sit over her chest (y ≈ 1030-1300) and the panel captions sit on top of the panel.

usage: python3 build.py   (then: sh work/b1021/mattes.sh 86; python3 tools/sfx.py mix 86)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gstyle import G, Words, load_caps, mark  # noqa: E402

NN = "86"
DUR = 91.016           # (2731 plate frames - 0.5) / 30
g = G(dur=DUR, reel=NN)
g.PANEL_TOP = 300      # her pushed head top ≈ y 730-790: captions go on top of the panel

FIX = {
    u"й": None, u"мутіги": u"тільки", u"розумно,": u"розумний,", u"що власне,": u"щоб, власне,",
    u"Клод": u"Claude", u"Опус": u"Opus", u"Hyperframes,": u"HyperFrames,", u"Більшовтого": u"Більше того,",
    u"Hyperframe": u"HyperFrames,", u"сікей?": u"який", u"шфайі": u"файлі", u"ваше": u"має",
    u"тер": u"рілс:", u"кольори,": u"кольори", u"бустилі": u"стилі", u"опасу.": u"Opus,",
    u"область": u"Opus", u"Hyperframes.": u"HyperFrames.", u"Hyperframes": u"HyperFrames",
    u"HyperFrame": u"HyperFrames", (u"опус", 82.5): u"Opus", u"її": None,
    u"провокації,": u"АІ-провокації,", u"підпишись)": u"підпишись",
}
CAPS = load_caps(NN, FIX)
# «швидкий» (raw 27.23-27.88) is in the plate, but whisper left it empty
CAPS.append({"w": u"швидкий", "s": 24.68, "e": 25.33, "src": "script"})
CAPS.sort(key=lambda c: c["s"])
W = Words(CAPS)
S, E = W.s, W.e

B, P, F, C, J = [], [], [], [], []
BLACKOUT, PLACE, HALF = [], [], []
g.cta_start = S(u"А", 87.63)


def js(s):
    J.append(s)


P.append(u'<svg class="sk" id="skP" data-layout-allow-occlusion width="1080" height="1240" viewBox="0 0 1080 1240"></svg>')

EXTRA = u'''
    .glass { position: absolute; border-radius: 36px;
             background: rgba(255,255,255,.62);
             -webkit-backdrop-filter: blur(22px) saturate(1.5); backdrop-filter: blur(22px) saturate(1.5);
             box-shadow: inset 0 1px 0 rgba(255,255,255,.85), inset 0 0 0 1px rgba(255,255,255,.45),
                         0 12px 36px rgba(36,25,25,.16); }
    .cm { left: 150px; top: 1030px; width: 780px; padding: 24px 28px; }
    .cm .hd { display: flex; align-items: center; gap: 14px; font-size: 26px; font-weight: 500;
              color: #574142; margin-bottom: 16px; }
    .cm .hd .mark { color: #241919; }
    .cm .hd b { width: 40px; height: 40px; border-radius: 50%; background: #DEBFBF; display: inline-block; }
    .bub { display: inline-block; border-radius: 26px; padding: 16px 24px; font-size: 36px;
           font-weight: 500; line-height: 1.25; background: rgba(255,255,255,.94); color: #241919;
           border-top-left-radius: 8px; }
    .gp { left: 0; right: 0; margin: auto; width: max-content; top: 1080px; height: 108px; border-radius: 54px;
          padding: 0 40px 0 30px; display: flex; align-items: center; gap: 20px; font-size: 44px;
          font-weight: 700; color: #241919; letter-spacing: -.01em; }
    .gp .mark { color: #7A1424; }
    .repo { left: 150px; top: 1030px; width: 780px; padding: 26px 30px; }
    .repo .r1 { display: flex; align-items: center; gap: 16px; font-size: 26px; color: #574142; font-weight: 500; }
    .repo .r1 i { font-style: normal; font-weight: 700; color: #241919; }
    .repo .nm { font-size: 46px; font-weight: 700; color: #241919; margin: 12px 0 18px; letter-spacing: -.01em; }
    .repo .r2 { display: flex; align-items: center; gap: 16px; }
    .free { border-radius: 16px; border: 2px solid #DEBFBF; background: #FFF8F7; color: #7A1424;
            font-size: 28px; font-weight: 500; padding: 8px 18px; }
    .codeb { margin-left: auto; border-radius: 16px; background: #7A1424; color: #fff; font-size: 30px;
             font-weight: 700; padding: 12px 28px; }
'''

# 1 · BEHIND — «Opus 5.5»: the cover frame ---------------------------------------------
t_op, e_op = S(u"\"Opus", 1.70), E(u"5.5", 2.19)
B.append(u'        <div id="bw1" class="big hid" data-layout-allow-occlusion style="top:300px; font-size:190px">Opus 5.5</div>')
g.matte("b1", 0.0, 3.2)
js(u'  rise("#bw1", 0.20); sink("#bw1", %.3f);' % (S(u"такий", 2.43) + 0.25))
g.sfx("whoosh-short", 0.2)
BLACKOUT.append((t_op - 0.03, e_op))

# 2 · ABOVE (over her chest) — the TikTok comment she got -----------------------------
t_tak, e_zav, t_ale = S(u"такий", 2.43), E(u"заважають\".", 4.15), S(u"але", 7.43)
F.append(u'''
        <div id="c1" class="glass cm hid">
          <div class="hd">%s<span>коментар</span></div>
          <div><span class="bub">Opus 5.5 такий розумний, що скіли тільки заважають</span></div>
        </div>''' % mark("tiktok", 34))
js(u'  rise("#c1", %.3f); sink("#c1", %.3f);' % (t_tak + 0.15, t_ale - 0.1))
g.sfx("notification", t_tak + 0.15)
BLACKOUT.append((t_tak - 0.03, e_zav))

# meme on «фігня»
g.meme(F, J, "63", E(u"фігня.", 8.22) + 0.1, dur=1.2)

# 3 · glass pill — Claude Opus 5.5 ----------------------------------------------------
t_cl, t_ale2 = S(u"Claude", 9.55), S(u"Але", 13.51)
F.append(u'        <div id="gp1" class="glass gp hid">%s<span>Claude Opus 5.5</span></div>' % mark("claude", 56))
js(u'  pop("#gp1", %.3f); out("#gp1", %.3f);' % (t_cl - 0.05, t_ale2 - 0.15))
g.sfx("pop", t_cl - 0.05)
BLACKOUT.append((t_cl - 0.03, E(u"5.5", 10.68)))

# meme on «який я так багато розповідаю»
g.meme(F, J, "51", E(u"розповідаю,", 19.84) + 0.1, dur=1.2)

# 4 · HALF 1 — the scheme: код -> рендер -> відео --------------------------------------
h0 = S(u"Він", 22.53) - 0.15
h1 = E(u"у відео.", 30.67) + 0.35
HALF.append((h0, h1))
t_vidp, t_rend, t_vid = S(u"відповідає", 22.86), S(u"рендер.", 26.84), S(u"відео", 28.10)
js(u'''
  sketch("a1", "skP"); box("a1", 100, 470, 250, 150, {seed: 3, fill: true});
  label("a1", 225, 562, "код", {size: 60});
  draw("a1", %.3f);
  sketch("a2", "skP"); arrow("a2", 370, 560, 700, 560, {seed: 5, bend: -.12});
  label("a2", 535, 500, "рендер", {size: 50});
  draw("a2", %.3f);
  sketch("a3", "skP"); box("a3", 720, 470, 260, 150, {seed: 7});
  label("a3", 850, 562, "відео", {size: 60});
  draw("a3", %.3f);
  erase("a1", %.3f); erase("a2", %.3f); erase("a3", %.3f);
''' % (h0 + 0.6, t_rend - 0.75, t_vid - 0.2, h1, h1, h1))
g.sfx("whoosh-short", h0); g.sfx("click-soft", t_rend); g.sfx("click-soft", t_vid)

# 5 · BEHIND — «HyperFrames», literally as she says «вирізати мене, щоб поставити щось за фоном»
t_vyr, e_fon = S(u"вирізати", 37.17), E(u"фоном.", 39.09)
B.append(u'        <div id="bw2" class="big hid" data-layout-allow-occlusion style="top:300px; font-size:170px">HyperFrames</div>')
g.matte("b2", round(t_vyr - 0.4, 3), round(e_fon - t_vyr + 1.0, 3))
js(u'  rise("#bw2", %.3f); sink("#bw2", %.3f);' % (S(u"щоб", 38.13) - 0.1, e_fon + 0.2))
g.sfx("whoosh-short", S(u"щоб", 38.13) - 0.1)

# meme on «видумати велосипед»
g.meme(F, J, "60", E(u"велосипед", 40.83) + 0.1, dur=1.2)

# 6 · glass repo card — free, take it from GitHub ----------------------------------------
t_nav, t_bezk, t_vz, t_vyk = S(u"навіщо,", 45.0), S(u"безкоштовний,", 48.16), S(u"взяти", 48.88), S(u"використати", 50.87)
F.append(u'''
        <div id="rp" class="glass repo hid">
          <div class="r1"><i>GitHub</i><span>· skill</span></div>
          <div class="nm">hyperframes</div>
          <div class="r2"><span id="fr" class="free hid">безкоштовно</span><span id="cb" class="codeb">Code</span></div>
        </div>''')
js(u'''
  rise("#rp", %.3f);
  pop("#fr", %.3f);
  tl.to("#cb", {keyframes: {scale: [1, .9, 1]}, duration: .3, ease: "power2.out"}, %.3f);
  sink("#rp", %.3f);
''' % (S(u"HyperFrames,", 46.22) - 0.2, t_bezk, t_vz, t_vyk - 0.25))
g.sfx("pop", S(u"HyperFrames,", 46.22) - 0.2); g.sfx("click", t_vz)

# 7 · FULL — the file, platform-ad sequence (a plausible editor; only her labels) --------
f0 = t_vyk - 0.15
t_dvi, t_odna, t_obr = S(u"дві", 54.93), S(u"Одна", 55.93), S(u"обрізати", 58.38)
t_seif, t_rozm, t_vyr2 = S(u"сейф-зона,", 60.34), S(u"розміщати", 61.94), S(u"вирізати", 63.28)
t_sche, t_shr, t_kol, t_anim = S(u"ще", 64.88), S(u"шрифти,", 66.62), S(u"кольори", 67.16), S(u"анімації.", 68.08)
f1 = t_anim + 0.75
C.append(u"""
        <div id="stage">
          <div id="win">
            <div class="ed-bar"><i></i><i></i><i></i><span>монтаж.md</span></div>
            <div id="s1" class="ed-sec" style="top:78px">
              <div class="ed-h">1 · Основа</div>
              <div class="ed-repo"><div><i>GitHub</i> · skill</div><b>hyperframes</b><span class="ed-free">безкоштовно</span></div>
            </div>
            <div id="s2" class="ed-sec dim" style="top:318px">
              <div class="ed-h">2 · Як виглядає рілс</div>
              <div class="ed-row"><u id="k1"></u>не обрізати верх і низ голови</div>
              <div class="ed-row"><u id="k2"></u>сейф-зона</div>
              <div class="ed-row"><u id="k3"></u>де можна і де не можна розміщати елементи</div>
              <div class="ed-row"><u id="k4"></u>як вирізати погані дублі</div>
            </div>
            <div id="s3" class="ed-sec dim" style="top:668px">
              <div class="ed-h">3 · Дизайн</div>
              <div class="ed-row" id="d1"><em class="ed-aa">Aa</em>шрифти</div>
              <div class="ed-row" id="d2"><em class="ed-sw"><s style="background:#7A1424"></s><s style="background:#F2C7CA"></s><s style="background:#fff"></s></em>кольори</div>
              <div class="ed-row" id="d3"><em class="ed-cv"><svg width="56" height="40" viewBox="0 0 56 40"><path d="M4 36 C 22 36, 26 4, 52 4" fill="none" stroke="#7A1424" stroke-width="4" stroke-linecap="round"/></svg></em>стиль анімації</div>
            </div>
          </div>
        </div>""")
EXTRA += u"""
    #cover { overflow: hidden; background: radial-gradient(120% 80% at 50% 35%, #FFFFFF 0%, #F6EFEF 70%, #F1E7E7 100%); }
    #stage { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; perspective: 2200px; }
    #win { position: absolute; left: 0; top: 0; width: 760px; height: 980px; background: #fff;
           border-radius: 28px; font-family: "Google Sans", sans-serif; color: #241919; overflow: hidden;
           box-shadow: 0 2px 6px rgba(36,25,25,.10), 0 30px 80px rgba(36,25,25,.22);
           transform-origin: 0 0; will-change: transform; }
    .ed-bar { position: absolute; left: 0; top: 0; width: 760px; height: 56px; background: #FFF0F0;
              display: flex; align-items: center; gap: 10px; padding: 0 22px; box-sizing: border-box; }
    .ed-bar i { width: 14px; height: 14px; border-radius: 50%; background: #DEBFBF; }
    .ed-bar span { margin-left: 18px; font-size: 22px; font-weight: 500; color: #574142; background: #fff;
                   border-radius: 12px 12px 0 0; padding: 14px 20px 12px; align-self: flex-end; }
    .ed-sec { position: absolute; left: 36px; width: 688px; transition: none; }
    .ed-sec.dim { opacity: .3; }
    .ed-h { font-size: 32px; font-weight: 700; color: #7A1424; margin-bottom: 18px; letter-spacing: -.01em; }
    .ed-repo { border: 2px solid #ECE6E6; border-radius: 20px; padding: 20px 24px; font-size: 22px;
               color: #574142; position: relative; }
    .ed-repo i { font-style: normal; font-weight: 700; color: #241919; }
    .ed-repo b { display: block; font-size: 36px; color: #241919; margin-top: 6px; }
    .ed-free { position: absolute; right: 22px; top: 50%; transform: translateY(-50%); border-radius: 14px;
               border: 2px solid #DEBFBF; background: #FFF8F7; color: #7A1424; font-size: 22px; padding: 6px 14px; }
    .ed-row { display: flex; align-items: center; gap: 18px; font-size: 27px; font-weight: 500; height: 64px;
              border-bottom: 2px solid #F3ECEC; }
    .ed-row u { width: 34px; height: 34px; border-radius: 10px; border: 3px solid #DEBFBF; flex: none;
                position: relative; box-sizing: border-box; }
    .ed-row u::after { content: ""; position: absolute; left: 8px; top: 2px; width: 9px; height: 17px;
                       border: solid #fff; border-width: 0 4px 4px 0; transform: rotate(45deg); }
    .ed-row em { font-style: normal; width: 64px; flex: none; display: flex; align-items: center; gap: 4px; }
    .ed-aa { font-size: 34px; font-weight: 700; color: #7A1424; }
    .ed-sw s { width: 18px; height: 18px; border-radius: 50%; border: 2px solid #DEBFBF; display: block; }
"""


def cam(px, py, sc, cx=540, cy=860):
    # the window turns and scales about its own centre (380, 490)
    return (round(cx - 380 - sc * (px - 380), 1), round(cy - 490 - sc * (py - 490), 1))


V = {
    "WIDE": (1.1,) + cam(380, 490, 1.1),
    "S1": (1.3,) + cam(380, 190, 1.3, cy=820),
    "S2": (1.3,) + cam(380, 480, 1.3, cy=820),
    "S3": (1.3,) + cam(380, 800, 1.3, cy=880),
}
v = {k: {"s": a, "x": b, "y": c} for k, (a, b, c) in V.items()}
js(u"""
  gsap.set("#win", {transformOrigin: "380px 490px"});
  gsap.set("#win", {x: %(S1x)s, y: %(S1y)s + 220, scale: %(S1s)s * .86, rotationX: 24, rotationY: -20, rotationZ: 5});
  tl.to("#win", {x: %(S1x)s, y: %(S1y)s, scale: %(S1s)s, rotationX: 8, rotationY: -10, rotationZ: 2, duration: 1.2, ease: "power3.out"}, %(f0)s + .1);
  tl.to("#win", {x: %(Wx)s, y: %(Wy)s, scale: %(Ws)s, rotationX: 6, rotationY: 9, rotationZ: -1, duration: 1.2, ease: "power3.inOut"}, %(dvi)s - .5);
  tl.to("#s2", {opacity: 1, duration: .3}, %(dvi)s); tl.to("#s3", {opacity: 1, duration: .3}, %(dvi)s + .25);
  tl.to("#s1", {opacity: .3, duration: .3}, %(odna)s); tl.to("#s3", {opacity: .3, duration: .3}, %(odna)s);
  tl.to("#win", {x: %(S2x)s, y: %(S2y)s, scale: %(S2s)s, rotationX: 3, rotationY: -6, rotationZ: 0, duration: 1.2, ease: "power3.inOut"}, %(odna)s - .3);
  [["#k1", %(obr)s], ["#k2", %(seif)s], ["#k3", %(rozm)s], ["#k4", %(vyr2)s]].forEach(function (k) {
    tl.to(k[0], {backgroundColor: "#7A1424", borderColor: "#7A1424", duration: .15}, k[1]);
    tl.fromTo(k[0], {scale: 1}, X({keyframes: {scale: [1, 1.25, 1]}, duration: .3, ease: "power2.out"}), k[1]);
  });
  tl.to("#s2", {opacity: .3, duration: .3}, %(sche)s); tl.to("#s3", {opacity: 1, duration: .3}, %(sche)s);
  tl.to("#win", {x: %(S3x)s, y: %(S3y)s, scale: %(S3s)s, rotationX: -3, rotationY: 7, rotationZ: 0, duration: 1.2, ease: "power3.inOut"}, %(sche)s - .3);
  [["#d1", %(shr)s], ["#d2", %(kol)s], ["#d3", %(anim)s]].forEach(function (k) {
    tl.fromTo(k[0], {backgroundColor: "rgba(122,20,36,0)"}, X({backgroundColor: "rgba(122,20,36,.08)", duration: .2}), k[1]);
  });
  tl.fromTo("#d3 path", {strokeDasharray: 70, strokeDashoffset: 70}, X({strokeDashoffset: 0, duration: .5, ease: "power2.inOut"}), %(anim)s);
  full(%(f0)s, %(f1)s);
  gsap.set("#stage", {autoAlpha: 0}); tl.set("#stage", {autoAlpha: 1}, %(f0)s); tl.set("#stage", {autoAlpha: 0}, %(f1)s + .9);
""" % dict(
           **{"S1x": v["S1"]["x"], "S1y": v["S1"]["y"], "S1s": v["S1"]["s"],
              "S2x": v["S2"]["x"], "S2y": v["S2"]["y"], "S2s": v["S2"]["s"],
              "S3x": v["S3"]["x"], "S3y": v["S3"]["y"], "S3s": v["S3"]["s"],
              "Wx": v["WIDE"]["x"], "Wy": v["WIDE"]["y"], "Ws": v["WIDE"]["s"],
              "f0": "%.3f" % f0, "f1": "%.3f" % f1, "dvi": "%.3f" % t_dvi, "odna": "%.3f" % t_odna,
              "obr": "%.3f" % t_obr, "seif": "%.3f" % t_seif, "rozm": "%.3f" % t_rozm, "vyr2": "%.3f" % t_vyr2,
              "sche": "%.3f" % t_sche, "shr": "%.3f" % t_shr, "kol": "%.3f" % t_kol, "anim": "%.3f" % t_anim}))
g.sfx("whoosh-short", f0); g.sfx("whoosh-short", t_dvi - 0.5); g.sfx("whoosh-short", t_odna - 0.3)
for t in (t_obr, t_seif, t_rozm, t_vyr2):
    g.sfx("click-soft", t)
g.sfx("whoosh-short", t_sche - 0.3); g.sfx("whoosh-short", f1)
BLACKOUT.append((t_obr - 0.25, E(u"дублі.", 64.18)))
BLACKOUT.append((t_shr - 0.03, E(u"анімації.", 68.08)))

# 8 · HALF 2 — the scheme: HyperFrames = камера, Opus = монтажер ------------------------
k0 = S(u"абсолютно", 75.93) - 0.2
k1 = E(u"камерою.", 86.98) + 0.3
HALF.append((k0, k1))
t_rizni, t_kam, t_opus, t_mont = S(u"різні", 76.83), S(u"камера,", 80.67), S(u"Opus", 82.52), S(u"монтажер", 84.39)
js(u'''
  sketch("m1", "skP"); box("m1", 90, 450, 400, 130, {seed: 11, fill: true});
  label("m1", 290, 532, "HyperFrames", {size: 50});
  draw("m1", %.3f);
  sketch("m2", "skP"); box("m2", 590, 450, 400, 130, {seed: 13});
  label("m2", 790, 532, "Opus", {size: 56});
  draw("m2", %.3f);
  sketch("m3", "skP"); label("m3", 290, 650, "камера", {size: 50, color: "#7A1424"});
  draw("m3", %.3f);
  sketch("m4", "skP"); label("m4", 790, 650, "монтажер", {size: 50, color: "#7A1424"});
  draw("m4", %.3f);
  erase("m1", %.3f); erase("m2", %.3f); erase("m3", %.3f); erase("m4", %.3f);
''' % (k0 + 0.6, t_rizni + 0.1, t_kam - 0.05, t_mont - 0.05, k1, k1, k1, k1))
g.sfx("whoosh-short", k0); g.sfx("click-soft", t_kam); g.sfx("click-soft", t_mont)

# 9 · CTA — «Підпишись» in the subtitle band ----------------------------------------------
t_pid = S(u"то обов'язково", 89.86) - 0.05
F.append(u'''        <div id="ctp" class="pill hid" style="left:0; right:0; margin:auto; width:max-content; top:1404px;
             font-size:50px; padding:28px 60px">Підпишись</div>''')
js(u'  pop("#ctp", %.3f);' % t_pid)
g.sfx("pop", t_pid)
BLACKOUT.append((t_pid - 0.03, DUR))

# ---------------------------------------------------------------- half screens + their mattes
for i, (a, b) in enumerate(HALF):
    g.matte("half%d" % (i + 1), round(a - 0.1, 3), round(b - a + 1.2, 3))
    js("  half(%.3f, %.3f);" % (a, b))
    PLACE.append((a + 0.4, b + 0.2, "top", 300))


def main():
    chunks = g.chunks(CAPS, place=PLACE)
    doc = g.document(title=u"Reel 86 — чи потрібні скіли", plate="assets/base.mp4",
                     behind="\n".join(B), panel="\n".join(P), front="\n".join(F), cover="\n".join(C),
                     js="\n".join(J), chunks=chunks, blackout=BLACKOUT, extra_css=EXTRA)
    g.write(HERE, doc)
    print("index.html  %d caption chunks, %d sfx cues, %d mattes, %d memes" % (len(chunks), len(g.cues), len(g.mattes), len(g.memes)))


main()
