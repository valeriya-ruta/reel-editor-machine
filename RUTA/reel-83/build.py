# -*- coding: utf-8 -*-
"""Reel 83 — «Чому я пощу двічі на день». Batch 1215 (raw 20261215_132847).
STYLE.md §00 + her review of reel 61 (2026-11-23); reel-61's skeleton and idioms.

Chain: FULL 1 (opens the reel) her real widgets rebuilt 1:1 — «3 рілси» today
(ось так виглядають мої рілси) -> «New followers this week +169» (моя
статистика), zoom into +169, a «0 ₴ на рекламу» pill -> meme 20 on «То як це
можливо?» -> behind «двічі на день» -> a views chip 300 -> 400 -> 500 ->
HALF 1 the scheme: тоді 40 рілсів -> 1 приносить підписників; тепер 10 -> 1
залітає -> a strip of 27 reels, 4 light up (чотири залетіли) -> meme 10 on
«лише 300?» -> shuffle: набрати підписників (struck) / продавати послуги ->
HALF 2 the scheme: мої рілси -> прогрів -> підписники -> послуга -> the reel
strip again as a big data set: 40 reels, 4 hit, then only 3 left (вибірка в
три рілси) -> shuffle пощу багато / аналізую / гіпотези / постити краще ->
meme 35 on «класних цифр» -> FULL 2 her RUTA app rebuilt 1:1 from
app-screenshots/app-ruta.jpg: СТАТИСТИКА + ХІТ (Клод аналізує), the script
card (RUTA пише сценарії), «Змонтувати · Рілс» (монтує відео), the date chip
(планує наперед) -> shuffle 1 година · контент / 1 година · зйомка ->
behind «4 години» -> CTA pill «Підпишись» in the subtitle band.

usage: python3 build.py   (then sfx mix, mattes, check, render — BUILD-BRIEF.md)
"""
import os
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

REFRESH = (u'<svg viewBox="0 0 24 24" width="%d" height="%d"><path d="M19 12a7 7 0 1 1-2.05-4.95" fill="none" '
           u'stroke="%s" stroke-width="2.6" stroke-linecap="round"/><path d="M18.6 3.6v4.4h-4.4" fill="none" '
           u'stroke="%s" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>')
CHECK = (u'<svg viewBox="0 0 24 24" width="46" height="46"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" '
         u'stroke="#2a1a1f" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>')
CAM = (u'<svg viewBox="0 0 24 24" width="50" height="50"><rect x="3" y="6.5" width="12.5" height="11" rx="2.6" '
       u'fill="none" stroke="#fff" stroke-width="2.2"/><path d="M15.5 10.5l5-3v9l-5-3" fill="none" stroke="#fff" '
       u'stroke-width="2.2" stroke-linejoin="round"/></svg>')
UP = (u'<svg viewBox="0 0 24 24" width="40" height="40"><path d="M12 20V5M5.5 11.5L12 5l6.5 6.5" fill="none" '
      u'stroke="#4ADE80" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>')
CAL = (u'<svg viewBox="0 0 24 24" width="30" height="30"><rect x="3.5" y="5" width="17" height="15" rx="2.5" '
       u'fill="none" stroke="#5f5f5f" stroke-width="1.8"/><path d="M3.5 9.5h17M8 3v4M16 3v4" stroke="#5f5f5f" '
       u'stroke-width="1.8" stroke-linecap="round"/><g fill="#5f5f5f"><circle cx="8" cy="13" r="1"/>'
       u'<circle cx="12" cy="13" r="1"/><circle cx="16" cy="13" r="1"/><circle cx="8" cy="16.5" r="1"/>'
       u'<circle cx="12" cy="16.5" r="1"/></g></svg>')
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

    /* widget 1: «3 рілси» (app-screenshots/widgets/reels-today.jpg, 966 x 1178) */
    #wa { width: 966px; height: 1178px; background: #fff; border-radius: 58px;
          box-shadow: 0 2px 6px rgba(36,25,25,.10), 0 30px 80px rgba(36,25,25,.22); }
    #wa .hdr { left: 0; top: 0; width: 966px; height: 388px; background: #DF0070; border-radius: 0 0 70px 70px; }
    #wa .dt { left: 58px; top: 72px; font-size: 38px; font-weight: 500; color: #fff; }
    #wa .rf { left: 810px; top: 47px; width: 100px; height: 100px; border-radius: 50%; background: #BF005F;
              display: flex; align-items: center; justify-content: center; }
    #wa .n { left: 54px; top: 150px; font-size: 136px; font-weight: 700; color: #fff; letter-spacing: -.01em; }
    #wa .rd { left: 678px; top: 232px; font-size: 38px; font-weight: 700; color: #fff; }
    #wa .bar { top: 328px; height: 22px; border-radius: 11px; background: #fff; }
    #wa .it { left: 33px; width: 899px; height: 229px; border-radius: 60px; background: #F4F2F3; }
    #wa .it.on { background: #FDDDE9; }
    #wa .it .ic { position: absolute; left: 39px; top: 58px; width: 112px; height: 112px; border-radius: 50%;
                  background: #E6E1E2; display: flex; align-items: center; justify-content: center; }
    #wa .it.on .ic { background: #DF0070; }
    #wa .it .tt { position: absolute; left: 187px; top: 36px; width: 690px; font-size: 40px; font-weight: 500;
                  line-height: 1.24; color: #2a1a1f; }
    #wa .it .st { position: absolute; left: 187px; font-size: 34px; font-weight: 500; color: #6f6767; }
    #wa .it.on .st { color: #B0005A; }
    #wa .sb { left: 948px; top: 452px; width: 10px; height: 340px; border-radius: 5px; background: #C9C4C5; }

    /* widget 2: followers (app-screenshots/widgets/ig-followers.jpg, 961 x 570) */
    #wb { width: 961px; height: 570px; background: #111216; border-radius: 60px; visibility: hidden;
          box-shadow: 0 2px 6px rgba(20,12,12,.2), 0 30px 80px rgba(20,12,12,.32); }
    #wb .t { left: 52px; top: 80px; font-size: 41px; color: #A9ABB8; }
    #wb .rf { left: 807px; top: 53px; width: 100px; height: 100px; border-radius: 50%; background: #26272C;
              display: flex; align-items: center; justify-content: center; }
    #wb .n { left: 46px; top: 166px; line-height: 1; font-size: 134px; font-weight: 700; color: #fff; letter-spacing: -.02em; }
    #wb .g { font-size: 38px; font-weight: 700; color: #4ADE80; display: flex; align-items: center; gap: 4px; }
    #wb .k { font-size: 35px; font-weight: 700; color: #fff; }
    .ad0 { left: 0; right: 0; margin: auto; width: max-content; top: 1130px; font-size: 52px; padding: 26px 50px; }

    /* her RUTA app home (app-screenshots/app-ruta.jpg, laid out on its own 1028 x 2000 px) */
    #ra { width: 1028px; height: 2000px; background: #F7F7F5; border-radius: 48px; visibility: hidden;
          box-shadow: 0 2px 6px rgba(36,25,25,.10), 0 30px 80px rgba(36,25,25,.22); color: #1b1b1b; }
    #ra .h1 { left: 45px; top: 52px; font-size: 66px; font-weight: 700; letter-spacing: -.01em; }
    #ra .h2 { left: 45px; top: 150px; font-size: 33px; color: #6b6b6b; }
    #ra .ring { left: 838px; top: 58px; width: 128px; height: 128px; border-radius: 50%; border: 8px solid #1F4AA0;
                font-size: 50px; font-weight: 700; display: flex; align-items: center; justify-content: center; }
    #ra .sec { font-size: 29px; font-weight: 500; letter-spacing: .12em; color: #6f6f6f; }
    #ra .plus { left: 905px; top: 281px; width: 74px; height: 74px; border-radius: 50%; background: #1F4AA0; color: #fff;
                font-size: 54px; line-height: 70px; text-align: center; }
    #ra .cd { left: 45px; width: 938px; background: #fff; border-radius: 42px; border: 2px solid #ECEAE8; }
    #ra .pie { position: absolute; left: 44px; width: 78px; height: 78px; border-radius: 50%; }
    #ra .ct { position: absolute; left: 160px; line-height: 1.1; font-size: 39px; font-weight: 700; white-space: nowrap; }
    #ra .cb { position: absolute; left: 160px; top: 106px; width: 640px; font-size: 34px; line-height: 1.38; color: #555; }
    #ra .cs { position: absolute; left: 160px; font-size: 33px; color: #8a8a8a; white-space: nowrap; }
    #ra .cs b { font-weight: 500; }
    #ra .dc { position: absolute; left: 739px; width: 160px; height: 54px; border-radius: 27px; background: #EFEFEF;
              font-size: 29px; color: #3c3c3c; display: flex; align-items: center; justify-content: center; gap: 8px; }
    #ra .bdg { position: absolute; left: 826px; top: 46px; width: 74px; height: 38px; border-radius: 10px;
               background: #EFEFEF; font-size: 27px; font-weight: 500; color: #555; text-align: center; line-height: 38px; }
    #ra .btn { left: 43px; top: 1004px; width: 724px; height: 138px; border-radius: 26px; background: #1F4AA0;
               color: #fff; font-size: 39px; font-weight: 500; display: flex; align-items: center; justify-content: center; gap: 22px; }
    #ra .btn2 { left: 790px; top: 1004px; width: 193px; height: 138px; border-radius: 69px; background: #fff;
                border: 2px solid #E6E4E2; font-size: 35px; color: #333; display: flex; align-items: center; justify-content: center; }
    #ra .th { position: absolute; left: 43px; width: 118px; height: 147px; border-radius: 14px; object-fit: cover; }
    #ra .rt { position: absolute; left: 193px; line-height: 1.15; font-size: 37px; font-weight: 500; white-space: nowrap; }
    #ra .rv { position: absolute; left: 193px; line-height: 1.15; font-size: 31px; color: #8a8a8a; white-space: nowrap; }
    #ra .rv b { display: inline-block; line-height: 1; font-size: 52px; font-weight: 700; color: #1b1b1b; margin-right: 10px; }
    #ra .hit { position: absolute; left: 785px; width: 110px; height: 53px; border-radius: 26px; background: #E6F4EA;
               color: #2F8F4E; font-size: 28px; font-weight: 700; display: flex; align-items: center; justify-content: center; gap: 4px; }
    #ra .nav { left: 35px; top: 1818px; width: 958px; height: 147px; border-radius: 60px; background: #fff;
               box-shadow: 0 4px 24px rgba(0,0,0,.10); }
    #ra .nv { position: absolute; top: 86px; width: 160px; text-align: center; font-size: 27px; color: #555; }
    #ra .fab { left: 449px; top: 1821px; width: 128px; height: 128px; border-radius: 50%; background: #2A5CB5;
               color: #fff; font-size: 80px; line-height: 122px; text-align: center; box-shadow: 0 8px 24px rgba(31,74,160,.35); }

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


def cam(w, h, px, py, sc, cx=540, cy=900):
    """a window of w x h turns and scales about its centre: put its point p at (cx, cy)"""
    return "x: %s, y: %s, scale: %s" % (round(cx - w / 2.0 - sc * (px - w / 2.0), 1),
                                         round(cy - h / 2.0 - sc * (py - h / 2.0), 1), sc)


# 1 · FULL 1 — her widgets, rebuilt 1:1: «3 рілси» then the followers card ------
t_rils, t_a, t_stat = S(u"рілси,", 1.49), S(u"а", 1.97), S(u"статистика", 3.18)
t_i, t_zhod, t_to = S(u"і", 4.41), S(u"жодної", 5.99), S(u"То", 7.43)
f1a, f1b = 0.0, t_to - 0.28
ITEMS = [(423, True, u"Що треба знати про віджети в Claude?", u"Зняти"),
         (668, False, u"Мій додаток нарешті в плюсі: що змінилося?", u"Готово"),
         (915, False, u"Чи можуть Whiteboards у Claude замінити Miro для команди?", u"Готово")]
wa = [u'<div class="hdr"></div>', u'<div class="dt">Вівторок, 15 грудня</div>',
      u'<div class="rf">%s</div>' % (REFRESH % (52, 52, "#fff", "#fff")),
      u'<div class="n">3 рілси</div>', u'<div class="rd">2 з 3 готово</div>',
      u'<div class="bar" style="left:58px;width:275px"></div>', u'<div class="bar" style="left:346px;width:276px"></div>',
      u'<div class="bar" style="left:635px;width:275px;background:#F590BA"></div>', u'<div class="sb"></div>']
for y, on, tt, st in ITEMS:
    wa.append(u'<div class="it%s" style="top:%dpx"><div class="ic">%s</div><div class="tt">%s</div>'
              u'<div class="st" style="top:%dpx">%s</div></div>'
              % (" on" if on else "", y, CAM if on else CHECK, tt, 152 if y != 423 else 155, st))
CHART = (u'<svg style="left:0;top:0" width="961" height="570" viewBox="0 0 961 570">'
         u'<path d="M512 455 C540 446 560 440 590 432 C620 424 640 414 670 410 C700 405 705 380 722 350 '
         u'C735 325 745 318 760 312 C775 305 780 278 795 258 C808 242 818 238 830 226 L862 205 L862 505 L512 505 Z" fill="#1B4A2D"/>'
         u'<path d="M548 437 L862 313" stroke="#8A8D98" stroke-width="7" stroke-dasharray="2 15" stroke-linecap="round" fill="none"/>'
         u'<path d="M512 455 C540 446 560 440 590 432 C620 424 640 414 670 410 C700 405 705 380 722 350 '
         u'C735 325 745 318 760 312 C775 305 780 278 795 258 C808 242 818 238 830 226 L846 216" stroke="#4ADE80" '
         u'stroke-width="15" stroke-linecap="round" fill="none"/>'
         u'<circle cx="862" cy="203" r="35" fill="#4ADE80"/><circle cx="850" cy="196" r="4.5" fill="#111216"/>'
         u'<circle cx="874" cy="196" r="4.5" fill="#111216"/><circle cx="843" cy="210" r="5" fill="#F5A3B5"/>'
         u'<circle cx="881" cy="210" r="5" fill="#F5A3B5"/>'
         u'<path d="M852 212 Q862 222 872 212" stroke="#111216" stroke-width="3.5" fill="none" stroke-linecap="round"/></svg>')
wb = [CHART, u'<div class="t">New followers this week</div>',
      u'<div class="rf">%s</div>' % (REFRESH % (52, 52, "#fff", "#fff")),
      u'<div class="n" id="wbn">+169</div>',
      u'<div class="g" style="left:52px;top:318px">64% ' + UP + u'</div>',
      u'<div class="k" style="left:52px;top:400px">Views</div>', u'<div class="g" style="left:322px;top:398px">25% ' + UP + u'</div>',
      u'<div class="k" style="left:52px;top:468px">Reach</div>', u'<div class="g" style="left:322px;top:466px">37% ' + UP + u'</div>']
C.append(u'        <div class="stage" id="st1"><div id="wa" class="uiw">%s</div><div id="wb" class="uiw">%s</div>'
         u'<div class="fade"></div><div id="ad0" class="pill ad0 hid">0 грн на рекламу</div></div>' % (u"".join(wa), u"".join(wb)))
WA = (966, 1178)
WB = (961, 570)
js(u"""
  gsap.set("#wa", {transformOrigin: "483px 589px", %(wa0)s, rotationX: 18, rotationY: -16, rotationZ: 4});
  tl.to("#wa", {%(wa1)s, rotationX: 8, rotationY: -10, rotationZ: 1.5, duration: 1.3, ease: "power3.out"}, 0.05);
  tl.to("#wa", {%(wa2)s, rotationX: 4, rotationY: 6, rotationZ: 0, duration: 1.0, ease: "power3.inOut"}, %(rils).3f - .3);
  tl.to("#wa", {y: -1700, rotationX: 28, duration: .75, ease: "power3.in"}, %(a).3f);
  tl.set("#wa", {autoAlpha: 0}, %(a).3f + .76);
  gsap.set("#wb", {transformOrigin: "480px 285px", %(wb0)s, rotationX: -24, rotationY: 18, rotationZ: -4});
  tl.set("#wb", {visibility: "visible"}, %(a).3f + .2);
  tl.to("#wb", {%(wb1)s, rotationX: 8, rotationY: -10, rotationZ: 1.5, duration: 1.0, ease: "power3.out"}, %(a).3f + .2);
  tl.to("#wb", {%(wb2)s, rotationX: 3, rotationY: -4, rotationZ: 0, duration: 1.0, ease: "power3.inOut"}, %(stat).3f - .1);
  tl.fromTo("#wbn", {color: "#ffffff"}, X({color: "#4ADE80", duration: .25, yoyo: true, repeat: 1}), %(stat).3f + .7);
  tl.to("#wb", {%(wb3)s, rotationX: 9, rotationY: 12, rotationZ: -1.5, duration: 1.2, ease: "power3.inOut"}, %(i).3f);
  pop("#ad0", %(zhod).3f);
  tl.set("#st1", {autoAlpha: 0}, %(f1).3f + .9);
  full(%(f0).3f, %(f1).3f);
  tl.set("#scrim", {autoAlpha: 0}, 0.52);
""" % {"wa0": cam(966, 1178, 483, 589, 0.62, cy=1150), "wa1": cam(966, 1178, 483, 589, 0.8, cy=880),
       "wa2": cam(966, 1178, 470, 700, 0.95, cy=880),
       "wb0": cam(961, 570, 480, 285, 0.7, cy=1700), "wb1": cam(961, 570, 480, 285, 0.95, cy=850),
       "wb2": cam(961, 570, 230, 230, 1.75, cy=780), "wb3": cam(961, 570, 480, 285, 0.98, cy=760),
       "rils": t_rils, "a": t_a, "stat": t_stat, "i": t_i, "zhod": t_zhod, "f0": f1a, "f1": f1b})
g.sfx("whoosh-short", 0.05); g.sfx("whoosh-short", t_a); g.sfx("click-soft", t_stat + 0.7)
g.sfx("pop", t_zhod); g.sfx("whoosh-short", f1b)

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

# 10 · FULL 2 — her RUTA app, rebuilt 1:1 from app-screenshots/app-ruta.jpg -------
f2a = S(u"система:", 82.90) - 0.25
t_kl, t_an, t_ruta, t_pyshe = S(u"Клод", 83.50), S(u"аналізує", 83.89), S(u"RUTA", 85.07), S(u"пише", 85.62)
t_mont, t_plan, t_nap = S(u"монтує", 87.17), S(u"планує", 89.37), S(u"наперед.", 90.01)
f2b = S(u"Мені", 90.60) - 0.2
RA = [u'<div class="h1">Добрий день, Рута</div>', u'<div class="h2">Готова створювати?</div>',
      u'<div class="ring">15</div>', u'<div class="sec" style="left:48px;top:298px">СЬОГОДНІ</div>',
      u'<div class="plus">+</div>',
      u'<div class="cd" id="rc1" style="top:383px;height:207px"><div class="pie" style="top:50px;'
      u'background:conic-gradient(#D07A35 0 72%,#F6E3D3 72% 100%);box-shadow:inset 0 0 0 3px #D07A35"></div>'
      u'<div class="ct" style="top:38px">Ти шукаєш ідею для свого</div>'
      u'<div class="cs" id="rmt" style="top:116px"><b style="color:#C9772F">Змонтувати</b> · Рілс</div>'
      u'<div class="dc" style="top:112px">' + CAL + u'8 ВЕР</div></div>',
      u'<div class="cd" id="rc2" style="top:620px;height:307px"><div class="pie" style="top:48px;'
      u'background:conic-gradient(#7CBF4E 0 66%,#E4F2DA 66% 100%);box-shadow:inset 0 0 0 3px #7CBF4E"></div>'
      u'<div class="ct" style="top:40px">Система, яка сама розбирає дз…</div><div class="bdg">1/2</div>'
      u'<div class="cb" id="rcb">Знаєте, що займає в мене мінімум 30% робочого часу?</div>'
      u'<div class="cs" style="top:218px"><b style="color:#7CBF4E">Готово</b> · Сторіс</div>'
      u'<div class="dc" id="rdc" style="top:212px">' + CAL + u'8 ВЕР</div></div>',
      u'<div class="btn">✨ Дай мені ідеї</div><div class="btn2">Глянути</div>',
      u'<div class="sec" style="left:48px;top:1227px">СТАТИСТИКА</div>',
      u'<div style="left:822px;top:1222px;font-size:34px;font-weight:500;color:#1F4AA0">більше ›</div>',
      u'<div class="cd" id="rst" style="top:1302px;height:455px">'
      u'<img class="th" src="assets/ui/th1.jpg" style="top:46px">'
      u'<div class="rt" style="top:38px">А на годиннику перша ночі і …</div>'
      u'<div class="hit" id="rh1" style="top:32px">↗ ХІТ</div>'
      u'<div class="rv" style="top:102px"><b>14 752</b> переглядів&nbsp;&nbsp; 58 вподобань</div>'
      u'<div class="rv" style="top:172px">9 коментарів</div>'
      u'<div style="position:absolute;left:43px;top:240px;width:852px;height:2px;background:#EEEDEB"></div>'
      u'<div class="hit" id="rh2" style="top:288px">↗ ХІТ</div>'
      u'<img class="th" src="assets/ui/th2.jpg" style="top:275px">'
      u'<div class="rt" style="top:284px">Підписуйся, щоб не пропуст…</div>'
      u'<div class="rv" style="top:362px"><b>3 178</b> переглядів&nbsp;&nbsp; 53 вподобань&nbsp;&nbsp; 3 коментарів</div></div>',
      u'<div class="nav"><div class="nv" style="left:30px;color:#1F4AA0;font-weight:500">Головна</div>'
      u'<div class="nv" style="left:220px">План</div><div class="nv" style="left:578px">Інсайти</div>'
      u'<div class="nv" style="left:768px">Профіль</div></div>', u'<div class="fab">+</div>']
C.append(u'        <div class="stage" id="st2"><div id="ra" class="uiw">%s</div><div class="fade"></div></div>' % u"".join(RA))
RW, RH = 1028, 2000
js(u"""
  gsap.set("#ra", {transformOrigin: "514px 1000px", %(r0)s, rotationX: 22, rotationY: -18, rotationZ: 4});
  gsap.set("#st2", {autoAlpha: 0}); tl.set("#st2", {autoAlpha: 1}, %(f0).3f - .01);
  tl.set("#ra", {visibility: "visible"}, %(f0).3f);
  tl.to("#ra", {%(r1)s, rotationX: 8, rotationY: -10, rotationZ: 1.5, duration: 1.1, ease: "power3.out"}, %(f0).3f + .05);
  tl.to("#ra", {%(r2)s, rotationX: 4, rotationY: 8, rotationZ: 0, duration: 1.0, ease: "power3.inOut"}, %(kl).3f - .3);
  tl.to(["#rh1", "#rh2"], {scale: 1.18, duration: .25, yoyo: true, repeat: 1, stagger: .15}, %(an).3f);
  tl.to("#ra", {%(r3)s, rotationX: 3, rotationY: -8, rotationZ: 0, duration: 1.0, ease: "power3.inOut"}, %(ruta).3f - .4);
  tl.to("#rc2", {borderColor: "#1F4AA0", boxShadow: "0 0 0 6px rgba(31,74,160,.16)", duration: .3}, %(pyshe).3f);
  tl.to("#ra", {%(r4)s, rotationX: 4, rotationY: 7, duration: 1.0, ease: "power3.inOut"}, %(mont).3f - .55);
  tl.to("#rc2", {borderColor: "#ECEAE8", boxShadow: "0 0 0 0 rgba(31,74,160,0)", duration: .3}, %(mont).3f - .55);
  tl.to("#rmt", {scale: 1.12, transformOrigin: "0 50%%", duration: .25, yoyo: true, repeat: 1}, %(mont).3f);
  tl.to("#ra", {%(r5)s, rotationX: 2, rotationY: -6, duration: 1.0, ease: "power3.inOut"}, %(plan).3f - .6);
  tl.to("#rdc", {backgroundColor: "#1F4AA0", color: "#fff", duration: .25}, %(plan).3f);
  tl.to("#rdc path, #rdc rect", {stroke: "#fff", duration: .25}, %(plan).3f);
  tl.to("#rdc circle", {fill: "#fff", duration: .25}, %(plan).3f);
  full(%(f0).3f, %(f1).3f);
""" % {"r0": cam(RW, RH, 514, 1000, 0.55, cy=1300), "r1": cam(RW, RH, 514, 1000, 0.74, cy=900),
       "r2": cam(RW, RH, 514, 1450, 0.98, cy=860), "r3": cam(RW, RH, 514, 770, 1.05, cy=840),
       "r4": cam(RW, RH, 420, 490, 1.4, cy=840), "r5": cam(RW, RH, 760, 850, 1.6, cy=840),
       "f0": f2a, "f1": f2b, "kl": t_kl, "an": t_an, "ruta": t_ruta, "pyshe": t_pyshe, "mont": t_mont,
       "plan": t_plan})
g.sfx("whoosh-short", f2a); g.sfx("whoosh-short", t_kl - 0.3); g.sfx("click-soft", t_an)
g.sfx("whoosh-short", t_ruta - 0.4); g.sfx("whoosh-short", t_mont - 0.55); g.sfx("whoosh-short", t_plan - 0.6)
g.sfx("click", t_plan); g.sfx("whoosh-short", f2b)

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
    chunks = g.chunks(CAPS, place=PLACE)
    doc = g.document(title=u"Reel 83 — Чому я пощу двічі на день", plate="assets/base.mp4",
                     behind="\n".join(B), panel="\n".join(P), front="\n".join(F), cover="\n".join(C),
                     js="\n".join(J), chunks=chunks, blackout=BLACKOUT, extra_css=EXTRA)
    g.write(HERE, doc)
    print("index.html  %d caption chunks, %d sfx cues, %d mattes" % (len(chunks), len(g.cues), len(g.mattes)))
    for a, b in HALF:
        print("half %.2f-%.2f (%.1f s)" % (a, b, b - a))


main()
