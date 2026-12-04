# -*- coding: utf-8 -*-
"""Reel 95 — «Карусель з рілса?» (Рута-app demo, her take 20261203_120415 + her phone
screen recording). Full-screen phone mock-up with her cut-out top-left; makeup waits and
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
    #phoneb { position: absolute; left: 138px; top: 115px; width: 804px; height: 1690px; border-radius: 98px;
              background: #0b0b0d; box-shadow: 0 0 0 2px #2b2b30 inset, 0 30px 80px rgba(0,0,0,.55), 0 4px 14px rgba(0,0,0,.4);
              opacity: 0; }
    #scr { position: absolute; left: 160px; top: 137px; width: 760px; height: 1646px; border-radius: 76px;
           object-fit: fill; opacity: 0; }
    .pip { opacity: 0; filter: drop-shadow(0 8px 24px rgba(0,0,0,.5)); }
    .spd { position: absolute; right: 190px; top: 300px; padding: 14px 30px; border-radius: 40px; background: #fff;
           color: #7A1424; font-weight: 700; font-size: 52px; letter-spacing: -0.02em;
           box-shadow: 0 1px 3px rgba(36,25,25,.12), 0 10px 30px rgba(36,25,25,.2); }
"""

# 1 · BEHIND — the cover: «Карусель з рілса?» --------------------------------------------
T0 = S(u"для того,", 4.5) - 0.12          # the phone arrives on «для того, щоб створювати контент»
B.append(u'        <div id="bw1" class="big" data-layout-allow-occlusion style="top:292px; font-size:122px">Карусель<br>з рілса?</div>')
g.matte("b1", 0.0, round(T0 + 0.1, 3))
js(u'  sink("#bw1", %.3f);' % (T0 - 0.25))
BLACKOUT.append((S(u"Рута", 4.2) - 0.03, E(u"Рута", 4.2)))

# 2 · FULL — her phone recording on a device mock-up, her cut-out top-left -----------------
T1 = E(u"просто.", 127.7) + 0.2
g.mattes.append(u'      <div id="phoneb"></div>')
g.mattes.append(
    u'      <video id="scr" src="assets/screen.mp4" data-start="0" data-duration="%.3f" data-media-start="0"\n'
    u'             muted playsinline></video>' % DUR)
g.matte("pip", round(T0, 3), round(T1 - T0, 3))
g.mattes[-1] = g.mattes[-1].replace(u'class="plate matte"', u'class="plate pip"')
js(u'''
  gsap.set("#matte-pip", {transformOrigin: "0%% 100%%", x: 40, y: -420, scale: .38});
  tl.fromTo("#phoneb", {opacity: 0, y: 60, scale: .96}, X({opacity: 1, y: 0, scale: 1, duration: .5, ease: "power3.out"}), %(a).3f);
  tl.fromTo("#scr", {opacity: 0, y: 60, scale: .96}, X({opacity: 1, y: 0, scale: 1, duration: .5, ease: "power3.out"}), %(a).3f);
  tl.fromTo("#matte-pip", {opacity: 0}, X({opacity: 1, duration: .35, ease: "power2.out"}), %(a).3f + .25);
  tl.to("#phoneb", {opacity: 0, y: 40, duration: .3, ease: "power2.in"}, %(b).3f);
  tl.to("#scr", {opacity: 0, y: 40, duration: .3, ease: "power2.in"}, %(b).3f);
  tl.to("#matte-pip", {opacity: 0, duration: .25, ease: "power1.in"}, %(b).3f);
''' % {"a": T0, "b": T1})
g.sfx("whoosh-short", T0)

# 3 · speed tags on the sped spans (plate -> final timeline) --------------------------------
segs = json.load(open(os.path.join(ROOT, "work", "r95", "speedinfo.json")))["segs"]
acc = 0.0
for i, (a, b, s) in enumerate(segs):
    d = (b - a) / 30.0 / s
    if s != 1:
        F.append(u'        <div id="sp%d" class="spd hid">⏩ ×%s</div>' % (i, (u"%g" % s)))
        js(u'  tl.fromTo("#sp%d", {autoAlpha: 0, y: 20}, X({autoAlpha: 1, y: 0, duration: .25, ease: "power2.out"}), %.3f);' % (i, acc + 0.08))
        js(u'  tl.to("#sp%d", {autoAlpha: 0, duration: .2}, %.3f);' % (i, acc + d - 0.2))
    acc += d

# 4 · MEMES ---------------------------------------------------------------------------------
g.meme(F, J, "30", E(u"готова.", 56.0) + 0.1, dur=1.1)       # «вона вже готова» — stunned
g.meme(F, J, "26", E(u"так гарно буде.", 117.1) + 0.05, dur=1.1)        # «нічого, і так гарно буде»

# 5 · CTA — «Пиши «Рута»» -------------------------------------------------------------------
t_pyshy = S(u"пиши", 129.7)
F.append(u'''        <div id="ctp1" class="pill hid" style="left:0; right:0; margin:auto; width:max-content; top:1404px;
             font-size:46px; padding:28px 56px">Пиши «Рута» в коментарі</div>''')
js(u'  pop("#ctp1", %.3f);' % (t_pyshy - 0.1))
g.sfx("pop", t_pyshy - 0.1)
BLACKOUT.append((t_pyshy - 0.05, DUR))


def main():
    chunks = g.chunks(CAPS, place=PLACE)
    doc = g.document(title=u"Reel 95 — Карусель з рілса", plate="assets/base.mp4",
                     behind="\n".join(B), panel="\n".join(P), front="\n".join(F), cover="\n".join(C),
                     js="\n".join(J), chunks=chunks, blackout=BLACKOUT, extra_css=EXTRA)
    g.write(HERE, doc)
    print("index.html  %d caption chunks, %d sfx cues, %d mattes, %d memes" % (len(chunks), len(g.cues), len(g.mattes), len(g.memes)))


main()
