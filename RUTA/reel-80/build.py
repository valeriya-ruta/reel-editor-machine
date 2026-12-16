# -*- coding: utf-8 -*-
"""Reel 80 — «Що таке агент у Claude насправді?». Batch 2026-12-15 (raw
20261215_130102). STYLE.md §00 + her review of reel 61 (natural editing: one
meaningful moment per sentence group). Skeleton and idioms from reel-61 / reel-70.

Chain: behind «AI-агент» (cover) -> meme 34 on «розчарую» -> her punch-ins ->
FULL 1 Claude «Заплановані задачі»: нагадування / повторювана задача switch on
-> her «Твій Клод вже є агент» clean -> FULL 2 Claude «Customize»: інструкції,
контекст, памʼять, конектори, скіли tick on their words -> shuffle «змонтувати
відео» / «ідеї для контенту», each turns red when «він робить» -> meme 35 ->
behind «24/7» -> HALF the scheme: процеси -> ШІ, three agents talking to each
other struck out -> meme 60 -> CTA pill «Підпишись» in the subtitle band +
the slot «як реально використовувати ШІ в роботі».

usage: python3 build.py
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
sys.path.insert(0, HERE)
from gstyle import G, Words, load_caps  # noqa: E402
import ui  # noqa: E402

NN = "80"
DUR = float(open(os.path.join(HERE, "DUR")).read())
g = G(dur=DUR, reel=NN)
# her head top is high on this plate (y ≈ 390 punched in, 450 wide; +330 when
# pushed by the half): panel captions sit at top 580, the sketch above y 540
g.PANEL_TOP = 580

FIX = {
    # «в нього вже налаштовані інструкції» — whisper: «в ньому вже не лише в інструкції»
    u"ньому": u"нього", (u"не", 21.5): u"налаштовані", u"лише": None, u"в інструкції,": u"інструкції,",
    u"Коннектор": u"конектори,", u"Скумід!": u"скіли,",
    u"ви": u"він", u"кого": u"тебе", u"пречуєте": u"працює",
    u"Хорись": u"Хочеш", u"мотивати": u"змонтувати", (u"відео", 29.5): u"відео —", u"бідмонтуй": u"він монтує",
    u"Хочете": u"Хочеш", (u"контенту", 31.6): u"контенту —",
    u"рівну": u"рівно", u"Т.": u"те,",
    u"Я": u"я", (u"У", 45.5): u"і", (u"мене", 45.7): u"мені",
}
CAPS = load_caps(NN, FIX)
W = Words(CAPS)
S, E = W.s, W.e

B, P, F, C, J = [], [], [], [], []
BLACKOUT, PLACE, HALF = [], [], []


def js(s):
    J.append(s)


def cam(cx0, cy0, px, py, sc, cx=540, cy=760):
    """window turns and scales about its centre (cx0, cy0); put its point
    (px, py) at screen (cx, cy)"""
    return (round(cx - cx0 - sc * (px - cx0), 1), round(cy - cy0 - sc * (py - cy0), 1))


P.append(u'<svg class="sk" id="skP" data-layout-allow-occlusion width="1080" height="1240" viewBox="0 0 1080 1240"></svg>')
EXTRA = ui.CSS
g.cta_start = S(u"підпишись", 53.03) - 0.25     # «І підпишись на мене…»

# 1 · BEHIND — «AI-агент», the cover frame ------------------------------------
t_ai, e_ai = S(u"AI-агентів", 1.01), E(u"AI-агентів", 1.01)
t_ale = S(u"Але", 2.37)
B.append(u'        <div id="bw1" class="big hid" data-layout-allow-occlusion style="top:272px; font-size:200px">AI-агент</div>')
g.matte("b1", 0.0, round(t_ale + 0.7, 3))
js(u'  tl.set("#bw1", {autoAlpha: 1}, 0); sink("#bw1", %.3f);' % (t_ale + 0.3))
BLACKOUT.append((t_ai - 0.03, e_ai))

# meme 34 «хіханьки хаханьки закінчились» — right after «я тебе розчарую»
g.meme(F, J, "34", E(u"розчарую,", 2.79) + 0.1, dur=1.2)

# 2 · FULL 1 — Claude «Заплановані задачі»: нагадування, повторювана задача ----
f0 = S(u"Коли", 9.03) - 0.1
t_kor, t_nag, t_pov, t_zad = S(u"користуєшся", 9.50), S(u"нагадування", 12.22), S(u"повторювані", 12.94), S(u"задачі,", 13.44)
f1 = E(u"задачі,", 13.44) + 0.15
C.append(ui.TASKS)
O = (400, 260)
WIDE = (1.2,) + cam(*O, px=400, py=260, sc=1.2)
ROW0 = (1.6,) + cam(*O, px=485, py=150, sc=1.6)
ROW1 = (1.6,) + cam(*O, px=485, py=200, sc=1.6)
js(u"""
  gsap.set("#win1", {transformOrigin: "400px 260px"});
  gsap.set("#win1", {x: %(wx)s, y: %(wy)s + 220, scale: %(ws)s * .86, rotationX: 24, rotationY: -20, rotationZ: 5});
  tl.to("#win1", {x: %(wx)s, y: %(wy)s, scale: %(ws)s, rotationX: 9, rotationY: -12, rotationZ: 2, duration: 1.2, ease: "power3.out"}, %(f0).3f + .1);
  tl.to("#win1", {rotationX: 6, rotationY: -6, rotationZ: 1, duration: 1.4, ease: "sine.inOut"}, %(f0).3f + 1.3);
  tl.to("#win1", {x: %(ax)s, y: %(ay)s, scale: %(as)s, rotationX: 3, rotationY: 6, rotationZ: 0, duration: 1.1, ease: "power3.inOut"}, %(nag).3f - .9);
  tl.to("#tr0 .tg", {backgroundColor: "#7A1424", duration: .2}, %(nag).3f);
  tl.to("#tr0 .tg u", {x: 18, duration: .3, ease: "back.out(2)"}, %(nag).3f);
  tl.to("#win1", {x: %(bx)s, y: %(by)s, scale: %(bs)s, rotationX: -2, rotationY: 4, duration: .6, ease: "power3.inOut"}, %(pov).3f - .4);
  tl.to("#tr1 .tg", {backgroundColor: "#7A1424", duration: .2}, %(pov).3f + .1);
  tl.to("#tr1 .tg u", {x: 18, duration: .3, ease: "back.out(2)"}, %(pov).3f + .1);
  tl.to("#win1", {x: %(wx)s, y: %(wy)s, scale: %(ws)s, rotationX: 9, rotationY: 12, rotationZ: -2, duration: .9, ease: "power3.inOut"}, %(zad).3f);
  full(%(f0).3f, %(f1).3f);
  tl.set("#stage1", {autoAlpha: 0}, %(f1).3f + .9);
""" % {"wx": WIDE[1], "wy": WIDE[2], "ws": WIDE[0], "ax": ROW0[1], "ay": ROW0[2], "as": ROW0[0],
       "bx": ROW1[1], "by": ROW1[2], "bs": ROW1[0], "f0": f0, "f1": f1, "nag": t_nag, "pov": t_pov, "zad": t_zad})
g.sfx("whoosh-short", f0); g.sfx("whoosh-short", t_nag - 0.9); g.sfx("click", t_nag); g.sfx("click", t_pov + 0.1)
g.sfx("whoosh-short", f1)
BLACKOUT.append((t_nag - 0.03, E(u"повторювані", 12.94)))

# 3 · FULL 2 — Claude «Customize»: what makes it an agent, ticked on her words ---
g0 = S(u"неймовірного", 20.42) + 0.1
items = [S(u"інструкції,", 21.82), S(u"контекст,", 22.63), S(u"памʼять,", 23.27),
         S(u"конектори,", 23.95), S(u"скіли,", 24.73)]
g1 = S(u"працює", 26.35) - 0.1
C.append(ui.CUST % {"rows": ui.cust_rows()})
TOP = (1.6,) + cam(*O, px=485, py=200, sc=1.6)
BOT = (1.6,) + cam(*O, px=485, py=320, sc=1.6)
js(u"""
  gsap.set("#win2", {transformOrigin: "400px 260px"});
  gsap.set("#stage2", {autoAlpha: 0}); tl.set("#stage2", {autoAlpha: 1}, %(g0).3f - .05);
  gsap.set("#win2", {x: %(wx)s, y: %(wy)s + 240, scale: %(ws)s * .85, rotationX: 26, rotationY: 18, rotationZ: -5});
  tl.to("#win2", {x: %(tx)s, y: %(ty)s, scale: %(ts)s, rotationX: 8, rotationY: 10, rotationZ: -2, duration: 1.2, ease: "power3.out"}, %(g0).3f + .1);
  tl.to("#win2", {x: %(bx)s, y: %(by)s, scale: %(bs)s, rotationX: 3, rotationY: -6, rotationZ: 0, duration: 1.3, ease: "power3.inOut"}, %(i2).3f);
  tl.to("#win2", {x: %(wx)s, y: %(wy)s, scale: %(ws)s, rotationX: 9, rotationY: -12, rotationZ: 2, duration: 1.0, ease: "power3.inOut"}, %(i4).3f + .45);
""" % {"wx": WIDE[1], "wy": WIDE[2], "ws": WIDE[0], "tx": TOP[1], "ty": TOP[2], "ts": TOP[0],
       "bx": BOT[1], "by": BOT[2], "bs": BOT[0], "g0": g0, "i2": items[2] - 0.2, "i4": items[4]})
for i, t in enumerate(items):
    js(u'  tl.to("#cr%d .ok", {backgroundColor: "#7A1424", borderColor: "#7A1424", duration: .2}, %.3f);'
       u' tl.to("#cr%d .ok span", {opacity: 1, duration: .15}, %.3f);'
       u' tl.fromTo("#cr%d", {boxShadow: "0 0 0 0 rgba(122,20,36,0)"}, X({boxShadow: "0 0 0 5px rgba(122,20,36,.16)", duration: .3, yoyo: true, repeat: 1}), %.3f);'
       % (i, t, i, t, i, t))
    g.sfx("click-soft", t)
js(u'  full(%.3f, %.3f);' % (g0, g1))
g.sfx("whoosh-short", g0); g.sfx("whoosh-short", g1)
BLACKOUT.append((items[0] - 0.03, E(u"скіли,", 24.73)))

# 4 · ABOVE — what she asks for, one slot; red when «він робить» it -----------
R = [(u"змонтувати відео", S(u"змонтувати", 29.10) - 0.1, S(u"він монтує", 30.08)),
     (u"ідеї для контенту", S(u"ідеї", 31.35) - 0.1, S(u"придумує", 32.31))]
for i, (txt, t, d) in enumerate(R):
    F.append(u'        <div id="r%d" class="shuf hid" style="top:296px"><span class="chip"><i></i>%s</span></div>' % (i, txt))
    js(u'  tl.to("#r%d .chip", {backgroundColor: "#7A1424", borderColor: "#7A1424", color: "#FFFFFF", duration: .25}, %.3f);'
       u' tl.to("#r%d .chip i", {backgroundColor: "#FFFFFF", duration: .25}, %.3f);' % (i, d, i, d))
    g.sfx("pop", t); g.sfx("click-soft", d)
js(u'  shuffle(["#r0", "#r1"], [%.3f, %.3f], %.3f);' % (R[0][1], R[1][1], E(u"контенту.", 33.01) + 0.3))

# meme 35 (deal-with-it hamster) — «і додатково шукати нічого не треба»
g.meme(F, J, "35", E(u"треба.", 38.38) + 0.1, dur=1.1)

# 5 · BEHIND — «24/7» ------------------------------------------------------------
t_24, e_7 = S(u"24", 41.35), E(u"7", 42.17)
B.append(u'        <div id="bw2" class="big hid" data-layout-allow-occlusion style="top:272px; font-size:230px">24/7</div>')
g.matte("b2", round(t_24 - 0.6, 3), round(e_7 - t_24 + 1.3, 3))
js(u'  rise("#bw2", %.3f); sink("#bw2", %.3f);' % (t_24 - 0.35, e_7 + 0.35))
g.sfx("whoosh-short", t_24 - 0.35)
BLACKOUT.append((t_24 - 0.03, e_7))

# 6 · HALF — the scheme: процеси -> ШІ; agents talking to each other, struck ----
k0 = S(u"всі", 43.20) - 0.3
k1 = E(u"собою.", 48.23) - 0.1
HALF.append((k0, k1))
t_pro, t_shi, t_ag, t_sp, t_neb = (S(u"процеси", 43.49), S(u"штучному", 44.48), S(u"агентів,", 46.75),
                                    S(u"що спілкуються", 47.33), S(u"собою.", 48.23))
js(u'''
  sketch("s1", "skP"); box("s1", 60, 330, 230, 110, {seed: 3}); label("s1", 175, 398, "процеси", {size: 44});
  draw("s1", %.3f);
  sketch("s2", "skP"); arrow("s2", 300, 385, 420, 385, {seed: 5, bend: .12});
  box("s2", 425, 330, 130, 110, {seed: 7, fill: true}); label("s2", 490, 398, "ШІ", {size: 52});
  draw("s2", %.3f);
  sketch("s3", "skP"); box("s3", 630, 300, 170, 84, {seed: 9}); label("s3", 715, 354, "агент", {size: 40});
  box("s3", 860, 300, 170, 84, {seed: 11}); label("s3", 945, 354, "агент", {size: 40});
  box("s3", 745, 448, 170, 84, {seed: 13}); label("s3", 830, 502, "агент", {size: 40});
  draw("s3", %.3f, .3);
  sketch("s4", "skP"); ln("s4", 800, 342, 860, 342, {seed: 15}); ln("s4", 715, 384, 790, 448, {seed: 17});
  ln("s4", 945, 384, 870, 448, {seed: 19});
  draw("s4", %.3f, .25);
  sketch("s5", "skP"); ln("s5", 620, 290, 1040, 540, {stroke: "#7A1424", strokeWidth: 7, seed: 21});
  ln("s5", 620, 540, 1040, 290, {stroke: "#7A1424", strokeWidth: 7, seed: 23});
  draw("s5", %.3f, .25);
  erase("s1", %.3f); erase("s2", %.3f); erase("s3", %.3f); erase("s4", %.3f); erase("s5", %.3f);
''' % (t_pro - 0.3, t_shi - 0.3, t_ag - 0.3, t_sp - 0.1, t_neb, k1, k1, k1, k1, k1))
g.sfx("whoosh-short", k0); g.sfx("click-soft", t_pro); g.sfx("click-soft", t_shi); g.sfx("pop", t_ag); g.sfx("click", t_neb)

# meme 60 (conspiracy board) — the agents «що спілкуються між собою»
g.meme(F, J, "60", k1 + 0.9, dur=1.2)     # once the panel is gone

# 7 · CTA — «Підпишись» in the subtitle band; what for, in the slot above --------
t_pidp = S(u"підпишись", 53.03)
F.append(u'''        <div id="ctp" class="pill hid" style="left:0; right:0; margin:auto; width:max-content; top:1404px;
             font-size:46px; padding:28px 56px">Підпишись</div>''')
F.append(u'        <div id="cw" class="shuf hid" style="top:296px"><span class="chip"><i></i>як реально використовувати ШІ в роботі</span></div>')
js(u'  pop("#ctp", %.3f);' % (t_pidp - 0.1))
js(u'  shuffle(["#cw"], [%.3f], %.3f);' % (S(u"як", 54.49) - 0.1, DUR + 1))
g.sfx("pop", t_pidp - 0.1); g.sfx("pop", S(u"як", 54.49) - 0.1)
BLACKOUT.append((t_pidp - 0.05, DUR))

# ---------------------------------------------------------------- half screens + their mattes
for i, (a, b) in enumerate(HALF):
    g.matte("half%d" % (i + 1), round(a - 0.1, 3), round(b - a + 1.2, 3))
    js("  half(%.3f, %.3f);" % (a, b))


def main():
    chunks = g.chunks(CAPS, place=PLACE)
    doc = g.document(title=u"Reel 80 — агент у Claude", plate="assets/base.mp4",
                     behind="\n".join(B), panel="\n".join(P), front="\n".join(F), cover="\n".join(C),
                     js="\n".join(J), chunks=chunks, blackout=BLACKOUT, extra_css=EXTRA)
    g.write(HERE, doc)
    print("index.html  %d caption chunks, %d sfx cues, %d mattes" % (len(chunks), len(g.cues), len(g.mattes)))
    if "-v" in sys.argv:
        print(" ".join(u"%s/%.2f" % (c["w"], c["s"]) for c in CAPS))


main()
