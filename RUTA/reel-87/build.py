# -*- coding: utf-8 -*-
"""Reel 87 — «Що я віддаю Claude, а що ніколи не делегую?» (cover «Агенти 24/7 — це міф»).
Posts Mon 7 Dec 2026. Batch 2026-12-02 (raw 20261202_123759), level: normal
(the locked look, reel-61/85 density). STYLE.md §00 + her review of reel 61.

Chain: behind «Агенти 24/7 — це міф» (cover frame) -> meme «шо за хуйня» on
«Повна хуйня!» -> FULL: her real 30-day Instagram summary (insta-1201-174211)
as the one proof on «набирає купу підписників повністю органічно», slow zoom
to Followers / +142 -> her cuts carry «Я Клоду делегую майже все» -> shuffle,
checklist cards: Сценарій / Повідомлення, ticked on «перевіряю» -> meme «десь
пройоб але де» on «може зробити помилку» -> HALF: the «агент 24/7» scheme
(придумує -> пише -> постить), a Threads post card, struck on «не залітають»
-> behind «з головою» -> CTA pill «Зміни мою думку в коментарях».

usage: python3 build.py   (then: sh work/b1021/mattes.sh 87; python3 tools/sfx.py mix 87)
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gstyle import G, Words, load_caps, mark  # noqa: E402

NN = "87"
DUR = 81.083           # (2433 plate frames - 0.5) / 30, floored
g = G(dur=DUR, reel=NN)
g.PANEL_TOP = 730

# her real screenshot (proof is a screenshot, §4a) — copied next to the page
SHOT = "insta-30d.jpg"
shutil.copyfile(os.path.join(ROOT, "app-screenshots", "b1202", "insta-1201-174211.jpg"),
                os.path.join(HERE, "assets", SHOT))

FIX = {
    u"2х4х7": u"24/7,", u"сценарій": u"сценарій —", u"Ковна!": u"Повна", u"Купи": u"купу", u"пеше": u"пише",
    (u"я", 24.0): u"є", (u"про", 26.8): u"перевіряю.", (u"відео.", 27.0): None,
    u"скремту,": u"скрипту,", u"ні.": u"так,", u"Та,": None,
    u"бачив": u"бачила", u"такий": u"такі", u"пост": u"пости", u"фітрець,": u"в Threads,",
    u"який...": u"які", (u"ти,", 63.1): u"те,", (u"щоб", 63.4): u"що",
    
}
CAPS = load_caps(NN, FIX)
W = Words(CAPS)
S, E = W.s, W.e
g.cta_start = S(u"Хто", 75.43)

B, P, F, C, J = [], [], [], [], []
BLACKOUT, PLACE, HALF = [], [], []


def js(s):
    J.append(s)


P.append(u'<svg class="sk" id="skP" data-layout-allow-occlusion width="1080" height="1240" viewBox="0 0 1080 1240"></svg>')
EXTRA = u""

# 1 · BEHIND — the cover: «Агенти 24/7 — це міф» --------------------------------------
B.append(u'        <div id="bw1" class="big hid" data-layout-allow-occlusion style="top:290px; font-size:110px">Агенти 24/7<br>— це міф</div>')
g.matte("b1", 0.0, 3.0)
js(u'  rise("#bw1", %.3f); sink("#bw1", %.3f);' % (0.15, S(u"самі", 2.67) + 0.05))
g.sfx("whoosh-short", 0.15)
BLACKOUT.append((0.0, S(u"самі", 2.67)))

# 2 · MEME — «шо за хуйня» on «Повна хуйня!» ------------------------------------------
g.meme(F, J, "63", E(u"хуйня!", 6.38) + 0.08, dur=1.1)

# 3 · FULL — her real Instagram 30-day summary: the proof -----------------------------
f0 = S(u"набирає", 10.62) - 0.25
f1 = E(u"таргету.", 13.47) + 0.15
t_pid, t_org = S(u"підписників", 11.72), S(u"органічно,", 12.81)
C.append(u"""
        <div id="stage">
          <div id="win"><img src="assets/%s" width="1080" height="753"></div>
        </div>""" % SHOT)
EXTRA += u"""
    #cover { background: radial-gradient(120% 80% at 50% 35%, #FFFFFF 0%, #F6EFEF 70%, #F1E7E7 100%); }
    #stage { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; perspective: 2200px; }
    #win { position: absolute; left: 0; top: 0; width: 1080px; height: 753px; border-radius: 34px; overflow: hidden;
           background: #fff; box-shadow: 0 2px 6px rgba(36,25,25,.10), 0 30px 80px rgba(36,25,25,.22);
           transform-origin: 540px 376px; will-change: transform; }
    #win img { display: block; }
    #hl { position: absolute; left: 618px; top: 438px; width: 418px; height: 272px; border-radius: 30px;
          box-shadow: 0 0 0 6px #7A1424; opacity: 0; }
"""
C[-1] = C[-1].replace(u'</div>\n        </div>', u'<div id="hl"></div></div>\n        </div>')


def cam(px, py, sc, cx=540, cy=760):
    return (round(cx - 540 - sc * (px - 540), 1), round(cy - 376 - sc * (py - 376), 1))


WIDE = (0.92,) + cam(540, 376, 0.92)
FOL = (1.3,) + cam(826, 420, 1.3)       # Followers 2,506 + Net followers +142
js(u"""
  gsap.set("#win", {x: %(wx)s, y: %(wy)s + 200, scale: %(ws)s * .9, rotationX: 22, rotationY: -16, rotationZ: 4});
  tl.to("#win", {x: %(wx)s, y: %(wy)s, scale: %(ws)s, rotationX: 7, rotationY: -9, rotationZ: 1, duration: 1.0, ease: "power3.out"}, %(f0)s + .1);
  tl.to("#win", {x: %(fx)s, y: %(fy)s, scale: %(fs)s, rotationX: 2, rotationY: 4, rotationZ: 0, duration: 1.6, ease: "power2.inOut"}, %(pid)s - .1);
  tl.fromTo("#hl", {opacity: 0, scale: 1.06}, X({opacity: 1, scale: 1, duration: .35, ease: "power2.out"}), %(org)s);
  full(%(f0)s, %(f1)s);
""" % {"wx": WIDE[1], "wy": WIDE[2], "ws": WIDE[0], "fx": FOL[1], "fy": FOL[2], "fs": FOL[0],
       "f0": "%.3f" % f0, "f1": "%.3f" % f1, "pid": "%.3f" % t_pid, "org": "%.3f" % t_org})
g.sfx("whoosh-short", f0); g.sfx("click-soft", t_org); g.sfx("whoosh-short", f1)

# 4 · ABOVE — the checklist through one slot: Сценарій, Повідомлення, ticked on «перевіряю»
t_sc, t_pv1 = S(u"сценарій", 25.85), S(u"повідомлення,", 28.11)
t_chk1 = S(u"перевіряю.", 26.57)
t_chk2 = S(u"перевіряю", 32.19)
t_end = E(u"відправкою.", 32.91) + 0.1
SH = [(u"sc", u"Сценарій", t_sc - 0.1, t_chk1), (u"pv", u"Повідомлення", t_pv1 - 0.1, t_chk2)]
for sid, txt, _, _ in SH:
    F.append(u'        <div id="sh%s" class="shuf hid"><span class="chip"><span class="check" id="ck%s"></span>%s</span></div>'
             % (sid, sid, txt))
EXTRA += u"""
    .shuf { top: 330px; }
    .shuf .check { position: relative; width: 40px; height: 40px; }
"""
js(u'  shuffle([%s], [%s], %.3f);' % (", ".join('"#sh%s"' % s for s, _, _, _ in SH),
                                    ", ".join("%.3f" % t for _, _, t, _ in SH), t_end))
for sid, _, t, tc in SH:
    js(u'  tl.set("#ck%s", {className: "check on"}, %.3f);' % (sid, tc))
    js(u'  tl.fromTo("#ck%s", {scale: .6}, X({scale: 1, duration: .35, ease: POP}), %.3f);' % (sid, tc))
    g.sfx("pop", t)
    g.sfx("click", tc)

# 5 · MEME — «десь пройоб але де» on «десь може зробити помилку» ------------------------
g.meme(F, J, "33", E(u"помилку.", 41.05) + 0.05, dur=1.05)

# 6 · HALF — the «агент 24/7» scheme, then the Threads posts that don't fly -------------
h1a = S(u"в мене", 50.84) - 0.45
h1b = E(u"залітають.", 61.09) + 0.2
HALF.append((h1a, h1b))
t_ag, t_prd, t_pyshe, t_post = S(u"агент", 51.16), S(u"сам придумує,", 52.90), S(u"пише,", 53.68), S(u"постить».", 54.14)
t_thr, t_ne = S(u"в Threads,", 55.97), S(u"не", 60.91)
js(u'''
  sketch("a1", "skP"); box("a1", 330, 330, 420, 130, {seed: 3, fill: true});
  label("a1", 540, 415, "агент 24/7", {size: 60});
  draw("a1", %.3f);
  sketch("p1", "skP"); arrow("p1", 420, 470, 220, 580, {seed: 5, bend: .08}); label("p1", 190, 640, "придумує", {size: 50});
  draw("p1", %.3f, .3);
  sketch("p2", "skP"); arrow("p2", 540, 470, 540, 580, {seed: 7}); label("p2", 540, 640, "пише", {size: 50});
  draw("p2", %.3f, .3);
  sketch("p3", "skP"); arrow("p3", 660, 470, 860, 580, {seed: 9, bend: -.08}); label("p3", 880, 640, "постить", {size: 50});
  draw("p3", %.3f, .3);
  sketch("x1", "skP");
  ln("x1", 160, 330, 900, 690, {stroke: "#7A1424", strokeWidth: 8, seed: 13});
  ln("x1", 160, 690, 900, 330, {stroke: "#7A1424", strokeWidth: 8, seed: 17});
  draw("x1", %.3f, .3);
  erase("a1", %.3f); erase("p1", %.3f); erase("p2", %.3f); erase("p3", %.3f); erase("x1", %.3f);
''' % (t_ag - 0.3, t_prd - 0.1, t_pyshe - 0.1, t_post - 0.1, t_ne - 0.05, h1b, h1b, h1b, h1b, h1b))
# the Threads mark lands on «в Threads» next to the box, so «такі пости» has a place
P.append(u'        <div id="thr" class="hid" style="position:absolute; left:775px; top:345px; color:#1E1E1E">%s</div>'
         % mark("threads", 110))
js(u'  pop("#thr", %.3f); out("#thr", %.3f);' % (t_thr - 0.05, h1b))
g.sfx("whoosh-short", h1a); g.sfx("click-soft", t_prd); g.sfx("click-soft", t_pyshe); g.sfx("click-soft", t_post)
g.sfx("pop", t_thr); g.sfx("click", t_ne)

# 7 · BEHIND — «з головою» -----------------------------------------------------------------
t_zg = S(u"з", 71.91)
B.append(u'        <div id="bw2" class="big hid" data-layout-allow-occlusion style="top:330px; font-size:200px">з головою</div>')
g.matte("b2", round(t_zg - 0.6, 3), 3.4)
js(u'  rise("#bw2", %.3f); sink("#bw2", %.3f);' % (t_zg - 0.3, E(u"повністю.", 74.47) - 0.2))
g.sfx("whoosh-short", t_zg - 0.3)

# 8 · CTA — pill in the subtitle band ------------------------------------------------------
t_kom = S(u"в", 77.02)
F.append(u'''        <div id="ctp" class="pill hid" style="left:0; right:0; margin:auto; width:max-content; top:1404px;
             font-size:46px; padding:28px 56px">Зміни мою думку в коментарях</div>''')
js(u'  pop("#ctp", %.3f);' % (t_kom - 0.1))
g.sfx("pop", t_kom - 0.1)
BLACKOUT.append((t_kom - 0.05, DUR))

# ---------------------------------------------------------------- half screens + their mattes
for i, (a, b) in enumerate(HALF):
    g.matte("half%d" % (i + 1), round(a - 0.1, 3), round(b - a + 1.2, 3))
    js("  half(%.3f, %.3f);" % (a, b))
    PLACE.append((a + 0.4, b + 0.2, "bottom", 850))


def main():
    chunks = g.chunks(CAPS, place=PLACE)
    doc = g.document(title=u"Reel 87 — агенти 24/7", plate="assets/base.mp4",
                     behind="\n".join(B), panel="\n".join(P), front="\n".join(F), cover="\n".join(C),
                     js="\n".join(J), chunks=chunks, blackout=BLACKOUT, extra_css=EXTRA)
    g.write(HERE, doc)
    print("index.html  %d caption chunks, %d sfx cues, %d mattes, %d memes" % (len(chunks), len(g.cues), len(g.mattes), len(g.memes)))


main()
