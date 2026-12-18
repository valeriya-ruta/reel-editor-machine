# -*- coding: utf-8 -*-
"""Reel 1218-ruta — «Що ж таке мій застосунок RUTA» (an ad for her app). Raw 20261218_161326.
Rework (her 12-18 review of the 59 s cut: too choppy, the expert setup gone): work/r1218-ruta/recut.py,
110.5 s. Title «що таке RUTA» + the app icon on top; her on camera for the expert setup («коли ти
експерка… вебінари…»), «найкращий аналіз… гарантую» and «Коротше… для експерток» with pills.

Chain: behind «RUTA» (cover frame) -> pill «$130 MRR» -> FULL 1 what RUTA is: wordmark, her home
screen in a phone, a voice chip on «голосових» -> shuffle рілс / карусель / Threads / сторіс ->
meme 43 on «губишся» -> FULL 2 the core: her screen recording braindump -> reel (taps, progress,
ready reel), a checklist гачок / формат / заклик до дії, 8 carousel styles flip + badge «8»,
Threads editor, stories editor pan -> her on camera «додаткові функції» -> FULL 3 competitor
analysis + reel scan (recording), Інсайти weekly recap (recording) -> CTA: gift card «14 днів
безкоштовно», static «пиши в коментарі RUTA».
All app imagery: her CURRENT app, assets/screenshots 57/88-95/99/101 + recordings 144/148/149
(clips sped up to her words by work/r1218-ruta/clips.py). Old blue UI never.

usage: python3 work/r1218-ruta/clips.py; python3 build.py; sh work/b1021/mattes.sh 1218-ruta; python3 tools/sfx.py mix 1218-ruta
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gstyle import G, Words, load_caps, mark  # noqa: E402

NN = "1218-ruta"
DUR = 110.517          # (3316 plate frames - 0.5) / 30
g = G(dur=DUR, reel=NN)

FIX = {u"РЮЛСа,": u"рілса,", u"«Трес»,": u"Threads,"}
CAPS = load_caps(NN, FIX)
W = Words(CAPS)
S, E = W.s, W.e

B, P, F, C, J = [], [], [], [], []
BLACKOUT = []
g.cta_start = S(u"Тому,", 103.92)


def js(s):
    J.append(s)


def f3(x):
    return "%.3f" % x


EXTRA = u'''
    #cover { background: radial-gradient(120% 70% at 50% 18%, #FFFFFF 0%, #FBF3F4 52%, #F2E2E5 100%); overflow: hidden; }
    .blob { position: absolute; border-radius: 50%; filter: blur(90px); opacity: .55; }
    #stage { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; perspective: 2600px;
             -webkit-mask-image: linear-gradient(#000 0, #000 1300px, transparent 1392px);
             mask-image: linear-gradient(#000 0, #000 1300px, transparent 1392px); }
    #win { position: absolute; left: 0; top: 0; width: 1080px; height: 2338px; background: #fff;
           border-radius: 130px; overflow: hidden; border: 24px solid #1b1414;
           box-shadow: 0 2px 6px rgba(36,25,25,.10), 0 50px 120px rgba(90,20,36,.30);
           transform-origin: 540px 1169px; will-change: transform; }
    #win .scr { position: absolute; left: 0; top: 0; width: 1032px; height: 2290px; object-fit: cover; object-position: top; }
    #win .island { position: absolute; left: 0; right: 0; margin: auto; top: 26px; width: 300px; height: 84px;
                   border-radius: 42px; background: #0d0a0a; z-index: 5; }
    #panS { position: absolute; left: 0; top: 120px; width: 1032px; height: 2170px; overflow: hidden; }
    #panS img { position: absolute; left: 0; top: 0; width: 1032px; }
    .ring { position: absolute; width: 170px; height: 170px; margin: -85px 0 0 -85px; border-radius: 50%;
            border: 10px solid #7A1424; opacity: 0; z-index: 6; }
    .ftl { position: absolute; left: 0; right: 0; margin: auto; width: max-content; top: 300px;
           display: flex; align-items: center; gap: 22px; font-size: 66px; font-weight: 700;
           letter-spacing: -0.02em; color: #241919; white-space: nowrap; z-index: 3;
           background: #fff; border-radius: 999px; padding: 16px 40px 16px 16px; font-size: 58px;
           box-shadow: 0 1px 3px rgba(36,25,25,.10), 0 14px 36px rgba(36,25,25,.16); }
    .ftl b { display: inline-flex; align-items: center; justify-content: center; min-width: 76px; height: 76px;
             padding: 0 18px; border-radius: 999px; background: #7A1424; color: #fff; font-size: 38px; font-weight: 700; }
    .sub { position: absolute; left: 0; right: 0; margin: auto; width: max-content; top: 408px; z-index: 3;
           background: rgba(255,255,255,.9); border-radius: 999px; padding: 8px 26px;
           font-size: 40px; font-weight: 500; color: #574142; }
    .tile { width: 84px; height: 84px; border-radius: 24px; background: #7A1424; color: #fff; font-weight: 700;
            font-size: 52px; display: flex; align-items: center; justify-content: center;
            box-shadow: 0 8px 24px rgba(122,20,36,.30); }
    .wcard { position: absolute; background: #fff; border-radius: 40px;
             box-shadow: 0 1px 3px rgba(36,25,25,.10), 0 18px 44px rgba(36,25,25,.20); }
    #mic { left: 0; right: 0; margin: auto; width: max-content; top: 1120px; padding: 26px 46px 26px 26px;
           display: flex; align-items: center; gap: 26px; border-radius: 999px; font-size: 54px; font-weight: 700; color: #241919; }
    #mic .m { width: 104px; height: 104px; border-radius: 50%; background: #7A1424; display: flex;
              align-items: center; justify-content: center; }
    #mic .bars { display: flex; align-items: center; gap: 9px; height: 70px; }
    #mic .bars i { display: block; width: 11px; height: 70px; border-radius: 6px; background: #7A1424; transform-origin: 50% 50%; }
    #chk { left: 0; right: 0; margin: auto; width: 640px; top: 820px; padding: 40px 48px; }
    #chk .r { display: flex; align-items: center; gap: 26px; font-size: 54px; font-weight: 700; color: #241919;
              height: 96px; opacity: .28; }
    #chk .r + .r { border-top: 2px solid #F1E4E5; }
    #chk .c { width: 58px; height: 58px; border-radius: 50%; border: 4px solid #D9C4C6; position: relative; flex: none; }
    #chk .r.on { opacity: 1; }
    #chk .r.on .c { background: #7A1424; border-color: #7A1424; }
    #chk .r.on .c::after { content: ""; position: absolute; left: 17px; top: 7px; width: 13px; height: 26px;
                           border: solid #fff; border-width: 0 6px 6px 0; transform: rotate(45deg); }
    #eight { left: 700px; top: 470px; width: 250px; height: 250px; border-radius: 50%; background: #7A1424;
             color: #fff; display: flex; flex-direction: column; align-items: center; justify-content: center;
             box-shadow: 0 18px 44px rgba(122,20,36,.35); }
    #eight .n { font-size: 130px; font-weight: 700; line-height: .9; }
    #eight .t { font-size: 34px; font-weight: 500; }
    #ttl { position: absolute; left: 0; width: 1080px; top: 120px; display: flex; flex-direction: column;
           align-items: center; gap: 16px; color: #fff; z-index: 4;
           text-shadow: 0 4px 24px rgba(20,12,12,.45), 0 2px 6px rgba(20,12,12,.35); }
    #ttl img { width: 170px; height: 170px; border-radius: 42px; box-shadow: 0 14px 40px rgba(20,12,12,.35); }
    #ttl .k { font-size: 118px; font-weight: 700; line-height: 1; letter-spacing: -0.02em; white-space: nowrap; }
    .pill { left: 0; right: 0; margin: auto; width: max-content; top: 290px; padding: 24px 44px;
            display: flex; align-items: center; gap: 22px; font-size: 60px; font-weight: 700; color: #241919; }
    .pill img { width: 84px; height: 84px; border-radius: 22px; }
    #mrr { left: 0; right: 0; margin: auto; width: max-content; top: 290px; padding: 24px 44px;
           display: flex; align-items: center; gap: 22px; font-size: 64px; font-weight: 700; color: #241919; }
    #mrr .up { width: 64px; height: 64px; border-radius: 50%; background: #E8F5EC; display: flex; align-items: center; justify-content: center; }
    #gift { left: 0; right: 0; margin: auto; width: max-content; top: 290px; padding: 22px 44px 22px 26px;
            display: flex; align-items: center; gap: 22px; font-size: 60px; font-weight: 700; color: #241919; }
    #gift img { width: 96px; height: 96px; }
    .cmt { position: absolute; left: 80px; width: 920px; top: 1010px; border-radius: 36px; overflow: hidden;
           box-shadow: 0 18px 44px rgba(20,12,12,.35); background: #1f2024; }
    .cmt img { display: block; width: 920px; }
    #cta { position: absolute; left: 0; width: 1080px; top: 1180px; text-align: center; color: #fff;
           text-shadow: 0 4px 24px rgba(20,12,12,.45), 0 2px 6px rgba(20,12,12,.35); }
    #cta .a { font-size: 58px; font-weight: 700; }
    #cta .k { font-size: 150px; font-weight: 700; line-height: 1.05; letter-spacing: -0.02em; }
    #cta .b { font-size: 50px; font-weight: 500; }
'''

# 1 · TOP — the title «що таке RUTA» + the app icon (her 12-18 note; the cover frame) -----------
t_130 = S(u"130", 4.92)
F.append(u'        <div id="ttl" class="hid" data-layout-allow-occlusion><img src="assets/ui/ruta-icon.png" alt="">'
         u'<div class="k">що таке RUTA</div></div>')
js(u'  tl.fromTo("#ttl", {autoAlpha: 1, y: 0}, {autoAlpha: 1, y: 0, duration: .01}, 0); sink("#ttl", %s);' % f3(t_130 - 0.3))
g.sfx("whoosh-short", 0.05)

# 2 · ABOVE — «$130 MRR» on her number ----------------------------------------------
F.append(u'''        <div id="mrr" class="wcard hid"><span class="up"><svg width="38" height="38" viewBox="0 0 24 24">
          <path d="M4 16l6-6 4 4 6-7" fill="none" stroke="#1E8E3E" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
          <path d="M15 7h5v5" fill="none" stroke="#1E8E3E" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg></span>
          $130 MRR</div>''')
js(u'  pop("#mrr", %s); out("#mrr", %s);' % (f3(t_130 - 0.05), f3(S(u"Мєжду прочім,", 6.52) + 1.0)))
g.sfx("pop", t_130 - 0.05)

F1_START = S(u"RUTA", 15.26) - 0.25
# 2b · ON CAMERA — the comments under her viral reel on «всі питали в коментарях… А що це таке?» (her 12-18 note)
CM = [("152-comment-what-is-ruta.jpg", u"Що таке рута?", 183), ("153-comment-what-app-is-this.jpg", u"Що це за додаток?", 181),
      ("154-comment-tell-about-app.jpg", u"", 238), ("156-comment-what-does-it-make.jpg", u"", 194)]
for f in [c[0] for c in CM] + ["157-comment-didnt-say-what-app-does.jpg"]:
    shutil.copy(os.path.join(ROOT, "assets", "screenshots", f), os.path.join(HERE, "assets", "ui", f))
cm_t = [S(u"всі", 10.58) - 0.1, S(u"коментарі", 11.1) - 0.15, S(u"під", 11.56) - 0.05, S(u"це що", 12.12) - 0.05]
t_a_shcho = S(u"А що", 13.0)
for i, (f, _, h) in enumerate(CM):
    F.append(u'        <div id="cm%d" class="cmt hid"><img src="assets/ui/%s" alt=""></div>' % (i, f))
    g.sfx("pop", cm_t[i])
F.append(u'        <div id="cm4" class="cmt hid" style="height:213px"><img src="assets/ui/157-comment-didnt-say-what-app-does.jpg" alt=""></div>')
g.sfx("pop", t_a_shcho - 0.05)
js(u'  shuffle(["#cm0", "#cm1", "#cm2", "#cm3"], [%s], %s);' % (", ".join(f3(t) for t in cm_t), f3(t_a_shcho - 0.05)))
js(u'  shuffle(["#cm4"], [%s], %s);' % (f3(t_a_shcho - 0.05), f3(F1_START - 0.15)))

# ---- the cover: one phone for all three full screens --------------------------------
SHOTS = ["57-app-phone-01-home-today.jpg", "99-app-phone-25b-stories-editor-long.jpg", "101-app-phone-27-threads-editor.jpg"]
STYLES = sorted(f for f in os.listdir(os.path.join(ROOT, "assets", "screenshots"))
                if f.split("-")[0] in [str(n) for n in range(88, 96)])
for f in SHOTS + STYLES:
    shutil.copy(os.path.join(ROOT, "assets", "screenshots", f), os.path.join(HERE, "assets", "ui", f))
shutil.copy(os.path.join(ROOT, "assets", "brand", "ruta-icon-512.png"), os.path.join(HERE, "assets", "ui", "ruta-icon.png"))

t_ruta2 = S(u"RUTA", 15.26)
F1 = (t_ruta2 - 0.25, S(u"Коли", 22.49) - 0.1)
F2 = (S(u"Ти розповідаєш", 41.21) + 0.85, S(u"І", 65.21) - 0.3)
F3 = (S(u"Наприклад,", 70.45) - 0.35, S(u"І це", 74.58) - 0.25)
F4 = (S(u"І", 82.06) - 0.3, S(u"Коротше,", 90.07) - 0.3)

# clip / still windows (plate seconds); clips.py made each clip exactly this long
V_VOICE = (F2[0] + 0.25, 10.1)          # 144: dump fills, tap Рілс, progress, ready, editor scroll
V_COMP = (F3[0] + 0.25, 4.0)            # 149: competitor result, reel scan -> «Бери!»
V_INS = (F4[0] + 0.25, 8.0)          # 148: Інсайти -> Твій тиждень -> 4 241 -> Що зайшло -> Наступні 10 постів


def vid(i, src, start, dur):
    return (u'            <video id="%s" class="scr hid" src="assets/ui/%s" data-start="%.3f" data-duration="%.3f" '
            u'data-media-start="0" muted playsinline></video>' % (i, src, start, dur))


styles_html = u"\n".join(u'            <img id="st%d" class="scr hid" src="assets/ui/%s">' % (i, f) for i, f in enumerate(STYLES))
C.append(u"""
        <div class="blob" style="left:-220px; top:-160px; width:760px; height:620px; background:#F3C9D0"></div>
        <div class="blob" style="left:560px; top:1180px; width:720px; height:640px; background:#EBC2CB"></div>
        <div id="stage">
          <div id="win" data-layout-allow-occlusion data-layout-allow-overlap>
            <img id="sHome" class="scr" src="assets/ui/57-app-phone-01-home-today.jpg">
%(vv)s
%(styles)s
            <img id="sThr" class="scr hid" src="assets/ui/101-app-phone-27-threads-editor.jpg">
            <div id="panS" class="hid"><img id="sSto" src="assets/ui/99-app-phone-25b-stories-editor-long.jpg"></div>
%(vc)s
%(vi)s
            <i class="island"></i>
            <i id="ring1" class="ring" style="left:290px; top:1790px"></i>
          </div>
        </div>
        <div id="t0" class="ftl hid"><span class="tile">R</span>RUTA</div>
        <div id="t0s" class="sub hid">застосунок для створення контенту</div>
        <div id="t1" class="ftl hid"><b>1</b>Голос → сценарій рілса</div>
        <div id="t2" class="ftl hid"><b>2</b>Карусель з дизайном</div>
        <div id="t3" class="ftl hid"><b>3</b>Threads</div>
        <div id="t4" class="ftl hid"><b>4</b>Сторіс-сторітелінг</div>
        <div id="t5" class="ftl hid"><b>+</b>Аналіз конкурентів</div>
        <div id="t6" class="ftl hid"><b>+</b>Розбір рілсів</div>
        <div id="t7" class="ftl hid"><b>+</b>Інсайти</div>
        <div id="t7s" class="sub hid">що залетіло і що робити далі</div>
        <div id="mic" class="wcard hid"><span class="m"><svg width="56" height="56" viewBox="0 0 24 24"><path fill="#fff"
          d="M12 14a3 3 0 0 0 3-3V5a3 3 0 0 0-6 0v6a3 3 0 0 0 3 3zm5-3a5 5 0 0 1-10 0H5a7 7 0 0 0 6 6.92V21h2v-3.08A7 7 0 0 0 19 11h-2z"/></svg></span>
          <span class="bars"><i></i><i></i><i></i><i></i><i></i><i></i><i></i></span>голосові</div>
        <div id="chk" class="wcard hid">
          <div class="r" id="ck1"><span class="c"></span>гачок</div>
          <div class="r" id="ck2"><span class="c"></span>формат</div>
          <div class="r" id="ck3"><span class="c"></span>заклик до дії</div>
        </div>
        <div id="eight" class="wcard hid"><span class="n">8</span><span class="t">дизайнів</span></div>""" % dict(
    vv=vid("vVoice", "voice.mp4", V_VOICE[0], V_VOICE[1]), styles=styles_html,
    vc=vid("vComp", "comp.mp4", V_COMP[0], V_COMP[1]), vi=vid("vIns", "ins.mp4", V_INS[0], V_INS[1])))


def cam(px, py, sc, cx=540, cy=1100):
    """phone point (px, py) lands on screen (cx, cy) at scale sc (origin = phone centre 540, 1169)"""
    return dict(x=round(cx - 540 - sc * (px - 540), 1), y=round(cy - 1169 - sc * (py - 1169), 1), scale=sc)


def move(t, c, d=1.0, rx=6, ry=-8, rz=0, ease="back.out(1.2)"):
    js(u'  tl.to("#win", {x: %s, y: %s, scale: %s, rotationX: %s, rotationY: %s, rotationZ: %s, duration: %s, ease: "%s"}, %s);'
       % (c["x"], c["y"], c["scale"], rx, ry, rz, d, ease, f3(t)))


def show(sel, t):
    js(u'  tl.set("%s", {autoAlpha: 1}, %s);' % (sel, f3(t)))


def hide(sel, t):
    js(u'  tl.set("%s", {autoAlpha: 0}, %s);' % (sel, f3(t)))


def title(sel, t0, t1):
    js(u'  rise("%s", %s, 40); sink("%s", %s);' % (sel, f3(t0), sel, f3(t1)))


WIDE = cam(540, 1169, 0.6, cy=1175)           # whole phone, top ≈ 525
js(u'  gsap.set("#win", {x: %(x)s, y: %(y)s + 300, scale: %(scale)s * .88, rotationX: 24, rotationY: -16, rotationZ: 4});' % WIDE)

# FULL 1 — what RUTA is -----------------------------------------------------------
f0, f1 = F1
js(u'  full(%s, %s);' % (f3(f0), f3(f1)))
g.sfx("whoosh-short", f0)
move(f0 + 0.3, WIDE, d=1.3, rx=8, ry=-10, rz=1, ease="power3.out")
js(u'  pop("#t0", %s); sink("#t0", %s);' % (f3(t_ruta2 - 0.05), f3(f1 - 0.1)))
title("#t0s", S(u"застосунок", 17.15), f1 - 0.1)
t_gol = S(u"голосових.", 21.53)
move(t_gol - 1.6, cam(540, 900, 0.64, cy=1060), d=1.4, rx=4, ry=8, rz=0, ease="sine.inOut")
js(u'  pop("#mic", %s); out("#mic", %s);' % (f3(t_gol - 0.15), f3(f1 - 0.1)))
js(u'  tl.fromTo("#mic .bars i", {scaleY: .25}, {scaleY: 1, duration: .18, ease: "sine.inOut", repeat: 9, yoyo: true,'
   u' stagger: {each: .06, from: "center"}, immediateRender: false}, %s);' % f3(t_gol))
g.sfx("pop", t_gol - 0.15)
g.sfx("whoosh-short", f1)

# ON CAMERA — the expert setup: «коли ти експерка… можеш вести вебінари…» -------------------
def pill(i, html, t0, t1, sfx=True):
    F.append(u'        <div id="%s" class="wcard pill hid">%s</div>' % (i, html))
    js(u'  pop("#%s", %s); out("#%s", %s);' % (i, f3(t0), i, f3(t1)))
    if sfx:
        g.sfx("pop", t0)


pill("exp1", u"ти — експерка", S(u"експерка,", 22.89) - 0.05, S(u"Ти можеш", 26.11) - 0.15)
pill("exp2", u"вебінари годинами", S(u"вебінари,", 27.09) - 0.1, S(u"Але", 28.99) - 0.1)

# shuffle — the four formats she names --------------------------------------------
fmts = [(u"рілс", S(u"рілса,", 31.25)), (u"карусель", S(u"карусель,", 31.97)),
        (u"Threads", S(u"Threads,", 32.77)), (u"сторіс", S(u"сторіс,", 33.25))]
for i, (w, t) in enumerate(fmts):
    F.append(u'        <div id="sh%d" class="shuf hid" style="top:300px"><span class="chip"><i></i>%s</span></div>' % (i, w))
    g.sfx("key-mech", t - 0.05)
js(u'  shuffle(["#sh0", "#sh1", "#sh2", "#sh3"], [%s], %s);'
   % (", ".join(f3(t - 0.05) for _, t in fmts), f3(S(u"то", 34.55) + 0.05)))

# MEME — «то ти губишся»: which way? -------------------------------------------------
g.meme(F, J, "43", E(u"ти губишся.", 34.69) + 0.05, dur=1.0)

# ON CAMERA — «Так от, RUTA крутиться навколо голосових»: the voice chip again, in front
t_gol2 = S(u"голосових.", 40.51)
pill("mic2", u'<img src="assets/ui/ruta-icon.png" alt="">голосові → контент', S(u"RUTA", 39.11) - 0.05,
     S(u"Ти розповідаєш", 41.21) + 0.75)

# FULL 2 — the core: voice -> reel / carousel / Threads / stories ------------------------
f0, f1 = F2
js(u'  full(%s, %s);' % (f3(f0), f3(f1)))
g.sfx("whoosh-short", f0)
hide("#sHome", V_VOICE[0]); show("#vVoice", V_VOICE[0])
title("#t1", f0 + 0.3, S(u"Або", 52.03) - 0.35)
# dump fills (zoomed on the text), tap Рілс, progress, ready card, editor scroll
move(f0 + 0.4, cam(540, 700, 0.7, cy=1000), d=1.2, rx=6, ry=-8, ease="power3.out")
t_tap = V_VOICE[0] + 2.8 + 1.35              # the Рілс tile tap in the recording
move(t_tap - 1.3, cam(540, 1880, 0.72, cy=1110), d=1.0, rx=4, ry=6)
js(u'  tl.fromTo("#ring1", {autoAlpha: .9, scale: .35}, {autoAlpha: 0, scale: 1.25, duration: .55, ease: "power2.out", immediateRender: false}, %s);' % f3(t_tap))
g.sfx("click-soft", t_tap)
move(V_VOICE[0] + 2.8 + 3.0, WIDE, d=1.0, rx=6, ry=-6)
t_g, t_f, t_z = S(u"гачком,", 50.07), S(u"з форматом,", 50.75), S(u"з закликом", 51.35)
js(u'  pop("#chk", %s); out("#chk", %s);' % (f3(t_g - 0.35), f3(S(u"Або", 52.03) - 0.2)))
for i, t in enumerate((t_g, t_f, t_z)):
    js(u'  tl.set("#ck%d", {attr: {class: "r on"}}, %s); tl.fromTo("#ck%d .c", {scale: .6}, {scale: 1, duration: .35, ease: POP, immediateRender: false}, %s);'
       % (i + 1, f3(t + 0.05), i + 1, f3(t + 0.05)))
    g.sfx("key-mech", t + 0.05)
g.sfx("pop", t_g - 0.35)
# carousel: the same cover slide through all 8 of her styles
t_car = S(u"Або", 52.03)
title("#t2", t_car - 0.1, S(u"Або", 58.51) - 0.35)
hide("#vVoice", t_car + 0.2)
t_flip0, step = t_car + 0.2, 0.6
for i in range(len(STYLES)):
    show("#st%d" % i, t_flip0 + i * step)
    if i:
        hide("#st%d" % (i - 1), t_flip0 + i * step + 0.02)
    g.sfx("key-mech", t_flip0 + i * step, db=-4)
move(t_car - 0.2, cam(540, 1000, 0.64, cy=1080), d=1.1, rx=4, ry=10, rz=-1)
t_8 = S(u"вісім", 55.31)
js(u'  pop("#eight", %s); out("#eight", %s);' % (f3(t_8 - 0.05), f3(S(u"Або", 58.51) - 0.2)))
g.sfx("pop", t_8 - 0.05)
# Threads
t_thr = S(u"Або", 58.51)
title("#t3", t_thr - 0.1, S(u"або", 60.99) - 0.3)
show("#sThr", t_thr + 0.1); hide("#st%d" % (len(STYLES) - 1), t_thr + 0.12)
move(t_thr - 0.1, cam(540, 760, 0.7, cy=1020), d=1.1, rx=6, ry=-10, rz=1)
g.sfx("whoosh-short", t_thr - 0.1, db=-6)
# stories: a slow pan down the long stories editor
t_sto = S(u"або", 60.99)
title("#t4", t_sto - 0.05, f1 - 0.1)
show("#panS", t_sto + 0.2); hide("#sThr", t_sto + 0.22)
js(u'  tl.fromTo("#sSto", {y: 0}, {y: -2600, duration: %s, ease: "sine.inOut", immediateRender: false}, %s);' % (f3(f1 - t_sto - 0.2), f3(t_sto + 0.3)))
move(t_sto - 0.1, cam(540, 1100, 0.64, cy=1100), d=1.1, rx=4, ry=8, rz=0)
g.sfx("whoosh-short", t_sto - 0.05, db=-6)
g.sfx("whoosh-short", f1)

# FULL 3 — competitor + reel analysis -------------------------------------------------------------
f0, f1 = F3
js(u'  full(%s, %s);' % (f3(f0), f3(f1)))
g.sfx("whoosh-short", f0)
hide("#panS", f0); show("#vComp", V_COMP[0])
js(u'  tl.set("#win", {x: %(x)s, y: %(y)s + 220, scale: %(scale)s, rotationX: 14, rotationY: 12, rotationZ: -2}, %(t)s);' % dict(WIDE, t=f3(f0)))
move(f0 + 0.15, cam(540, 900, 0.66, cy=1050), d=1.2, rx=6, ry=-8, ease="power3.out")
t_k = S(u"аналіз", 71.27)
title("#t5", t_k - 0.3, S(u"аналіз", 72.88) - 0.3)
t_rs = S(u"аналіз", 72.88)
title("#t6", t_rs - 0.2, f1 - 0.1)
move(V_COMP[0] + 2.25 + 0.6, cam(540, 1150, 0.8, cy=1040), d=1.0, rx=4, ry=6)    # «Бери!»
g.sfx("click-soft", V_COMP[0] + 2.25)
g.sfx("whoosh-short", f1)

# ON CAMERA — «І це найкращий аналіз конкурентів… Ну, я гарантую.»
pill("best", u"найкращий аналіз конкурентів", S(u"найкращий", 74.78) - 0.05, S(u"Ну,", 80.92) - 0.1)
pill("gar", u"✓ гарантую", S(u"гарантую.", 81.26) - 0.05, F4[0] + 0.1)

# FULL 4 — Інсайти -----------------------------------------------------------------------------
f0, f1 = F4
js(u'  full(%s, %s);' % (f3(f0), f3(f1)))
g.sfx("whoosh-short", f0)
hide("#vComp", f0); show("#vIns", V_INS[0])
js(u'  tl.set("#win", {x: %(x)s, y: %(y)s + 220, scale: %(scale)s, rotationX: 14, rotationY: -12, rotationZ: 2}, %(t)s);' % dict(WIDE, t=f3(f0)))
move(f0 + 0.15, WIDE, d=1.1, rx=6, ry=-6, ease="power3.out")
title("#t7", V_INS[0] - 0.05, f1 - 0.1)
title("#t7s", S(u"а", 87.54) - 0.1, f1 - 0.1)
move(S(u"цифри,", 86.68) - 0.6, cam(540, 900, 0.7, cy=1050), d=1.0, rx=4, ry=8)
g.sfx("whoosh-short", f1)

# ON CAMERA — «Коротше, RUTA — найкраще рішення для експерток…»
pill("forx", u'<img src="assets/ui/ruta-icon.png" alt="">рішення для експерток', S(u"експерток,", 92.77) - 0.05,
     S(u"Тому", 97.03) - 0.1)

# CTA — the gift, then the static comment ask ------------------------------------------
t_dar = S(u"дарую", 105.86)
F.append(u'        <div id="gift" class="wcard hid"><img src="assets/emoji/wrapped-gift.png" alt="">14 днів безкоштовно</div>')
js(u'  pop("#gift", %s);' % f3(t_dar - 0.05))
g.sfx("pop", t_dar - 0.05)
t_pys = S(u"Просто", 107.62)
F.append(u'        <div id="cta" class="hid"><div class="a">пиши в коментарі</div><div class="k">RUTA</div>'
         u'<div class="b">і отримай посилання</div></div>')
js(u'  tl.set("#cta", {autoAlpha: 1}, %s);' % f3(t_pys - 0.05))
BLACKOUT.append((t_pys - 0.1, DUR))
g.sfx("kaching", S(u"RUTA", 108.54), db=-4)


def main():
    chunks = g.chunks(CAPS)
    doc = g.document(title=u"Reel 1218 — що таке RUTA", plate="assets/base.mp4",
                     behind="\n".join(B), panel="\n".join(P), front="\n".join(F), cover="\n".join(C),
                     js="\n".join(J), chunks=chunks, blackout=BLACKOUT, extra_css=EXTRA)
    g.write(HERE, doc)
    print("index.html  %d caption chunks, %d sfx cues, %d mattes" % (len(chunks), len(g.cues), len(g.mattes)))


main()
