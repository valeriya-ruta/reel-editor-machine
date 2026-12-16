# -*- coding: utf-8 -*-
"""Reel 83 — «Чому я пощу двічі на день». Batch 1215 (raw 20261215_132847).
STYLE.md §00 + her review of reel 61 (2026-11-23); reel-61's skeleton and idioms.

Chain (reworked 2026-12-16 after her review): she points UP on «ось так виглядають мої
рілси» -> her real reels grid tiles above her head (screenshots 24-28, 277-551 views); she
points DOWN on «моя статистика» -> her real Instagram summary on her chest (29, 90 days) ->
pill «0 грн на рекламу» -> meme 20 on «То як це можливо?» -> behind «двічі на день» -> a
views chip 300 -> 400 -> 500 -> HALF 1 the scheme: тоді 40 рілсів -> 1 приносить
підписників; тепер 10 -> 1 залітає -> a strip of 27 reels, 4 light up -> meme 10 on «лише
300?» -> shuffle: набрати підписників (struck) / продавати послуги -> HALF 2 the scheme: мої
рілси -> прогрів -> підписники -> послуга -> the reel strip as a big data set: 40 reels, 4
hit, then only 3 left -> shuffle пощу багато / аналізую / гіпотези / постити краще -> meme
35 on «класних цифр» -> FULL 2 her CURRENT RUTA app screens (assets/screenshots, Dec 16) in
one phone window, each swiping in on its word: Інсайти (Клод аналізує), the reel editor
(RUTA пише сценарії), Home with the «Змонтувати» card (монтує відео), the carousel editor
(дизайн каруселей), the План calendar (планує наперед) -> shuffle 1 година · контент /
1 година · зйомка -> behind «4 години» -> CTA pill «Підпишись» in the subtitle band.

usage: python3 build.py   (then sfx mix, mattes, check, render — BUILD-BRIEF.md)
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gstyle import G, Words, load_caps  # noqa: E402

NN = "83"
DUR = 103.350          # (3101 plate frames - 0.5) / 30
g = G(dur=DUR, reel=NN)
g.PANEL_TOP = 660      # panel captions 660-778; her pushed hair ≈ 830 on the "in" clips

FIX = {
    (u"більше", 14.6): u"більшість", u"ревсів": u"рілсів", u"перенедів,": u"переглядів,",
    u"постати?": u"постити,", u"устаннення": u"останні", u"тут": u"з", u"яке": u"які",
    u"набрали": u"набрали", u"підписок.": u"підписників,", u"води": u"вони",
    u'"кожен': u"«кожен", u'десятий",': u"десятий»", u"ріл": u"рілс",
    u"рюсики": u"рілси", (u"залітило", 67.7): u"залетіли,", u"залітило.": u"залетіли.",
    u"вторинси": u"в три рілси.", u"зенкоросели": u"дизайн каруселей",
    u"блогі,": u"блозі,", u"Підпишись.": u"підпишись.", u"Тобто": u"тобто",
    u"даних": u"даних:", u"Сорок": u"40", u"видаляю.": u"видаляю", u"До": u"до",
}
CAPS = load_caps(NN, FIX)
W = Words(CAPS)
S, E = W.s, W.e

B, P, F, C, J = [], [], [], [], []
BLACKOUT, PLACE, HALF = [], [], []


def js(s):
    J.append(s)


g.cta_start = S(u"І", 99.97)

P.append(u'<svg class="sk" id="skP" data-layout-allow-occlusion width="1080" height="1240" viewBox="0 0 1080 1240"></svg>')

EYE = (u'<svg viewBox="0 0 24 24" width="46" height="46"><path d="M2 12s3.6-6.5 10-6.5S22 12 22 12s-3.6 6.5-10 6.5S2 12 2 12z" '
       u'fill="none" stroke="#7A1424" stroke-width="2.2"/><circle cx="12" cy="12" r="3.2" fill="#7A1424"/></svg>')

EXTRA = u'''
    #cover { overflow: hidden; background: radial-gradient(120% 80% at 50% 35%, #FFFFFF 0%, #F6EFEF 70%, #F1E7E7 100%); }
    .stage { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; perspective: 2400px; }
    .fade { position: absolute; left: 0; top: 1300px; width: 1080px; height: 620px; pointer-events: none;
            background: linear-gradient(to bottom, rgba(244,236,236,0) 0%, rgba(244,236,236,.94) 28%, #F3EAEA 100%); }
    .uiw { position: absolute; left: 0; top: 0; overflow: hidden; font-family: "Google Sans", sans-serif;
           will-change: transform; }
    .uiw > div, .uiw > svg, .uiw > img { position: absolute; }

    /* opening: her reels grid tiles above her head, her IG summary on her chest */
    .rg { position: absolute; left: 0; right: 0; top: 300px; margin: auto; width: max-content; display: flex; gap: 12px; }
    .rt1 { position: relative; width: 168px; height: 224px; border-radius: 18px; overflow: hidden; visibility: hidden;
           box-shadow: 0 1px 3px rgba(36,25,25,.18), 0 10px 30px rgba(36,25,25,.22); }
    .rt1 img { position: absolute; left: 0; width: 100%; }
    #ig.igs { left: 0; right: 0; margin: auto; top: 975px; width: 600px; height: 427px; overflow: hidden; padding: 0; box-sizing: content-box; }
    #ig.igs img { width: 600px; height: 427px; display: block; }
    .ad0 { left: 0; right: 0; margin: auto; width: max-content; top: 330px; font-size: 52px; padding: 26px 50px; }

    /* her RUTA app (current screens, assets/screenshots 57-135): one phone window, screens swipe in */
    #ph { left: 150px; top: 270px; width: 780px; height: 1260px; border-radius: 56px; overflow: hidden; visibility: hidden;
          background: #fff; box-shadow: 0 2px 6px rgba(36,25,25,.10), 0 30px 80px rgba(36,25,25,.22); }
    #ph img { position: absolute; left: 0; top: 0; width: 780px; }

    /* the views chip, the reel strips, the shuffles */
    .vw { left: 0; right: 0; margin: auto; width: max-content; top: 320px; }
    .vw .chip { font-size: 46px; padding: 18px 34px; background: #fff; border-color: #fff; gap: 16px;
                box-shadow: 0 1px 3px rgba(36,25,25,.10), 0 10px 30px rgba(36,25,25,.14); }
    .vw .num { position: relative; display: inline-block; width: 92px; height: 56px; overflow: hidden; }
    .vw .num span { position: absolute; left: 0; top: 0; font-weight: 700; color: #7A1424; }
    .strip { left: 0; right: 0; margin: auto; width: max-content; top: 300px; padding: 22px 24px; border-radius: 32px; }
    .strip .lb { font-size: 30px; font-weight: 500; color: #574142; margin: 0 0 14px 4px; }
    .strip .row { display: flex; gap: 5px; }
    .strip .row + .row { margin-top: 9px; }
    .tile { position: relative; width: 24px; height: 42px; border-radius: 6px; background: #E9E1E1; }
    .tile::after { content: ""; position: absolute; left: 50%; top: 50%; margin: -6px 0 0 -3px;
                   border-left: 9px solid #fff; border-top: 6px solid transparent; border-bottom: 6px solid transparent; }
    .s2 .tile { width: 31px; height: 54px; }
    .s2 .row { gap: 7px; }
    .shuf .chip { font-size: 46px; padding: 18px 32px; }
    .shuf .chip .x { position: relative; }
    .shuf .chip .x i { position: absolute; left: -6px; right: -6px; top: 52%; height: 5px; margin: 0; border-radius: 3px;
                       background: #7A1424; width: auto; transform-origin: 0 50%; transform: scaleX(0); }
'''



# 1 · ABOVE + BELOW — she points up at her reels, then down at her stats (her 12-16 review):
#     her real reels grid tiles (screenshots 24-28, 277-551 views) above her head, then her real
#     Instagram summary (29: 90 days, 3 months = «три місяці підряд») on her chest, then «0 грн»
t_a, t_stat, t_inst = S(u"а", 1.97), S(u"статистика", 3.18), E(u"Інстаграмі,", 3.86)
t_i, t_zhod, t_to = S(u"і", 4.41), S(u"жодної", 5.99), S(u"То", 7.43)
# (file, top of the tile inside the crop in source px: the crops carry slivers of the next row)
TILES = [("24-reel-cover-ai-agent-277-views.jpg", 6, 356), ("25-reel-cover-crm-471-views.jpg", 1, 357),
         ("26-reel-cover-claude-551-views.jpg", 11, 360), ("27-reel-cover-agents-24-7-353-views.jpg", 7, 359),
         ("28-reel-cover-claude-chinese-418-views.jpg", 1, 356)]
TW, TH = 168, 224
tl_ = []
for i, (f, top, w) in enumerate(TILES):
    sc = TW / float(w)
    tl_.append(u'<div class="rt1" id="rt%d"><img src="assets/ss/%s" style="top:%dpx"></div>' % (i, f, -round(top * sc)))
F.append(u'        <div id="rg" class="rg">%s</div>' % u"".join(tl_))
F.append(u'        <div id="ig" class="card igs hid"><img src="assets/ss/29-ig-summary-90d-187k-views.jpg"></div>')
F.append(u'        <div id="ad0" class="pill ad0 hid">0 грн на рекламу</div>')
js(u"""
  tl.fromTo("#rg .rt1", {autoAlpha: 0, y: 50, scale: .85}, X({autoAlpha: 1, y: 0, scale: 1, duration: .5, stagger: .07, ease: POP}), 0.02);
  tl.to("#rg .rt1", {autoAlpha: 0, y: -40, duration: .3, stagger: .03, ease: "power2.in"}, %(a).3f - .1);
  rise("#ig", %(a).3f, 120);
  sink("#ig", %(i).3f);
  pop("#ad0", %(zhod).3f);
  sink("#ad0", %(to).3f - .15);
""" % {"a": t_a, "i": t_i, "zhod": t_zhod, "to": t_to})
g.sfx("pop", 0.02); g.sfx("whoosh-short", t_a); g.sfx("pop", t_zhod)

# meme — «То як це можливо?»: ти бач, треба ж таке
g.meme(F, J, "20", E(u"можливо?", 7.92) + 0.1, dur=1.15)

# 2 · BEHIND — «двічі на день», the hook and the cover ---------------------------
t_dv, e_den = S(u"двічі", 10.81), E(u"день", 11.73)
B.append(u'        <div id="bw1" class="big hid" data-layout-allow-occlusion style="top:285px; font-size:185px">двічі<br>на день</div>')
g.matte("b1", round(t_dv - 0.55, 3), 3.7)
js(u'  rise("#bw1", %.3f); sink("#bw1", %.3f);' % (t_dv - 0.3, S(u"підряд.", 13.39) + 0.3))
g.sfx("whoosh-short", t_dv - 0.3)
BLACKOUT.append((t_dv - 0.03, e_den))

# 3 · ABOVE — the views chip: 300 -> 400 -> 500 переглядів ---------------------
t3, t4, t5 = S(u"300", 15.87), S(u"400", 16.39), S(u"500", 18.23)
F.append(u'        <div id="vw" class="vw hid" style="position:absolute"><span class="chip">%s<span class="num">'
         u'<span id="v3">300</span><span id="v4" style="opacity:0">400</span><span id="v5" style="opacity:0">500</span>'
         u'</span>переглядів</span></div>' % EYE)
js(u'''
  rise("#vw", %(a).3f);
  tl.to("#v3", {y: -50, opacity: 0, duration: .25, ease: "power2.in"}, %(b).3f);
  tl.fromTo("#v4", {y: 50, opacity: 0}, X({y: 0, opacity: 1, duration: .3, ease: RISE}), %(b).3f + .05);
  tl.to("#v4", {y: -50, opacity: 0, duration: .25, ease: "power2.in"}, %(c).3f - .1);
  tl.fromTo("#v5", {y: 50, opacity: 0}, X({y: 0, opacity: 1, duration: .3, ease: RISE}), %(c).3f - .05);
  sink("#vw", %(d).3f);
''' % {"a": t3 - 0.25, "b": t4, "c": t5, "d": S(u"Але", 18.83) - 0.1})
g.sfx("pop", t3 - 0.25); g.sfx("click-soft", t4); g.sfx("click-soft", t5)

# 4 · HALF 1 — the scheme: тоді 40 -> 1, тепер 10 -> 1 -----------------------------
h1a = S(u"запостити", 23.71) - 0.3
h1b = E(u"залітає.", 32.42) + 0.45
HALF.append((h1a, h1b))
t_40, t_odyn, t_teper = S(u"40", 24.37), S(u"один", 26.12), S(u"Тепер,", 28.30)
t_kozh, t_desy, t_post = S(u"кожен", 30.87), S(u"десятий", 31.46), S(u"пост", 32.16)
js(u'''
  sketch("a1", "skP"); box("a1", 90, 330, 330, 104, {seed: 3}); label("a1", 255, 398, "40 рілсів", {size: 50});
  draw("a1", %(a1).3f);
  sketch("a2", "skP"); arrow("a2", 440, 385, 640, 385, {seed: 5, bend: -.12}); label("a2", 540, 340, "1", {size: 48});
  box("a2", 660, 330, 330, 104, {seed: 7, fill: true}); label("a2", 825, 398, "підписники", {size: 48});
  draw("a2", %(a2).3f);
  tl.to(["#sk-a1", "#sk-a2"], {opacity: .3, duration: .4}, %(tp).3f);
  sketch("a3", "skP"); box("a3", 90, 500, 330, 104, {seed: 9, stroke: "#7A1424"}); label("a3", 255, 568, "10 рілсів", {size: 50, color: "#7A1424"});
  draw("a3", %(a3).3f);
  sketch("a4", "skP"); arrow("a4", 440, 555, 640, 555, {seed: 11, bend: -.12}); label("a4", 540, 510, "1", {size: 48});
  box("a4", 660, 500, 330, 104, {seed: 13, fill: true}); label("a4", 825, 568, "залітає", {size: 50});
  draw("a4", %(a4).3f);
  erase("a1", %(e).3f); erase("a2", %(e).3f); erase("a3", %(e).3f); erase("a4", %(e).3f);
''' % {"a1": t_40 - 0.3, "a2": t_odyn - 0.4, "tp": t_teper, "a3": t_kozh - 0.2, "a4": t_post - 0.55, "e": h1b})
g.sfx("pencil", t_40 - 0.3); g.sfx("pencil", t_odyn - 0.4); g.sfx("pencil", t_kozh - 0.2); g.sfx("click-soft", t_post)

# 5 · ABOVE — 27 reels in two weeks, four of them hit -----------------------------
t_zap, t_chot = S(u"запостила", 34.57), S(u"чотири", 36.43)
HITS1 = (4, 11, 17, 23)
F.append(u'        <div id="s1" class="card strip hid"><div class="lb">27 рілсів · 2 тижні</div><div class="row">%s</div></div>'
         % u"".join(u'<i class="tile" id="t1_%d"></i>' % i for i in range(27)))
js(u'  rise("#s1", %.3f);' % (t_zap - 0.4))
js(u'  tl.fromTo("#s1 .tile", {opacity: 0, y: 14}, X({opacity: 1, y: 0, duration: .25, stagger: .022, ease: RISE}), %.3f);' % (t_zap - 0.2))
js(u'  tl.to([%s], {backgroundColor: "#7A1424", scale: 1.18, duration: .3, stagger: .14, ease: POP}, %.3f);'
   % (", ".join('"#t1_%d"' % i for i in HITS1), t_chot))
js(u'  sink("#s1", %.3f);' % (S(u"А", 39.63) - 0.1))
g.sfx("pop", t_zap - 0.4); g.sfx("ping", t_chot)

# meme — «які набрали лише 300?»: пу пу пу
g.meme(F, J, "10", E(u"300?", 41.88) + 0.1, dur=1.15)

# 6 · ABOVE — shuffle: the goal is not followers, it is selling -------------------
t_nab, t_prod = S(u"набрати", 45.40), S(u"продавати", 46.68)
F.append(u'        <div id="g1" class="shuf hid"><span class="chip"><span class="x">набрати підписників<i></i></span></span></div>')
F.append(u'        <div id="g2" class="shuf hid"><span class="chip" style="background:#7A1424;border-color:#7A1424;color:#fff">продавати послуги</span></div>')
js(u'  shuffle(["#g1", "#g2"], [%.3f, %.3f], %.3f);' % (t_nab - 0.1, t_prod - 0.1, S(u"і", 47.70) + 0.6))
js(u'  tl.to("#g1 .x i", {scaleX: 1, duration: .3, ease: "power2.out"}, %.3f);' % (t_nab + 0.55))
g.sfx("pop", t_nab - 0.1); g.sfx("click", t_nab + 0.55); g.sfx("pop", t_prod - 0.1)

# 7 · HALF 2 — the scheme: my reels warm up the followers -> a service ------------
h2a = S(u"маячити", 49.87) - 0.6
h2b = E(u"згадають.", 60.33) + 0.05
HALF.append((h2a, h2b))
t_pidp, t_prog = S(u"підписані.", 52.45), S(u"прогріваються", 54.02)
t_bil, t_bach, t_mom = S(u"більше", 56.32), S(u"бачать,", 57.14), S(u"момент", 59.45)
TILE = u'box("b1", %d, 330, 84, 140, {seed: %d, r: 16}); blob("b1", "M%d 382 L%d 400 L%d 418 Z", [%d, 382, 22, 36], {seed: %d});'
tiles = u"".join(TILE % (x, 21 + i, x + 32, x + 54, x + 32, x + 32, 31 + i) for i, x in enumerate((100, 206, 312)))
js(u'''
  sketch("b1", "skP"); %(tiles)s label("b1", 249, 530, "мої рілси", {size: 44});
  draw("b1", %(b1).3f, .5);
  sketch("b2", "skP"); box("b2", 640, 340, 350, 120, {seed: 41}); label("b2", 815, 415, "підписники", {size: 50});
  draw("b2", %(b2).3f);
  sketch("b3", "skP"); arrow("b3", 425, 395, 625, 400, {seed: 43, bend: -.1}); label("b3", 525, 352, "прогрів", {size: 42});
  draw("b3", %(b3).3f);
  tl.to("#sk-b1", {scale: 1.06, transformOrigin: "250px 400px", duration: .25, yoyo: true, repeat: 1}, %(b4).3f);
  tl.to("#sk-b2", {scale: 1.06, transformOrigin: "815px 400px", duration: .25, yoyo: true, repeat: 1}, %(b5).3f);
  sketch("b6", "skP"); arrow("b6", 815, 475, 690, 565, {seed: 49, bend: -.2});
  box("b6", 420, 545, 260, 84, {seed: 51, fill: true}); label("b6", 550, 600, "послуга", {size: 46});
  draw("b6", %(b6).3f, .55);
  erase("b1", %(e).3f); erase("b2", %(e).3f); erase("b3", %(e).3f); erase("b6", %(e).3f);
''' % {"tiles": tiles, "b1": h2a + 0.6, "b2": t_pidp - 0.4, "b3": t_prog - 0.2, "b4": t_bil, "b5": t_bach,
       "b6": t_mom - 0.5, "e": h2b})
g.sfx("pencil", h2a + 0.6); g.sfx("pencil", t_pidp - 0.4); g.sfx("click-soft", t_bil); g.sfx("click-soft", t_bach)
g.sfx("pencil", t_mom - 0.5)

# 8 · ABOVE — the big data set: 40 reels, 4 hit, 36 don't, then a sample of 3 ----
t_mas, t_zal, t_nezal, t_vyb = S(u"масив", 66.04), S(u"залетіли,", 67.73), S(u"не", 69.09), S(u"вибірки", 72.00)
HITS2 = (6, 17, 23, 35)
rows = u"".join(u'<div class="row">%s</div>' % u"".join(u'<i class="tile" id="t2_%d"></i>' % (r * 20 + i) for i in range(20))
                for r in range(2))
F.append(u'        <div id="s2" class="card strip s2 hid">%s</div>' % rows)
miss = ", ".join('"#t2_%d"' % i for i in range(40) if i not in HITS2)
rest = ", ".join('"#t2_%d"' % i for i in range(3, 40))
js(u'  rise("#s2", %.3f);' % (t_mas - 0.35))
js(u'  tl.fromTo("#s2 .tile", {opacity: 0, scale: .5}, X({opacity: 1, scale: 1, duration: .25, stagger: .015, ease: POP}), %.3f);' % (t_mas - 0.2))
js(u'  tl.to([%s], {backgroundColor: "#7A1424", scale: 1.15, duration: .3, stagger: .1, ease: POP}, %.3f);'
   % (", ".join('"#t2_%d"' % i for i in HITS2), t_zal - 0.1))
js(u'  tl.to([%s], {backgroundColor: "#B9AAAA", duration: .3, stagger: .006}, %.3f);' % (miss, t_nezal))
js(u'  tl.to([%s], {opacity: .08, scale: .8, duration: .35, stagger: .004}, %.3f);' % (rest, t_vyb))
js(u'  tl.to(["#t2_0", "#t2_1", "#t2_2"], {backgroundColor: "#7A1424", scale: 1.2, duration: .3, ease: POP}, %.3f);' % (t_vyb + 0.3))
js(u'  sink("#s2", %.3f);' % (S(u"Тому", 73.17) - 0.1))
g.sfx("pop", t_mas - 0.35); g.sfx("ping", t_zal - 0.1); g.sfx("click-soft", t_nezal); g.sfx("click", t_vyb + 0.3)

# 9 · ABOVE — shuffle: what she does with all that data -------------------------
L4 = [(u"пощу багато", S(u"пощу", 73.74)), (u"аналізую", S(u"аналізую,", 74.67)),
      (u"роблю гіпотези", S(u"роблю", 75.50)), (u"постити краще", S(u"намагаюсь", 76.47))]
for i, (txt, _) in enumerate(L4):
    F.append(u'        <div id="q%d" class="shuf hid"><span class="chip"><i></i>%s</span></div>' % (i, txt))
js(u'  shuffle([%s], [%s], %.3f);' % (", ".join('"#q%d"' % i for i in range(4)),
                                       ", ".join("%.3f" % (t - 0.1) for _, t in L4), S(u"і", 78.20) + 0.3))
for _, t in L4:
    g.sfx("pop", t - 0.1)

# meme — «доходжу до класних цифр»: deal with it
g.meme(F, J, "35", E(u"цифр.", 80.22) + 0.05, dur=1.15)

# 10 · FULL 2 — her RUTA app, current screens from her Drive (assets/screenshots, Dec 16) ---
#     one phone window; each screen swipes in on the word that names it
f2a = S(u"система:", 82.90) - 0.25
t_kl, t_ruta, t_mont = S(u"Клод", 83.50), S(u"RUTA", 85.07), S(u"монтує", 87.17)
t_diz, t_plan = S(u"дизайн каруселей", 88.49), S(u"планує", 89.37)
f2b = S(u"Мені", 90.60) - 0.2
# (file, y shift in window px so the part she names sits above the fade, swipe-in time)
SCREENS = [("102-app-phone-28-insights.jpg", 0, f2a + 0.05),             # Клод аналізує мій контент
           ("71-app-phone-12-reel-editor-filled.jpg", 0, t_ruta - 0.2),    # RUTA пише сценарії
           ("57-app-phone-01-home-today.jpg", -350, t_mont - 0.2),         # монтує відео: «Змонтувати» card
           ("77-app-phone-18-carousel-editor-ai-models.jpg", 0, t_diz - 0.2),  # дизайн каруселей
           ("135-app-phone-38-plan-calendar.jpg", 0, t_plan - 0.2)]        # планує пости наперед
C.append(u'        <div class="stage" id="st2"><div id="ph" class="uiw">%s</div><div class="fade"></div></div>'
         % u"".join(u'<img id="sc%d" src="assets/ss/%s" style="top:%dpx">' % (i, f, y) for i, (f, y, _) in enumerate(SCREENS)))
js(u"""
  gsap.set("#st2", {autoAlpha: 0}); tl.set("#st2", {autoAlpha: 1}, %(f0).3f - .01);
  gsap.set("#ph", {transformOrigin: "390px 630px", y: 500, scale: .8, rotationX: 18, rotationY: -14, rotationZ: 3});
  gsap.set("#ph img:not(#sc0)", {xPercent: 102});
  tl.set("#ph", {visibility: "visible"}, %(f0).3f);
  tl.to("#ph", {y: 0, scale: 1, rotationX: 4, rotationY: -6, rotationZ: 0, duration: 1.1, ease: "power3.out"}, %(f0).3f + .05);
  tl.to("#ph", {rotationX: 0, rotationY: 0, duration: 6, ease: "none"}, %(f0).3f + 1.2);
""" % {"f0": f2a})
for i, (_, _, t) in enumerate(SCREENS[1:], 1):
    js(u'  tl.to("#sc%d", {xPercent: -30, duration: .5, ease: "power3.inOut"}, %.3f);'
       u' tl.fromTo("#sc%d", {xPercent: 102}, X({xPercent: 0, duration: .5, ease: "power3.inOut"}), %.3f);'
       % (i - 1, t, i, t))
    g.sfx("whoosh-short", t)
js(u"  full(%.3f, %.3f);" % (f2a, f2b))
g.sfx("whoosh-short", f2a); g.sfx("whoosh-short", f2b)

# 11 · ABOVE — shuffle: an hour on content, an hour filming ----------------------
t_g1, t_g2 = S(u"годину", 92.49), S(u"годину", 93.71)
F.append(u'        <div id="o1" class="shuf hid"><span class="chip"><i></i>1 година · контент</span></div>')
F.append(u'        <div id="o2" class="shuf hid"><span class="chip"><i></i>1 година · зйомка</span></div>')
js(u'  shuffle(["#o1", "#o2"], [%.3f, %.3f], %.3f);' % (t_g1 - 0.1, t_g2 - 0.1, S(u"тобто", 95.10) - 0.05))
g.sfx("pop", t_g1 - 0.1); g.sfx("pop", t_g2 - 0.1)

# 12 · BEHIND — «4 години» (на місяць) ----------------------------------------------
t_4, e_god = S(u"4", 95.61), E(u"годин", 96.05)
B.append(u'        <div id="bw2" class="big hid" data-layout-allow-occlusion style="top:420px; font-size:210px">4 години</div>')
g.matte("b2", round(t_4 - 0.55, 3), 3.6)
js(u'  rise("#bw2", %.3f); sink("#bw2", %.3f);' % (t_4 - 0.3, S(u"обсяг", 98.07) + 0.3))
g.sfx("whoosh-short", t_4 - 0.3)
BLACKOUT.append((t_4 - 0.03, e_god))

# 13 · CTA — «Підпишись» in the subtitle band ----------------------------------------
t_ob = S(u"обов'язково", 102.14)
F.append(u'''        <div id="ctp" class="pill hid" style="left:0; right:0; margin:auto; width:max-content; top:1404px;
             font-size:50px; padding:28px 60px">Підпишись</div>''')
js(u'  pop("#ctp", %.3f);' % (t_ob - 0.1))
g.sfx("pop", t_ob - 0.1)
BLACKOUT.append((t_ob - 0.15, DUR))

# ---------------------------------------------------------------- half screens + their mattes
for i, (a, b) in enumerate(HALF):
    g.matte("h%d" % (i + 1), round(a - 0.1, 3), round(b - a + 1.2, 3))
    js("  half(%.3f, %.3f);" % (a, b))
    PLACE.append((a + 0.4, b + 0.2, "bottom", 778))


def main():
    # her screenshots live in RUTA/assets/screenshots (git); the reel loads them from assets/ss
    ss = os.path.join(HERE, "assets", "ss")
    os.makedirs(ss, exist_ok=True)
    for f in [t[0] for t in TILES] + ["29-ig-summary-90d-187k-views.jpg"] + [s[0] for s in SCREENS]:
        shutil.copy(os.path.join(ROOT, "assets", "screenshots", f), os.path.join(ss, f))
    chunks = g.chunks(CAPS, place=PLACE)
    doc = g.document(title=u"Reel 83 — Чому я пощу двічі на день", plate="assets/base.mp4",
                     behind="\n".join(B), panel="\n".join(P), front="\n".join(F), cover="\n".join(C),
                     js="\n".join(J), chunks=chunks, blackout=BLACKOUT, extra_css=EXTRA)
    g.write(HERE, doc)
    print("index.html  %d caption chunks, %d sfx cues, %d mattes" % (len(chunks), len(g.cues), len(g.mattes)))
    for a, b in HALF:
        print("half %.2f-%.2f (%.1f s)" % (a, b, b - a))


main()
