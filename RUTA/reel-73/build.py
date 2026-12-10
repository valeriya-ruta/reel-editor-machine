# -*- coding: utf-8 -*-
"""Reel 73 — «Скрін → CRM +». Posts Thu 2026-12-04.
Batch 2026-12-02 (raw 20261202_115205). STYLE.md §00 + her reel-61 review.

Her call for this one: LESS animations, MORE SCREENSHOTS. So the reel is her
own cuts plus:

  behind «Скрін → CRM» on the hook (the cover frame)
  -> meme 25 (журнал обліку мишей) after «руками нудно»
  -> meme 35 (hamster, sunglasses) after «дивись магію»
  -> FULL: her real Claude report (claude-135153.jpg) floats in 3D on
     «відправляю скріншот» (the DM screenshot she sent sits at its top), the
     camera glides down to the report on «запускає скіл», rings the Ops line on
     «CRM», the Календар line on «календарі»; her real confirmation DM
     (insta-135314.jpg, links already blurred, signed «AI-асистентка Рути»)
     lands on «відправляє їй повідомлення» and pushes in slowly on
     «з підтвердженням»
  -> CTA pill «Пиши + в коментарях» in the subtitle band on «Пиши».

Both screenshots are shown as images at <= 1.2x their own pixels (crisp), never
retyped.

usage: python3 build.py   (then: heavy mattes.sh 73; heavy sfx.py mix 73)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gstyle import G, Words, load_caps  # noqa: E402

NN = "73"
DUR = 61.550           # (1847 plate frames - 0.5) / 30
g = G(dur=DUR, reel=NN)

FIX = {
    (u"супер", 2.4): u"суперпросту", (u"просту", 2.7): None,
    (u"Claude", 5.0): u"твій Claude",          # whisper: «твій плот» / «ці плот»
    u"Купок!": u"купу",
    (u"клад", 29.9): u"Claude,", (u"будь", 30.2): u"будь-який", (u"який", 30.6): None,
    (u"час.", 30.8): u"чат,", (u"скріншот.", 32.3): u"цей скріншот.",
    u"евент": u"івент", (u"Щоб", 43.7): u"щоб",
    u"(її": u"її", u"Таблицях)": u"Таблицях",
    (u"що", 52.2): u"щоб",
    u"звінка": u"дзвінка,", (u"і", 59.0): None, u"вкрито.": u"відкритий.",
    u"Пишу": u"Пиши", u"плюс": u"+",
}
CAPS = load_caps(NN, FIX)


def split(caps, word, near, parts):
    """one whisper token -> several caption words, its time shared out"""
    i = min((k for k, c in enumerate(caps) if c["w"] == word), key=lambda k: abs(caps[k]["s"] - near))
    c = caps[i]
    step = (c["e"] - c["s"]) / len(parts)
    caps[i:i + 1] = [dict(c, w=p, s=round(c["s"] + n * step, 3), e=round(c["s"] + (n + 1) * step, 3))
                     for n, p in enumerate(parts)]


# «…зробити або в ноушеновом Google Таблицях» = «або в Notion, або в Google Таблицях»
split(CAPS, u"ноушеновом", 49.2, [u"Notion,", u"або", u"в"])
W = Words(CAPS)
S, E = W.s, W.e

B, P, F, C, J = [], [], [], [], []
BLACKOUT = []


def js(s):
    J.append(s)


g.cta_start = S(u"І", 53.17)          # «І до речі, запис на консультацію…»

EXTRA = u""

# 1 · BEHIND — «Скрін переписки → CRM» from frame 0: the cover frame (cover table, work/b1202/PLAN.md).
# Her test: a stranger on the grid knows the topic from the cover alone. «Скрін переписки» is
# 1160 px at 150 px, so it sits small on top (100 px; block centred at x 510 to stay inside x 90-900) over a big «→ CRM» (180 px) her hair just reaches.
# Up from 0 (the cover), sinks after «автоматизацію»: the matte stays <= 4 s.
t_out = S(u"автоматизацію,", 3.15) + 0.3
B.append(u'        <div id="bw1" class="big" data-layout-allow-occlusion style="top:290px; line-height:1; padding-right:60px">'
         u'<div data-layout-allow-overlap style="font-size:100px; letter-spacing:-0.03em">Скрін переписки</div>'
         u'<div data-layout-allow-overlap style="font-size:180px; line-height:.9; margin-top:4px">→ CRM</div></div>')
g.matte("b1", 0.0, round(t_out + 0.5, 3))
js(u'  sink("#bw1", %.3f);' % t_out)

# 2 · MEMES — comic relief ------------------------------------------------------
g.meme(F, J, "25", E(u"нудно,", 16.61) + 0.1, dur=1.2)      # «руками нудно» -> журнал обліку мишей
g.meme(F, J, "35", E(u"магію.", 21.21) + 0.05, dur=1.0)     # «дивись магію» -> deal with it

# 3 · FULL — her real screenshots, platform-ad style ----------------------------
f0 = S(u"відправляю", 31.53) - 0.45
f1 = E(u"підтвердженням!", 42.57) + 0.05
t_zaraz = S(u"зараз", 33.40)
t_crm = S(u"CRM", 37.45)
t_kal = S(u"новий", 39.63)
t_vidpr = S(u"відправляє", 40.83)
t_pidtv = S(u"підтвердженням!", 42.57)

C.append(u"""
        <div id="stage">
          <div id="win">
            <img src="assets/claude-135153.jpg" width="1080" height="1718">
            <i id="hl1" class="hl" style="left:96px; top:832px; width:880px; height:150px"></i>
            <i id="hl2" class="hl" style="left:96px; top:990px; width:935px; height:212px"></i>
          </div>
          <div id="veil"></div>
          <div id="dm"><img src="assets/insta-135314.jpg" width="941" height="902"></div>
        </div>
        <div class="fade top"></div><div class="fade bot"></div>""")
EXTRA += u"""
    #cover { background: #F4EEEE; overflow: hidden; }   /* the tilted card must not hang out of it */
    #stage { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; perspective: 2400px; }
    #win { position: absolute; left: 0; top: 0; width: 1080px; height: 1718px; border-radius: 40px;
           overflow: hidden; background: #FAF9F7;
           box-shadow: 0 2px 6px rgba(36,25,25,.10), 0 30px 80px rgba(36,25,25,.22);
           transform-origin: 540px 859px; will-change: transform; }
    #win img, #dm img { display: block; }
    .hl { position: absolute; display: block; border: 6px solid #7A1424; border-radius: 26px;
          background: rgba(122,20,36,.06); opacity: 0; }
    #veil { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; background: #F4EEEE; opacity: 0; }
    #dm { position: absolute; left: 0; top: 0; width: 941px; height: 902px; border-radius: 44px; overflow: hidden;
          background: #fff; box-shadow: 0 2px 6px rgba(36,25,25,.12), 0 30px 80px rgba(36,25,25,.26);
          transform-origin: 470px 451px; opacity: 0; }
    .fade { position: absolute; left: 0; width: 1080px; pointer-events: none; }
    .fade.top { top: 0; height: 290px; background: linear-gradient(#F4EEEE 55%, rgba(244,238,238,0)); }
    .fade.bot { top: 1330px; height: 590px; background: linear-gradient(rgba(244,238,238,0), #F4EEEE 22%); }
"""


def cam(px, py, sc, ox=540, oy=859, cx=540, cy=835):
    # the window scales about its own centre O: an image point p lands at
    # O + s*(p - O) + (x, y). Put p at (cx, cy), the middle of y 290-1380.
    return (round(cx - ox - sc * (px - ox), 1), round(cy - oy - sc * (py - oy), 1))


A = (0.9,) + cam(540, 430, 0.9)      # the DM screenshot she sent, at the top
Bv = (0.86,) + cam(540, 1000, 0.86)    # the report
OPS = (0.95,) + cam(540, 905, 0.95)    # «1. Ops: перевела угоду…»
KAL = (0.95,) + cam(540, 1096, 0.95)   # «2. Календар: подія 11:30…»
DM = cam(470, 451, 0.95, ox=470, oy=451)
js(u"""
  gsap.set("#win", {x: %(ax)s, y: %(ay)s + 170, scale: %(as)s * .88, rotationX: 22, rotationY: -18, rotationZ: 4});
  tl.to("#win", {x: %(ax)s, y: %(ay)s, scale: %(as)s, rotationX: 8, rotationY: -10, rotationZ: 1.5, duration: 1.2, ease: "power3.out"}, %(f0)s + .12);
  tl.to("#win", {rotationX: 5, rotationY: -6, rotationZ: 1, duration: .65, ease: "sine.inOut"}, %(f0)s + 1.32);
  tl.to("#win", {x: %(bx)s, y: %(by)s, scale: %(bs)s, rotationX: 4, rotationY: 7, rotationZ: 0, duration: 1.4, ease: "power3.inOut"}, %(zaraz)s - .3);
  tl.to("#win", {rotationY: 3, duration: 2.0, ease: "sine.inOut"}, %(zaraz)s + 1.1);
  tl.to("#win", {x: %(ox)s, y: %(oy)s, scale: %(os)s, rotationX: 2, rotationY: -4, duration: 1.1, ease: "power3.inOut"}, %(crm)s - .55);
  tl.fromTo("#hl1", {opacity: 0, scale: 1.06}, X({opacity: 1, scale: 1, duration: .4, ease: POP}), %(crm)s);
  tl.to("#win", {x: %(kx)s, y: %(ky)s, scale: %(ks)s, rotationX: -2, rotationY: 4, duration: 1.0, ease: "power3.inOut"}, %(kal)s - .45);
  tl.to("#hl1", {opacity: 0, duration: .25}, %(kal)s - .2);
  tl.fromTo("#hl2", {opacity: 0, scale: 1.06}, X({opacity: 1, scale: 1, duration: .4, ease: POP}), %(kal)s + .1);
  tl.to("#veil", {opacity: .8, duration: .4}, %(vidpr)s - .05);
  gsap.set("#dm", {x: %(dx)s + 160, y: %(dy)s + 300, scale: .8, rotationX: 18, rotationY: 16, rotationZ: -3});
  tl.to("#dm", {opacity: 1, duration: .2}, %(vidpr)s - .05);
  tl.to("#dm", {x: %(dx)s, y: %(dy)s, scale: .95, rotationX: 5, rotationY: 6, rotationZ: -1, duration: .9, ease: "power3.out"}, %(vidpr)s - .05);
  tl.to("#dm", {y: %(dy)s - 40, scale: 1.0, rotationX: 2, rotationY: 2, rotationZ: 0, duration: 1.6, ease: "sine.inOut"}, %(pidtv)s - .4);
  full(%(f0)s, %(f1)s);
""" % {"ax": A[1], "ay": A[2], "as": A[0], "bx": Bv[1], "by": Bv[2], "bs": Bv[0],
       "ox": OPS[1], "oy": OPS[2], "os": OPS[0], "kx": KAL[1], "ky": KAL[2], "ks": KAL[0],
       "dx": DM[0], "dy": DM[1], "f0": "%.3f" % f0, "f1": "%.3f" % f1, "zaraz": "%.3f" % t_zaraz,
       "crm": "%.3f" % t_crm, "kal": "%.3f" % t_kal, "vidpr": "%.3f" % t_vidpr, "pidtv": "%.3f" % t_pidtv})
g.sfx("whoosh-short", f0); g.sfx("whoosh-short", t_zaraz - 0.3)
g.sfx("click-soft", t_crm); g.sfx("click-soft", t_kal + 0.1)
g.sfx("notification", t_vidpr); g.sfx("whoosh-short", f1)

# 4 · CTA — the pill in the subtitle band, on «Пиши» ---------------------------
t_pyshy = S(u"Пиши", 59.70)
F.append(u'''        <div id="ctp" class="pill hid" style="left:0; right:0; margin:auto; width:max-content; top:1404px;
             font-size:46px; padding:28px 56px">Пиши + в коментарях</div>''')
js(u'  pop("#ctp", %.3f);' % (t_pyshy - 0.1))
g.sfx("pop", t_pyshy)
BLACKOUT.append((t_pyshy - 0.05, DUR))


def main():
    if "--words" in sys.argv:
        print(" ".join(u"%s/%.2f" % (c["w"], c["s"]) for c in CAPS))
    chunks = g.chunks(CAPS)
    doc = g.document(title=u"Reel 73 — скрін у CRM", plate="assets/base.mp4",
                     behind="\n".join(B), panel="\n".join(P), front="\n".join(F), cover="\n".join(C),
                     js="\n".join(J), chunks=chunks, blackout=BLACKOUT, extra_css=EXTRA)
    g.write(HERE, doc)
    print("index.html  %d caption chunks, %d sfx cues, %d mattes, %d memes" % (len(chunks), len(g.cues), len(g.mattes), len(g.memes)))
    print("full %.2f-%.2f  crm %.2f kal %.2f dm %.2f  cta %.2f/%.2f" % (f0, f1, t_crm, t_kal, t_vidpr, g.cta_start, t_pyshy))


main()
