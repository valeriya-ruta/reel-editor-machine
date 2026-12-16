# -*- coding: utf-8 -*-
"""Reel 90 — «10 ефектів Claude-монтажу за 30 секунд». Batch 1215 (raw 20261215_131409).

Rebuilt 12-16 (the first build's sources were never committed). Her notes on the
first render: the split screen must be OUR half screen (white panel on top, her
pushed down: STYLE §00.3.3, CHECKLIST #9), and no old app screenshots (CHECKLIST #1):
the RUTA app is shown only from her 12-16 Drive screenshots (assets/screenshots 43, 52).

List format exactly as reel 74 (work/b1215/LIST-FORMAT.md): title + all 10 empty
numbers from frame 0, each effect name types in on the frame she says it, and each
effect is then performed ON her footage while she describes it. See PLAN.md.

usage: python3 build.py   (then: python3 tools/sfx.py mix 90, sh work/b1021/mattes.sh 90)
"""
import io
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gstyle import G, esc  # noqa: E402

NN = "90"
DUR = 37.883           # (1137 plate frames - 0.5) / 30
g = G(dur=DUR, reel=NN)
CTA = 36.47            # «І обов'язково підпишись!»
g.cta_start = CTA

# the 10 effects, her script's spelling, on the plate time she names each one
ITEMS = [
    (u"Хромакей", 0.00), (u"Спліт-скрін", 3.23), (u"Стоп-кадр", 6.50), (u"Близнюки", 9.69),
    (u"Стіна з картинок", 13.00), (u"Орбіта", 16.70), (u"Зум", 19.73), (u"Мокап", 22.90),
    (u"Текст за спиною", 26.60), (u"Скріншот як у SaaS-рекламі", 30.93),
]
T = {w: t for w, t in ITEMS}

# ---------------------------------------------------------------- captions
# whisper timing (work/r90/captions.json), what she SAID, spelled right
FIX = {u"Кадру": u"Кадр", u"заповнити": u"заповнюється", u"різка": u"різке",
       u"набреження": u"наближення", u"Тех": u"Текст", u"тех": u"текст", u"свій": u"стоїть",
       u"нехилом.": u"нахилом.", u"Я": u"І", u"Бояська,": u"обов'язково", u"о підпишись!": u"підпишись!"}
RAW = json.load(io.open(os.path.join(ROOT, "work", "r90", "captions.json"), encoding="utf-8"))["words"]
CAPS = []
for x in RAW:
    w = FIX.get(x["w"], x["w"])
    if w == u"3D":
        continue                                  # «3D-нахилом.» is one caption
    if w == u"нахилом.":
        w = u"3D-нахилом."
    CAPS.append({"w": w, "s": round(x["s"], 3), "e": round(x["e"], 3)})
for c in CAPS:
    if c["w"] == u"Мокап":
        c["s"] = 22.90
    if c["w"] == u"3D-нахилом.":
        c["s"] = 35.55
# the effect names are typed into the list on her word: blacked out as captions
# (STYLE §2b.1, as reel 74); her descriptions show word by word.
BLACKOUT = [(0.0, 0.62), (3.23, 4.20), (6.50, 7.40), (9.69, 10.70), (13.00, 14.09),
            (16.70, 17.31), (19.73, 20.40), (22.90, 23.47), (26.60, 27.60), (30.93, 33.00),
            (37.15, DUR)]

F, B, P, J = [], [], [], []   # front, behind, panel, js


def js(s):
    J.append(s)


EXTRA = u"""
    #root { background: #646562; }   /* the 220 px the push uncovers, under IG's top bar */
    #shade { position: absolute; left: 0; top: 0; width: 1080px; height: 1080px;
             background: linear-gradient(to bottom, rgba(12,10,10,.58) 0, rgba(12,10,10,.46) 440px,
                                         rgba(12,10,10,.20) 820px, rgba(12,10,10,0) 1080px); }
    .ls { color: #fff; text-shadow: 0 2px 4px rgba(0,0,0,.55), 0 0 18px rgba(0,0,0,.35); }
    #ttl { position: absolute; left: 0; width: 1080px; top: 284px; text-align: center;
           font-size: 78px; font-weight: 700; letter-spacing: -0.025em; line-height: 1; }  /* two lines: one line needs 1190 px */
    #sub { position: absolute; left: 0; width: 1080px; top: 452px; text-align: center;
           font-size: 33px; font-weight: 400; }
    #sub b { font-weight: 700; }
    .col { position: absolute; top: 518px; }
    .it { position: relative; height: 34px; line-height: 34px; font-size: 27px; white-space: nowrap;
          display: flex; }
    .it .n { width: 44px; text-align: right; font-weight: 700; flex: none; }
    .it .tx { position: relative; margin-left: 9px; font-weight: 500; }
    .it .hl { position: absolute; left: -9px; right: -9px; top: 1px; bottom: 1px; border-radius: 999px;
              background: #7A1424; opacity: 0; box-shadow: 0 4px 14px rgba(122,20,36,.35); }
    .it .tx s { text-decoration: none; position: relative; }

    /* 1 chroma key: the room is cut away (transparency grid), then a new background */
    .bgfill { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
    #ck1 { background-color: #fff;
           background-image: repeating-conic-gradient(#D9D9D9 0 25%, #FFFFFF 0 50%);
           background-size: 96px 96px; }
    #ck2 { background: radial-gradient(circle at 30% 22%, #C2475A 0, rgba(194,71,90,0) 520px),
                       radial-gradient(circle at 78% 70%, #E7A3AC 0, rgba(231,163,172,0) 560px),
                       linear-gradient(160deg, #7A1424 0%, #3B0A12 100%); }
    /* 2 split screen: the panel's content */
    #pshot { position: absolute; left: 150px; top: 728px; width: 780px; border-radius: 22px;
             box-shadow: 0 1px 3px rgba(36,25,25,.14), 0 14px 40px rgba(36,25,25,.18);
             border: 2px solid #EFE3E3; }
    /* 3 freeze frame */
    #frz { filter: saturate(.55) contrast(1.06); }
    #flash { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; background: #fff; }
    /* 5 wall of pictures */
    .tile { position: absolute; width: 270px; height: 384px; border: 5px solid #fff; border-radius: 22px;
            overflow: hidden; box-shadow: 0 6px 18px rgba(20,12,12,.28); }
    .tile img { width: 100%; height: 100%; object-fit: cover; display: block; }
    /* 6 orbit */
    .orb { position: absolute; left: 0; top: 0; width: 120px; height: 120px; margin: -60px 0 0 -60px;
           border-radius: 50%; background: #fff; display: flex; align-items: center; justify-content: center;
           box-shadow: 0 2px 6px rgba(20,12,12,.20), 0 12px 30px rgba(20,12,12,.26); }
    .orb img { max-width: 74px; max-height: 74px; display: block; }
    /* 8 mockup: the phone bezel rides the plate's transform (class matte) */
    #bez { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; border-radius: 130px;
           border: 30px solid #161213; box-shadow: 0 0 0 4px #3a3334, 0 40px 120px rgba(0,0,0,.45); }
    #bez i { position: absolute; left: 400px; top: 40px; width: 220px; height: 64px; border-radius: 32px;
             background: #161213; display: block; }
    /* 9 text behind me */
    #bigtx { top: 722px; font-size: 230px; }
    /* 10 SaaS-ad screenshot */
    #sscrim { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px;
              background: rgba(14,10,10,.55); -webkit-backdrop-filter: blur(14px); backdrop-filter: blur(14px); }
    #win { position: absolute; left: 90px; top: 760px; width: 900px; height: 562px; border-radius: 22px;
           overflow: hidden; background: #fff;
           box-shadow: 0 2px 6px rgba(0,0,0,.25), 0 40px 90px rgba(0,0,0,.45); }
    #win > img { width: 900px; height: 562px; display: block; }
    #spot { position: absolute; left: 6px; top: 36px; width: 136px; height: 28px; border-radius: 9px;
            box-shadow: 0 0 0 3000px rgba(12,9,9,.58); }
    #btnfx { position: absolute; left: 7px; top: 37px; width: 134px; height: 26px; border-radius: 8px;
             background: #fff; }
    #ring { position: absolute; left: 66px; top: 42px; width: 16px; height: 16px; border-radius: 50%;
            border: 2px solid #fff; }
    #cur { position: absolute; left: 0; top: 0; width: 15px; height: 22px; }
"""

# ---------------------------------------------------------------- the list (frame 0)
F.append(u'        <div id="shade"></div>')
LIST = []
LIST.append(u'        <div id="ttl" class="ls">10 ЕФЕКТІВ<br>CLAUDE-МОНТАЖУ</div>')
LIST.append(u'        <div id="sub" class="ls">за <b>30 секунд</b></div>')
COLS = [(0, 5, 150), (5, 10, 560)]
for a, b, x in COLS:
    rows = []
    for i in range(a, b):
        w = ITEMS[i][0]
        chars = u"".join(u'<s class="hid">%s</s>' % esc(ch) for ch in w)
        rows.append(u'<div class="it"><span class="n">%d.</span><span class="tx" id="tx%d"><i class="hl" id="hl%d"></i>%s</span></div>'
                    % (i + 1, i, i, chars))
    LIST.append(u'        <div class="col ls" style="left:%dpx">\n          %s\n        </div>' % (x, u"\n          ".join(rows)))

for i, (w, t) in enumerate(ITEMS):
    t0 = max(0.0, t + 0.05) if i else 0.0
    js(u'  (function () { var c = document.querySelectorAll("#tx%d s");'
       u' for (var k = 0; k < c.length; k++) tl.set(c[k], {autoAlpha: 1}, %.3f + k * .022); })();' % (i, t0))
    js(u'  tl.fromTo("#hl%d", {opacity: 0, scale: .7}, X({opacity: 1, scale: 1, duration: .22, ease: POP}), %.3f);'
       u' tl.to("#hl%d", {opacity: 0, duration: .3}, %.3f);' % (i, t0, i, t0 + 0.75))
    if i:
        g.sfx("key-mech", t0, db=-3)

# ---------------------------------------------------------------- the plate's framing
# Her plate sits 220 px lower for the whole reel (reel 74's layout: list above her head).
# tools/cut.py bakes a hard 100% <-> 110% step at every clip; her 12-16 rule wants those
# smooth (CHECKLIST #11), so each step is counter-scaled on the cut frame and eased out
# with the tiniest settle. The slow 4.5 % push of the kit is folded into the same track.
CLIPS = [(0.00, "in"), (3.23, "base"), (6.50, "in"), (9.50, "base"), (13.00, "in"), (16.70, "base"),
         (17.33, "in"), (19.73, "base"), (22.90, "in"), (26.60, "base"), (30.93, "in"), (34.27, "base"),
         (36.47, "in")]
MOCK = (22.86, 26.50)          # 8: the plate is inside a phone, its own scale


def slow(t):
    return 1 + 0.045 * t / DUR


js(u'  gsap.set(PUSH, {transformOrigin: "540px 960px", y: 220, scale: 1});')
SEG = []
for k, (t, mode) in enumerate(CLIPS):
    end = CLIPS[k + 1][0] if k + 1 < len(CLIPS) else DUR
    if t < MOCK[0] < end:
        end = MOCK[0]
    if k == 0:
        SEG.append(("lin", 0.0, end, slow(0), slow(end)))
        continue
    if MOCK[0] <= t < MOCK[1]:
        continue
    ratio = 1 / 1.10 if mode == "in" else 1.10
    if t == 26.60:
        # out of the phone: the mockup's own exit eases the plate back
        SEG.append(("lin", MOCK[1] + 0.7, end, slow(MOCK[1] + 0.7), slow(end)))
        continue
    SEG.append(("ease", t, t + 0.7, slow(t) * ratio, slow(t + 0.7)))
    SEG.append(("lin", t + 0.7, end, slow(t + 0.7), slow(end)))
# 7 «Зум»: one hard punch-in on her face on «різке» (an accent: allowed hard), smooth out
ZIN, ZOUT = 20.45, 22.00
out_seg = []
for s in SEG:
    if s[0] == "lin" and s[1] < ZIN < s[2]:
        out_seg.append(("lin", s[1], ZIN, s[3], slow(ZIN)))
        out_seg.append(("hard", ZIN, ZIN + 0.12, slow(ZIN), slow(ZIN) * 1.38))
        out_seg.append(("lin", ZIN + 0.12, ZOUT, slow(ZIN) * 1.38, slow(ZOUT) * 1.40))
        out_seg.append(("ease", ZOUT, ZOUT + 0.6, slow(ZOUT) * 1.40, slow(ZOUT + 0.6)))
        out_seg.append(("lin", ZOUT + 0.6, s[2], slow(ZOUT + 0.6), s[4]))
    else:
        out_seg.append(s)
for kind, a, b, s0, s1 in out_seg:
    if b <= a:
        continue
    ease = {"lin": '"none"', "ease": '"back.out(1.2)"', "hard": '"power3.out"'}[kind]
    js(u'  tl.fromTo(PUSH, {scale: %.4f}, X({scale: %.4f, duration: %.3f, ease: %s}), %.3f);' % (s0, s1, b - a, ease, a))

# ---------------------------------------------------------------- 1 Хромакей (0.00-3.10)
g.matte("ck", 0.0, 3.20)
B.append(u'        <div id="ck1" class="bgfill hid"></div>')
B.append(u'        <div id="ck2" class="bgfill hid"></div>')
js(u'  tl.fromTo("#ck1", {autoAlpha: 0}, X({autoAlpha: 1, duration: .25}), 0.65);')      # «вирізаю фон»
js(u'  tl.fromTo("#ck2", {autoAlpha: 0, scale: 1.08}, X({autoAlpha: 1, scale: 1, duration: .45, ease: RISE}), 2.61);')  # «інший фон»
js(u'  tl.set(["#ck1", "#ck2"], {autoAlpha: 0}, 3.20);')
g.sfx("whoosh-short", 0.65, db=-6); g.sfx("sparkle", 2.61, db=-4)

# ---------------------------------------------------------------- 2 Спліт-скрін (3.23-6.26): OUR half screen
# STYLE §00.3.3: the white panel comes down to y 1240 while her video goes down 330 px
# (on top of the reel's 220 px). On the panel: her current app (12-16 screenshot 52, План).
P.append(u'        <img id="pshot" src="assets/shots/plan.jpg">')
H0, H1 = 3.23, 5.62
js(u'''  tl.fromTo("#panel", {yPercent: -101}, X({yPercent: 0, duration: .85, ease: SLIDE}), %(a).3f);
  tl.fromTo(PUSH, {y: 220}, X({y: 550, duration: .85, ease: SLIDE}), %(a).3f);
  tl.to("#panel", {yPercent: -101, duration: .85, ease: SLIDE}, %(b).3f);
  tl.to(PUSH, {y: 220, duration: .85, ease: SLIDE}, %(b).3f);
  tl.fromTo("#pshot", {autoAlpha: 0, y: 40}, X({autoAlpha: 1, y: 0, duration: .7, ease: RISE}), %(a).3f + .45);
  // the list turns ink over the white panel (as captions do), back to white after
  tl.to(".ls", {color: "#241919", textShadow: "0 0 0 rgba(0,0,0,0)", duration: .3}, %(a).3f + .3);
  tl.to("#shade", {autoAlpha: 0, duration: .3}, %(a).3f + .3);
  tl.to(".ls", {color: "#ffffff", textShadow: "0 2px 4px rgba(0,0,0,.55), 0 0 18px rgba(0,0,0,.35)", duration: .3}, %(b).3f + .3);
  tl.to("#shade", {autoAlpha: 1, duration: .3}, %(b).3f + .3);''' % {"a": H0, "b": H1})
g.sfx("whoosh", H0, db=-5); g.sfx("whoosh-short", H1, db=-7)

# ---------------------------------------------------------------- 3 Стоп-кадр (6.50-9.49)
# the frame freezes on the accent word («акцентному» 8.53) while her voice runs on
FZ0, FZ1 = 8.533, 9.40
g.mattes.append(u'      <img id="frz" class="plate matte hid" src="assets/freeze.jpg">')
F.append(u'        <div id="flash" class="hid"></div>')
js(u'''  tl.set("#frz", {autoAlpha: 1}, %(a).3f); tl.set("#frz", {autoAlpha: 0}, %(b).3f);
  tl.fromTo("#flash", {autoAlpha: .75}, X({autoAlpha: 0, duration: .3, ease: "power2.out"}), %(a).3f);''' % {"a": FZ0, "b": FZ1})
g.sfx("click", FZ0, db=-2)

# ---------------------------------------------------------------- 4 Близнюки (9.69-12.83)
# two more copies of her (her matte, twice) step out from behind her
g.matte("tw", 9.60, 3.30)
TWV = (u'      <video id="%s" class="plate matte" src="assets/mattes/tw.webm"\n'
       u'             data-start="9.600" data-duration="3.300" data-media-start="0"\n'
       u'             muted playsinline style="filter: brightness(.9)"></video>')
g.mattes.insert(len(g.mattes) - 1, TWV % "twl")
g.mattes.insert(len(g.mattes) - 1, TWV % "twr")
js(u'''  tl.fromTo("#twl", {x: 0, autoAlpha: 0}, X({x: -330, autoAlpha: 1, duration: .55, ease: "back.out(1.2)"}), 9.69);
  tl.fromTo("#twr", {x: 0, autoAlpha: 0}, X({x: 330, autoAlpha: 1, duration: .55, ease: "back.out(1.2)"}), 9.80);
  tl.to(["#twl", "#twr"], {x: 0, autoAlpha: 0, duration: .35, ease: "power2.in"}, 12.55);''')
g.sfx("whoosh-short", 9.69, db=-5)

# ---------------------------------------------------------------- 5 Стіна з картинок (13.00-16.55)
# her own reels covers and current app screens fill a grid behind her on «швидко заповнюється»
g.matte("wl", 13.00, 3.60)
B.append(u'        <div id="wallbg" class="bgfill hid" style="background:#2a2223"></div>')
order = [5, 14, 2, 11, 17, 8, 0, 19, 6, 13, 3, 16, 9, 1, 18, 7, 12, 4, 15, 10]
for k in range(20):
    x, y = (k % 4) * 270, (k // 4) * 384
    B.append(u'        <div id="wt%d" class="tile hid" style="left:%dpx;top:%dpx"><img src="assets/wall/w%02d.jpg"></div>' % (k, x, y, k))
js(u'  tl.fromTo("#wallbg", {autoAlpha: 0}, X({autoAlpha: 1, duration: .3}), 14.11);')
for n, k in enumerate(order):
    t = 14.15 + n * 0.075
    js(u'  tl.fromTo("#wt%d", {autoAlpha: 0, scale: .6}, X({autoAlpha: 1, scale: 1, duration: .32, ease: POP}), %.3f);' % (k, t))
    if n % 4 == 0:
        g.sfx("pop", t, db=-9)
js(u'  tl.to(["#wallbg", ".tile"], {autoAlpha: 0, duration: .25}, 16.50);')

# ---------------------------------------------------------------- 6 Орбіта (16.70-19.58)
# logos circle her head: behind her on the far side (under her matte), in front on the near side
g.matte("ob", 16.70, 2.95)
LOGOS = ["claude", "chatgpt", "notion", "gemini", "canva", "figma"]
CX, CY, RX, RY = 540, 1150, 420, 120
O0, O1 = 16.75, 19.55
STEPS = 36
for i, name in enumerate(LOGOS):
    for layer, lst in (("b", B), ("f", F)):
        lst.append(u'        <div id="o%s%d" class="orb hid"><img src="assets/logos/%s.png"></div>' % (layer, i, name))
    ph = 2 * math.pi * i / len(LOGOS)
    kb, kf = [], []
    for s in range(STEPS + 1):
        a = ph + 2 * math.pi * 0.9 * s / STEPS
        x, y = CX + RX * math.cos(a), CY + RY * math.sin(a)
        sc = 0.82 + 0.22 * math.sin(a)
        front = math.sin(a) >= 0
        kb.append(u'{x: %.1f, y: %.1f, scale: %.3f, opacity: %d}' % (x, y, sc, 0 if front else 1))
        kf.append(u'{x: %.1f, y: %.1f, scale: %.3f, opacity: %d}' % (x, y, sc, 1 if front else 0))
    d = (O1 - O0) / STEPS
    for layer, kk in (("b", kb), ("f", kf)):
        js(u'  tl.set("#o%s%d", {visibility: "visible"}, %.3f); tl.to("#o%s%d", X({keyframes: [%s].map(function (k) { k.duration = %.4f; k.ease = "none"; return k; })}), %.3f);'
           % (layer, i, O0, layer, i, u", ".join(kk), d, O0))
        js(u'  tl.set("#o%s%d", {autoAlpha: 0}, %.3f);' % (layer, i, O1 + 0.02))
g.sfx("whoosh", O0, db=-6)

# ---------------------------------------------------------------- 7 Зум: the scale track above (20.45 hard in, 22.00 smooth out)
g.sfx("whoosh-short", ZIN, db=-4)

# ---------------------------------------------------------------- 8 Мокап (22.90-26.46)
# her video shrinks into a phone that drives up into the frame
F.append(u'        <div id="bez" class="matte hid"><i></i></div>')
M0, M1 = MOCK
js(u'''  tl.to("#root", {backgroundColor: "#3a3132", duration: .01}, %(a).3f);
  tl.set("#vid", {clipPath: "inset(0px round 130px)"}, %(a).3f);
  tl.set("#bez", {autoAlpha: 1}, %(a).3f);
  tl.fromTo(PUSH, {scale: .45, y: 1500, rotation: -6}, X({scale: .45, y: 150, rotation: 0, duration: .75, ease: "back.out(1.1)"}), %(a).3f);
  tl.fromTo(PUSH, {scale: .45}, X({scale: .47, duration: %(hold).3f, ease: "none"}), %(a).3f + .75);
  tl.to(PUSH, {scale: %(s1).4f, y: 220, duration: .7, ease: SLIDE}, %(b).3f);
  tl.to("#bez", {autoAlpha: 0, duration: .25}, %(b).3f + .45);
  tl.set("#vid", {clipPath: "none"}, %(b).3f + .7);
  tl.to("#root", {backgroundColor: "#646562", duration: .01}, %(b).3f + .7);''' % {
    "a": M0, "b": M1, "hold": M1 - M0 - 0.75, "s1": slow(M1 + 0.7)})
g.sfx("whoosh", M0, db=-5); g.sfx("whoosh-short", M1, db=-7)

# ---------------------------------------------------------------- 9 Текст за спиною (26.60-30.73)
g.matte("tx", 26.60, 4.20)
B.append(u'        <div id="bigtx" class="big hid">ТЕКСТ</div>')
js(u'  rise("#bigtx", 26.62, 80); tl.to("#bigtx", {autoAlpha: 0, duration: .3}, 30.55);')
g.sfx("whoosh-short", 26.62, db=-6)

# ---------------------------------------------------------------- 10 Скріншот як у SaaS-рекламі (30.93-36.25)
# her current app (12-16 laptop screenshot 43, Головна) slides in tilted in 3D; the camera
# glides into «+ Створити», the rest darkens, a cursor clicks it; out to the tilt again.
CURSOR = (u'<svg id="cur" viewBox="0 0 15 22"><path d="M1 1 L1 17 L5 13 L8 20 L11 19 L8 12 L14 12 Z" '
          u'fill="#1E1E1E" stroke="#fff" stroke-width="1.4" stroke-linejoin="round"/></svg>')
F.append(u'        <div id="sscrim" class="hid"></div>')
F.append(u'''        <div id="win" class="hid"><img src="assets/shots/home.jpg">
          <div id="btnfx" class="hid"></div><div id="spot" class="hid"></div><div id="ring" class="hid"></div>%s
        </div>''' % CURSOR)
js(u'''  gsap.set("#win", {transformPerspective: 1600, transformOrigin: "74px 50px"});
  tl.fromTo("#sscrim", {autoAlpha: 0}, X({autoAlpha: 1, duration: .4}), 30.93);
  tl.fromTo("#win", {autoAlpha: 0, y: 700, rotationX: 28, rotationY: -22, rotationZ: 4, scale: .9},
            X({autoAlpha: 1, y: 0, rotationX: 10, rotationY: -12, rotationZ: 0, scale: .86, duration: .9, ease: "power3.out"}), 30.95);
  tl.to("#win", {rotationX: 6, rotationY: -7, scale: .88, duration: 1.2, ease: "sine.inOut"}, 31.85);
  // «скріншот інтерфейсу»: the camera glides into the button
  tl.to("#win", {x: 376, y: 230, scale: 2.6, rotationX: 0, rotationY: 0, duration: 1.0, ease: "power3.inOut"}, 33.05);
  tl.fromTo("#spot", {autoAlpha: 0}, X({autoAlpha: 1, duration: .45}), 33.75);
  tl.fromTo("#cur", {autoAlpha: 0, x: 230, y: 150}, X({autoAlpha: 1, x: 230, y: 150, duration: .2}), 33.9);
  tl.to("#cur", {x: 84, y: 48, duration: .6, ease: "power2.inOut"}, 34.0);
  tl.to("#cur", {scale: .82, duration: .08, yoyo: true, repeat: 1}, 34.68);
  tl.fromTo("#btnfx", {autoAlpha: 0}, X({autoAlpha: .35, duration: .08, yoyo: true, repeat: 1}), 34.68);
  tl.fromTo("#ring", {autoAlpha: .9, scale: .4}, X({autoAlpha: 0, scale: 3.2, duration: .45, ease: "power2.out"}), 34.70);
  // «з легким 3D-нахилом»: back out to the tilted screen
  tl.to("#spot", {autoAlpha: 0, duration: .3}, 35.30);
  tl.to("#cur", {autoAlpha: 0, duration: .2}, 35.30);
  tl.to("#win", {x: 0, y: 0, scale: .86, rotationX: 10, rotationY: -12, duration: .8, ease: "power3.inOut"}, 35.35);
  tl.to("#win", {autoAlpha: 0, y: 140, duration: .3, ease: "power2.in"}, 36.17);
  tl.to("#sscrim", {autoAlpha: 0, duration: .3}, 36.17);''')
g.sfx("whoosh", 30.95, db=-5); g.sfx("whoosh-short", 33.05, db=-7); g.sfx("key-mech", 34.68, db=-1)
g.sfx("whoosh-short", 35.35, db=-8)

# the list over every effect (front, last)
F.extend(LIST)

# ---------------------------------------------------------------- CTA: follow
F.append(u'''        <div id="ctp" class="pill hid" style="left:560px; top:1404px;
             font-size:46px; padding:28px 56px">Підпишись</div>''')
js(u'  pop("#ctp", 37.18);')
g.sfx("pop", 37.18)


def main():
    chunks = g.chunks(CAPS)
    doc = g.document(title=u"Reel 90 — 10 ефектів Claude-монтажу", plate="assets/base.mp4",
                     behind="\n".join(B), panel="\n".join(P), front="\n".join(F), js="\n".join(J),
                     chunks=chunks, blackout=BLACKOUT, extra_css=EXTRA, push=False)
    g.write(HERE, doc)
    print("index.html  %d caption chunks, %d sfx cues, %d mattes, %d memes"
          % (len(chunks), len(g.cues), len(g.mattes), len(g.memes)))


main()
