# -*- coding: utf-8 -*-
"""Reel 84 — «Як налаштуватися на зйомку / розтрусити себе». Posts Thu 3 Dec.
Batch 2026-12-02 (raw 20261202_123042). Not in RUTA: script written from her
take. Level: normal, but a personal / comedy reel — behind-me words, her
punch-ins and memes carry it; small cards only where they carry information.

The warm-up (plate ≈ 36.8-61.7: shaking loose, «О-о-о», «На-а-а!») IS the
content: captions only, no graphics; one meme right after it.

Beats: behind «Як не боятись камери?» (the hook, the cover) -> card «20–25 рілсів» -> battery
full «у рілсах», drains on «не енергійна» -> [warm-up, clean] -> meme 49 after
«Це допомагає!» -> teleprompter card on «зчитувати з суфлера», Claude mark on
«Claude» -> meme 07 after «крінжово» -> behind «АКТОРИ» -> Zoom call card,
struck on «а в рілсах ні» -> voice waveform: flat on «на-на-на … штучний
інтелект», comes alive on «емоцію» -> CTA pill «Підпишись».

usage: python3 build.py   (then mattes, sfx mix — see BUILD-BRIEF.md)
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gstyle import G, Words, load_caps, mark  # noqa: E402

NN = "84"
DUR = 114.383          # (3432 plate frames - 0.5) / 30
g = G(dur=DUR, reel=NN)

FIX = {
    u"втретій,": u"в Threads,",
    (u"подуватень,", 11.2): u"по двадцять,", u"подуватень": u"по двадцять",
    (u"Я", 12.7): u"п'ять", u"трилсів,": u"рілсів.",
    (u"у", 31.4): None,
    # 50.5-51.6: unclear mumble inside the warm-up — footage kept, no caption
    (u"то", 50.5): None, u"подивусь": None, u"таку": None, u"компанію.": None,
    u"енергійніше,": u"енергійніша,",
    (u"а я", 63.3): u"але,", (u"бачила,", 63.5): u"бачите,", (u"що", 64.0): u"я ж",
    (u"я червона.", 64.5): u"червона.",
    u"Йоцебся!": u"І оце все", u"Допомагаємо": u"допомагає", (u"І не", 67.1): u"мені",
    u"Драбо": u"Треба",
    u"тісвий": u"ти своє", u"нананананан": u"«на-на-на-на»,", u"Будуть": u"будеш",
    u"мій клинж": u"мій крінж",
}
CAPS = load_caps(NN, FIX)
W = Words(CAPS)
S, E = W.s, W.e

B, P, F, C, J = [], [], [], [], []
BLACKOUT = []
NO_PAINT = [tuple(x) for x in json.load(open(os.path.join(ROOT, "work", "r" + NN, "cut.json")))["no_paint"]]
WARMUP = (36.83, 61.73)          # her warm-up on the plate: captions only


def js(s):
    J.append(s)


def clear(t0, t1, what):
    for a, b in list(NO_PAINT) + [WARMUP]:
        assert t1 <= a or t0 >= b, "%s %.2f-%.2f paints over %.2f-%.2f" % (what, t0, t1, a, b)


g.cta_start = S(u"Якщо", 107.1)

EXTRA = u'''
    .glass { position: absolute; border-radius: 36px; background: rgba(255,255,255,.62);
             -webkit-backdrop-filter: blur(22px) saturate(1.5); backdrop-filter: blur(22px) saturate(1.5);
             box-shadow: inset 0 1px 0 rgba(255,255,255,.85), inset 0 0 0 1px rgba(255,255,255,.45),
                         0 12px 36px rgba(36,25,25,.16); }
    .top { left: 0; right: 0; margin: auto; width: max-content; top: 310px; }
    /* 20–25 */
    #n1 { padding: 18px 40px 20px; display: flex; align-items: baseline; gap: 20px; }
    #n1 .num { font-size: 130px; }
    #n1 .u { font-size: 54px; font-weight: 500; color: #574142; }
    /* battery */
    #bat { padding: 22px 34px; display: flex; align-items: center; gap: 26px; }
    #bat .bt { width: 200px; height: 98px; border: 6px solid #241919; border-radius: 16px; padding: 6px;
               display: flex; gap: 6px; position: relative; }
    #bat .bt::after { content: ""; position: absolute; right: -18px; top: 28px; width: 11px; height: 30px;
                      border-radius: 0 5px 5px 0; background: #241919; }
    #bat .bt i { flex: 1; border-radius: 5px; background: #7A1424; display: block; }
    #bat .lb { position: relative; width: 250px; height: 66px; font-size: 54px; font-weight: 500; color: #241919; }
    #bat .lb span { position: absolute; left: 0; top: 0; white-space: nowrap; }
    /* teleprompter */
    #tp { width: 780px; padding: 24px 36px 26px; }
    #tp .hd { display: flex; align-items: center; gap: 14px; font-size: 36px; font-weight: 500; color: #574142; }
    #tp .hd b { width: 20px; height: 20px; border-radius: 50%; background: #7A1424; display: inline-block; }
    #tp .hd .cl { margin-left: auto; color: #7A1424; display: flex; }
    #tp .vw { height: 120px; overflow: hidden; margin-top: 14px; position: relative; }
    #tp .ls { position: absolute; left: 0; right: 0; top: 0; }
    #tp .ls i { display: block; height: 22px; border-radius: 11px; background: #E4D8D8; margin: 0 0 20px; }
    #tp .ls i.on { background: #241919; }
    /* zoom call */
    #zm { padding: 18px 22px; }
    #zm .hd { font-size: 36px; font-weight: 700; color: #241919; margin: 0 0 12px 4px; letter-spacing: -0.01em; }
    #zm .gr { display: flex; gap: 10px; }
    #zm .tl { width: 210px; height: 128px; border-radius: 14px; background: #3A3030; position: relative; }
    #zm .tl u { position: absolute; left: 50%; top: 50%; width: 60px; height: 60px; margin: -30px 0 0 -30px;
                border-radius: 50%; background: #8C7A7A; }
    #zm .tl.me { box-shadow: 0 0 0 4px #7A1424; }
    #zm .st { position: absolute; left: -10px; right: -10px; top: 50%; height: 10px; margin-top: -5px;
              border-radius: 5px; background: #7A1424; transform-origin: 0 50%; }
    #zm .stw { position: absolute; left: 0; right: 0; top: 0; bottom: 0; transform: rotate(-9deg); }
    /* voice waveform */
    #wv { padding: 22px 30px; display: flex; align-items: center; gap: 22px; }
    #wv b { width: 28px; height: 28px; border-radius: 50%; background: #7A1424; flex: none; }
    #wv .bars { display: flex; align-items: center; gap: 10px; height: 140px; }
    #wv .bars i { display: block; width: 13px; height: 140px; border-radius: 7px; background: #241919;
                  transform: scaleY(.12); }
'''

# 1 · BEHIND — the hook as the cover, on screen from frame 0: «Як не боятись камери?»
# (her note 2026-12-02: the cover is THIS reel's hook; two lines, top 290, 125 px like
# reel 85; inside x 90-900. Her head top is ≈ y 420-440 in the first half second,
# ≈ 500 from 1.0 s, ≈ 600 by 5 s — the second line clears her hair from 1.0 s.)
t_kam, e_kam, t_i = S(u"камери", 5.9), E(u"камери", 5.9), S(u"І", 7.4)
B.append(u'        <div id="bw1" class="big" data-layout-allow-occlusion style="top:290px; left:90px; width:810px; font-size:125px">Як не боятись<br>камери?</div>')
b1b = t_i - 0.1
g.matte("b1c", 0.0, round(b1b + 0.05, 3))
js(u'  tl.set("#bw1", {autoAlpha: 1}, 0); sink("#bw1", %.3f);' % (b1b - 0.35))
BLACKOUT.append((t_kam - 0.03, e_kam))

# 2 · ABOVE — «20–25 рілсів» ---------------------------------------------------
t_pach, t_20, t_25 = S(u"пачками,", 10.4), S(u"по двадцять,", 11.2), S(u"п'ять", 12.7)
F.append(u'''        <div id="n1" class="card top hid"><span class="num">20<span id="n25" class="hid">–25</span></span><span class="u">рілсів</span></div>''')
js(u'  pop("#n1", %.3f); fadein("#n25", %.3f, .25); out("#n1", %.3f);'
   % (t_20 - 0.05, t_25 - 0.05, S(u"І я вам", 14.0) - 0.35))
g.sfx("pop", t_20 - 0.05); g.sfx("click-soft", t_25 - 0.05)

# 3 · ABOVE — battery: full «у рілсах», drains on «не енергійна» -------------------
t_rils, t_ne, t_real, t_meni = S(u"рілсах", 15.6), S(u"не", 18.9), S(u"реальному", 20.0), S(u"Мені,", 20.7)
F.append(u'''        <div id="bat" class="card top hid"><div class="bt"><i></i><i></i><i></i><i></i></div>
          <div class="lb"><span id="lb1">у рілсах</span><span id="lb2" class="hid">в житті</span></div></div>''')
js(u'''  rise("#bat", %.3f);
  tl.to("#bat .bt i:nth-child(4)", {autoAlpha: 0, duration: .12}, %.3f);
  tl.to("#bat .bt i:nth-child(3)", {autoAlpha: 0, duration: .12}, %.3f);
  tl.to("#bat .bt i:nth-child(2)", {autoAlpha: 0, duration: .12}, %.3f);
  tl.to("#lb1", {autoAlpha: 0, y: -20, duration: .2}, %.3f); tl.fromTo("#lb2", {autoAlpha: 0, y: 20}, X({autoAlpha: 1, y: 0, duration: .25}), %.3f);
  tl.to("#bat .bt i:nth-child(1)", {keyframes: {opacity: [1, .25, 1, .25, 1]}, duration: .6, ease: "none"}, %.3f);
  sink("#bat", %.3f);''' % (t_rils - 0.2, t_ne, t_ne + 0.18, t_ne + 0.36, t_real - 0.1, t_real - 0.05,
                             t_real + 0.3, t_meni - 0.35))
g.sfx("pop", t_rils - 0.2); g.sfx("click-soft", t_ne); g.sfx("click-soft", t_real - 0.05)

# 4 · the warm-up: nothing on it. MEME 49 «справка шо в голові вавка» right after
# «Це допомагає!» (the sounds end; her next line starts at «Допомагає вийти»)
t_dopv = S(u"Допомагає", 59.8)
m1 = 58.55
assert m1 + 1.15 < t_dopv, t_dopv
g.meme(F, J, "49", m1, dur=1.15)

# 5 · ABOVE — the teleprompter: «зчитувати з суфлера … про Claude» ---------------
t_zch, t_sufl, t_cl, t_tomu = S(u"зчитувати", 69.2), S(u"суфлера", 69.9), S(u"Claude.", 72.2), S(u"Тому", 72.5)
F.append(u'''        <div id="tp" class="card top hid" style="padding:24px 36px 26px">
          <div class="hd"><b></b>Суфлер<span class="cl hid" id="tpc">%s</span></div>
          <div class="vw"><div class="ls"><i style="width:92%%"></i><i class="on" style="width:78%%"></i><i style="width:88%%"></i><i style="width:64%%"></i><i style="width:90%%"></i><i style="width:72%%"></i><i style="width:84%%"></i><i style="width:58%%"></i></div></div>
        </div>''' % mark("claude", 44))
clear(t_zch - 0.25, t_tomu, "teleprompter")
js(u'''  rise("#tp", %.3f);
  tl.to("#tp .ls", {y: -210, duration: %.3f, ease: "none"}, %.3f);
  pop("#tpc", %.3f);
  out("#tp", %.3f);''' % (t_zch - 0.25, t_cl - t_sufl, t_sufl, t_cl - 0.05, t_tomu + 0.05))
g.sfx("pop", t_zch - 0.25); g.sfx("click-soft", t_cl - 0.05)

# 6 · MEME 07 side-eye after «крінжово,» (a 1 s pause before «я пожалкую»)
t_ya = S(u"я", 76.0)
m2 = 75.05
assert m2 + 0.85 < t_ya, t_ya
g.meme(F, J, "07", m2, dur=0.85)

# 7 · BEHIND — «АКТОРИ» on «ми актори. Ми не експерти.» ----------------------------
t_akt, e_eksp = S(u"актори.", 84.4), E(u"експерти.", 85.6)
B.append(u'        <div id="bw2" class="big hid" data-layout-allow-occlusion style="top:495px; font-size:215px">Актори</div>')
b2a, b2b = t_akt - 0.3, e_eksp + 0.05
g.matte("b2", round(b2a - 0.1, 3), round(b2b - b2a + 0.6, 3))
js(u'  rise("#bw2", %.3f); sink("#bw2", %.3f);' % (b2a, b2b - 0.2))
g.sfx("whoosh-short", b2a)
BLACKOUT.append((t_akt - 0.03, E(u"актори.", 84.4)))

# 8 · ABOVE — a Zoom call: «на зумі можна бути експертом … а в рілсах ні» --------
t_zum, t_ril2, t_ni, t_tomu2 = S(u"зумі", 86.9), S(u"в рілсах", 90.7), S(u"ні.", 91.4), S(u"Тому", 91.8)
F.append(u'''        <div id="zm" class="card top hid"><div class="hd">Zoom</div>
          <div class="gr"><div class="tl"><u></u></div><div class="tl me"><u></u></div><div class="tl"><u></u></div></div>
          <span class="stw"><i class="st"></i></span></div>''')
js(u'''  gsap.set("#zm .st", {scaleX: 0});
  rise("#zm", %.3f);
  tl.fromTo("#zm .st", {scaleX: 0}, X({scaleX: 1, duration: .25, ease: "power2.out"}), %.3f);
  tl.to("#zm", {keyframes: {x: [0, -10, 9, -5, 2, 0]}, duration: .3, ease: "none"}, %.3f);
  sink("#zm", %.3f);''' % (t_zum - 0.3, t_ni - 0.1, t_ni - 0.1, t_tomu2 - 0.05))
g.sfx("pop", t_zum - 0.3); g.sfx("click", t_ni - 0.1)

# 9 · ABOVE — her voice: flat on «на-на-на … штучний інтелект», alive on «емоцію» --
t_na, t_emo, e_emo2, t_i2 = S(u"«на-на-на-на»,", 95.0), S(u"емоцію.", 100.8), E(u"емоціями!", 103.0), S(u"І,", 104.0)
NB = 26
F.append(u'        <div id="wv" class="card top hid"><b></b><div class="bars">%s</div></div>' % ("<i></i>" * NB))
import random  # noqa: E402
rnd = random.Random(84)
steps = []
t = t_emo - 0.05
while t < e_emo2 - 0.2:
    steps.append(t)
    t += 0.28
L = [u'  rise("#wv", %.3f);' % (t_na - 0.3)]
for k, t in enumerate(steps):
    hs = [round(rnd.uniform(.25, 1.0) * (1 - abs(i - NB / 2.0) / (NB * 0.75)), 2) for i in range(NB)]
    L.append(u'  tl.to("#wv .bars i", {scaleY: function (i) { return %s[i]; }, duration: .26, ease: "%s"}, %.3f);'
             % (json.dumps(hs), "back.out(2)" if k == 0 else "sine.inOut", t))
L.append(u'  tl.to("#wv .bars i", {scaleY: .12, duration: .25}, %.3f);' % (steps[-1] + 0.28))
L.append(u'  sink("#wv", %.3f);' % (min(e_emo2 + 0.2, t_i2 - 0.3)))
js(u"\n".join(L))
clear(t_na - 0.3, e_emo2 + 0.2, "waveform")
g.sfx("pop", t_na - 0.3); g.sfx("whoosh-short", t_emo - 0.05)

# 10 · CTA — «Підпишись» pill above her head; captions stay (her funny last line) --
t_pid = S(u"підпишіться,", 108.5)
F.append(u'        <div id="ctp" class="pill hid" style="left:0; right:0; margin:auto; width:max-content; top:320px; font-size:60px; padding:30px 72px">Підпишись</div>')
js(u'  pop("#ctp", %.3f);' % (t_pid - 0.1))
g.sfx("pop", t_pid - 0.1)


def main():
    chunks = g.chunks(CAPS)
    doc = g.document(title=u"Reel 84 — як налаштуватися на зйомку", plate="assets/base.mp4",
                     behind="\n".join(B), panel="\n".join(P), front="\n".join(F), cover="\n".join(C),
                     js="\n".join(J), chunks=chunks, blackout=BLACKOUT, extra_css=EXTRA)
    g.write(HERE, doc)
    print("index.html  %d caption chunks, %d sfx cues, %d mattes, memes %s"
          % (len(chunks), len(g.cues), len(g.mattes), [m[0] for m in g.memes]))
    if "--words" in sys.argv:
        print(" ".join(u"%s/%.1f" % (c["w"], c["s"]) for c in CAPS))


main()
