# -*- coding: utf-8 -*-
"""Reel 86 — «Досі не віриш у Claude-монтаж? Як він сам знає, які відео вже
змонтовані?». Posts Sat 5 Dec 2026. Batch 2026-12-02 (raw 20261202_123503),
level: normal (the locked look, reel-61 density). STYLE.md §00 + her review of 61.

Chain: behind «Як Claude знає, що монтувати?» (cover frame) -> her cuts carry
«він сам розуміє, які першими» -> HALF 1, the scheme: Google Диск with clips ->
«посилання» -> Клод, the clips ticked on «змонтує», «сьогодні» under them ->
meme «deal with it» on «як це зробила я» -> FULL: her content-plan app (План),
platform-ad camera: Сьогодні / Завтра / Післязавтра light up on her words, the
three statuses flip Змонтувати -> Готово in that order on «змонтує» -> meme
«журнал обліку мишей» on «з таким-то кодом» -> glass Drive card: 15 clips land on
«15 відео», ticked on «монтує», «Заплановано» on «планує» -> glass card: sun ->
Instagram line, morning to evening -> behind «День в день» -> CTA: consultation
shuffle, pill «Пиши мені — розкажу про умови» in the subtitle band.

usage: python3 build.py   (then: sh work/b1021/mattes.sh 86; python3 tools/sfx.py mix 86)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gstyle import G, Words, load_caps, mark  # noqa: E402

NN = "86"
DUR = 66.583           # (1998 plate frames - 0.5) / 30, floored
g = G(dur=DUR, reel=NN)
g.PANEL_TOP = 730      # panel captions: glyphs end ≈ 822, her pushed hair at ≈ 875

FIX = {
    u"збутую": u"змонтує", u"концентрацію": u"консультацію",
}
CAPS = load_caps(NN, FIX)
W = Words(CAPS)
S, E = W.s, W.e
g.cta_start = S(u"І,", 53.80)

B, P, F, C, J = [], [], [], [], []
BLACKOUT, PLACE, HALF = [], [], []


def js(s):
    J.append(s)


P.append(u'<svg class="sk" id="skP" data-layout-allow-occlusion width="1080" height="1240" viewBox="0 0 1080 1240"></svg>')
EXTRA = u""

# 1 · BEHIND — the cover: «Як Claude знає, що монтувати?» -------------------------
# her head top ≈ y 470-540 here (the «in» framing, she leans in): two lines at 112 px from y 290, so
# her hair just touches the bottom of «що монтувати?»
t_vin = S(u"Він", 3.86)
B.append(u'        <div id="bw1" class="big hid" data-layout-allow-occlusion style="top:290px; font-size:112px">'
         u'Як Claude знає,<br>що монтувати?</div>')
g.matte("b1", 0.0, round(t_vin + 0.25, 3))
js(u'  rise("#bw1", %.3f); sink("#bw1", %.3f);' % (0.1, t_vin - 0.15))
g.sfx("whoosh-short", 0.1)

# 2 · HALF 1 — the scheme: Google Диск -> посилання -> Клод --------------------------
h0 = S(u"Якщо", 8.60) - 0.15
h1 = E(u"підписувати.", 17.90) + 0.15
HALF.append((h0, h1))
t_zav, t_posyl, t_zmon = S(u"завантажити", 9.49), S(u"посилання,", 11.81), S(u"змонтує", 13.42)
t_sogo, t_rozd = S(u"сьогодні.", 15.12), S(u"розділяти", 17.14)
CLIPS = [(132, 450), (227, 450), (322, 450)]      # three clip rectangles inside the Drive box, 80 x 110
clip_js = u"".join(
    u'  box("d1", %d, %d, 80, 110, {seed: %d, r: 14});\n'
    u'  blob("d1", "M %d %d L %d %d L %d %d Z", [%d, %d, 26, 30], {seed: %d, fill: "#1E1E1E"});\n'
    % (x, y, 31 + i, x + 30, y + 40, x + 30, y + 70, x + 56, y + 55, x + 30, y + 40, 41 + i)
    for i, (x, y) in enumerate(CLIPS))
tick_js = u"".join(
    u'  ln("tk", %d, %d, %d, %d, {stroke: "#7A1424", strokeWidth: 7, seed: %d});\n'
    u'  ln("tk", %d, %d, %d, %d, {stroke: "#7A1424", strokeWidth: 7, seed: %d});\n'
    % (x + 14, y + 92, x + 34, y + 116, 51 + i, x + 34, y + 116, x + 76, y + 70, 61 + i)
    for i, (x, y) in enumerate(CLIPS))
js(u'''
  sketch("d1", "skP"); box("d1", 100, 360, 340, 240, {seed: 3});
  label("d1", 270, 420, "Google Диск", {size: 46});
%s  draw("d1", %.3f, .5);
  sketch("a1", "skP"); arrow("a1", 460, 480, 690, 480, {seed: 5, bend: -.12});
  label("a1", 575, 420, "посилання", {size: 40, color: "#7A1424"});
  draw("a1", %.3f, .5);
  sketch("k1", "skP"); box("k1", 710, 410, 270, 140, {seed: 7, fill: true});
  label("k1", 845, 498, "Клод", {size: 62});
  draw("k1", %.3f, .5);
  sketch("tk", "skP");
%s  draw("tk", %.3f, .22);
  sketch("sg", "skP"); label("sg", 270, 668, "сьогодні", {size: 48, color: "#7A1424"});
  under("sg", 180, 684, 360, {stroke: "#7A1424", strokeWidth: 5, seed: 71});
  draw("sg", %.3f, .4);
  erase("d1", %.3f); erase("a1", %.3f); erase("k1", %.3f); erase("tk", %.3f); erase("sg", %.3f);
''' % (clip_js, t_zav - 0.1, t_posyl - 0.45, t_posyl + 0.1, tick_js, t_zmon, t_sogo - 0.1,
       h1, h1, h1, h1, h1))
g.sfx("whoosh-short", h0); g.sfx("click-soft", t_posyl); g.sfx("click", t_zmon); g.sfx("click-soft", t_sogo)

# 3 · MEME — «deal with it» on «як це зробила я» --------------------------------------
f0 = S(u"Він", 23.25) - 0.05
t_ya = E(u"я,", 21.69) + 0.02
g.meme(F, J, "35", t_ya, dur=round(min(1.1, f0 - t_ya - 0.02), 3))

# 4 · FULL — her content-plan app (План) as a platform-ad sequence ----------------------
# Her real app's look (app-screenshots/app-ruta.jpg: cards, a status pie, «Змонтувати ·
# Рілс», date chips, the bottom nav), rebuilt as its «План» view. Titles are her own
# reels of this week on their real dates. No numbers beyond the dates.
f1 = E(u"порядку.", 29.88) + 0.25
t_pob = S(u"побачить,", 23.57)
t_d1, t_d2, t_d3 = S(u"сьогодні,", 25.27), S(u"завтра,", 26.25), S(u"післязавтра,", 26.89)
t_zm2, t_por = S(u"змонтує", 28.06), S(u"порядку.", 29.88)
DAYS = [(u"СЬОГОДНІ", u"Що таке MCP простими словами", u"2 ГРУД", 190),
        (u"ЗАВТРА", u"Як налаштуватися на зйомку", u"3 ГРУД", 345),
        (u"ПІСЛЯЗАВТРА", u"Скрін переписки → CRM", u"4 ГРУД", 500),
        (u"СБ, 5 ГРУДНЯ", u"Як Claude знає, що монтувати?", u"5 ГРУД", 655)]
CAL = u'<svg width="13" height="13" viewBox="0 0 24 24"><path fill="currentColor" d="M19 4h-1V2h-2v2H8V2H6v2H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6a2 2 0 0 0-2-2zm0 16H5V10h14v10zM7 12h2v2H7zm4 0h2v2h-2zm4 0h2v2h-2z"/></svg>'
cards = []
for i, (lab, ttl, date, y) in enumerate(DAYS):
    cards.append(u'''
            <div class="rp-sec" id="sec%(i)d" style="top:%(y)dpx">%(lab)s</div>
            <div class="rp-card" id="card%(i)d" style="top:%(cy)dpx">
              <i class="rp-pie"></i><i class="rp-pie ok" id="pie%(i)d"></i>
              <div class="rp-tt">%(ttl)s</div>
              <div class="rp-st"><span class="rp-a" id="sa%(i)d">Змонтувати</span><span class="rp-b" id="sb%(i)d">Готово</span><em>· Рілс</em></div>
              <div class="rp-dt">%(cal)s%(date)s</div>
            </div>''' % {"i": i, "y": y, "cy": y + 22, "lab": lab, "ttl": ttl, "cal": CAL, "date": date})
WEEK = [(u"Пн", 30), (u"Вт", 1), (u"Ср", 2), (u"Чт", 3), (u"Пт", 4), (u"Сб", 5), (u"Нд", 6)]
week = u"".join(u'<div class="rp-wd%s"><span>%s</span><b>%d</b></div>' % (" on" if d == 2 else "", n, d) for n, d in WEEK)
NAV = u'''<div class="rp-nav"><div class="rp-ni">Головна</div><div class="rp-ni on">План</div>
              <div class="rp-plus">+</div><div class="rp-ni">Інсайти</div><div class="rp-ni">Профіль</div></div>'''
C.append(u"""
        <div id="stage">
          <div id="win">
            <div class="rp-h">План</div>
            <div class="rp-sub">30 листопада – 6 грудня</div>
            <div class="rp-add">+</div>
            <div class="rp-week">%s</div>%s
            %s
          </div>
        </div>""" % (week, u"".join(cards), NAV))
EXTRA += u"""
    #cover { background: radial-gradient(120% 80% at 50% 35%, #FFFFFF 0%, #F6EFEF 70%, #F1E7E7 100%); }
    #stage { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; perspective: 2200px; }
    #win { position: absolute; left: 0; top: 0; width: 430px; height: 900px; background: #F7F7F5;
           border-radius: 34px; font-family: "Google Sans", sans-serif; color: #1B1B1B; overflow: hidden;
           box-shadow: 0 2px 6px rgba(36,25,25,.10), 0 30px 80px rgba(36,25,25,.22);
           transform-origin: 0 0; will-change: transform; }
    #win > div { position: absolute; }
    .rp-h { left: 24px; top: 34px; font-size: 34px; font-weight: 700; letter-spacing: -0.01em; }
    .rp-sub { left: 24px; top: 80px; font-size: 15px; color: #6B6B6B; }
    .rp-add { left: 370px; top: 36px; width: 40px; height: 40px; border-radius: 50%; background: #1E4BA3;
              color: #fff; font-size: 28px; line-height: 38px; text-align: center; }
    .rp-week { left: 16px; top: 112px; width: 398px; display: flex; justify-content: space-between; }
    .rp-wd { width: 50px; height: 58px; border-radius: 16px; background: #fff; border: 1px solid #ECECEC;
             display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 2px; }
    .rp-wd span { font-size: 11px; color: #7A7A7A; } .rp-wd b { font-size: 17px; font-weight: 700; }
    .rp-wd.on { background: #1E4BA3; border-color: #1E4BA3; } .rp-wd.on span, .rp-wd.on b { color: #fff; }
    .rp-sec { left: 26px; font-size: 13px; font-weight: 500; letter-spacing: .1em; color: #8A8A8A; }
    .rp-card { left: 16px; width: 398px; height: 106px; background: #fff; border-radius: 22px;
               border: 1px solid #ECECEC; box-shadow: 0 1px 4px rgba(0,0,0,.04); }
    .rp-card > * { position: absolute; }
    .rp-pie { left: 18px; top: 24px; width: 38px; height: 38px; border-radius: 50%;
              background: conic-gradient(#C9773A 0 72%, #F6E4D6 72% 100%); box-shadow: inset 0 0 0 2px #F6E4D6; }
    .rp-pie.ok { background: #76BF4E; box-shadow: inset 0 0 0 2px #E5F3DC; opacity: 0; visibility: hidden; }
    .rp-tt { left: 72px; top: 18px; width: 310px; font-size: 18px; font-weight: 700; line-height: 1.2;
             white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
    .rp-st { left: 72px; top: 62px; font-size: 15px; display: flex; gap: 5px; }
    .rp-a { color: #C9773A; font-weight: 500; } .rp-b { color: #5FAE38; font-weight: 500; display: none; }
    .rp-st em { font-style: normal; color: #8A8A8A; }
    .rp-dt { right: 14px; bottom: 14px; display: flex; align-items: center; gap: 5px; padding: 5px 10px;
             border-radius: 12px; background: #F1F1EF; color: #6B6B6B; font-size: 12px; font-weight: 500; }
    .rp-nav { left: 12px; top: 818px; width: 406px; height: 66px; border-radius: 26px; background: #fff;
              box-shadow: 0 2px 14px rgba(0,0,0,.08); display: flex; align-items: center; justify-content: space-around; }
    .rp-ni { font-size: 12px; color: #7A7A7A; } .rp-ni.on { color: #1E4BA3; font-weight: 500; }
    .rp-plus { width: 54px; height: 54px; border-radius: 50%; background: #1E4BA3; color: #fff; font-size: 32px;
               line-height: 52px; text-align: center; margin-top: -26px; box-shadow: 0 6px 16px rgba(30,75,163,.35); }
"""


def cam(px, py, sc, cx=540, cy=820):
    # the window turns and scales about its own centre (215, 450): a point p of
    # it lands at O + s*(p - O) + (x, y); this puts p at (cx, cy)
    return (round(cx - 215 - sc * (px - 215), 1), round(cy - 450 - sc * (py - 450), 1))


WIDE = (1.16,) + cam(215, 450, 1.16, cy=790)
D1 = (2.1,) + cam(215, 262, 2.1, cy=760)
D2 = (2.1,) + cam(215, 417, 2.1, cy=760)
D3 = (2.1,) + cam(215, 572, 2.1, cy=760)
MID = (1.5,) + cam(215, 420, 1.5, cy=660)
js(u"""
  gsap.set("#win", {transformOrigin: "215px 450px"});
  gsap.set("#win", {x: %(wx)s, y: %(wy)s + 240, scale: %(ws)s * .86, rotationX: 24, rotationY: -20, rotationZ: 5});
  tl.to("#win", {x: %(wx)s, y: %(wy)s, scale: %(ws)s, rotationX: 9, rotationY: -12, rotationZ: 2, duration: 1.2, ease: "power3.out"}, %(f0)s + .1);
  tl.to("#win", {rotationX: 6, rotationY: -7, rotationZ: 1, duration: .9, ease: "sine.inOut"}, %(f0)s + 1.3);
  tl.to("#win", {x: %(ax)s, y: %(ay)s, scale: %(as)s, rotationX: 3, rotationY: 6, rotationZ: 0, duration: .75, ease: "power3.inOut"}, %(d1)s - .6);
  tl.to("#win", {x: %(bx)s, y: %(by)s, scale: %(bs)s, rotationX: 2, rotationY: -3, duration: .5, ease: "power3.inOut"}, %(d2)s - .35);
  tl.to("#win", {x: %(cx)s, y: %(cy)s, scale: %(cs)s, rotationX: 2, rotationY: 4, duration: .45, ease: "power3.inOut"}, %(d3)s - .3);
  tl.to("#win", {x: %(mx)s, y: %(my)s, scale: %(ms)s, rotationX: 5, rotationY: -6, rotationZ: 1, duration: .8, ease: "power3.inOut"}, %(zm)s - .6);
  tl.to("#win", {x: %(wx)s, y: %(wy)s, scale: %(ws)s, rotationX: 10, rotationY: 14, rotationZ: -2, duration: .9, ease: "power3.inOut"}, %(por)s - .35);
  full(%(f0)s, %(f1)s);
""" % {"wx": WIDE[1], "wy": WIDE[2], "ws": WIDE[0], "ax": D1[1], "ay": D1[2], "as": D1[0],
       "bx": D2[1], "by": D2[2], "bs": D2[0], "cx": D3[1], "cy": D3[2], "cs": D3[0],
       "mx": MID[1], "my": MID[2], "ms": MID[0], "f0": "%.3f" % f0, "f1": "%.3f" % f1,
       "d1": "%.3f" % t_d1, "d2": "%.3f" % t_d2, "d3": "%.3f" % t_d3, "zm": "%.3f" % t_zm2, "por": "%.3f" % t_por})
for i, t in enumerate((t_d1, t_d2, t_d3)):          # the days light up in order, and stay lit
    js(u'  tl.to("#sec%d", {color: "#1E4BA3", duration: .15}, %.3f);' % (i, t))
    js(u'  tl.to("#card%d", {borderColor: "#1E4BA3", boxShadow: "0 0 0 3px rgba(30,75,163,.22)", duration: .2}, %.3f);' % (i, t))
    g.sfx("click-soft", t)
for i in range(3):                                   # then they get edited in that order
    t = t_zm2 + 0.05 + 0.36 * i
    js(u'  tl.fromTo("#pie%d", {autoAlpha: 0, scale: .6}, X({autoAlpha: 1, scale: 1, duration: .35, ease: POP}), %.3f);' % (i, t))
    js(u'  tl.set("#sa%d", {display: "none"}, %.3f); tl.set("#sb%d", {display: "inline"}, %.3f);' % (i, t, i, t))
    g.sfx("click", t)
g.sfx("whoosh-short", f0); g.sfx("whoosh-short", t_d1 - 0.6); g.sfx("whoosh-short", t_por - 0.35); g.sfx("whoosh-short", f1)
BLACKOUT.append((t_d1 - 0.03, E(u"післязавтра,", 26.89)))     # the app's section labels say them as she does

# 5 · MEME — «журнал обліку мишей» on «з таким-то кодом» --------------------------------
t_kod = E(u"кодом.", 34.21)
g.meme(F, J, "25", t_kod + 0.08, dur=1.1)

# 6 · ABOVE — glass Drive card: 15 clips, ticked on «монтує», «Заплановано» on «планує» --
t15, t_mt, t_pl, e_dni = S(u"15", 36.23), S(u"монтує", 39.84), S(u"планує", 40.70), E(u"дні.", 42.40)
PLAY = u'<svg width="16" height="16" viewBox="0 0 24 24"><path fill="#fff" d="M8 5v14l11-7z"/></svg>'
thumbs = u"".join(u'<div class="th" id="th%d">%s<u></u></div>' % (i, PLAY) for i in range(15))
F.append(u'''
        <div id="drv" class="glass hid">
          <div class="dh">%s<span>Google Диск</span><em>›</em><span>Зйомка</span><b>15 відео</b></div>
          <div class="ths">%s</div>
          <div class="dp hid" id="dpl"><svg width="22" height="22" viewBox="0 0 24 24"><path fill="currentColor" d="M19 4h-1V2h-2v2H8V2H6v2H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6a2 2 0 0 0-2-2zm0 16H5V10h14v10z"/></svg>Заплановано</div>
        </div>''' % (mark("googledrive", 34), thumbs))
EXTRA += u"""
    #drv { left: 120px; top: 300px; width: 840px; padding: 22px 26px 26px; }
    #drv .dh { display: flex; align-items: center; gap: 12px; font-size: 28px; font-weight: 500; color: #241919; }
    #drv .dh .mark { color: #241919; } #drv .dh em { font-style: normal; color: #8A7A7A; }
    #drv .dh b { margin-left: auto; font-size: 26px; font-weight: 500; color: #574142; }
    #drv .ths { display: flex; gap: 7px; margin-top: 18px; }
    #drv .th { position: relative; width: 45px; height: 80px; border-radius: 9px; display: flex; align-items: center;
               justify-content: center; background: linear-gradient(160deg, #8C7470 0%, #4E3B3A 100%); }
    #drv .th u { position: absolute; right: -6px; top: -8px; width: 24px; height: 24px; border-radius: 50%;
                 background: #7A1424; box-shadow: 0 0 0 2px #fff; opacity: 0; transform: scale(.4); }
    #drv .th u::after { content: ""; position: absolute; left: 8px; top: 4px; width: 6px; height: 11px;
                        border: solid #fff; border-width: 0 3px 3px 0; transform: rotate(45deg); }
    #drv .dp { position: absolute; right: 26px; bottom: -26px; display: flex; align-items: center; gap: 10px;
               padding: 12px 22px; border-radius: 999px; background: #7A1424; color: #fff; font-size: 26px; font-weight: 500;
               box-shadow: 0 8px 22px rgba(122,20,36,.28); }
"""
js(u'  rise("#drv", %.3f);' % (t15 - 0.3))
js(u'  tl.fromTo("#drv .th", {autoAlpha: 0, y: 24, scale: .8}, X({autoAlpha: 1, y: 0, scale: 1, duration: .3, ease: POP, stagger: .03}), %.3f);' % (t15 - 0.05))
js(u'  tl.to("#drv .th u", {opacity: 1, scale: 1, duration: .22, ease: POP, stagger: .045}, %.3f);' % t_mt)
js(u'  pop("#dpl", %.3f);' % t_pl)
js(u'  sink("#drv", %.3f);' % (e_dni + 0.15))
g.sfx("pop", t15 - 0.3); g.sfx("click-soft", t_mt); g.sfx("pop", t_pl)

# 7 · ABOVE — glass card: morning (sun) -> evening (moon) -> Instagram ---------------------
t_zn, t_zr, t_vv, t_ig = S(u"знімаю", 44.30), S(u"зранку,", 44.70), S(u"ввечері", 46.27), S(u"Інстаграм.", 48.13)
SUN = (u'<svg width="74" height="74" viewBox="0 0 24 24"><path fill="currentColor" d="M12 7a5 5 0 1 0 0 10 5 5 0 0 0 0-10zM2 13h2a1 1 0 0 0 0-2H2a1 1 0 0 0 0 2zm18 0h2a1 1 0 0 0 0-2h-2a1 1 0 0 0 0 2zM11 2v2a1 1 0 0 0 2 0V2a1 1 0 0 0-2 0zm0 18v2a1 1 0 0 0 2 0v-2a1 1 0 0 0-2 0zM5.99 4.58a1 1 0 0 0-1.41 1.41l1.06 1.06a1 1 0 0 0 1.41-1.41L5.99 4.58zm12.37 12.37a1 1 0 0 0-1.41 1.41l1.06 1.06a1 1 0 0 0 1.41-1.41l-1.06-1.06zm1.06-10.96a1 1 0 0 0-1.41-1.41l-1.06 1.06a1 1 0 0 0 1.41 1.41l1.06-1.06zM7.05 18.36a1 1 0 0 0-1.41-1.41l-1.06 1.06a1 1 0 0 0 1.41 1.41l1.06-1.06z"/></svg>')
MOON = (u'<svg width="64" height="64" viewBox="0 0 24 24"><path fill="currentColor" d="M12 3a9 9 0 1 0 9 9c0-.46-.04-.92-.1-1.36a5.39 5.39 0 0 1-4.4 2.26 5.4 5.4 0 0 1-3.14-9.8c-.44-.06-.9-.1-1.36-.1z"/></svg>')
F.append(u'''
        <div id="day" class="glass hid">
          <span class="ic" id="dsun">%s</span>
          <span class="tr"><i id="dbar"></i></span>
          <span class="ic" id="dmoon">%s</span>
          <span class="ic ig" id="dig">%s</span>
        </div>''' % (SUN, MOON, mark("instagram", 58)))
EXTRA += u"""
    #day { left: 150px; top: 330px; width: 780px; height: 140px; display: flex; align-items: center; gap: 26px; padding: 0 40px; }
    #day .ic { color: #7A1424; display: flex; } #day .ig { color: #241919; }
    #day .tr { position: relative; flex: 1; height: 10px; border-radius: 5px; background: rgba(122,20,36,.14); overflow: hidden; }
    #day .tr i { position: absolute; left: 0; top: 0; bottom: 0; width: 100%; border-radius: 5px; background: #7A1424;
                 transform-origin: 0 50%; transform: scaleX(0); }
"""
js(u'''
  rise("#day", %.3f);
  tl.fromTo("#dsun", {scale: .5}, X({scale: 1, duration: .5, ease: POP}), %.3f);
  tl.fromTo("#dmoon, #dig", {autoAlpha: .25}, X({autoAlpha: .25, duration: .01}), %.3f);
  tl.fromTo("#dbar", {scaleX: 0}, X({scaleX: 1, duration: %.3f, ease: "power1.inOut"}), %.3f);
  tl.fromTo("#dmoon", {autoAlpha: .25, scale: .6}, X({autoAlpha: 1, scale: 1, duration: .5, ease: POP}), %.3f);
  tl.fromTo("#dig", {autoAlpha: .25, scale: .6}, X({autoAlpha: 1, scale: 1, duration: .5, ease: POP}), %.3f);
  sink("#day", %.3f);
''' % (t_zn - 0.15, t_zr, t_zn - 0.15, t_vv - t_zr - 0.3, t_zr + 0.3, t_vv, t_ig, t_ig + 1.1))
g.sfx("pop", t_zn - 0.15); g.sfx("click-soft", t_vv); g.sfx("ping", t_ig)

# 8 · BEHIND — «День в день» ----------------------------------------------------------------
t_den, e_den = S(u"день", 50.15), E(u"день,", 50.75)
B.append(u'        <div id="bw2" class="big hid" data-layout-allow-occlusion style="top:385px; font-size:150px">День в день</div>')
g.matte("b2", round(t_den - 0.6, 3), round(e_den - t_den + 1.4, 3))
js(u'  rise("#bw2", %.3f); sink("#bw2", %.3f);' % (t_den - 0.35, e_den + 0.45))
g.sfx("whoosh-short", t_den - 0.35)
BLACKOUT.append((t_den - 0.03, e_den))

# 9 · CTA — the consultation through one slot; «Пиши мені — розкажу про умови» -----------
t_kons, t_mont, t_tv, e_st = S(u"консультація,", 54.63), S(u"монтаж", 56.93), S(u"твоєму", 59.29), E(u"стилі.", 59.69)
t_pyshy = S(u"пиши", 64.80)
SH = [(u"k", mark("claude", 38) + u"Консультація", t_kons - 0.05),
      (u"m", u"<i></i>налаштуємо монтаж під тебе", t_mont - 0.1),
      (u"s", u"<i></i>одразу у твоєму стилі", t_tv - 0.25)]
for sid, html, _ in SH:
    F.append(u'        <div id="sh%s" class="shuf hid"><span class="chip">%s</span></div>' % (sid, html))
EXTRA += u"""
    .shuf { top: 350px; }
    .shuf .chip .mark { color: #D97757; }
"""
js(u'  shuffle([%s], [%s], %.3f);' % (", ".join('"#sh%s"' % s for s, _, _ in SH),
                                    ", ".join("%.3f" % t for _, _, t in SH), e_st + 0.45))
for _, _, t in SH:
    g.sfx("pop", t)
F.append(u'''        <div id="ctp" class="pill hid" style="left:0; right:0; margin:auto; width:max-content; top:1404px;
             font-size:44px; padding:28px 52px">Пиши мені — розкажу про умови</div>''')
js(u'  pop("#ctp", %.3f);' % (t_pyshy - 0.1))
g.sfx("pop", t_pyshy - 0.1)
BLACKOUT.append((t_pyshy - 0.05, DUR))

# ---------------------------------------------------------------- half screens + their mattes
for i, (a, b) in enumerate(HALF):
    g.matte("half%d" % (i + 1), round(a - 0.1, 3), round(b - a + 1.2, 3))
    js("  half(%.3f, %.3f);" % (a, b))
    PLACE.append((a + 0.4, b + 0.2, "bottom", 850))


def main():
    chunks = g.chunks(CAPS, place=PLACE)
    doc = g.document(title=u"Reel 86 — як Claude знає, що монтувати", plate="assets/base.mp4",
                     behind="\n".join(B), panel="\n".join(P), front="\n".join(F), cover="\n".join(C),
                     js="\n".join(J), chunks=chunks, blackout=BLACKOUT, extra_css=EXTRA)
    g.write(HERE, doc)
    print("index.html  %d caption chunks, %d sfx cues, %d mattes, %d memes" % (len(chunks), len(g.cues), len(g.mattes), len(g.memes)))
    for m in g.memes:
        print("  meme %s %.2f-%.2f" % m)


main()
