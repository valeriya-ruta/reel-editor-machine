# -*- coding: utf-8 -*-
"""Reel 89 — «Як я наважилась вайбкодити». Batch 1215 (raw 20261215_131116).
STYLE.md §00 + her review of reel 61 (natural editing). Skeleton from reel-61/build.py.

Beats: behind «120$ MRR» -> glass card 46 $ net -> meme 31 (задовбало) ->
HALF 1 scheme: 1 сторітел -> 10-15 сторіз x клієнти -> FULL 1 one slide copied
over and over (текст / інтерактив / візуал light up on her words, copies pile up)
-> FULL 2 the pick-from-a-list tool (example UI: dropdowns open, an item is
picked on «обираю», «Готово» on «і все») -> meme 35 (полегшило життя) ->
HALF 2 scheme: tools -> one platform -> behind «RUTA» -> FULL 3 her real RUTA
home screen (current Drive screenshot «RUTA app screenshots/phone/01-home-today.png»,
synced by assets/screenshots/sync.py) in 3D, settles on the greeting + «Сьогодні» cards ->
meme 30 (119 користувачів) -> CTA pill «Підпишись».

usage: python3 build.py   (then: sh work/b1021/mattes.sh 89; python3 tools/sfx.py mix 89)
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gstyle import G, Words, load_caps  # noqa: E402

NN = "89"
DUR = 79.683           # (2391 plate frames - 0.5) / 30
g = G(dur=DUR, reel=NN)
g.PANEL_TOP = 540      # panel captions: bottom 658, her pushed hair at ≈ 700

# whisper -> what she said (checked with whisper medium on the unclear spans)
FIX = {
    u"120$": u"120 $", (u"доларів", 3.1): None, u"46$": u"46 $", (u"доларів", 5.8): None,
    u"Олесторітал": u"Один сторітел", u"сайт.": u"слайд:",
    (u"Таке", 25.4): u"такий-то", (u"тут", 25.7): None, (u"таке", 26.2): u"такий-то", (u"тут", 26.4): None,
    (u"таке", 27.0): u"такий-то", u"тут візуал.": u"візуал,", (u"таке", 27.8): u"такий-то",
    u"тут текст,": u"текст,", u"визуал.": u"візуал.", u"Текс": u"текст",
    u"6": u"ось", u"18": u"це мене", u"зато": u"задовбало,", u"мало!": None,
    u"Сьогодні": u"що я", u"обов'язкували.": u"подумала:",
    u"Сашу": u"все,", (u"треба", 39.8): u"треба,", (u"подумала", 51.8): u"подумала:", (u"мені", 39.6): u"що мені", u"якби": u"якби,", u"вса.": u"все.",
    (u"мене", 42.4): u"мені", u"платформу.": u"платформу", u"де створення": u"для створення",
    u"роти.": u"RUTA.", u"рік,": u"рік", u"Тому,": u"тому,", u"Мої": u"має",
    (u"зробити", 73.1): u"розробити", (u"у", 78.6): u"обов'язково", u"повіскопі": None,
}
CAPS = load_caps(NN, FIX)
W = Words(CAPS)
S, E = W.s, W.e

B, P, F, C, J = [], [], [], [], []
BLACKOUT, PLACE, HALF = [], [], []
g.cta_start = S(u"Тому", 72.0)


def js(s):
    J.append(s)


P.append(u'<svg class="sk" id="skP" data-layout-allow-occlusion width="1080" height="1240" viewBox="0 0 1080 1240"></svg>')

EXTRA = u'''
    #cover { background: radial-gradient(120% 80% at 50% 35%, #FFFFFF 0%, #F6EFEF 70%, #F1E7E7 100%); }
    .stage { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; perspective: 2200px; }
    .win { position: absolute; left: 0; top: 0; background: #fff; border-radius: 28px;
           font-family: "Google Sans", sans-serif; color: #241919; overflow: hidden;
           box-shadow: 0 2px 6px rgba(36,25,25,.10), 0 30px 80px rgba(36,25,25,.22);
           transform-origin: 0 0; will-change: transform; }
    .net { left: 0; right: 0; margin: auto; width: max-content; top: 330px; padding: 22px 40px;
           display: flex; align-items: baseline; gap: 18px; }
    .net b { font-size: 76px; font-weight: 700; color: #7A1424; letter-spacing: -0.02em; }
    .net span { font-size: 34px; font-weight: 500; color: #574142; }

    /* FULL 1: one story slide, copied over and over */
    #uw1 { width: 540px; height: 960px; background: #FFF8F7; }
    .slot { position: absolute; left: 40px; width: 460px; border-radius: 26px; border: 4px dashed #DEBFBF;
            background: #fff; display: flex; align-items: center; justify-content: center;
            font-size: 40px; font-weight: 500; color: #574142; }
    #uw1 { z-index: 5; }
    .copy { z-index: 1; position: absolute; width: 540px; height: 960px; border-radius: 28px; background: #fff;
            box-shadow: 0 10px 30px rgba(36,25,25,.14); left: 0; top: 0; }
    .copy i { position: absolute; left: 40px; width: 460px; border-radius: 22px; background: #F4E6E6; }
    #cnt { position: absolute; left: 0; right: 0; margin: auto; width: max-content; top: 330px;
           font-size: 120px; font-weight: 700; color: #7A1424; letter-spacing: -0.03em; }

    /* FULL 2: the pick-from-a-list tool (example UI, labels she says) */
    #uw2 { width: 760px; height: 820px; padding: 44px 44px; }
    #uw2 .t { font-size: 44px; font-weight: 700; margin-bottom: 30px; }
    .dd { position: relative; border: 3px solid #DEBFBF; border-radius: 22px; height: 104px; margin-bottom: 26px;
          padding: 0 28px; display: flex; align-items: center; gap: 18px; font-size: 36px; background: #fff; }
    .dd em { font-style: normal; color: #574142; width: 230px; }
    .dd b { font-weight: 500; color: #7A1424; }
    .dd::after { content: "⌄"; position: absolute; right: 26px; top: 18px; font-size: 40px; color: #574142; }
    #menu { position: absolute; left: 290px; top: 250px; width: 420px; background: #fff; border-radius: 22px;
            box-shadow: 0 2px 6px rgba(36,25,25,.12), 0 20px 50px rgba(36,25,25,.20); padding: 12px 0; }
    #menu div { font-size: 34px; padding: 18px 30px; }
    #menu .on { background: #FFF0F0; color: #7A1424; font-weight: 700; }
    #go { position: absolute; left: 44px; right: 44px; bottom: 44px; height: 110px; border-radius: 55px;
          background: #7A1424; color: #fff; font-size: 40px; font-weight: 700; text-align: center; line-height: 110px; }

    /* FULL 3: her real RUTA home screen (1170x2532 -> 1080x2337) */
    #uw3 { width: 1080px; height: 2337px; border-radius: 60px; }
    #uw3 img { display: block; width: 1080px; height: 2337px; }
'''


def cam(px, py, sc, ox, oy, cx=540, cy=900):
    """window origin O=(ox,oy); a point p lands at O + s*(p - O) + (x, y)"""
    return (sc, round(cx - ox - sc * (px - ox), 1), round(cy - oy - sc * (py - oy), 1))


# 1 · BEHIND — «120$ MRR» (the hook and the cover frame) ------------------------
t_120, e_mrr = S(u"120 $", 2.29), E(u"MRR", 3.79)
B.append(u'        <div id="bw1" class="big hid" data-layout-allow-occlusion style="top:272px; font-size:170px">120$ MRR</div>')
g.matte("b1", 0.0, 4.3)
js(u'  rise("#bw1", %.3f); sink("#bw1", %.3f);' % (0.15, 4.1))
g.sfx("whoosh-short", 0.15)
BLACKOUT.append((t_120 - 0.03, e_mrr))

# 2 · ABOVE — glass card: 46 $ net ---------------------------------------------------
t_46, t_ale = S(u"46 $", 5.15), S(u"але", 7.43)
F.append(u'        <div id="net" class="glass net hid"><b>46 $</b><span>чистого доходу</span></div>')
js(u'  pop("#net", %.3f); sink("#net", %.3f);' % (t_46 - 0.05, t_ale + 0.3))
g.sfx("pop", t_46 - 0.05)

# 3 · MEME — задовбало ----------------------------------------------------------------
g.meme(F, J, "31", E(u"форматі.", 16.18) + 0.1, dur=1.1)

# 4 · HALF 1 — the scheme: 1 сторітел = 10-15 сторіз, x every client ------------------
h0 = S(u"10-15", 17.95) - 0.35
h1 = E(u"декілька.", 21.39) + 0.25
HALF.append((h0, h1))
t_kozh, t_kl = S(u"кожного", 20.15), S(u"а клієнтів", 20.91)
st = "".join(u'rect("s2", %d, 295, 90, 120);' % (330 + i * 112) for i in range(6))
js(u'''
  function rect(n, x, y, w, h) { box(n, x, y, w, h, {seed: x, fill: false}); }
  sketch("s1", "skP"); box("s1", 60, 295, 220, 120, {seed: 3, fill: true});
  label("s1", 170, 368, "сторітел", {size: 44});
  draw("s1", %.3f);
  sketch("s2", "skP"); %s label("s2", 880, 480, "10–15 сторіз", {size: 44});
  draw("s2", %.3f, .12);
  sketch("s3", "skP");
  box("s3", 60, 440, 200, 84, {seed: 21}); label("s3", 160, 494, "клієнт 1", {size: 38});
  box("s3", 280, 440, 200, 84, {seed: 23}); label("s3", 380, 494, "клієнт 2", {size: 38});
  box("s3", 500, 440, 200, 84, {seed: 25}); label("s3", 600, 494, "клієнт 3", {size: 38});
  draw("s3", %.3f, .25);
  erase("s1", %.3f); erase("s2", %.3f); erase("s3", %.3f);
''' % (h0 + 0.45, st, S(u"сторіз,", 18.34) - 0.1, t_kl - 0.1, h1, h1, h1))
g.sfx("whoosh-short", h0); g.sfx("click-soft", S(u"сторіз,", 18.34)); g.sfx("click", t_kl)

# 5 · FULL 1 — the same slide, copied again and again ---------------------------------
f0 = S(u"Тобто", 22.03) - 0.2
f1 = E(u"візуал.", 31.09) + 0.15
copies = "".join(u'<div class="copy hid" id="cp%d"><i style="top:90px;height:200px"></i>'
                 u'<i style="top:360px;height:170px"></i><i style="top:600px;height:280px"></i></div>' % i
                 for i in range(6))
C.append(u'''
        <div class="stage" id="st1"><div id="cnt" class="hid">×100</div><div id="uw1h" style="position:absolute;left:0;top:0">%s
          <div id="uw1" class="win">
            <div class="slot" id="sl1" style="top:90px;height:200px">текст</div>
            <div class="slot" id="sl2" style="top:360px;height:170px">інтерактив</div>
            <div class="slot" id="sl3" style="top:600px;height:280px">візуал</div>
          </div></div></div>''' % copies)
w1 = cam(270, 480, 1.0, 270, 480, cy=1090)
words1 = [(u"текст,", 25.83, "#sl1"), (u"інтерактив,", 26.47, "#sl2"), (u"візуал,", 27.19, "#sl3"),
          (u"текст,", 27.97, "#sl1"), (u"інтерактив,", 28.36, "#sl2"), (u"візуал.", 28.86, "#sl3"),
          (u"текст", 29.21, "#sl1"), (u"інтерактив", 29.55, "#sl2"), (u"візуал.", 29.98, "#sl3"),
          (u"текст", 30.50, "#sl1"), (u"інтерактив", 30.66, "#sl2"), (u"візуал.", 31.09, "#sl3")]
js(u'''
  gsap.set("#uw1h", {x: %(x)s, y: %(y)s});
  gsap.set("#uw1", {transformOrigin: "270px 480px", rotationX: 22, rotationY: -18, rotationZ: 4, scale: .8, y: 200});
  gsap.set(".copy", {transformOrigin: "270px 480px"});
  tl.to("#uw1", {rotationX: 8, rotationY: -10, rotationZ: 2, scale: 1, y: 0, duration: 1.3, ease: "power3.out"}, %(f0)s + .15);
  tl.to("#uw1", {rotationX: 4, rotationY: 8, rotationZ: -1, duration: 6, ease: "sine.inOut"}, %(f0)s + 1.5);
  pop("#cnt", %(t100)s);
''' % {"x": w1[1], "y": w1[2], "f0": "%.3f" % f0, "t100": "%.3f" % (S(u"100", 22.78) - 0.05)})
for i in range(6):   # a copy peels off the stack on each «такий-то»/«текст» run
    t = S(u"копіювала", 23.42) + i * 0.45
    js(u'  tl.fromTo("#cp%d", {autoAlpha: 0, x: 0, y: 0, rotation: 0}, X({autoAlpha: 1, x: %d, y: %d, rotation: %.1f, duration: .45, ease: "power3.out"}), %.3f);'
       % (i, (-1) ** i * (60 + 22 * i), -30 - 14 * i, (-1) ** i * (3 + i), t))
for w, near, sel in words1:
    t = S(w, near)
    js(u'  tl.set("%s", {backgroundColor: "#7A1424", color: "#FFFFFF", borderColor: "#7A1424"}, %.3f); tl.to("%s", {backgroundColor: "#FFFFFF", color: "#574142", borderColor: "#DEBFBF", duration: .3, ease: "power1.in"}, %.3f);' % (sel, t, sel, t + 0.08))
js(u'  full(%.3f, %.3f);' % (f0, f1))
g.sfx("whoosh-short", f0); g.sfx("pop", S(u"100", 22.78) - 0.05); g.sfx("whoosh-short", f1)
for w, near, sel in words1[::3]:
    g.sfx("click-soft", S(w, near))

# 6 · FULL 2 — the tool: pick from a list --------------------------------------------
q0 = S(u"чого", 35.40) - 0.3
q1 = E(u"все.", 40.78) + 0.2
C.append(u'''
        <div class="stage" id="st2"><div id="uw2" class="win">
          <div class="t">Сторітел</div>
          <div class="dd"><em>Текст</em><b id="v1" class="hid">Історія</b></div>
          <div class="dd"><em>Інтерактив</em><b id="v2" class="hid">Опитування</b></div>
          <div class="dd"><em>Візуал</em><b id="v3" class="hid">Фото</b></div>
          <div id="menu" class="hid"><div>Питання</div><div id="mo">Опитування</div><div>Слайдер</div><div>Тест</div></div>
          <div id="go">Готово</div>
        </div></div>''')
EXTRA += u"    #uw2 .dd:nth-of-type(1) {} \n"
WIDE2 = cam(380, 410, 1.05, 380, 410, cy=880)
ZM2 = cam(420, 400, 1.25, 380, 410, cy=840)
t_obyr, t_spys, t_vse = S(u"обираю", 37.76), S(u"списку,", 38.48), S(u"все.", 40.78)
js(u'''
  gsap.set("#uw2", {transformOrigin: "380px 410px", x: %(wx)s, y: %(wy)s + 240, scale: .85, rotationX: 24, rotationY: 18, rotationZ: -4});
  tl.to("#uw2", {x: %(wx)s, y: %(wy)s, scale: %(ws)s, rotationX: 8, rotationY: 10, rotationZ: -2, duration: 1.2, ease: "power3.out"}, %(q0)s + .15);
  tl.to("#uw2", {x: %(zx)s, y: %(zy)s, scale: %(zs)s, rotationX: 3, rotationY: -4, rotationZ: 0, duration: 1.1, ease: "power3.inOut"}, %(obyr)s - .6);
  fadein("#v1", %(obyr)s - .3, .2);
  tl.fromTo("#menu", {autoAlpha: 0, y: -16}, X({autoAlpha: 1, y: 0, duration: .25}), %(obyr)s);
  tl.to("#mo", {backgroundColor: "#FFF0F0", color: "#7A1424", fontWeight: 700, duration: .15}, %(spys)s);
  tl.to("#menu", {autoAlpha: 0, duration: .2}, %(spys)s + .45);
  fadein("#v2", %(spys)s + .5, .2);
  fadein("#v3", %(spys)s + .9, .2);
  tl.to("#uw2", {x: %(wx)s, y: %(wy)s, scale: %(ws)s, rotationX: 6, rotationY: -10, rotationZ: 1, duration: 1.0, ease: "power3.inOut"}, %(spys)s + .9);
  tl.fromTo("#go", {scale: 1}, X({scale: .94, duration: .12, yoyo: true, repeat: 1}), %(vse)s);
  full(%(q0)s, %(q1)s);
''' % {"wx": WIDE2[1], "wy": WIDE2[2], "ws": WIDE2[0], "zx": ZM2[1], "zy": ZM2[2], "zs": ZM2[0],
       "q0": "%.3f" % q0, "q1": "%.3f" % q1, "obyr": "%.3f" % t_obyr, "spys": "%.3f" % t_spys, "vse": "%.3f" % t_vse})
g.sfx("whoosh-short", q0); g.sfx("click", t_obyr); g.sfx("click-soft", t_spys); g.sfx("click", t_vse)
g.sfx("whoosh-short", q1)

# 7 · MEME — полегшило життя ---------------------------------------------------------
g.meme(F, J, "35", E(u"життя,", 43.93) + 0.05, dur=1.1)

# 8 · HALF 2 — the scheme: several tools -> one platform -----------------------------
k0 = S(u"розробила", 46.64) - 0.2
k1 = E(u"контенту?", 55.74) + 0.25
HALF.append((k0, k1))
t_dek, t_odnu = S(u"декілька", 47.52), S(u"одну", 54.32)
js(u'''
  sketch("k1", "skP"); box("k1", 50, 290, 290, 96, {seed: 31, fill: true}); label("k1", 195, 350, "сторітели", {size: 44});
  draw("k1", %.3f);
  sketch("k2", "skP"); box("k2", 395, 290, 290, 96, {seed: 33}); label("k2", 540, 350, "інструмент", {size: 44});
  draw("k2", %.3f);
  sketch("k3", "skP"); box("k3", 740, 290, 290, 96, {seed: 35}); label("k3", 885, 350, "інструмент", {size: 44});
  draw("k3", %.3f);
  sketch("k4", "skP"); arrow("k4", 195, 396, 400, 455, {seed: 41, bend: -.1}); arrow("k4", 540, 396, 540, 450, {seed: 43});
  arrow("k4", 885, 396, 680, 455, {seed: 45, bend: .1});
  box("k4", 330, 462, 420, 80, {seed: 47, fill: true, stroke: "#7A1424", strokeWidth: 6}); label("k4", 540, 514, "одна платформа", {size: 44});
  draw("k4", %.3f, .3);
  erase("k1", %.3f); erase("k2", %.3f); erase("k3", %.3f); erase("k4", %.3f);
''' % (k0 + 0.5, t_dek, t_dek + 0.5, t_odnu - 0.6, k1, k1, k1, k1))
g.sfx("whoosh-short", k0); g.sfx("click-soft", t_dek); g.sfx("click-soft", t_dek + 0.5); g.sfx("click", t_odnu)

# 9 · BEHIND — «RUTA» -----------------------------------------------------------------
t_ru, e_ru = S(u"RUTA.", 62.44), E(u"RUTA.", 62.44)
B.append(u'        <div id="bw2" class="big hid" data-layout-allow-occlusion style="top:272px; font-size:190px">RUTA</div>')
g.matte("b2", round(t_ru - 0.7, 3), 2.9)
js(u'  rise("#bw2", %.3f); sink("#bw2", %.3f);' % (t_ru - 0.45, t_ru + 1.6))
g.sfx("whoosh-short", t_ru - 0.45)
BLACKOUT.append((t_ru - 0.03, e_ru))

# 10 · FULL 3 — her real RUTA home screen, «як ви її бачите» ---------------------------
APP_SHOT = u"RUTA app screenshots/phone/01-home-today.png"   # current app, Drive, Dec 16


def drive_shot(drive_path):
    """local file in assets/screenshots for a Drive path (via drive-ids.tsv, so renames don't break it)"""
    d = os.path.join(ROOT, "assets", "screenshots")
    for line in open(os.path.join(d, "drive-ids.tsv"), encoding="utf-8"):
        f, _, p = line.rstrip("\n").split("\t")
        if p == drive_path and os.path.exists(os.path.join(d, f)):
            return os.path.join(d, f)
    sys.exit("missing %s: run python3 RUTA/assets/screenshots/sync.py" % drive_path)


shutil.copy(drive_shot(APP_SHOT), os.path.join(HERE, "assets", "app-home.jpg"))
r0 = S(u"зараз", 65.52) - 0.3
r1 = E(u"бачите,", 67.18) + 0.35
C.append(u'''
        <div class="stage" id="st3"><div id="uw3" class="win"><img src="assets/app-home.jpg"></div></div>''')
WIDE3 = cam(540, 1168, 0.55, 540, 1168, cy=1060)
ZM3 = cam(540, 1000, 0.86, 540, 1168, cy=1240)   # screen top at y 380: captions sit above it, on the plain background
g.WORD_TOP = [(r0 + 0.45, r1 + 0.4, 250)]   # word captions over FULL 3 (ink, cover is up)
t_vygl = S(u"виглядає", 65.98)
js(u'''
  gsap.set("#uw3", {transformOrigin: "540px 1168px", x: %(wx)s, y: %(wy)s + 300, scale: .46, rotationX: 22, rotationY: -20, rotationZ: 4});
  tl.to("#uw3", {x: %(wx)s, y: %(wy)s, scale: %(ws)s, rotationX: 8, rotationY: -12, rotationZ: 2, duration: 1.1, ease: "power3.out"}, %(r0)s + .15);
  tl.to("#uw3", {x: %(zx)s, y: %(zy)s, scale: %(zs)s, rotationX: 0, rotationY: 0, rotationZ: 0, duration: 1.2, ease: "power3.inOut"}, %(vy)s + .3);
  full(%(r0)s, %(r1)s);
''' % {"wx": WIDE3[1], "wy": WIDE3[2], "ws": WIDE3[0], "zx": ZM3[1], "zy": ZM3[2], "zs": ZM3[0],
       "r0": "%.3f" % r0, "r1": "%.3f" % r1, "vy": "%.3f" % t_vygl})
g.sfx("whoosh-short", r0); g.sfx("whoosh-short", t_vygl + 0.3); g.sfx("whoosh-short", r1)

# 11 · MEME — 119 користувачів -------------------------------------------------------
g.meme(F, J, "30", E(u"користувачів", 68.99) + 0.1, dur=1.2)

# 12 · CTA — «Підпишись» in the subtitle band -----------------------------------------
t_pid = S(u"обов'язково", 78.63)
F.append(u'''        <div id="ctp" class="pill hid" style="left:0; right:0; margin:auto; width:max-content; top:1404px;
             font-size:50px; padding:28px 60px">Підпишись</div>''')
js(u'  pop("#ctp", %.3f);' % (t_pid - 0.1))
g.sfx("pop", t_pid - 0.1)
BLACKOUT.append((t_pid - 0.05, DUR))

for sid, a, b in (("#st1", f0, f1), ("#st2", q0, q1), ("#st3", r0, r1)):
    js(u'  gsap.set("%s", {autoAlpha: 0}); tl.set("%s", {autoAlpha: 1}, %.3f); tl.set("%s", {autoAlpha: 0}, %.3f);' % (sid, sid, a - 0.05, sid, b + 0.9))

# ---------------------------------------------------------------- half screens + their mattes
for i, (a, b) in enumerate(HALF):
    g.matte("half%d" % (i + 1), round(a - 0.1, 3), round(b - a + 1.2, 3))
    js("  half(%.3f, %.3f);" % (a, b))
    PLACE.append((a + 0.4, b + 0.2, "bottom", 660))


def main():
    chunks = g.chunks(CAPS, place=PLACE)
    doc = g.document(title=u"Reel 89 — як я наважилась вайбкодити", plate="assets/base.mp4",
                     behind="\n".join(B), panel="\n".join(P), front="\n".join(F), cover="\n".join(C),
                     js="\n".join(J), chunks=chunks, blackout=BLACKOUT, extra_css=EXTRA)
    g.write(HERE, doc)
    print("index.html  %d caption chunks, %d sfx cues, %d mattes" % (len(chunks), len(g.cues), len(g.mattes)))


main()
