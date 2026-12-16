# -*- coding: utf-8 -*-
"""Reel 78 — «На чому працює бекенд мого застосунку?». Posts 2026-12-18.
Raw 20261215_132438. STYLE.md §00 + her review of reel 61 (natural editing).

Chain: behind «бекенд» (cover frame) -> meme 51 on «не лише гарно виглядає» ->
HALF the scheme: three boxes живе / памʼятає / думає land on her words, then
живе -> Vercel, памʼятає -> Supabase -> FULL her current RUTA app in a phone
(assets/screenshots 60 / 66 / 62, Dec 16 2026): the + menu, tap Рілс on «RUTA»,
the reel Claude wrote + chip Claude, her dump turning into text + chip Whisper -> behind «Claude Code» -> meme 35 on her
improvised flex -> CTA: a RUTA card, kaching on «гроші», pill «Підпишись».

usage: python3 build.py   (then: sh work/b1021/mattes.sh 78; python3 tools/sfx.py mix 78)
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gstyle import G, Words, load_caps, mark  # noqa: E402

NN = "78"
DUR = 38.216           # (1147 plate frames - 0.5) / 30
g = G(dur=DUR, reel=NN)
g.PANEL_TOP = 740      # panel captions: bottom 858; her pushed hair ≈ 900-930

FIX = {
    u'«"А на': u"А на", u'застосунку?"': u"застосунку?",
    u"Дивімо": u"де він", u"це версал.": u"це Vercel.",
    u"(а ще": u"а ще", u"логін": u"логіни", u"декілька": u"кілька", u"плюшок)": u"плюшок,",
    u"це супа": u"це", u"бейс.": u"Supabase.", u"думаю,": u"думає,",
    u"віз,": u"Whisper,", u"переглядячи": u"що переводить",
    (u"і", 28.7): u"І", (u"в", 29.1): u"все", u"сеться": u"це", u"новой": u"навайбкодила",
    u"кодила": None, u"Клод": u"Claude", u"Код.": u"Code.",
    # her improvised one-liner after «Claude Code» (0.8 s) — not intelligible even on
    # a solo re-hear; no caption, the meme carries it
    (u"Я", 31.5): None, u"круто": None, u"вам": None, u"опецити!": None,
}
CAPS = load_caps(NN, FIX)
W = Words(CAPS)
S, E = W.s, W.e

B, P, F, C, J = [], [], [], [], []
BLACKOUT, HALF = [], []

g.cta_start = S(u"Тому", 32.50)


def js(s):
    J.append(s)


P.append(u'<svg class="sk" id="skP" data-layout-allow-occlusion width="1080" height="1240" viewBox="0 0 1080 1240"></svg>')

EXTRA = u'''
    .glass { position: absolute; border-radius: 36px; background: rgba(255,255,255,.62);
             -webkit-backdrop-filter: blur(22px) saturate(1.5); backdrop-filter: blur(22px) saturate(1.5);
             box-shadow: inset 0 1px 0 rgba(255,255,255,.85), inset 0 0 0 1px rgba(255,255,255,.45),
                         0 12px 36px rgba(36,25,25,.16); }
'''

# 1 · BEHIND — «бекенд» (the hook word, the cover frame) -------------------------
t_bk, e_bk = S(u"бекенд", 0.94), E(u"бекенд", 0.94)
B.append(u'        <div id="bw1" class="big hid" data-layout-allow-occlusion style="top:420px; font-size:230px">бекенд</div>')
g.matte("b1", 0.3, 3.9)
js(u'  rise("#bw1", %.3f); sink("#bw1", %.3f);' % (t_bk - 0.35, 3.75))
g.sfx("whoosh-short", t_bk - 0.35)
BLACKOUT.append((t_bk - 0.03, e_bk))

# 2 · MEME — «а не лише гарно виглядає»: the knowing smirk ------------------------
g.meme(F, J, "51", E(u"виглядає", 8.69) + 0.1, dur=1.2)

# 3 · HALF — the scheme: three parts, then who does each --------------------------
h0 = S(u"де він", 11.47) - 0.2
h1 = S(u"а", 21.97) + 0.85          # the cover is fully up by then; the panel leaves under it
HALF.append((h0, h1))
t_zh, t_pam, t_dum = S(u"живе,", 12.07), S(u"памʼятає,", 13.00), S(u"думає", 14.46)
t_host, t_ver = S(u"хостинг", 15.95), S(u"це Vercel.", 16.93)
t_baza, t_supa = S(u"база", 18.50), S(u"Supabase.", 21.54)
ROWS = [300, 450, 600]
js(u'''
  sketch("r1", "skP"); box("r1", 110, %(y0)d, 320, 110, {seed: 3, fill: true}); label("r1", 270, %(l0)d, "живе", {size: 54});
  draw("r1", %(zh)s);
  sketch("r2", "skP"); box("r2", 110, %(y1)d, 320, 110, {seed: 5, fill: true}); label("r2", 270, %(l1)d, "памʼятає", {size: 54});
  draw("r2", %(pam)s);
  sketch("r3", "skP"); box("r3", 110, %(y2)d, 320, 110, {seed: 7, fill: true}); label("r3", 270, %(l2)d, "думає", {size: 54});
  draw("r3", %(dum)s);
  sketch("v1", "skP"); arrow("v1", 450, %(m0)d, 610, %(m0)d, {seed: 9, bend: .12});
  box("v1", 630, %(y0)d, 330, 110, {seed: 11}); label("v1", 795, %(l0)d, "Vercel", {size: 56});
  draw("v1", %(host)s);
  sketch("v2", "skP"); arrow("v2", 450, %(m1)d, 610, %(m1)d, {seed: 13, bend: .12});
  box("v2", 630, %(y1)d, 330, 110, {seed: 15}); label("v2", 795, %(l1)d, "Supabase", {size: 56});
  draw("v2", %(supa)s);
''' % {"y0": ROWS[0], "y1": ROWS[1], "y2": ROWS[2], "l0": ROWS[0] + 72, "l1": ROWS[1] + 72, "l2": ROWS[2] + 72,
       "m0": ROWS[0] + 55, "m1": ROWS[1] + 55,
       "zh": "%.3f" % (t_zh - 0.3), "pam": "%.3f" % (t_pam - 0.3), "dum": "%.3f" % (t_dum - 0.3),
       "host": "%.3f" % (t_ver - 1.3), "supa": "%.3f" % (t_supa - 1.35)})
g.sfx("whoosh-short", h0)
g.sfx("pencil", t_zh - 0.3); g.sfx("pencil", t_pam - 0.3); g.sfx("pencil", t_dum - 0.3)
g.sfx("click-soft", t_ver - 0.1); g.sfx("click-soft", t_supa - 0.1)
g.matte("half1", round(h0 - 0.1, 3), round(h1 - h0 + 1.2, 3))
# the panel leaves under the rising cover (h1); for the captions the half ends
# where the cover starts, so words from there on sit in the ink band over the cover
F_START = S(u"а", 21.97) - 0.05
js(u"  /* half(%.3f, %.3f) */" % (h0, F_START + 0.06))
js(u'  tl.fromTo("#panel", {yPercent: -101}, X({yPercent: 0, duration: .85, ease: SLIDE}), %.3f);' % h0)
js(u'  tl.fromTo(PUSH, {y: 0}, X({y: 330, duration: .85, ease: SLIDE}), %.3f);' % h0)
js(u'  tl.to("#panel", {yPercent: -101, duration: .85, ease: SLIDE}, %.3f);' % h1)
js(u'  tl.to(PUSH, {y: 0, duration: .85, ease: SLIDE}, %.3f);' % h1)

# 4 · FULL — her current RUTA app (assets/screenshots, Dec 16 2026) in a phone ------
# Real screenshots, untouched, in our own phone frame (no bezel baked in):
#   «всі мої АІ функції в RUTA»  -> 60 the + menu (Сторіс / Карусель / Рілс / Threads), tap Рілс on «RUTA»
#   «різні моделі Claude»        -> 66 the reel Claude just wrote from her dump, chip Claude
#   «Whisper … голос в текст»    -> 62 her spoken dump turning into text, chip Whisper
# The old blue home screen is retired: never bring it back.
SHOTS = {"menu": "60-app-phone-03-create-menu.jpg", "ready": "66-app-phone-09-braindump-reel-ready.jpg",
         "dump": "62-app-phone-05-braindump-typing.jpg"}
os.makedirs(os.path.join(HERE, "assets", "ui"), exist_ok=True)
for _k, _f in SHOTS.items():
    shutil.copy(os.path.join(ROOT, "assets", "screenshots", _f), os.path.join(HERE, "assets", "ui", _f))
f0 = S(u"а", 21.97) - 0.05
f1 = S(u"І", 28.70) - 0.15
t_ai, t_ruta, t_mod, t_cl, t_wh = S(u"АІ", 23.54), S(u"в RUTA", 24.21), S(u"моделі", 25.57), S(u"Claude,", 25.97), S(u"Whisper,", 26.75)
t_tekst = S(u"текст", 28.27)
C.append(u"""
        <div id="stage">
          <div id="win" data-layout-allow-occlusion data-layout-allow-overlap>
            <img id="sMenu" data-layout-allow-occlusion src="assets/ui/%(menu)s">
            <img id="sReady" data-layout-allow-occlusion class="hid" src="assets/ui/%(ready)s">
            <img id="sDump" data-layout-allow-occlusion class="hid" src="assets/ui/%(dump)s">
            <i id="tap"></i>
          </div>
        </div>
        <div id="veil" class="hid"></div>
        <div id="chCl" class="ai hid" data-layout-allow-occlusion data-layout-allow-overlap style="top:820px">%(cl)s<span>Claude</span></div>
        <div id="chWh" class="ai hid" data-layout-allow-occlusion data-layout-allow-overlap style="top:820px">%(oa)s<span>Whisper</span><em>голос → текст</em></div>""" % dict(
    SHOTS, cl=mark("claude", 68), oa=mark("openai", 68)))
EXTRA += u"""
    #cover { background: radial-gradient(120% 80% at 50% 35%, #FFFFFF 0%, #F6EFEF 70%, #F1E7E7 100%); }
    #stage { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; perspective: 2600px;
             -webkit-mask-image: linear-gradient(#000 0, #000 1290px, transparent 1385px);
             mask-image: linear-gradient(#000 0, #000 1290px, transparent 1385px); }
    #veil { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px;
            background: radial-gradient(70% 40% at 50% 52%, rgba(255,255,255,.88), rgba(255,255,255,.55)); }
    #win { position: absolute; left: 0; top: 0; width: 1080px; height: 2337px; background: #fff;
           border-radius: 120px; overflow: hidden; border: 26px solid #1b1414;
           box-shadow: 0 2px 6px rgba(36,25,25,.10), 0 40px 100px rgba(36,25,25,.28);
           transform-origin: 0 0; will-change: transform; }
    #win img { position: absolute; left: 0; top: 0; width: 1080px; height: 2337px; }
    #tap { position: absolute; left: 578px; top: 1803px; width: 140px; height: 140px; border-radius: 50%;
           background: rgba(36,25,25,.28); opacity: 0; }
    .ai { position: absolute; left: 0; right: 0; margin: auto; width: max-content; display: flex; align-items: center;
          gap: 20px; padding: 26px 46px; border-radius: 999px; background: #fff; font-size: 60px; font-weight: 700;
          color: #241919; box-shadow: 0 1px 3px rgba(36,25,25,.10), 0 14px 36px rgba(36,25,25,.18); }
    .ai .mark { color: #7A1424; }
    .ai em { font-style: normal; font-weight: 500; font-size: 44px; color: #574142; margin-left: 6px; }
"""


def cam(px, py, sc, cx=540, cy=700):
    # the phone turns and scales about its own centre (540, 1168)
    return (round(cx - 540 - sc * (px - 540), 1), round(cy - 1168 - sc * (py - 1168), 1))


WIDE = (0.5,) + cam(540, 1168, 0.5)
BTN = (0.78,) + cam(560, 1700, 0.78, cy=760)      # the Рілс / Threads bubbles, bottom of the + menu
js(u"""
  gsap.set("#win", {transformOrigin: "540px 1168px"}); gsap.set("#tap", {scale: .4});
  gsap.set("#win", {x: %(wx)s, y: %(wy)s + 260, scale: %(ws)s * .86, rotationX: 26, rotationY: -18, rotationZ: 5});
  tl.to("#win", {x: %(wx)s, y: %(wy)s, scale: %(ws)s, rotationX: 10, rotationY: -12, rotationZ: 2, duration: 1.2, ease: "power3.out"}, %(f0)s + .35);
  tl.to("#win", {x: %(bx)s, y: %(by)s, scale: %(bs)s, rotationX: 4, rotationY: 6, rotationZ: 0, duration: 1.1, ease: "back.out(1.2)"}, %(ai)s - .55);
  tl.to("#tap", {opacity: 1, scale: 1, duration: .14, ease: "power2.out"}, %(ruta)s);
  tl.to("#tap", {opacity: 0, scale: 1.3, duration: .3, ease: "power1.out"}, %(ruta)s + .2);
  tl.to("#win", {x: %(wx)s, y: %(wy)s, scale: %(ws)s, rotationX: 6, rotationY: -6, rotationZ: 0, duration: 1.0, ease: "back.out(1.2)"}, %(mod)s - .6);
  tl.fromTo("#sReady", {autoAlpha: 0}, X({autoAlpha: 1, duration: .3}), %(mod)s - .45);
  fadein("#veil", %(cl)s - .1, .3);
  rise("#chCl", %(cl)s);
  sink("#chCl", %(wh)s - .2);
  tl.fromTo("#sDump", {autoAlpha: 0}, X({autoAlpha: 1, duration: .3}), %(wh)s - .3);
  rise("#chWh", %(wh)s);
  tl.to("#win", {rotationX: 8, rotationY: 8, rotationZ: -1, duration: 1.6, ease: "sine.inOut"}, %(wh)s);
  sink("#chWh", %(tekst)s - .1); tl.to("#veil", {autoAlpha: 0, duration: .35}, %(tekst)s - .1);
  full(%(f0)s, %(f1)s);
""" % {"wx": WIDE[1], "wy": WIDE[2], "ws": WIDE[0], "bx": BTN[1], "by": BTN[2], "bs": BTN[0],
       "f0": "%.3f" % f0, "f1": "%.3f" % f1, "ai": "%.3f" % t_ai, "ruta": "%.3f" % t_ruta, "mod": "%.3f" % t_mod,
       "cl": "%.3f" % (t_cl - 0.15), "wh": "%.3f" % (t_wh - 0.1), "tekst": "%.3f" % (S(u"голос", 27.79) + 0.25)})
g.sfx("whoosh-short", f0); g.sfx("whoosh-short", t_ai - 0.55); g.sfx("click-soft", t_ruta)
g.sfx("pop", t_cl - 0.15); g.sfx("pop", t_wh - 0.1); g.sfx("whoosh-short", f1)

# 5 · BEHIND — «Claude Code» --------------------------------------------------------
t_cc, e_cc = S(u"Claude", 31.03), E(u"Code.", 31.21)
B.append(u'        <div id="bw2" class="big hid" data-layout-allow-occlusion style="top:340px; font-size:175px">Claude Code</div>')
g.matte("b2", 29.6, 2.0)
js(u'  rise("#bw2", %.3f); sink("#bw2", %.3f);' % (S(u"навайбкодила", 29.93) + 0.05, 31.3))
g.sfx("whoosh-short", S(u"навайбкодила", 29.93) + 0.05)
BLACKOUT.append((t_cc - 0.03, e_cc + 0.05))

# 6 · MEME — her improvised flex right after «Claude Code»: deal with it ------------
g.meme(F, J, "35", 31.5, dur=0.85)

# 7 · CTA — the app she means, money, «Підпишись» ------------------------------------
t_rut2, t_gr, t_pid = S(u"RUTA,", 35.03), S(u"гроші", 36.77), S(u"то", 37.30)
F.append(u'''        <div id="rc" class="card hid" style="left:0; right:0; margin:auto; width:max-content; top:330px;
             padding:22px 40px; display:flex; align-items:center; gap:20px">
          <span style="width:64px;height:64px;border-radius:18px;background:#7A1424;color:#fff;font-weight:700;
                font-size:40px;display:flex;align-items:center;justify-content:center">R</span>
          <span style="font-size:56px;font-weight:700;letter-spacing:.02em;color:#241919">RUTA</span></div>''')
F.append(u'''        <div id="ctp" class="pill hid" style="left:0; right:0; margin:auto; width:max-content; top:1404px;
             font-size:50px; padding:28px 60px">Підпишись</div>''')
js(u'  pop("#rc", %.3f); sink("#rc", %.3f);' % (t_rut2 - 0.1, t_pid - 0.1))
js(u'  pop("#ctp", %.3f);' % (t_pid - 0.05))
g.sfx("pop", t_rut2 - 0.1); g.sfx("kaching", t_gr); g.sfx("pop", t_pid - 0.05)
BLACKOUT.append((t_pid - 0.05, DUR))


def main():
    chunks = g.chunks(CAPS)
    doc = g.document(title=u"Reel 78 — бекенд мого застосунку", plate="assets/base.mp4",
                     behind="\n".join(B), panel="\n".join(P), front="\n".join(F), cover="\n".join(C),
                     js="\n".join(J), chunks=chunks, blackout=BLACKOUT, extra_css=EXTRA)
    g.write(HERE, doc)
    print("index.html  %d caption chunks, %d sfx cues, %d mattes" % (len(chunks), len(g.cues), len(g.mattes)))
    print(" ".join(u"%s/%.2f" % (c["w"], c["s"]) for c in CAPS))


main()
