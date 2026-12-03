# -*- coding: utf-8 -*-
"""Reel 89 — «Що потрібно, щоб налаштувати систему контенту в Claude?».
Posts Wed 9 Dec 2026. Batch 2026-12-02 (raw 20261202_124354), level: normal
(the locked look, reel-61/85 density). STYLE.md §00 + her review of reel 61.

Chain: behind «Контент через Claude: що налаштувати?» (cover frame) -> FULL 1:
her real 30-day Instagram summary on «росту органічно» (zoom to followers) ->
her «Дякуємо!» bow left clean -> FULL 2: «Buffer», her real reel insights
screenshots fanned, zoom to Views on «аналітику» -> shuffle «3 акаунти» /
«по 10 постів» -> meme «ніхуя собі» on «дуже щедро» -> the setup steps through
one slot (Tone of Voice, сценарист, дизайн-система, монтаж, рутина) -> Threads /
Fathom through the slot -> meme «боже поможи» on «я нічого не розумію» ->
behind RUTA lockup -> HALF: RUTA + Buffer + Клод, circled on «Це все! Три додатки»
-> CTA pill «Пиши +».

usage: python3 build.py   (then: sh work/b1021/mattes.sh 89; python3 tools/sfx.py mix 89)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gstyle import G, Words, load_caps, mark  # noqa: E402

NN = "89"
DUR = 108.383          # (3252 plate frames - 0.5) / 30, floored
g = G(dur=DUR, reel=NN)
g.PANEL_TOP = 730      # panel captions: glyphs end ≈ 822, her pushed hair at ≈ 900

FIX = {
    u"пощупу": u"пощу", u"безтаргитої": u"без таргету і", u"підлічати": u"підключити",
    u"пишуть": u"пише", u"сейт.": u"цей", u"треці,": u"Threads,", u"трець.": u"Threads,",
    u"ідею,": u"ідеї,", u"це і": u"це і є", u"консертацій": u"консультацій,",
    u"більше": u"більшість", (u"з", 83.4): None, u"Ціп": u"Це", u"ця!": u"все!", (u"три", 94.6): u"Три", u"завдяки": u"завдяки якій",
    (u"з цим", 97.2): None, u"якогось": u"якої", u"процес.": u"процес.",
    u"Рута.": u"RUTA.",          # her app's name is RUTA, in English caps (her note 2026-12-03)
}
CAPS = load_caps(NN, FIX)
W = Words(CAPS)
S, E = W.s, W.e
g.cta_start = S(u"А", 95.5)

B, P, F, C, J = [], [], [], [], []
BLACKOUT, PLACE, HALF = [], [], []


def js(s):
    J.append(s)


P.append(u'<svg class="sk" id="skP" data-layout-allow-occlusion width="1080" height="1240" viewBox="0 0 1080 1240"></svg>')
EXTRA = u"""
    .shuf { top: 360px; }
    .shuf .chip .mark { color: #241919; }
    .shuf .chip b.n { display: inline-flex; align-items: center; justify-content: center; width: 52px; height: 52px;
                      border-radius: 50%; background: #7A1424; color: #fff; font-size: 30px; font-weight: 700; }
    #cover { background: radial-gradient(120% 80% at 50% 35%, #FFFFFF 0%, #F6EFEF 70%, #F1E7E7 100%); }
    .stage { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; perspective: 2200px; }
    .shot { position: absolute; left: 0; top: 0; border-radius: 28px; overflow: hidden; background: #fff;
            box-shadow: 0 2px 6px rgba(36,25,25,.10), 0 30px 80px rgba(36,25,25,.22);
            transform-origin: 0 0; will-change: transform; }
    .shot img { display: block; width: 100%; height: 100%; }
    .wm { position: absolute; left: 0; right: 0; margin: auto; width: max-content; top: 330px;
          font-family: "Google Sans", sans-serif; font-weight: 700; font-size: 64px; letter-spacing: -0.03em;
          color: #241919; background: #fff; border-radius: 999px; padding: 18px 48px;
          box-shadow: 0 1px 3px rgba(36,25,25,.10), 0 10px 30px rgba(36,25,25,.12); }
"""


def cam(px, py, sc, w, h, cx=540, cy=900):
    # a card turns and scales about its own centre (w/2, h/2): a point p of it lands at
    # O + s*(p - O) + (x, y); this puts p at (cx, cy)
    return (round(cx - w / 2.0 - sc * (px - w / 2.0), 1), round(cy - h / 2.0 - sc * (py - h / 2.0), 1))


# 1 · BEHIND — the cover: «Контент через Claude: що налаштувати?» ----------------------
# three lines at 105 px: her head top ≈ y 585 on this wide shot, last line ends ≈ 583
B.append(u'        <div id="bw1" class="big hid" data-layout-allow-occlusion style="top:300px; font-size:105px">'
         u'Контент через<br>Claude: що<br>налаштувати?</div>')
g.matte("b1", 0.0, 4.4)
js(u'  rise("#bw1", %.3f); sink("#bw1", %.3f);' % (0.15, S(u"Розкажіть", 5.1) - 1.2))
g.sfx("whoosh-short", 0.15)

# 2 · FULL 1 — her real 30-day summary on «росту органічно» -----------------------------
# insta-1201-174211.jpg (1080 x 753) shown at 900 x 627.5 — zoom ≤ 1.5x of its pixels
W1, H1 = 900.0, 627.5
f1a = S(u"росту", 13.0) - 0.45
f1b = E(u"гроші.", 15.93) + 0.1
C.append(u'''        <div class="stage" id="st1">
          <div class="shot" id="sh1" style="width:900px; height:627.5px"><img src="assets/shots/insta-1201-174211.jpg"></div>
        </div>''')
WIDE1 = (1.0,) + cam(450, 313, 1.0, W1, H1)
FOL = (1.42,) + cam(685, 300, 1.42, W1, H1)       # Followers 2,506 / Net followers +142
js(u"""
  gsap.set("#sh1", {transformOrigin: "450px 313.75px"});
  gsap.set("#sh1", {x: %(wx)s, y: %(wy)s + 220, scale: .86, rotationX: 24, rotationY: -20, rotationZ: 5});
  tl.to("#sh1", {x: %(wx)s, y: %(wy)s, scale: 1, rotationX: 8, rotationY: -10, rotationZ: 2, duration: 1.0, ease: "power3.out"}, %(a)s + .1);
  tl.to("#sh1", {x: %(fx)s, y: %(fy)s, scale: %(fs)s, rotationX: 2, rotationY: 5, rotationZ: 0, duration: 1.1, ease: "power3.inOut"}, %(org)s - .1);
  tl.to("#sh1", {x: %(wx)s, y: %(wy)s, scale: 1, rotationX: 9, rotationY: 12, rotationZ: -2, duration: .9, ease: "power3.inOut"}, %(zar)s);
  full(%(a)s, %(b)s);
""" % {"wx": WIDE1[1], "wy": WIDE1[2], "fx": FOL[1], "fy": FOL[2], "fs": FOL[0],
       "a": "%.3f" % f1a, "b": "%.3f" % f1b, "org": "%.3f" % S(u"органічно", 13.4),
       "zar": "%.3f" % S(u"заробляю", 15.3)})
g.sfx("whoosh-short", f1a); g.sfx("whoosh-short", S(u"органічно", 13.4) - 0.1); g.sfx("whoosh-short", f1b)

# 3 · FULL 2 — «Buffer»: her real reel insights, fanned; zoom to Views on «аналітику» ---
# insta-1201-174244 / 174253 / 174312 (1080 x ~1012) at 560 x 525
W2, H2 = 560.0, 525.0
f2a = S(u"це Buffer.", 19.46) - 0.2
f2b = E(u"наперед.", 24.0) + 0.05
t_anal, t_kan, t_plan = S(u"аналітику", 21.3), S(u"каналів", 22.3), S(u"планувати", 22.9)
C.append(u'''        <div class="stage hid" id="st2">
          <div class="wm" id="wm2">Buffer</div>
          <div class="shot" id="s2c" style="width:560px; height:525px"><img src="assets/shots/insta-1201-174312.jpg"></div>
          <div class="shot" id="s2b" style="width:560px; height:525px"><img src="assets/shots/insta-1201-174253.jpg"></div>
          <div class="shot" id="s2a" style="width:560px; height:525px"><img src="assets/shots/insta-1201-174244.jpg"></div>
        </div>''')
C0 = cam(280, 262, 1.0, W2, H2)
VIEWS = (1.75,) + cam(280, 400, 1.75, W2, H2)      # Views / Viewers / watch time / Follows
js(u"""
  tl.set("#st1", {autoAlpha: 0}, %(a)s - .05); tl.set("#st2", {autoAlpha: 1}, %(a)s - .05);
  gsap.set(["#s2a", "#s2b", "#s2c"], {transformOrigin: "280px 262.5px"});
  gsap.set("#s2a", {x: %(cx)s, y: %(cy)s + 260, scale: .9, rotationX: 22, rotationY: -18, rotationZ: 4});
  gsap.set("#s2b", {x: %(cx)s, y: %(cy)s + 260, scale: .9, rotationX: 22, rotationY: -18, rotationZ: 4});
  gsap.set("#s2c", {x: %(cx)s, y: %(cy)s + 260, scale: .9, rotationX: 22, rotationY: -18, rotationZ: 4});
  tl.fromTo("#wm2", {autoAlpha: 0, y: 30}, X({autoAlpha: 1, y: 0, duration: .5, ease: RISE}), %(a)s + .35);
  tl.to("#s2a", {x: %(cx)s, y: %(cy)s, scale: 1, rotationX: 8, rotationY: -10, rotationZ: 2, duration: 1.0, ease: "power3.out"}, %(a)s + .1);
  tl.to("#s2b", {x: %(cx)s - 30, y: %(cy)s - 18, scale: .96, rotationX: 8, rotationY: -10, rotationZ: -3, duration: 1.0, ease: "power3.out"}, %(a)s + .15);
  tl.to("#s2c", {x: %(cx)s - 60, y: %(cy)s - 36, scale: .92, rotationX: 8, rotationY: -10, rotationZ: -7, duration: 1.0, ease: "power3.out"}, %(a)s + .2);
  tl.to("#wm2", {autoAlpha: 0, y: -30, duration: .3, ease: "power2.in"}, %(anal)s - .45);
  tl.to("#s2a", {x: %(vx)s, y: %(vy)s, scale: %(vs)s, rotationX: 2, rotationY: 4, rotationZ: 0, duration: 1.0, ease: "power3.inOut"}, %(anal)s - .4);
  tl.to(["#s2b", "#s2c"], {autoAlpha: 0, duration: .3}, %(anal)s - .4);
  tl.to("#s2a", {x: %(cx)s + 235, y: %(cy)s + 30, scale: .9, rotationX: 6, rotationY: 12, rotationZ: 6, duration: .8, ease: "power3.inOut"}, %(kan)s - .15);
  tl.to("#s2b", {autoAlpha: 1, x: %(cx)s, y: %(cy)s - 10, scale: .9, rotationX: 6, rotationY: 0, rotationZ: 0, duration: .8, ease: "power3.inOut"}, %(kan)s - .1);
  tl.to("#s2c", {autoAlpha: 1, x: %(cx)s - 235, y: %(cy)s + 30, scale: .9, rotationX: 6, rotationY: -12, rotationZ: -6, duration: .8, ease: "power3.inOut"}, %(kan)s - .05);
  full(%(a)s, %(b)s);
""" % {"a": "%.3f" % f2a, "b": "%.3f" % f2b, "cx": C0[0], "cy": C0[1], "vx": VIEWS[1], "vy": VIEWS[2], "vs": VIEWS[0],
       "anal": "%.3f" % t_anal, "kan": "%.3f" % t_kan})
g.sfx("whoosh-short", f2a); g.sfx("whoosh-short", t_anal - 0.4); g.sfx("click-soft", t_kan - 0.1)
g.sfx("whoosh-short", f2b)

# 4 · ABOVE — the free plan, one slot: 3 акаунти -> по 10 постів --------------------------
t_try, t_des, t_kozh = S(u"три", 26.4), S(u"десять", 28.3), E(u"в кожен.", 29.0)
SH1 = [(u"ak", u'<b class="n">3</b>акаунти', t_try - 0.05), (u"po", u'<b class="n">10</b>постів у кожен', t_des - 0.05)]
for sid, html, _ in SH1:
    F.append(u'        <div id="sh%s" class="shuf hid"><span class="chip">%s</span></div>' % (sid, html))
js(u'  shuffle([%s], [%s], %.3f);' % (", ".join('"#sh%s"' % s for s, _, _ in SH1),
                                    ", ".join("%.3f" % t for _, _, t in SH1), t_kozh + 0.3))
for _, _, t in SH1:
    g.sfx("pop", t)

# 5 · MEME — «НІХУЯ СОБІ» on «це дуже щедро» -------------------------------------------------
g.meme(F, J, "30", E(u"щедро.", 31.8) + 0.05, dur=1.1)

# 6 · ABOVE — the steps through one slot ----------------------------------------------------
STEPS = [(u"s2", u'<b class="n">2</b>Tone of Voice', S(u"Tone", 34.1) - 0.1),
         (u"s3", u'<b class="n">3</b>Сценарист', S(u"сценариста,", 39.7) - 0.1),
         (u"s4", u'<b class="n">4</b>Дизайн-система', S(u"дизайн-систему,", 48.3) - 0.1),
         (u"s5", u'<b class="n">5</b>Монтаж у Клоді', S(u"монтаж", 53.6) - 0.1),
         (u"s6", u'<b class="n">6</b>Рутина щотижня', S(u"це рутина,", 57.5) - 0.05)]
for sid, html, _ in STEPS:
    F.append(u'        <div id="sh%s" class="shuf hid"><span class="chip">%s</span></div>' % (sid, html))
js(u'  shuffle([%s], [%s], %.3f);' % (", ".join('"#sh%s"' % s for s, _, _ in STEPS),
                                    ", ".join("%.3f" % t for _, _, t in STEPS), E(u"процес.", 62.7) + 0.2))
for _, _, t in STEPS:
    g.sfx("pop", t)

# 7 · ABOVE — Threads, then Fathom, through the slot ------------------------------------------
SH2 = [(u"th", mark("threads", 40) + u"Threads", S(u"Threads,", 65.5) - 0.05),
       (u"fa", mark("fathom", 40) + u"Fathom", S(u"Fathom", 75.2) - 0.05)]
for sid, html, _ in SH2:
    F.append(u'        <div id="sh%s" class="shuf hid"><span class="chip">%s</span></div>' % (sid, html))
js(u'  shuffle([%s], [%s], %.3f);' % (", ".join('"#sh%s"' % s for s, _, _ in SH2),
                                    ", ".join("%.3f" % t for _, _, t in SH2), E(u"ідей.", 77.3) + 0.2))
for _, _, t in SH2:
    g.sfx("pop", t)

# 8 · MEME — «боже поможи» on «я нічого не розумію» ----------------------------------------
g.meme(F, J, "46", E(u"не розумію»,", 81.9) + 0.05, dur=1.1)

# 9 · BEHIND — the RUTA lockup (her real logo, ruta.media/ruta-app): app icon + «RUTA» ----
# her note 2026-12-03: the app is RUTA in English caps, shown as the site sets it —
# Product Sans Bold 700, letter-spacing .14em, white; the 192 px icon shown at <= 190 px.
t_ruta = S(u"RUTA.", 85.2)
B.append(u'        <div id="bw2" class="big hid lockup" data-layout-allow-occlusion style="top:330px">'
         u'<img src="assets/ruta-app.png" alt=""><span>RUTA</span></div>')
EXTRA += u"""
    @font-face { font-family: "ProductSansB"; font-weight: 700; font-display: block;
                 src: url("assets/fonts/ProductSans-Bold.ttf") format("truetype"); }
    .lockup { display: flex; align-items: center; justify-content: center; gap: 38px; }
    .lockup img { width: 176px; height: 176px; border-radius: 26%; flex: none;
                  box-shadow: 0 6px 24px rgba(36,25,25,.18); }
    .lockup span { font-family: "ProductSansB", "Google Sans", sans-serif; font-weight: 700;
                   font-size: 168px; letter-spacing: .14em; line-height: 1; margin-right: -.14em; }
"""
g.matte("b2", round(t_ruta - 0.6, 3), 4.6)
js(u'  rise("#bw2", %.3f); sink("#bw2", %.3f);' % (t_ruta - 0.15, t_ruta + 3.6))
g.sfx("whoosh-short", t_ruta - 0.15)

# 10 · HALF — Рута + Buffer + Клод = three apps, circled on «Це все!» -----------------------
h1a = S(u"Плюс", 90.4) - 0.3
h1b = E(u"додатки.", 94.9) + 0.15
HALF.append((h1a, h1b))
t_buf, t_klod, t_tse = S(u"Buffer", 91.0), S(u"Клоді.", 93.5), S(u"Це", 94.0)
js(u'''
  sketch("a1", "skP"); box("a1", 60, 400, 280, 130, {seed: 3, fill: true}); label("a1", 200, 483, "RUTA", {size: 58});
  sketch("a2", "skP"); box("a2", 400, 400, 280, 130, {seed: 7}); label("a2", 540, 483, "Buffer", {size: 56});
  sketch("a3", "skP"); box("a3", 740, 400, 280, 130, {seed: 9}); label("a3", 880, 483, "Клод", {size: 58});
  sketch("p1", "skP"); label("p1", 370, 485, "+", {size: 64}); label("p1", 710, 485, "+", {size: 64});
  sketch("o1", "skP"); ell("o1", 540, 465, 1040, 250, {seed: 13, stroke: "#7A1424", strokeWidth: 6});
  draw("a1", %.3f, .3); draw("a2", %.3f, .3); draw("p1", %.3f, .2); draw("a3", %.3f, .3); draw("o1", %.3f, .5);
  erase("a1", %.3f); erase("a2", %.3f); erase("a3", %.3f); erase("p1", %.3f); erase("o1", %.3f);
''' % (h1a + 0.55, t_buf - 0.25, t_buf - 0.1, t_klod - 0.3, t_tse - 0.1, h1b, h1b, h1b, h1b, h1b))
g.sfx("whoosh-short", h1a); g.sfx("click-soft", t_buf - 0.2); g.sfx("click-soft", t_klod - 0.3); g.sfx("ping", t_tse)

# 11 · CTA — «Пиши +» pill above her head -----------------------------------------------
t_pyshy = S(u"то пиши", 98.1)
F.append(u'''        <div id="ctp" class="pill hid" style="left:0; right:0; margin:auto; width:max-content; top:380px;
             font-size:52px; padding:28px 60px">Пиши «+»</div>''')
js(u'  pop("#ctp", %.3f);' % (t_pyshy + 0.1))
g.sfx("pop", t_pyshy + 0.1)

# ---------------------------------------------------------------- half screens + their mattes
for i, (a, b) in enumerate(HALF):
    g.matte("half%d" % (i + 1), round(a - 0.1, 3), round(b - a + 1.2, 3))
    js("  half(%.3f, %.3f);" % (a, b))
    PLACE.append((a + 0.4, b + 0.2, "bottom", 850))


def main():
    chunks = g.chunks(CAPS, place=PLACE)
    doc = g.document(title=u"Reel 89 — система контенту в Claude", plate="assets/base.mp4",
                     behind="\n".join(B), panel="\n".join(P), front="\n".join(F), cover="\n".join(C),
                     js="\n".join(J), chunks=chunks, blackout=BLACKOUT, extra_css=EXTRA)
    g.write(HERE, doc)
    print("index.html  %d caption chunks, %d sfx cues, %d mattes, %d memes" % (len(chunks), len(g.cues), len(g.mattes), len(g.memes)))


main()
