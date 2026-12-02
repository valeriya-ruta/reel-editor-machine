# -*- coding: utf-8 -*-
"""Reel 80 — «Як монтувати в Claude відео більше 1 ГБ і не залежати від ноутбука?».
Posts Sat 12 Dec 2026. Batch 2026-12-02 (raw 20261202_121850), level: normal
(the locked look, reel-61 density). STYLE.md §00 + her review of reel 61.

Chain: behind «Відео більше 30 МБ?» (cover frame) -> FULL 1: a Claude chat, a big
video dropped in, «File is larger than 30 MB» on «більше 30 мегабайт» -> meme
«Бля шо куда» on «упс» -> the skills through one slot (shuffle) -> meme «нє» on
«неприкольно» -> «Чат» struck / «Код» lit on «до коду, а не до чату» -> HALF 1:
комп'ютер vs хмара, хмара circled on «краще», laptop struck, a phone -> хмара ->
two plan cards Max $100 / Pro $20, «=» on «такий самий», energy bars on «енергії» ->
HALF 2: GitHub (інструкції) + Google Диск (відео, «на перегляд») -> хмара ->
FULL 2: the cloud environment's Network access, Limited -> Full on «full»,
drive.google.com let through on «Google» -> CTA pill «Записуйся на налаштування».

usage: python3 build.py   (then: sh work/b1021/mattes.sh 80; python3 tools/sfx.py mix 80)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gstyle import G, Words, load_caps, mark  # noqa: E402

NN = "80"
DUR = 100.483          # (3015 plate frames - 0.5) / 30, floored
g = G(dur=DUR, reel=NN)
g.PANEL_TOP = 730

FIX = {
    (u"І це", 9.0): u"І ти",
    (u"в", 35.0): u"вміє", u"мій": u"брати", u"брате": None,
    (u"на", 39.8): u"в",
    u"будь": u"будь-де.", (u"яка.", 46.3): None,
    u"з залежною": u"з залежністю",
    u"в момент:": u"момент:",
    u"далі.": u"дані.",
}
CAPS = load_caps(NN, FIX)
W = Words(CAPS)
S, E = W.s, W.e
g.cta_start = S(u"А", 93.2)

B, P, F, C, J = [], [], [], [], []
BLACKOUT, PLACE, HALF = [], [], []


def js(s):
    J.append(s)


P.append(u'<svg class="sk" id="skP" data-layout-allow-occlusion width="1080" height="1240" viewBox="0 0 1080 1240"></svg>')
EXTRA = u""


def cam(px, py, sc, w=800, h=540, cx=540, cy=760):
    # the window turns and scales about its own centre: a point p of it lands at
    # O + s*(p - O) + (x, y); this puts p at (cx, cy)
    return (sc, round(cx - w / 2 - sc * (px - w / 2), 1), round(cy - h / 2 - sc * (py - h / 2), 1))


# 1 · BEHIND — the cover frame: «Відео більше 30 МБ?» -------------------------------
B.append(u'        <div id="bw1" class="big" data-layout-allow-occlusion style="top:300px; font-size:140px">Відео більше<br>30 МБ?</div>')
g.matte("b1", 0.0, 3.4)
js(u'  sink("#bw1", %.3f);' % (S(u"змонтувати", 2.3) + 0.3))

# 2 · FULL 1 — a Claude chat: the video goes in, «larger than 30 MB» comes back -----
f0 = S(u"кидаєш", 3.9) - 0.25
f1 = E(u"може.", 8.7) + 0.25
t_chat, t_30 = S(u"в чат,", 4.9), S(u"30", 7.1)
C.append(u"""
        <div id="stage1" class="stage">
          <div id="win1" class="win">
            <div class="ch-top">%(claude)s<span>Claude</span></div>
            <div class="ch-msg">Змонтуй мені це відео, будь ласка</div>
            <div class="ch-in">
              <div id="file" class="ch-file"><span class="ch-fi">&#9654;</span><span><b>reel-raw.mp4</b><br><em>1,2 GB</em></span></div>
              <div class="ch-ph">Reply to Claude…</div>
              <div class="ch-send">&#8593;</div>
            </div>
            <div id="err" class="ch-err"><b>!</b>File is larger than 30 MB</div>
          </div>
        </div>""" % {"claude": mark("claude", 24)})
EXTRA += u"""
    #cover { overflow: hidden; background: radial-gradient(120% 80% at 50% 35%, #FFFFFF 0%, #F6EFEF 70%, #F1E7E7 100%); }
    .stage { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; perspective: 2200px; }
    .win { position: absolute; left: 0; top: 0; width: 800px; height: 540px; background: #FAF9F5;
           border-radius: 16px; font-family: "Google Sans", sans-serif; color: #1F1E1D; overflow: hidden;
           box-shadow: 0 2px 6px rgba(36,25,25,.10), 0 30px 80px rgba(36,25,25,.22);
           transform-origin: 400px 270px; will-change: transform; }
    .ch-top { display: flex; align-items: center; gap: 10px; padding: 20px 26px; font-size: 18px; font-weight: 500;
              border-bottom: 1px solid #ECEAE3; }
    .ch-top .mark { color: #D97757; }
    .ch-msg { position: absolute; right: 40px; top: 120px; max-width: 420px; background: #EFEDE6; border-radius: 16px;
              padding: 14px 18px; font-size: 16px; }
    .ch-in { position: absolute; left: 80px; right: 80px; bottom: 70px; height: 190px; background: #fff;
             border: 1px solid #DAD7CE; border-radius: 18px; box-shadow: 0 4px 14px rgba(31,30,29,.06); }
    .ch-file { position: absolute; left: 18px; top: 18px; display: flex; align-items: center; gap: 12px;
               width: 230px; height: 64px; padding: 0 14px; border: 1px solid #E6E3DA; border-radius: 12px;
               background: #FAF9F5; font-size: 14px; line-height: 1.3; opacity: 0; visibility: hidden; }
    .ch-file em { font-style: normal; color: #5E5D59; }
    .ch-fi { width: 36px; height: 36px; border-radius: 9px; background: #1F1E1D; color: #fff; display: flex;
             align-items: center; justify-content: center; font-size: 13px; flex: none; }
    .ch-ph { position: absolute; left: 22px; top: 104px; font-size: 16px; color: #8C8A83; }
    .ch-send { position: absolute; right: 16px; bottom: 16px; width: 38px; height: 38px; border-radius: 10px;
               background: #D97757; color: #fff; display: flex; align-items: center; justify-content: center; font-size: 20px; }
    .ch-err { position: absolute; left: 80px; bottom: 22px; display: flex; align-items: center; gap: 10px;
              font-size: 16px; font-weight: 500; color: #B3261E; opacity: 0; visibility: hidden; }
    .ch-err b { width: 22px; height: 22px; border-radius: 50%; background: #B3261E; color: #fff; display: flex;
                align-items: center; justify-content: center; font-size: 14px; }
    .ch-file.bad { border-color: #B3261E; background: #FCEEEE; }
"""
WIDE1 = cam(400, 270, 1.25)
INZ = cam(300, 405, 2.05)           # the input box, the file chip and the error under it
js(u"""
  gsap.set("#win1", {x: %(wx)s, y: %(wy)s + 220, scale: %(ws)s * .86, rotationX: 24, rotationY: -20, rotationZ: 5});
  tl.to("#win1", {x: %(wx)s, y: %(wy)s, scale: %(ws)s, rotationX: 9, rotationY: -12, rotationZ: 2, duration: 1.1, ease: "power3.out"}, %(f0).3f + .1);
  tl.fromTo("#file", {autoAlpha: 0, y: -160, scale: 1.3, rotation: -6}, X({autoAlpha: 1, y: 0, scale: 1, rotation: 0, duration: .55, ease: "back.out(1.6)"}), %(chat).3f - .1);
  tl.to("#win1", {x: %(ix)s, y: %(iy)s, scale: %(is)s, rotationX: 3, rotationY: 6, rotationZ: 0, duration: 1.2, ease: "power3.inOut"}, %(chat).3f + .4);
  tl.to("#file", {borderColor: "#B3261E", backgroundColor: "#FCEEEE", duration: .2}, %(n30).3f);
  tl.fromTo("#err", {autoAlpha: 0, y: 10}, X({autoAlpha: 1, y: 0, duration: .25, ease: "power2.out"}), %(n30).3f);
  tl.to("#win1", {x: "+=10", duration: .06, yoyo: true, repeat: 5, ease: "none"}, %(n30).3f + .05);
  tl.set("#stage1", {autoAlpha: 0}, %(f1).3f + .9);
  full(%(f0).3f, %(f1).3f);
""" % {"wx": WIDE1[1], "wy": WIDE1[2], "ws": WIDE1[0], "ix": INZ[1], "iy": INZ[2], "is": INZ[0],
       "f0": f0, "f1": f1, "chat": t_chat, "n30": t_30})
g.sfx("whoosh-short", f0); g.sfx("pop", t_chat - 0.1); g.sfx("notification", t_30); g.sfx("whoosh-short", f1)

# 3 · MEME — «Бля шо куда» on «упс» --------------------------------------------------
g.meme(F, J, "43", E(u"упс,", 10.4) + 0.05, dur=1.15)

# 4 · ABOVE — the skills, one slot (shuffle) ------------------------------------------
t_5, t_skaz, t_treba, t_vsi, t_e = S(u"5", 14.4), S(u"сказав,", 16.9), S(u"треба", 17.6), S(u"скіли", 18.8), E(u"потрібні.", 19.4)
SH = [(u"s1", u"/edit-video", t_5 - 0.05), (u"s2", u"/captions", t_skaz), (u"s3", u"/cut-silence", t_treba + 0.15),
      (u"s4", u"/subtitles-v2", t_vsi - 0.1), (u"s5", u"/final-final", t_vsi + 0.45)]
for sid, txt, _ in SH:
    F.append(u'        <div id="sh%s" class="shuf hid"><span class="chip"><i></i>%s</span></div>' % (sid, txt))
EXTRA += u"""
    .shuf { top: 350px; }
"""
js(u'  shuffle([%s], [%s], %.3f);' % (", ".join('"#sh%s"' % s for s, _, _ in SH),
                                    ", ".join("%.3f" % t for _, _, t in SH), t_e + 0.35))
for _, _, t in SH:
    g.sfx("pop", t)

# 5 · MEME — the angry doll on «неприкольно» ------------------------------------------
g.meme(F, J, "45", E(u"неприкольно.", 27.2) + 0.05, dur=1.1)

# 6 · ABOVE — «Чат» struck, «Код» lit: «доступ саме до коду, а не до чату» ---------------
t_kod, t_chat2, t_e6 = S(u"коду,", 32.4), S(u"чату.", 33.6), E(u"відео.", 36.0)
F.append(u'''        <div id="cc" class="hid" style="position:absolute; left:0; right:0; margin:auto; width:max-content; top:380px; display:flex; gap:22px">
          <span id="ccode" class="chip on" style="font-size:46px; padding:20px 34px">%s Claude Code</span>
          <span id="cchat" class="chip" style="font-size:46px; padding:20px 34px; position:relative; background:#fff">Chat<u id="strk"></u></span>
        </div>''' % mark("claude", 40))
EXTRA += u"""
    #cc .chip { box-shadow: 0 1px 3px rgba(36,25,25,.10), 0 10px 30px rgba(36,25,25,.14); }
    #cchat { color: #574142; }
    #strk { position: absolute; left: 18px; right: 18px; top: 50%; height: 6px; margin-top: -3px; border-radius: 3px;
            background: #7A1424; transform-origin: 0 50%; transform: scaleX(0); }
"""
js(u'''  pop("#cc", %.3f);
  tl.fromTo("#cchat", {autoAlpha: 0, x: -30}, X({autoAlpha: 1, x: 0, duration: .45, ease: POP}), %.3f);
  tl.to("#strk", {scaleX: 1, duration: .3, ease: "power2.out"}, %.3f);
  tl.to("#cchat", {opacity: .55, duration: .3}, %.3f);
  tl.to("#ccode", {scale: 1.08, duration: .25, yoyo: true, repeat: 1}, %.3f);
  out("#cc", %.3f);''' % (t_kod - 0.1, t_chat2 - 0.35, t_chat2 + 0.05, t_chat2 + 0.3, S(u"код", 34.7), t_e6 - 0.1))
g.sfx("pop", t_kod - 0.1); g.sfx("click", t_chat2 + 0.05)

# 7 · HALF 1 — комп'ютер or хмара; хмара wins; a phone reaches it ------------------------
h1a = S(u"або", 38.7) - 0.45
h1b = E(u"будь-де.", 45.9) + 0.2
HALF.append((h1a, h1b))
t_komp, t_hm, t_kr, t_zal, t_tel = S(u"комп'ютері,", 39.1), S(u"хмарі.", 40.0), S(u"краще,", 41.3), S(u"залежиш", 42.7), S(u"телефона", 45.3)
CLOUD = ("M 640 450 C 600 450 590 392 640 385 C 645 330 725 315 760 355 C 790 315 870 325 875 380 "
         "C 930 382 935 450 885 450 Z")
js(u'''
  sketch("pc", "skP"); box("pc", 120, 330, 300, 150, {seed: 3});
  label("pc", 270, 422, "комп'ютер", {size: 50});
  draw("pc", %.3f);
  sketch("cl", "skP"); blob("cl", "%s", [590, 315, 345, 135], {seed: 5, fill: "#F2C7CA", fillStyle: "hachure"});
  label("cl", 760, 428, "хмара", {size: 52});
  draw("cl", %.3f);
  sketch("ok", "skP"); ell("ok", 762, 385, 420, 230, {seed: 9, stroke: "#7A1424", strokeWidth: 6});
  draw("ok", %.3f, .6);
  sketch("xx", "skP"); ln("xx", 140, 350, 400, 460, {stroke: "#7A1424", strokeWidth: 7, seed: 13});
  ln("xx", 140, 460, 400, 350, {stroke: "#7A1424", strokeWidth: 7, seed: 17});
  draw("xx", %.3f, .3);
  sketch("ph", "skP"); box("ph", 430, 520, 96, 170, {seed: 21, r: 22});
  ln("ph", 458, 668, 498, 668, {seed: 23, strokeWidth: 5});
  draw("ph", %.3f, .4);
  sketch("pa", "skP"); arrow("pa", 545, 600, 740, 500, {seed: 25, bend: .12});
  draw("pa", %.3f, .5);
  erase("pc", %.3f); erase("cl", %.3f); erase("ok", %.3f); erase("xx", %.3f); erase("ph", %.3f); erase("pa", %.3f);
''' % (t_komp - 0.3, CLOUD, t_hm - 0.3, t_kr - 0.15, t_zal - 0.05, t_tel - 0.35, t_tel + 0.15,
       h1b, h1b, h1b, h1b, h1b, h1b))
g.sfx("whoosh-short", h1a); g.sfx("click-soft", t_kr); g.sfx("click", t_zal); g.sfx("click-soft", t_tel)

# 8 · ABOVE — the plans: Max $100 vs Pro $20, the same thing, less energy -----------------
t_100, t_20, t_sam, t_en, t_e8 = S(u"100", 54.4), S(u"20", 56.4), S(u"самий,", 58.2), S(u"енергії.", 60.9), E(u"енергії.", 60.9)
F.append(u'''        <div id="plans" style="position:absolute; left:0; right:0; margin:auto; width:820px; top:330px; height:250px">
          <div id="pmax" class="card pl hid" style="left:0"><span class="lbl">Max</span><span class="num">$100</span>
            <span class="en"><s style="width:100%%"></s></span></div>
          <div id="peq" class="num hid" style="position:absolute; left:376px; top:78px; font-size:90px">=</div>
          <div id="ppro" class="card pl hid" style="right:0"><span class="lbl">Pro</span><span class="num">$20</span>
            <span class="en"><s id="enp" style="width:100%%"></s></span></div>
        </div>''')
EXTRA += u"""
    .pl { top: 0; width: 340px; padding: 28px 34px; }
    .pl .num { display: block; font-size: 96px; }
    .pl .lbl { margin-bottom: 8px; font-size: 32px; }
    .en { display: block; margin-top: 20px; height: 18px; border-radius: 9px; background: #EFE3E3; overflow: hidden; }
    .en s { display: block; height: 100%; border-radius: 9px; background: #7A1424; }
"""
js(u'''  pop("#pmax", %.3f); pop("#ppro", %.3f); pop("#peq", %.3f);
  tl.to("#enp", {width: "20%%", duration: .6, ease: "power2.inOut"}, %.3f);
  out("#pmax", %.3f); out("#ppro", %.3f); out("#peq", %.3f);''' % (
    t_100 - 0.1, t_20 - 0.1, t_sam - 0.1, t_en - 0.1, t_e8 + 0.2, t_e8 + 0.2, t_e8 + 0.2))
g.sfx("pop", t_100 - 0.1); g.sfx("kaching", t_20 - 0.1); g.sfx("click-soft", t_sam); g.sfx("click-soft", t_en)

# 9 · HALF 2 — GitHub (інструкції) + Google Диск (відео, на перегляд) -> хмара -----------
h2a = S(u"переносиш", 70.8) - 0.4
h2b = E(u"папки.", 79.6) + 0.15
HALF.append((h2a, h2b))
t_ins, t_gh, t_vid, t_gd, t_per = S(u"інструкції", 71.9), S(u"GitHub,", 73.9), S(u"відео", 75.2), S(u"Google", 76.3), S(u"перегляд", 78.4)
CLOUD2 = ("M 420 680 C 380 680 370 622 420 615 C 425 560 505 545 540 585 C 570 545 650 555 655 610 "
          "C 710 612 715 680 665 680 Z")
js(u'''
  sketch("gh", "skP"); box("gh", 90, 300, 360, 160, {seed: 31});
  label("gh", 270, 370, "GitHub", {size: 58});
  label("gh", 270, 430, "інструкції", {size: 42, color: "#7A1424"});
  draw("gh", %.3f);
  sketch("gd", "skP"); box("gd", 630, 300, 360, 160, {seed: 33, fill: true});
  label("gd", 810, 370, "Google Диск", {size: 54});
  label("gd", 810, 430, "відео", {size: 42, color: "#7A1424"});
  draw("gd", %.3f);
  sketch("pr", "skP"); label("pr", 810, 510, "доступ: на перегляд", {size: 40, color: "#7A1424"});
  under("pr", 650, 525, 970, {stroke: "#7A1424", seed: 35});
  draw("pr", %.3f, .4);
  sketch("c2", "skP"); blob("c2", "%s", [370, 545, 345, 135], {seed: 37});
  label("c2", 540, 660, "Claude", {size: 46});
  sketch("a2", "skP"); arrow("a2", 250, 475, 400, 610, {seed: 39, bend: -.12});
  arrow("a2", 880, 550, 690, 635, {seed: 41, bend: .12});
  draw("c2", %.3f, .5); draw("a2", %.3f, .45);
  erase("gh", %.3f); erase("gd", %.3f); erase("pr", %.3f); erase("c2", %.3f); erase("a2", %.3f);
''' % (t_ins - 0.35, t_vid - 0.2, t_per - 0.2, CLOUD2, t_gd + 0.4, t_gd + 0.9,
       h2b, h2b, h2b, h2b, h2b))
g.sfx("whoosh-short", h2a); g.sfx("click-soft", t_gh); g.sfx("click-soft", t_gd); g.sfx("click", t_per)

# 10 · FULL 2 — the cloud environment: Network access Limited -> Full ---------------------
f2a = S(u"у хмарному", 80.9) - 0.3
f2b = E(u"дані.", 89.0) + 0.25
t_net, t_lim, t_full, t_goo = S(u"нетворку.", 83.2), S(u"limited,", 85.0), S(u"full,", 86.1), S(u"Google", 87.9)
C.append(u"""
        <div id="stage2" class="stage" style="visibility:hidden">
          <div id="win2" class="win">
            <div class="ch-top">%(claude)s<span>Claude Code</span><em class="cc-cl">&#9729; cloud</em></div>
            <div class="cc-h">Environment settings</div>
            <div class="cc-l">Name</div><div class="cc-f">reels</div>
            <div class="cc-l">Network access</div>
            <div class="cc-seg"><span id="slim" class="on">Limited</span><span id="sfull">Full</span><i id="sthumb"></i></div>
            <div class="cc-log" id="log"><b>&#10003;</b> drive.google.com</div>
            <div class="cc-btns"><span class="cl-b">Cancel</span><span class="cl-b pri" id="save">Save</span></div>
          </div>
        </div>""" % {"claude": mark("claude", 24)})
EXTRA += u"""
    .cc-cl { margin-left: auto; font-style: normal; font-size: 14px; color: #5E5D59; background: #EFEDE6; border-radius: 8px; padding: 4px 10px; }
    .cc-h { font-size: 24px; font-weight: 500; margin: 26px 40px 10px; }
    .cc-l { font-size: 14px; color: #5E5D59; margin: 16px 40px 8px; }
    .cc-f { height: 42px; margin: 0 40px; border: 1px solid #DAD7CE; border-radius: 10px; padding: 0 14px; line-height: 40px;
            font-size: 16px; background: #fff; }
    .cc-seg { position: relative; display: flex; width: 320px; height: 48px; margin: 0 40px; padding: 4px; border-radius: 12px;
              background: #EFEDE6; font-size: 16px; font-weight: 500; }
    .cc-seg span { position: relative; z-index: 1; flex: 1; text-align: center; line-height: 40px; color: #5E5D59; }
    .cc-seg span.on { color: #1F1E1D; }
    #sthumb { position: absolute; left: 4px; top: 4px; width: 156px; height: 40px; border-radius: 9px; background: #fff;
              box-shadow: 0 1px 3px rgba(31,30,29,.2); }
    .cc-log { margin: 22px 40px 0; font-size: 15px; color: #1F1E1D; font-family: ui-monospace, monospace; opacity: 0; }
    .cc-log b { color: #1E7B34; }
    .cc-btns { position: absolute; right: 40px; bottom: 26px; display: flex; gap: 10px; }
    .cl-b { font-size: 14px; font-weight: 500; padding: 9px 18px; border-radius: 9px; background: #F2F0EA; color: #1F1E1D; }
    .cl-b.pri { background: #1F1E1D; color: #fff; }
"""
WIDE2 = cam(400, 270, 1.25)
SEG = cam(200, 290, 2.6)
js(u"""
  tl.set("#stage2", {autoAlpha: 1}, %(f2a).3f - .05);
  gsap.set("#win2", {x: %(wx)s, y: %(wy)s + 220, scale: %(ws)s * .86, rotationX: 24, rotationY: 20, rotationZ: -5});
  tl.to("#win2", {x: %(wx)s, y: %(wy)s, scale: %(ws)s, rotationX: 9, rotationY: 12, rotationZ: -2, duration: 1.2, ease: "power3.out"}, %(f2a).3f + .1);
  tl.to("#win2", {x: %(sx)s, y: %(sy)s, scale: %(ss)s, rotationX: 3, rotationY: -5, rotationZ: 0, duration: 1.2, ease: "power3.inOut"}, %(net).3f - .4);
  tl.to("#slim", {scale: 1.12, duration: .2, yoyo: true, repeat: 1}, %(lim).3f);
  tl.to("#sthumb", {x: 156, duration: .35, ease: "back.out(1.6)"}, %(full).3f);
  tl.to("#slim", {color: "#5E5D59", duration: .2}, %(full).3f + .1); tl.to("#sfull", {color: "#1F1E1D", duration: .2}, %(full).3f + .1);
  tl.to("#log", {opacity: 1, duration: .3}, %(goo).3f);
  tl.to("#save", {scale: .92, duration: .1, yoyo: true, repeat: 1}, %(goo).3f + .6);
  tl.to("#win2", {x: %(wx)s, y: %(wy)s, scale: %(ws)s, rotationX: 10, rotationY: -14, rotationZ: 2, duration: 1.0, ease: "power3.inOut"}, %(goo).3f + .2);
  tl.set("#stage2", {autoAlpha: 0}, %(f2b).3f + .9);
  full(%(f2a).3f, %(f2b).3f);
""" % {"wx": WIDE2[1], "wy": WIDE2[2], "ws": WIDE2[0], "sx": SEG[1], "sy": SEG[2], "ss": SEG[0],
       "f2a": f2a, "f2b": f2b, "net": t_net, "lim": t_lim, "full": t_full, "goo": t_goo})
g.sfx("whoosh-short", f2a); g.sfx("whoosh-short", t_net - 0.4); g.sfx("click", t_full); g.sfx("ping", t_goo)
g.sfx("whoosh-short", f2b)

# 11 · CTA — «Записуйся на налаштування» pill in the subtitle band --------------------------
t_zap = S(u"записуйся", 98.7)
F.append(u'''        <div id="ctp" class="pill hid" style="left:0; right:0; margin:auto; width:max-content; top:1404px;
             font-size:46px; padding:28px 56px">Записуйся на налаштування</div>''')
js(u'  pop("#ctp", %.3f);' % (t_zap - 0.1))
g.sfx("pop", t_zap - 0.1)
BLACKOUT.append((t_zap - 0.05, DUR))

# ---------------------------------------------------------------- half screens + their mattes
for i, (a, b) in enumerate(HALF):
    g.matte("half%d" % (i + 1), round(a - 0.1, 3), round(b - a + 1.2, 3))
    js("  half(%.3f, %.3f);" % (a, b))
    PLACE.append((a + 0.4, b + 0.2, "bottom", 850))


def main():
    chunks = g.chunks(CAPS, place=PLACE)
    doc = g.document(title=u"Reel 80 — відео більше 30 МБ", plate="assets/base.mp4",
                     behind="\n".join(B), panel="\n".join(P), front="\n".join(F), cover="\n".join(C),
                     js="\n".join(J), chunks=chunks, blackout=BLACKOUT, extra_css=EXTRA)
    g.write(HERE, doc)
    print("index.html  %d caption chunks, %d sfx cues, %d mattes, %d memes" % (len(chunks), len(g.cues), len(g.mattes), len(g.memes)))


main()
