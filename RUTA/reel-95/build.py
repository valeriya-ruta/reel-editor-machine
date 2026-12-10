# -*- coding: utf-8 -*-
"""Reel 95 — «Карусель з рілса?» (Рута-app demo, her take 20261203_120415 + her phone
screen recording). v2: her full screen / screen recording big + small round camera; makeup waits and
the logo search sped up 2.5-4x on the plate (work/r95/speedmap.json).
usage: python3 build.py   (then: sh work/b1021/mattes.sh 95; python3 tools/sfx.py mix 95)"""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gstyle import G, Words, load_caps  # noqa: E402

NN = "95"
DUR = 130.883          # (3927 plate frames - 0.5) / 30, floored
g = G(dur=DUR, reel=NN)

FIX = {
    u"Кінець брифінгу": None, u"Дякуємо!": None, u"Володимир": None, u"Валерій Павлович,": None,
    u"директорка відео каналізації «Телефонізація» Володимир": None,
    u"Валерій Павлович, директорка відео каналізації «Телефонізація»": None,
    u"Ммм": None, u"Ммм.": None, u"Мхмхмхм": None, u"Раутер.": None,
    u"Доброго": None, u"дня!": None, (u"і", 36.4): None,
    u"зборю": u"створю", u"залиці": u"залетів", u"брілось,": u"рілс,", u"яке": u"якого",
    u"до Чого": u"Чого", u"ліси,": u"рілси,",
    u"дувнішнішніш.": u"Іду вниз, вниз, вниз.", u"дотаскає": u"Натискаю",
    u"Яна": u"Я", u"Доскаєна": u"натискаю", u"Усе.": u"Все,",
    u"займеться.": u"займе буквально кілька хвилин.",
    u"в подраоті?": u"OpenRouter?", u"даршу?": u"дешево?", u"АйАй": u"AI",
    u"сладідний": u"слайд.", u"ніонз,": u"Єдиний нюанс,",
    (u"у", 97.4): u"вони", u"невсім.": u"всі", u"Вийде": u"вирізані.", u"за": None, u"нею.": None,
    (u"я", 98.9): None, u"ми": u"О,", u"з тебе": u"ось цей", u"класні.": u"класний.",
    u"Та": u"Зараз я", u"все.": u"його завантажу.",
    (u"так", 117.1): u"так гарно буде.",
    u"закласно": u"класно", u"проще.": u"просто.",
    u"Рута": u"RUTA", u"Рута,": u"RUTA,", u"рута": u"RUTA", u"«Рута»": u"«RUTA»",
}
CAPS = [c for c in load_caps(NN, FIX) if not (49.9 <= c["s"] <= 52.2 and c["w"] != u"Це")]
W = Words(CAPS)
S, E = W.s, W.e
g.cta_start = S(u"Якщо", 128.0)

B, P, F, C, J = [], [], [], [], []
BLACKOUT, PLACE = [], []


def js(s):
    J.append(s)


EXTRA = u"""
    #bgs { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; opacity: 0;
           background: linear-gradient(180deg, #F4F0EB 0%, #EAE4DD 100%); }
    #scr { position: absolute; left: 90px; top: 220px; width: 544px; height: 1060px; border-radius: 36px; overflow: hidden;
           opacity: 0; box-shadow: 0 0 0 2px rgba(36,25,25,.08), 0 18px 50px rgba(36,25,25,.28); }
    #scrv { position: absolute; left: 0; top: -50.1px; width: 544.3px; height: 1178.9px; max-width: none; object-fit: fill; }
    #cam { position: absolute; left: 700px; top: 560px; width: 290px; height: 290px; border-radius: 50%; overflow: hidden;
           border: 9px solid #fff; box-shadow: 0 10px 34px rgba(36,25,25,.38); opacity: 0; background: #ddd; }
    #camv { position: absolute; left: -90px; top: -330px; width: 445px; height: 791px; max-width: none; }
    .spd { position: absolute; left: 60px; top: 300px; padding: 14px 30px 14px 24px; border-radius: 40px; background: #fff;
           display: flex; align-items: center; gap: 12px;
           color: #7A1424; font-weight: 700; font-size: 52px; letter-spacing: -0.02em;
           box-shadow: 0 1px 3px rgba(36,25,25,.12), 0 10px 30px rgba(36,25,25,.2); }
    .spd svg { width: 54px; height: 54px; fill: #7A1424; }
    .tap { position: absolute; width: 76px; height: 76px; border-radius: 50%; border: 6px solid #7A1424;
           background: rgba(255,255,255,.35); box-shadow: 0 0 0 4px rgba(255,255,255,.85), 0 4px 16px rgba(36,25,25,.3); }
    .proof { position: absolute; left: 0; right: 0; margin: auto; top: 300px; width: 780px;
             border-radius: 32px; background: #fff; padding: 12px;
             box-shadow: 0 1px 3px rgba(36,25,25,.12), 0 14px 40px rgba(36,25,25,.28); }
    .proof img { display: block; width: 100%; border-radius: 22px; }
    .hl { position: absolute; border: 6px solid #7A1424; border-radius: 22px; opacity: 0; }
"""
SX, SY, SS = 90.0, 220.0 - 70 * 0.7162, 0.7162   # screen recording (760x1646, rows 70..1550 shown) -> canvas; safe zone 60-1020 x 220-1500

# 1 · BEHIND — the cover: «Карусель з рілса?» behind her, then she is full screen until the screen part -----
T0 = S(u"для того,", 4.5) - 0.12
B.append(u'        <div id="bw1" class="big" data-layout-allow-occlusion style="top:292px; font-size:122px">Карусель<br>з рілса?</div>')
g.matte("b1", 0.0, round(T0 + 0.1, 3))
js(u'  sink("#bw1", %.3f);' % (T0 - 0.25))
BLACKOUT.append((S(u"RUTA", 4.2) - 0.03, E(u"RUTA", 4.2)))

# 2 · SCREEN sections: recording big, her in a small round camera; no matte ----------------
# (final-timeline seconds). Between them: her full screen doing makeup.
SECS = [(E(u"зробити.", 23.4) + 0.08, 46.85), (65.95, min(E(u"запостити.", 121.8) + 0.1, S(u"На", 122.6) - 0.04))]
g.mattes.append(u'      <div id="bgs"></div>')
g.mattes.append(
    u'      <div id="scr"><video id="scrv" src="assets/screen.mp4" data-start="0" data-duration="%.3f" data-media-start="0"\n'
    u'             muted playsinline></video></div>' % DUR)
g.mattes.append(
    u'      <div id="cam"><video id="camv" src="assets/base.mp4" data-start="0" data-duration="%.3f" data-media-start="0"\n'
    u'             muted playsinline></video></div>' % DUR)
for i, (a, b) in enumerate(SECS):
    js(u'''
  tl.fromTo(["#bgs", "#scr"], {opacity: 0, scale: .97}, X({opacity: 1, scale: 1, duration: .3, ease: "power3.out"}), %(a).3f);
  tl.fromTo("#cam", {opacity: 0, scale: .6}, X({opacity: 1, scale: 1, duration: .4, ease: POP}), %(a).3f + .2);
  tl.set(["#bgs", "#scr", "#cam"], {opacity: 0}, %(b).3f);
''' % {"a": a, "b": b})
    g.sfx("whoosh-short", a)
    js(u"  // full(%.3f, %.3f)" % (a - 0.45, b - 0.40))      # ink captions over the light screen (kit regex)
js(u'  gsap.set("#cam", {transformOrigin: "50%% 50%%"}); gsap.set(["#bgs", "#scr"], {transformOrigin: "50%% 50%%"});')


# camera crop follows her face (source px of the 1080x1920 plate; 660 px square -> 302 px circle)
FACE = [(24, 525, 975), (28, 545, 1000), (33, 440, 1000), (38, 485, 1025), (43, 430, 1000), (46, 450, 1000),
        (67, 495, 1025), (72, 440, 1000), (77, 510, 1050), (80, 530, 1025), (85, 475, 1130), (90, 470, 1080),
        (95, 490, 1080), (100, 485, 1075), (105, 430, 1150), (110, 475, 1205), (114, 445, 1160),
        (118, 440, 1125), (121, 610, 1140), (123, 610, 1140)]
_k = 272.0 / 660
def _pos(cx, cy):
    return -(cx - 330) * _k, -(cy + 55 - 330) * _k
_x, _y = _pos(FACE[0][1], FACE[0][2])
js(u'  gsap.set("#camv", {left: %.1f, top: %.1f});' % (_x, _y))
for (t0, x0, y0), (t1, x1, y1) in zip(FACE, FACE[1:]):
    xx, yy = _pos(x1, y1)
    js(u'  tl.to("#camv", {left: %.1f, top: %.1f, duration: %.2f, ease: "none", immediateRender: false}, %.2f);' % (xx, yy, t1 - t0, t0))

# 2b · PROOF — her IG-insights screenshot (Views + Follows ringed) ------------------------------------
p0, p1 = S(u"в мене", 12.0) - 0.05, E(u"OpenRouter.", 14.9) + 0.45
F.append(u'        <div id="proof" class="proof hid"><img src="assets/proof-insights.jpg" alt="">'
         u'<div id="hl1" class="hl" style="left:7%; top:59.5%; width:18%; height:10.5%"></div>'
         u'<div id="hl2" class="hl" style="left:53%; top:84.5%; width:12%; height:10%"></div></div>')
js(u'  pop("#proof", %.3f); sink("#proof", %.3f);' % (p0, p1))
js(u'  tl.fromTo("#hl1", {opacity: 0, scale: 1.5}, X({opacity: 1, scale: 1, duration: .4, ease: POP}), %.3f);' % (p0 + 0.75))
js(u'  tl.fromTo("#hl2", {opacity: 0, scale: 1.5}, X({opacity: 1, scale: 1, duration: .4, ease: POP}), %.3f);' % (p0 + 2.1))
g.sfx("pop", p0)

# 3 · TAPS — one ring per press (screen px of the 760x1646 recording) -----------------------------
TAPS = [  # t, x, y, what
    (32.70, 439, 886, u"OpenRouter row"), (38.00, 621, 696, u"Відкрити"), (41.85, 175, 434, u"Ще формати"),
    (43.15, 549, 1243, u"Карусель"), (66.95, 373, 1411, u"Відкриваю"),
    (72.80, 503, 1241, u"next"), (74.30, 503, 1241, u"next"), (75.40, 503, 1241, u"next"),
    (76.40, 503, 1241, u"next"), (77.80, 503, 1241, u"next"),
    (80.35, 604, 1350, u"slide 6"), (81.40, 604, 1350, u"trash"), (84.00, 71, 1350, u"slide 1"),
    (106.35, 85, 1468, u"Тип"), (109.00, 135, 1175, u"Простий"), (110.45, 380, 465, u"Фото/Відео"),
    (112.75, 198, 1244, u"Фото"), (118.65, 705, 236, u"Зберегти"),
]
TAPXY = []
for i, (t, x, y, what) in enumerate(TAPS):
    cx, cy = SX + SS * x, SY + SS * y
    TAPXY.append((t, cx, cy, what))
    F.append(u'        <div id="tp%d" class="tap hid" style="left:%.0fpx; top:%.0fpx"></div>' % (i, cx - 38, cy - 38))
    js(u'  tl.fromTo("#tp%d", {autoAlpha: 0, scale: .35}, X({autoAlpha: 1, scale: 1, duration: .16, ease: "power2.out"}), %.3f);' % (i, t))
    js(u'  tl.to("#tp%d", {autoAlpha: 0, scale: 1.55, duration: .4, ease: "power1.in"}, %.3f);' % (i, t + 0.24))
    if not any(a <= t <= b for a, b in SECS):
        raise SystemExit("tap %s at %.2f is outside the screen sections" % (what, t))

# 4 · speed tags on the sped spans (plate -> final timeline) ---------------------------------------
FF = u'<svg viewBox="0 0 24 24"><path d="M3 5l9 7-9 7zM12 5l9 7-9 7z"/></svg>'
segs = json.load(open(os.path.join(ROOT, "work", "r95", "speedinfo.json")))["segs"]
acc = 0.0
for i, (a, b, s) in enumerate(segs):
    d = (b - a) / 30.0 / s
    if s != 1:
        F.append(u'        <div id="sp%d" class="spd hid">%s<span>×%s</span></div>' % (i, FF, (u"%g" % s)))
        js(u'  tl.fromTo("#sp%d", {autoAlpha: 0, y: 20}, X({autoAlpha: 1, y: 0, duration: .25, ease: "power2.out"}), %.3f);' % (i, acc + 0.08))
        js(u'  tl.to("#sp%d", {autoAlpha: 0, duration: .2}, %.3f);' % (i, acc + d - 0.2))
    acc += d

# 5 · MEMES ---------------------------------------------------------------------------------------
g.meme(F, J, "30", E(u"готова.", 56.0) + 0.1, dur=1.1)
g.meme(F, J, "26", E(u"так гарно буде.", 117.1) + 0.05, dur=1.1)

# 6 · CTA — «Пиши RUTA в коментарі» (her full screen) ---------------------------------------------
t_pyshy = S(u"пиши", 129.7)
F.append(u'''        <div id="ctp1" class="pill hid" style="left:0; right:0; margin:auto; width:max-content; top:1404px;
             font-size:46px; padding:28px 56px">Пиши RUTA в коментарі</div>''')
js(u'  pop("#ctp1", %.3f);' % (t_pyshy - 0.1))
g.sfx("pop", t_pyshy - 0.1)
BLACKOUT.append((t_pyshy - 0.05, DUR))

# 7 · self-check: captions never over a tap ring ---------------------------------------------------
try:
    from PIL import ImageFont
    _f = ImageFont.truetype(os.path.join(ROOT, "assets", "fonts", "ProductSans-Black.woff"), 90)
except Exception:
    _f = None
from gstyle import cap_size  # noqa: E402
for t, cx, cy, what in TAPXY:
    for c in CAPS:
        if c["s"] - 0.1 <= t + 0.3 and c["e"] + 0.1 >= t - 0.1 and 1413 - 46 < cy + 46 and cy - 46 < 1531:
            fs = cap_size(c["w"].upper())
            w = (_f.getlength(c["w"].upper()) * fs / 90.0) if _f else len(c["w"]) * 60
            if abs(cx - 540) < w / 2 + 46:
                print("WARN caption %r @%.2f over tap %s (%.0f,%.0f)" % (c["w"], c["s"], what, cx, cy))


def main():
    PLACE.append((0, 999, "bottom", 1500))      # captions: below the screen, inside the IG safe zone
    chunks = g.chunks(CAPS, place=PLACE)
    doc = g.document(title=u"Reel 95 — Карусель з рілса", plate="assets/base.mp4",
                     behind="\n".join(B), panel="\n".join(P), front="\n".join(F), cover="\n".join(C),
                     js="\n".join(J), chunks=chunks, blackout=BLACKOUT, extra_css=EXTRA)
    g.write(HERE, doc)
    print("index.html  %d caption chunks, %d sfx cues, %d mattes, %d memes" % (len(chunks), len(g.cues), len(g.mattes), len(g.memes)))


main()
