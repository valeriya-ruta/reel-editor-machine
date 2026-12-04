# -*- coding: utf-8 -*-
"""Reel 75 — «Побачила класний рілс і хочеш такий самий: як Claude копіює його за
посиланням?». Posts Sun 2026-12-07. Batch 2026-12-02 (raw 20261202_115640).
STYLE.md §00 + her reel-61 review. Her call: NORMAL animations, with her screenshot.

Chain:
  behind «Як повторити / чужий рілс?» (the cover, on from frame 0)
  -> FULL: her real Claude screenshot (claude-134659.jpg) floats in 3D on
     «посилання»: her link + «Хочу такий рілс повторити» ringed on «Повтори»;
     the camera glides down to the refusal on «вибач» and pushes in slowly,
     «На жаль, я не можу відкрити цей рілс» ringed, «я не бачу» underlined on «бачу»
  -> meme 01 (ЦИТЬ) after «слухай уважно»
  -> behind «Apify» on «Перший — це Apify»
  -> glass card: the reel link is struck on «не може», «reel.mp4» lands on
     «файл може», tagged «Apify» on «це робить Apify»
  -> glass card 2: «reel.mp4» on «транскрибувати», its text types in on «текст»
  -> meme 60 (conspiracy board) after «за яким принципом він побудований»
  -> FULL: Claude's connectors, rebuilt (only the names she says): Apify on,
     OpenRouter flips on on its word, «відео → текст», «Whisper» on its word
  -> HALF: the pipeline, Excalidraw: посилання -> Apify -> файл .mp4 ->
     OpenRouter·Whisper -> текст -> Claude -> «рілс по кроках», each on its word
  -> CTA pill «Підпишись» in the subtitle band on «підпишись».

usage: python3 build.py   (then: heavy mattes.sh 75; heavy sfx.py mix 75)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gstyle import G, Words, load_caps, mark  # noqa: E402

NN = "75"
DUR = float(open(os.path.join(HERE, "DUR.txt")).read()) if os.path.exists(os.path.join(HERE, "DUR.txt")) else 67.4
g = G(dur=DUR, reel=NN)
g.PANEL_TOP = 730      # panel captions: glyphs end ≈ 822, her pushed hair lower (checked on the plate)

FIX = {
    (u"щоб", 10.9): u"якщо",
    u"Тришки!": u"трошки", (u"не", 15.6): None, u"тривіальне,": u"нетривіальний,",
    (u"по", 17.1): u"по-християнський,", u"християнське,": None,
    u"епіфай.": u"Apify,", u"EP5.": u"Apify.", u"Друге!": u"Другий",
    u"ріус?": u"рілс,",
    u"відув": u"відео", u"робот.": u"робить.",
    u"Епіфай!": u"Apify",
}
CAPS = load_caps(NN, FIX)


def split(caps, word, near, parts):
    """one whisper token -> several caption words, its time shared out"""
    i = min((k for k, c in enumerate(caps) if c["w"] == word), key=lambda k: abs(caps[k]["s"] - near))
    c = caps[i]
    step = (c["e"] - c["s"]) / len(parts)
    caps[i:i + 1] = [dict(c, w=p, s=round(c["s"] + n * step, 3), e=round(c["s"] + (n + 1) * step, 3))
                     for n, p in enumerate(parts)]


# align.py glues short words to their neighbour («це підключити»): split them back
for c in [c for c in CAPS if " " in c["w"]]:
    split(CAPS, c["w"], c["s"], c["w"].split(" "))
for c in CAPS:
    if c["w"] == u"з" and abs(c["s"] - 43.28) < 0.1:
        c["w"] = u"за"          # «за яким принципом»
# «в якому я виспорюю» = «в якому є Whisper» (a solo medium pass, unprompted)
for c in CAPS:
    if c["w"] == u"я" and abs(c["s"] - 50.0) < 0.1:
        c["w"] = u"є"
    if c["w"] == u"виспорюю,":
        c["w"] = u"Whisper,"
W = Words(CAPS)
S, E = W.s, W.e

B, P, F, C, J = [], [], [], [], []
BLACKOUT, PLACE, HALF = [], [], []


def js(s):
    J.append(s)


g.cta_start = S(u"Якщо", 65.67)

P.append(u'<svg class="sk" id="skP" data-layout-allow-occlusion width="1080" height="1240" viewBox="0 0 1080 1240"></svg>')

EXTRA = u'''
    .glass { position: absolute; border-radius: 36px; background: rgba(255,255,255,.62);
             -webkit-backdrop-filter: blur(22px) saturate(1.5); backdrop-filter: blur(22px) saturate(1.5);
             box-shadow: inset 0 1px 0 rgba(255,255,255,.85), inset 0 0 0 1px rgba(255,255,255,.45),
                         0 12px 36px rgba(36,25,25,.16); }
    .gc { left: 140px; top: 300px; width: 800px; padding: 24px 26px; }
    .lnk { position: relative; display: inline-flex; align-items: center; gap: 14px; border-radius: 24px;
           background: rgba(255,255,255,.94); padding: 16px 24px; font-size: 34px; font-weight: 500; color: #241919; }
    .lnk u { text-decoration: underline; text-decoration-color: rgba(36,25,25,.35); text-underline-offset: 6px; }
    .lnk .st { position: absolute; left: 16px; right: 16px; top: 50%; height: 5px; margin-top: -2px;
               border-radius: 3px; background: #7A1424; transform-origin: 0 50%; transform: scaleX(0); }
    .file { display: inline-flex; align-items: center; gap: 16px; border-radius: 24px; background: #7A1424;
            color: #fff; padding: 16px 26px; font-size: 36px; font-weight: 500; }
    .file .pl { width: 0; height: 0; border-left: 22px solid #fff; border-top: 14px solid transparent;
                border-bottom: 14px solid transparent; }
    .tag { display: inline-flex; align-items: center; border-radius: 16px; background: #fff; color: #7A1424;
           border: 2px solid #DEBFBF; padding: 10px 20px; font-size: 30px; font-weight: 700; }
    .r2 { margin-top: 16px; display: flex; align-items: center; gap: 16px; justify-content: flex-end; }
    .tx { margin-top: 16px; background: rgba(255,255,255,.94); border-radius: 24px; padding: 18px 24px;
          font-size: 31px; line-height: 1.35; color: #241919; }
    .tx span { display: block; white-space: nowrap; }
'''

# 1 · BEHIND — the cover: «Як повторити чужий рілс?», on from frame 0 -------------
t_pos = S(u"посилання", 2.64)
B.append(u'        <div id="bw1" class="big" data-layout-allow-occlusion style="top:340px; font-size:120px">Як повторити<br>чужий рілс?</div>')
f0 = round(t_pos - 0.35, 3)                     # the full screen covers it from here
g.matte("b1", 0.0, round(f0 + 0.9, 3))
js(u'  tl.to("#bw1", {autoAlpha: 0, y: 40, duration: .35, ease: "power2.in"}, %.3f);' % (f0 + 0.6))

# 2 · FULL — her real screenshot: Claude can't open the reel ---------------------
f1 = round(E(u"скріншот»", 10.04) + 0.12, 3)
t_povt, t_vyb, t_bach = S(u"«Повтори", 4.88), S(u"«вибач,", 8.58), S(u"бачу,", 9.32)
C.append(u"""
        <div id="stage">
          <div id="win">
            <img src="assets/claude-134659.jpg" width="1080" height="1700">
            <i id="hl1" class="hl" style="left:132px; top:188px; width:600px; height:84px"></i>
            <i id="hl2" class="hl" style="left:40px; top:332px; width:950px; height:80px"></i>
            <i id="ul2" class="ul" style="left:522px; top:540px; width:442px"></i>
          </div>
        </div>
        <div class="fade top"></div><div class="fade bot"></div>""")
EXTRA += u"""
    #cover { background: #F4EEEE; overflow: hidden; }
    #stage { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; perspective: 2400px; }
    #win { position: absolute; left: 0; top: 0; width: 1080px; height: 1700px; border-radius: 40px;
           overflow: hidden; background: #FAF9F7;
           box-shadow: 0 2px 6px rgba(36,25,25,.10), 0 30px 80px rgba(36,25,25,.22);
           transform-origin: 540px 850px; will-change: transform; }
    #win img { display: block; }
    .hl { position: absolute; display: block; border: 6px solid #7A1424; border-radius: 24px;
          background: rgba(122,20,36,.05); opacity: 0; }
    .ul { position: absolute; display: block; height: 7px; border-radius: 4px; background: #7A1424;
          transform-origin: 0 50%; transform: scaleX(0); }
    .fade { position: absolute; left: 0; width: 1080px; pointer-events: none; }
    .fade.top { top: 0; height: 290px; background: linear-gradient(#F4EEEE 55%, rgba(244,238,238,0)); }
    .fade.bot { top: 1330px; height: 590px; background: linear-gradient(rgba(244,238,238,0), #F4EEEE 22%); }
"""


def cam(px, py, sc, ox=540, oy=850, cx=540, cy=820):
    # an image point p lands at O + s*(p - O) + (x, y); put p at (cx, cy)
    return (round(cx - ox - sc * (px - ox), 1), round(cy - oy - sc * (py - oy), 1))


TOP = (1.0,) + cam(540, 400, 1.0)       # her message + the start of the reply
REF = (1.06,) + cam(504, 470, 1.06)       # the refusal paragraph
REF2 = (1.12,) + cam(504, 450, 1.12)      # slow push in
js(u"""
  gsap.set("#win", {x: %(ax)s, y: %(ay)s + 180, scale: %(as)s * .88, rotationX: 22, rotationY: -18, rotationZ: 4});
  tl.to("#win", {x: %(ax)s, y: %(ay)s, scale: %(as)s, rotationX: 8, rotationY: -10, rotationZ: 1.5, duration: 1.25, ease: "power3.out"}, %(f0)s + .12);
  tl.to("#win", {rotationX: 5, rotationY: -6, rotationZ: 1, duration: 2.2, ease: "sine.inOut"}, %(f0)s + 1.4);
  tl.fromTo("#hl1", {opacity: 0, scale: 1.06}, X({opacity: 1, scale: 1, duration: .4, ease: POP}), %(povt)s);
  tl.to("#hl1", {opacity: 0, duration: .25}, %(vyb)s - .55);
  tl.to("#win", {x: %(rx)s, y: %(ry)s, scale: %(rs)s, rotationX: 3, rotationY: 5, rotationZ: 0, duration: 1.0, ease: "power3.inOut"}, %(vyb)s - .5);
  tl.fromTo("#hl2", {opacity: 0, scale: 1.05}, X({opacity: 1, scale: 1, duration: .4, ease: POP}), %(vyb)s + .1);
  tl.to("#win", {x: %(px)s, y: %(py)s, scale: %(ps)s, rotationX: 1, rotationY: 2, duration: %(pd)s, ease: "sine.inOut"}, %(vyb)s + .5);
  tl.fromTo("#ul2", {scaleX: 0}, X({scaleX: 1, duration: .45, ease: "power2.out"}), %(bach)s);
  full(%(f0)s, %(f1)s);
""" % {"ax": TOP[1], "ay": TOP[2], "as": TOP[0], "rx": REF[1], "ry": REF[2], "rs": REF[0],
       "px": REF2[1], "py": REF2[2], "ps": REF2[0], "pd": "%.2f" % (f1 - t_vyb - 0.4),
       "f0": "%.3f" % f0, "f1": "%.3f" % f1, "povt": "%.3f" % t_povt, "vyb": "%.3f" % t_vyb,
       "bach": "%.3f" % t_bach})
g.sfx("whoosh-short", f0); g.sfx("click-soft", t_povt); g.sfx("whoosh-short", t_vyb - 0.5)
g.sfx("click", t_vyb + 0.1); g.sfx("pencil", t_bach); g.sfx("whoosh-short", f1)

# 3 · MEME — «тому слухай уважно» -> ЦИТЬ --------------------------------------
g.meme(F, J, "01", E(u"уважно.", 18.62) + 0.08, dur=1.1, slot="l")

# 4 · BEHIND — «Apify» -------------------------------------------------------------
t_ap, e_ap = S(u"Apify,", 21.81), E(u"Apify,", 21.81)
B.append(u'        <div id="bw2" class="big hid" data-layout-allow-occlusion style="top:410px; font-size:220px">Apify</div>')
g.matte("b2", round(t_ap - 0.6, 3), round(e_ap - t_ap + 1.6, 3))
js(u'  rise("#bw2", %.3f); sink("#bw2", %.3f);' % (t_ap - 0.35, e_ap + 0.55))
g.sfx("whoosh-short", t_ap - 0.35)
BLACKOUT.append((t_ap - 0.03, e_ap + 0.4))

# 5 · ABOVE — glass card: the link can't be opened, the file can ------------------
t_fl1, t_nemozhe, t_fl2, t_ap2 = S(u"файл", 24.14), S(u"не", 27.32), S(u"файл", 28.61), S(u"Apify.", 33.07)
F.append(u'''
        <div id="c1" class="glass gc hid">
          <div><span class="lnk">&#128279; <u>instagram.com/reel/…</u><i class="st"></i></span></div>
          <div class="r2"><span class="tag hid" id="c1t">Apify</span><span class="file hid" id="c1f"><i class="pl"></i>reel.mp4 &#10003;</span></div>
        </div>''')
js(u'''
  rise("#c1", %.3f);
  tl.fromTo("#c1 .st", {scaleX: 0}, X({scaleX: 1, duration: .35, ease: "power2.out"}), %.3f);
  tl.to("#c1 .lnk", {opacity: .55, duration: .3}, %.3f);
  pop("#c1f", %.3f);
  pop("#c1t", %.3f);
  sink("#c1", %.3f);
''' % (t_fl1 - 0.15, t_nemozhe, t_nemozhe + 0.3, t_fl2 - 0.05, t_ap2, E(u"Apify.", 33.07) + 0.35))
g.sfx("pop", t_fl1 - 0.15); g.sfx("click", t_nemozhe); g.sfx("pop", t_fl2 - 0.05); g.sfx("click-soft", t_ap2)

# 6 · ABOVE — glass card 2: the video becomes text --------------------------------
t_tr, t_tekst, t_rozib = S(u"транскрибувати", 35.48), S(u"текст.", 39.30), S(u"розібрати,", 41.40)
F.append(u'''
        <div id="c2" class="glass gc hid">
          <div><span class="file"><i class="pl"></i>reel.mp4</span></div>
          <div class="tx hid" id="c2x"><span id="c2a">«Ти точно вже пробувала так?</span><span id="c2b">Кидаєш Клоду посилання на рілс…»</span></div>
        </div>''')
js(u'''
  rise("#c2", %.3f);
  tl.fromTo("#c2x", {autoAlpha: 0, y: 20}, X({autoAlpha: 1, y: 0, duration: .35, ease: RISE}), %.3f);
  tl.fromTo("#c2a", {clipPath: "inset(0 100%% 0 0)"}, X({clipPath: "inset(0 0%% 0 0)", duration: .7, ease: "steps(28)"}), %.3f);
  tl.fromTo("#c2b", {clipPath: "inset(0 100%% 0 0)"}, X({clipPath: "inset(0 0%% 0 0)", duration: .8, ease: "steps(32)"}), %.3f);
  sink("#c2", %.3f);
''' % (t_tr - 0.1, t_tekst - 0.1, t_tekst, t_tekst + 0.7, t_rozib + 0.1))
g.sfx("pop", t_tr - 0.1); g.sfx("typing", t_tekst)

# 7 · MEME — «за яким принципом він побудований» -> the conspiracy board ----------
g.meme(F, J, "60", E(u"побудований.", 44.22) + 0.08, dur=1.0)

# 8 · FULL — Claude's connectors (rebuilt: only the names she says) ----------------
t_kon, t_vid, t_or, t_wh, t_robyt = (S(u"конектор", 45.96), S(u"відео", 46.54), S(u"OpenRouter,", 48.70),
                                       S(u"Whisper,", 50.16), S(u"саме", 51.12))
g0 = round(t_kon - 0.35, 3)
g1 = round(E(u"робить.", 51.66) + 0.15, 3)
C.append(u"""
        <div id="stage2">
          <div id="win2">
            <div class="cn-h">%(cl)s <b>Конектори</b></div>
            <div class="cn-r" id="rA"><span class="cn-i">A</span><div class="cn-t"><b>Apify</b><span>рілс → файл .mp4</span></div><em class="tg on"><u></u></em></div>
            <div class="cn-r" id="rO"><span class="cn-i">%(or)s</span><div class="cn-t"><b>OpenRouter</b><span id="oDesc" class="hid">відео → текст</span></div><em class="tg" id="tgO"><u></u></em></div>
            <div class="cn-m" id="oModel">модель <span class="chip"><i></i>Whisper</span></div>
          </div>
        </div>""" % {"cl": mark("claude", 46), "or": mark("openrouter", 40)})
EXTRA += u"""
    #stage2 { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; perspective: 2200px; }
    #win2 { position: absolute; left: 0; top: 0; width: 760px; height: 560px; background: #fff; border-radius: 28px;
            padding: 34px 36px; box-shadow: 0 2px 6px rgba(36,25,25,.10), 0 30px 80px rgba(36,25,25,.22);
            transform-origin: 380px 280px; will-change: transform; color: #241919; }
    .cn-h { display: flex; align-items: center; gap: 16px; font-size: 38px; margin-bottom: 26px; color: #7A1424; }
    .cn-h b { color: #241919; }
    .cn-r { display: flex; align-items: center; gap: 22px; padding: 22px 22px; border-radius: 22px; background: #FBF7F7;
            margin-bottom: 16px; }
    .cn-i { width: 70px; height: 70px; border-radius: 18px; background: #fff; border: 2px solid #EFE3E3; flex: none;
            display: flex; align-items: center; justify-content: center; font-size: 38px; font-weight: 700; color: #7A1424; }
    .cn-i .mark path { fill: #7A1424; }
    .cn-t { flex: 1; }
    .cn-t b { display: block; font-size: 36px; }
    .cn-t span { display: block; font-size: 26px; color: #574142; margin-top: 4px; }
    .tg { position: relative; width: 84px; height: 46px; border-radius: 23px; background: #CFC4C4; flex: none; }
    .tg u { position: absolute; left: 5px; top: 5px; width: 36px; height: 36px; border-radius: 50%; background: #fff;
            box-shadow: 0 1px 3px rgba(0,0,0,.25); }
    .tg.on { background: #7A1424; } .tg.on u { left: 43px; }
    .cn-m { display: flex; align-items: center; gap: 16px; padding: 6px 22px 0 114px; font-size: 28px; color: #574142;
            opacity: 0; }
    .cn-m .chip { font-size: 32px; padding: 10px 20px; }
"""
WW, WH = 760, 560


def cam2(px, py, sc, cx=540, cy=800):
    ox, oy = WW / 2.0, WH / 2.0
    return (round(cx - ox - sc * (px - ox), 1), round(cy - oy - sc * (py - oy), 1))


C2W = (1.15,) + cam2(380, 280, 1.15)
C2O = (1.32,) + cam2(380, 380, 1.32)
js(u"""
  gsap.set("#win2", {x: %(wx)s, y: %(wy)s + 200, scale: %(ws)s * .86, rotationX: 24, rotationY: 18, rotationZ: -4});
  tl.to("#win2", {x: %(wx)s, y: %(wy)s, scale: %(ws)s, rotationX: 9, rotationY: 10, rotationZ: -1.5, duration: 1.2, ease: "power3.out"}, %(g0)s + .12);
  tl.fromTo("#oDesc", {autoAlpha: 0, y: 8}, X({autoAlpha: 1, y: 0, duration: .35, ease: RISE}), %(vid)s);
  tl.to("#win2", {x: %(ox)s, y: %(oy)s, scale: %(os)s, rotationX: 3, rotationY: -6, rotationZ: 0, duration: 1.1, ease: "power3.inOut"}, %(or)s - .55);
  tl.to("#tgO", {backgroundColor: "#7A1424", duration: .2}, %(or)s);
  tl.to("#tgO u", {x: 38, duration: .3, ease: "back.out(2)"}, %(or)s);
  tl.fromTo("#oModel", {opacity: 0, y: 14}, X({opacity: 1, y: 0, duration: .4, ease: RISE}), %(wh)s - .05);
  tl.fromTo("#oModel .chip", {scale: .6}, X({scale: 1, duration: .5, ease: POP}), %(wh)s - .05);
  tl.to("#win2", {x: %(wx)s, y: %(wy)s, scale: %(ws)s, rotationX: 8, rotationY: -10, rotationZ: 1, duration: 1.0, ease: "power3.inOut"}, %(rob)s - .3);
  gsap.set("#stage2", {autoAlpha: 0});
  tl.set("#stage", {autoAlpha: 0}, %(g0)s - .05); tl.set("#stage2", {autoAlpha: 1}, %(g0)s - .05);
  full(%(g0)s, %(g1)s);
""" % {"wx": C2W[1], "wy": C2W[2], "ws": C2W[0], "ox": C2O[1], "oy": C2O[2], "os": C2O[0],
       "g0": "%.3f" % g0, "g1": "%.3f" % g1, "vid": "%.3f" % t_vid, "or": "%.3f" % t_or,
       "wh": "%.3f" % t_wh, "rob": "%.3f" % t_robyt})
g.sfx("whoosh-short", g0); g.sfx("whoosh-short", t_or - 0.55); g.sfx("click", t_or)
g.sfx("pop", t_wh - 0.05); g.sfx("whoosh-short", g1)

# 9 · HALF — the pipeline, Excalidraw ------------------------------------------------
k0 = round(S(u"підключити", 54.05) - 0.3, 3)
k1 = round(E(u"тобі.", 65.20) + 0.05, 3)
HALF.append((k0, k1))
t_dvi, t_plat = S(u"дві", 55.39), S(u"платформи,", 56.01)
t_apx, t_orx = S(u"Apify", 58.70), S(u"OpenRouter.", 59.71)
t_tx, t_kl, t_rozk = S(u"текст,", 61.82), S(u"Клод", 62.18), S(u"розкласти", 63.06)
js(u'''
  sketch("p1", "skP"); box("p1", 70, 300, 240, 92, {seed: 3}); label("p1", 190, 360, "посилання", {size: 40});
  draw("p1", %(k)s);
  sketch("p2", "skP"); box("p2", 440, 300, 210, 92, {seed: 5}); draw("p2", %(dvi)s);
  sketch("p3", "skP"); box("p3", 700, 462, 310, 124, {seed: 7}); draw("p3", %(plat)s);
  sketch("a1", "skP"); label("a1", 545, 360, "Apify", {size: 46, color: "#7A1424"});
  arrow("a1", 315, 346, 432, 346, {seed: 9, bend: -.12});
  box("a1", 790, 300, 220, 92, {seed: 11}); label("a1", 900, 360, "файл .mp4", {size: 38});
  arrow("a1", 655, 346, 782, 346, {seed: 13, bend: -.12});
  draw("a1", %(apx)s - .05, .45);
  sketch("o1", "skP"); label("o1", 855, 515, "OpenRouter", {size: 40, color: "#7A1424"});
  label("o1", 855, 563, "Whisper", {size: 40});
  arrow("o1", 900, 398, 878, 455, {seed: 15, bend: .1});
  draw("o1", %(orx)s - .05, .45);
  sketch("t1", "skP"); box("t1", 420, 478, 170, 92, {seed: 17}); label("t1", 505, 538, "текст", {size: 42});
  arrow("t1", 694, 524, 596, 524, {seed: 19, bend: .12});
  draw("t1", %(tx)s - .45, .45);
  sketch("c1", "skP"); box("c1", 70, 478, 200, 92, {seed: 21}); label("c1", 170, 538, "Claude", {size: 42});
  arrow("c1", 414, 524, 276, 524, {seed: 23, bend: .12});
  draw("c1", %(kl)s - .35, .4);
  sketch("r1", "skP"); box("r1", 330, 608, 380, 92, {seed: 25, fill: true}); label("r1", 520, 668, "рілс по кроках", {size: 44, color: "#7A1424"});
  arrow("r1", 170, 574, 322, 648, {seed: 27, bend: .18});
  draw("r1", %(rozk)s - .3, .45);
  ["p1","p2","p3","a1","o1","t1","c1","r1"].forEach(function (n) { erase(n, %(k1)s); });
''' % {"k": "%.3f" % (k0 + 0.6), "dvi": "%.3f" % t_dvi, "plat": "%.3f" % t_plat, "apx": "%.3f" % t_apx,
       "orx": "%.3f" % t_orx, "tx": "%.3f" % t_tx, "kl": "%.3f" % t_kl, "rozk": "%.3f" % t_rozk, "k1": "%.3f" % k1})
g.sfx("whoosh-short", k0); g.sfx("pencil", t_dvi); g.sfx("click-soft", t_apx); g.sfx("click-soft", t_orx)
g.sfx("pencil", t_tx - 0.45); g.sfx("click-soft", t_kl); g.sfx("pop", t_rozk)

# 10 · CTA — the pill in the subtitle band on «підпишись» -----------------------------
t_pidp = S(u"підпишись!", 66.68)
F.append(u'''        <div id="ctp" class="pill hid" style="left:0; right:0; margin:auto; width:max-content; top:1404px;
             font-size:46px; padding:28px 56px">Підпишись</div>''')
js(u'  pop("#ctp", %.3f);' % (t_pidp - 0.1))
g.sfx("pop", t_pidp)
BLACKOUT.append((t_pidp - 0.05, DUR))

# ---------------------------------------------------------------- half screens + their mattes
for i, (a, b) in enumerate(HALF):
    g.matte("half%d" % (i + 1), round(a - 0.1, 3), round(b - a + 1.2, 3))
    js("  half(%.3f, %.3f);" % (a, b))
    PLACE.append((a + 0.4, b + 0.2, "bottom", 850))


def main():
    import shutil
    shutil.copy(os.path.join(ROOT, "app-screenshots", "b1202", "claude-134659.jpg"), os.path.join(HERE, "assets"))
    if "--words" in sys.argv:
        print(" ".join(u"%s/%.2f" % (c["w"], c["s"]) for c in CAPS))
    chunks = g.chunks(CAPS, place=PLACE)
    doc = g.document(title=u"Reel 75 — як повторити чужий рілс", plate="assets/base.mp4",
                     behind="\n".join(B), panel="\n".join(P), front="\n".join(F), cover="\n".join(C),
                     js="\n".join(J), chunks=chunks, blackout=BLACKOUT, extra_css=EXTRA)
    g.write(HERE, doc)
    print("index.html  %d caption chunks, %d sfx cues, %d mattes, %d memes  DUR %.3f" % (len(chunks), len(g.cues), len(g.mattes), len(g.memes), DUR))
    print("full1 %.2f-%.2f  full2 %.2f-%.2f  half %.2f-%.2f  cta %.2f" % (f0, f1, g0, g1, k0, k1, g.cta_start))


main()
