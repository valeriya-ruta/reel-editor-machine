# -*- coding: utf-8 -*-
"""Reel 87 — «Що я автоматизувала в бізнесі? (40 речей)». Posts 2026-12-24.
Batch 2026-12-15 (raw 20261215_133218). List-reel format (work/b1215/LIST-FORMAT.md,
her 12-15 instructions win): the whole numbered list 1..40 is on screen from the
first frame, empty; each item types in next to its number on her word and stays.
Title «40 БІЗНЕС-ЗАДАЧ» / «які економлять мені 15 годин щотижня» (her exact text).
No tool logos: small HTML/SVG icon animations that say the item literally, on her
chest under the face. Captions only on the CTA line (the list IS the caption).
The plate sits 140 px lower so the list ends at her hairline, her face clear.

usage: python3 build.py   (then: python3 tools/sfx.py mix 87)
"""
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gstyle import G, Words, load_caps, esc  # noqa: E402

NN = "87"
DUR = 48.750           # (1463 plate frames - 0.5) / 30
SHIFT = 140            # plate pushed down: list over her hair, face clear
g = G(dur=DUR, reel=NN)

CAPS = load_caps(NN, {u"то підпишись.": u"підпишись."})
W = Words(CAPS)
S, E = W.s, W.e

ITEMS = [l.strip() for l in io.open(os.path.join(ROOT, "work", "r87", "script.orig.txt"), encoding="utf-8") if l.strip()]
assert len(ITEMS) == 40
# first word of each item as she says it (captions.json after align), item -> start
T = [0.00, 1.09, 2.27, 3.07, 4.43, 5.83, 7.02, 8.02, 9.20, 10.64,
     12.07, 13.08, 14.16, 15.40, 16.36, 17.89, 19.27, 19.93, 21.03, 21.70,
     22.62, 24.14, 25.30, 26.67, 27.40, 28.52, 29.51, 30.80, 32.00, 33.40,
     34.53, 35.82, 36.73, 37.98, 39.27, 40.73, 42.32, 43.65, 44.97, 46.10]
starts = sorted(c["s"] for c in CAPS)
for t in T:   # every item lands on a real word start
    assert min(abs(t - s) for s in starts) < 0.02, t

t_cta = S(u"Якщо", 47.03)
t_sub = S(u"підпишись.", 48.0)
g.cta_start = t_cta

B, F, J = [], [], []
def js(s): J.append(s)

# ------------------------------------------------------------------ the list
COLS = [(0, 14, 86, 318), (14, 27, 416, 295), (27, 40, 723, 318)]
TOP, ROW = 452, 25.5
B.append(u'        <div id="topfill"></div><div id="shade"></div>')
F.append(u'        <div id="ttl">40 БІЗНЕС-ЗАДАЧ</div>')
F.append(u'        <div id="sub">які <b>економлять</b> мені <b>15 годин щотижня</b></div>')
for a, b, x, w in COLS:
    for i in range(a, b):
        y = TOP + (i - a) * ROW
        chars = u"".join(u'<i>%s</i>' % esc(ch) for ch in ITEMS[i])
        F.append(u'        <div class="li" style="left:%dpx; top:%.1fpx; width:%dpx"><span class="n">%d.</span><span class="tx" id="it%d">%s</span></div>'
                 % (x, y, w, i + 1, i + 1, chars))
for i, t in enumerate(T):
    n = len(ITEMS[i])
    nxt = T[i + 1] if i + 1 < 40 else t_cta
    d = min(0.032 * n, 0.55, max(0.2, nxt - t - 0.1))
    js(u'  tl.to("#it%d i", {autoAlpha: 1, duration: .01, stagger: %.4f}, %.3f);' % (i + 1, d / n, t + 0.04))
    js(u'  tl.fromTo("#it%d", {color: "#FFE3E6"}, X({color: "#FFFFFF", duration: .6}), %.3f);' % (i + 1, t + 0.04 + d))
    g.sfx("key-press", t + 0.04, db=-12)

EXTRA = u'''
    #topfill { position: absolute; left: 0; top: 0; width: 1080px; height: 190px;
               background: linear-gradient(#5d5e5d 0%%, #5d5e5d 72%%, rgba(93,94,93,0) 100%%); }
    #shade { position: absolute; left: 0; top: 0; width: 1080px; height: 1000px;
             background: linear-gradient(rgba(16,10,10,.50) 0%%, rgba(16,10,10,.38) 40%%, rgba(16,10,10,.16) 72%%, rgba(16,10,10,0) 100%%); }
    #ttl { position: absolute; left: 0; width: 1080px; top: 280px; text-align: center; color: #fff;
           font: 700 92px/1 "Google Sans", sans-serif; letter-spacing: -.02em;
           text-shadow: 0 3px 16px rgba(0,0,0,.38), 0 1px 3px rgba(0,0,0,.30); }
    #sub { position: absolute; left: 0; width: 1080px; top: 388px; text-align: center; color: #fff;
           font: 400 36px/1.1 "Google Sans", sans-serif; text-shadow: 0 2px 10px rgba(0,0,0,.45); }
    #sub b { font-weight: 700; }
    .li { position: absolute; display: flex; white-space: nowrap; color: #fff;
          font: 500 20px/25.5px "Google Sans", sans-serif;
          text-shadow: 0 1px 2px rgba(0,0,0,.55), 0 2px 10px rgba(0,0,0,.40); }
    .li .n { width: 34px; flex: none; font-weight: 700; }
    .li .tx i { font-style: normal; opacity: 0; visibility: hidden; }
    /* memes: low, on her chest, so the list stays readable */
    .meme.c { left: 310px; top: 1070px; width: 460px; height: 450px; }
    /* icon stickers on her chest */
    .ic { position: absolute; left: 0; right: 0; margin: auto; top: 1130px; width: 230px; height: 230px;
          background: #fff; border-radius: 48px;
          box-shadow: 0 1px 3px rgba(36,25,25,.12), 0 14px 40px rgba(20,12,12,.30); }
    .ic.wide { width: 400px; }
    .ic svg { position: absolute; left: 15px; top: 15px; width: 200px; height: 200px; overflow: visible; }
    .ic svg * { fill: none; stroke: #7A1424; stroke-width: 10; stroke-linecap: round; stroke-linejoin: round; }
    .ic svg .f { fill: #7A1424; stroke: none; }
    .ic svg .g { stroke: #DEBFBF; }
    #ctp { left: 0; right: 0; margin: auto; width: max-content; top: 1404px; font-size: 50px; padding: 28px 60px; }
'''
EXTRA = EXTRA.replace("%%", "%")

# ------------------------------------------------------------------ icon animations
def icon(iid, t, svg, dur=1.3, wide=False, anim=u""):
    F.append(u'        <div id="%s" class="ic%s hid">%s</div>' % (iid, " wide" if wide else "", svg))
    js(u'  tl.fromTo("#%s", {autoAlpha: 0, scale: .6, y: 40}, X({autoAlpha: 1, scale: 1, y: 0, duration: .45, ease: POP}), %.3f);' % (iid, t))
    if anim:
        js(anim)
    js(u'  tl.to("#%s", {autoAlpha: 0, scale: .85, y: -30, duration: .25, ease: "power2.in"}, %.3f);' % (iid, t + dur - 0.25))
    g.sfx("pop", t, db=-4)

# 2 · Оновлення CRM: a call flies into the table, a new row fills
t = T[1]
icon("i2", t, u'''<svg viewBox="0 0 370 200" style="width:370px">
  <g id="i2p"><rect x="20" y="35" width="80" height="130" rx="18"/><path d="M50 145 H70"/></g>
  <rect x="190" y="35" width="160" height="130" rx="16"/><path d="M190 78 H350 M190 121 H350 M245 35 V165"/>
  <rect id="i2r" class="f" x="190" y="121" width="160" height="44" rx="0" style="opacity:0"/></svg>''', dur=1.15, wide=True,
     anim=u'''  tl.to("#i2p", {x: 190, scale: .35, transformOrigin: "50%% 50%%", autoAlpha: 0, duration: .45, ease: "power2.in"}, %.3f);
  tl.to("#i2r", {opacity: .85, duration: .2}, %.3f);''' % (t + 0.4, t + 0.8))
# 4 · Запрошення в календар: a date gets a tick
t = T[3]
icon("i4", t, u'''<svg viewBox="0 0 200 200"><rect x="28" y="45" width="144" height="125" rx="18"/>
  <path d="M28 85 H172 M70 28 V58 M130 28 V58"/><path id="i4c" d="M70 125 L92 147 L134 104" style="stroke-dasharray:110;stroke-dashoffset:110"/></svg>''',
     anim=u'  tl.to("#i4c", {strokeDashoffset: 0, duration: .35, ease: "power2.out"}, %.3f);' % (t + 0.5))
# 9 · Відповіді на коментарі: a comment, then her reply pops
t = T[8]
icon("i9", t, u'''<svg viewBox="0 0 200 200"><path class="g" d="M25 40 H125 Q140 40 140 55 V90 Q140 105 125 105 H55 L35 122 V105 Q25 105 25 90 Z"/>
  <path id="i9r" class="f" d="M70 100 H165 Q180 100 180 115 V150 Q180 165 165 165 H165 V182 L145 165 H85 Q70 165 70 150 V115 Q70 100 85 100 Z"/></svg>''',
     anim=u'  tl.fromTo("#i9r", {scale: 0, transformOrigin: "100%% 100%%"}, X({scale: 1, duration: .4, ease: POP}), %.3f);' % (t + 0.45))
# 12 · Холодні листи: the envelope flies off
t = T[11]
icon("i12", t, u'''<svg viewBox="0 0 200 200"><g id="i12e"><rect x="30" y="55" width="140" height="95" rx="12"/><path d="M32 62 L100 112 L168 62"/></g></svg>''',
     anim=u'  tl.to("#i12e", {x: 120, y: -90, rotation: -14, autoAlpha: 0, duration: .45, ease: "power2.in"}, %.3f);' % (t + 0.65))
# 16 · Нагадування про податки: the bell rings
t = T[15]
icon("i16", t, u'''<svg viewBox="0 0 200 200"><g id="i16b"><path d="M100 38 C72 38 60 62 60 90 V122 L46 145 H154 L140 122 V90 C140 62 128 38 100 38 Z"/>
  <path d="M86 160 Q100 176 114 160"/></g><circle id="i16d" class="f" cx="146" cy="50" r="16"/></svg>''',
     anim=u'''  tl.to("#i16b", {keyframes: {rotation: [0, 16, -14, 11, -8, 4, 0]}, transformOrigin: "50%% 15%%", duration: .7, ease: "none"}, %.3f);
  tl.fromTo("#i16d", {scale: 0, transformOrigin: "50%% 50%%"}, X({scale: 1, duration: .3, ease: POP}), %.3f);''' % (t + 0.35, t + 0.4))
# 23 · Брейндамп -> задачі: scribbles become a checklist
t = T[22]
icon("i23", t, u'''<svg viewBox="0 0 200 200"><g id="i23s" class="g"><path class="g" d="M35 60 q16 -14 32 0 t32 0 t32 0 t32 0"/>
  <path class="g" d="M35 100 q16 -14 32 0 t32 0 t32 0"/><path class="g" d="M35 140 q16 -14 32 0 t32 0 t32 0 t32 0"/></g>
  <g id="i23k" style="opacity:0"><rect x="30" y="42" width="30" height="30" rx="8"/><path d="M80 57 H170"/>
  <rect x="30" y="85" width="30" height="30" rx="8"/><path d="M80 100 H150"/><rect x="30" y="128" width="30" height="30" rx="8"/><path d="M80 143 H160"/>
  <path class="ck" d="M36 57 L44 65 L56 48"/><path class="ck" d="M36 100 L44 108 L56 91"/><path class="ck" d="M36 143 L44 151 L56 134"/></g></svg>''', dur=1.35,
     anim=u'''  tl.to("#i23s", {autoAlpha: 0, scale: .8, transformOrigin: "50%% 50%%", duration: .25}, %.3f);
  tl.to("#i23k", {opacity: 1, duration: .2}, %.3f);
  tl.fromTo("#i23k .ck", {autoAlpha: 0, scale: .3, transformOrigin: "50%% 50%%"}, X({autoAlpha: 1, scale: 1, duration: .25, stagger: .12, ease: POP}), %.3f);''' % (t + 0.45, t + 0.6, t + 0.7))
# 26 · Субтитри: a little video frame, the caption bar types in
t = T[25]
icon("i26", t, u'''<svg viewBox="0 0 370 200" style="width:370px"><rect x="20" y="22" width="330" height="156" rx="20"/>
  <path class="g" d="M165 70 L205 95 L165 120 Z"/><rect id="i26b" class="f" x="80" y="138" width="210" height="22" rx="11"/></svg>''', dur=1.0, wide=True,
     anim=u'  tl.fromTo("#i26b", {scaleX: 0, transformOrigin: "0%% 50%%"}, X({scaleX: 1, duration: .45, ease: "power2.out"}), %.3f);' % (t + 0.35))
# 30 · Аналітика рілсів: the bars grow
t = T[29]
icon("i30", t, u'''<svg viewBox="0 0 200 200"><path d="M30 168 H175"/>
  <rect class="f br" x="40" y="110" width="24" height="52" rx="6"/><rect class="f br" x="76" y="80" width="24" height="82" rx="6"/>
  <rect class="f br" x="112" y="95" width="24" height="67" rx="6"/><rect class="f br" x="148" y="45" width="24" height="117" rx="6"/></svg>''', dur=1.05,
     anim=u'  tl.fromTo("#i30 .br", {scaleY: 0, transformOrigin: "50%% 100%%"}, X({scaleY: 1, duration: .35, stagger: .08, ease: "power2.out"}), %.3f);' % (t + 0.25))
# 35 · Розсилки в телеграм боті: the paper plane goes
t = T[34]
icon("i35", t, u'''<svg viewBox="0 0 200 200"><g id="i35p"><path d="M28 100 L172 40 L128 165 L98 116 Z"/><path d="M98 116 L172 40"/></g></svg>''',
     anim=u'  tl.to("#i35p", {x: 140, y: -110, scale: .5, autoAlpha: 0, duration: .45, ease: "power2.in"}, %.3f);' % (t + 0.75))
# 40 · Брендбуки: the swatches
t = T[39]
icon("i40", t, u'''<svg viewBox="0 0 200 200"><circle class="f sw" cx="65" cy="70" r="30"/><circle class="sw" cx="135" cy="70" r="30" style="fill:#DEBFBF;stroke:none"/>
  <circle class="sw" cx="65" cy="138" r="30" style="fill:#241919;stroke:none"/><circle class="sw" cx="135" cy="138" r="28" style="fill:#FFF0F0"/></svg>''', dur=0.9,
     anim=u'  tl.fromTo("#i40 .sw", {scale: 0, transformOrigin: "50%% 50%%"}, X({scale: 1, duration: .3, stagger: .07, ease: POP}), %.3f);' % (t + 0.2))

# ------------------------------------------------------------------ memes (2)
# «Облік оплат» -> 25 «який нахуй журнал обліку мишей» (admin rage), after her word
g.meme(F, J, "25", E(u"платити!", 16.15) + 0.1, dur=1.25)
# «Нагадування про дедлайни» -> 42 «коли дедлайн / Вчора»
g.meme(F, J, "42", E(u"дедлайни", 23.52) + 0.1, dur=1.15)

# ------------------------------------------------------------------ CTA: follow
F.append(u'        <div id="ctp" class="pill hid">Підпишись</div>')
js(u'  pop("#ctp", %.3f);' % (t_sub - 0.05))
g.sfx("pop", t_sub - 0.05)
BLACKOUT = [(0, t_cta - 0.05), (t_sub - 0.05, DUR)]

# the plate sits SHIFT px lower, a slow push from its top edge
js(u'  gsap.set("#vid", {y: %d, transformOrigin: "540px 0px"});\n  tl.fromTo("#vid", {scale: 1}, {scale: 1.04, duration: %.3f, ease: "none"}, 0);' % (SHIFT, DUR))


def main():
    chunks = g.chunks(CAPS)
    doc = g.document(title=u"Reel 87 — 40 бізнес-задач", plate="assets/base.mp4",
                     behind="\n".join(B), front="\n".join(F), js="\n".join(J),
                     chunks=chunks, blackout=BLACKOUT, extra_css=EXTRA, push=False)
    g.write(HERE, doc)
    print("index.html  %d caption chunks, %d sfx cues, %d mattes" % (len(chunks), len(g.cues), len(g.mattes)))


main()
