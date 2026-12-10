# -*- coding: utf-8 -*-
"""Reel 92 — «Чому я прошу Claude робити каруселі, які можна редагувати, а не картинки?».
Posts Sun 13 Dec 2026. Batch 2026-12-02 (raw 20261202_125204), level: normal
(the locked reel-61 look). STYLE.md §00 + her review of reel 61.

Chain: behind «Каруселі, які / можна редагувати» (cover frame) -> glass card:
her client's carousel, three slides, each a flat JPEG (badges on «джипек»,
the slides tick through on «кожен слайд») -> meme side-eye -> HALF 1 the
scheme: JPEG = картинка vs дизайн-артефакт ≈ Figma / Canva, JPEG struck on
«редагувати» -> meme «deal with it» on «не треба нічого складного» -> glass
Claude prompt bar: «Зроби мені дизайн в дизайн-артефакті» types as she says
it, sent -> FULL: the design artifact as a platform-ad sequence (the title
text selected and retyped on «будь-який текст», the background colour changed
on «вносити зміни», a comment pinned on «коментувати», wide on «справжнім
дизайном») -> CTA pill «Підпишись».

usage: python3 build.py   (then: sh work/b1021/mattes.sh 92; python3 tools/sfx.py mix 92)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gstyle import G, Words, load_caps, mark  # noqa: E402

NN = "92"
DUR = 46.45            # (1394 plate frames - 0.5) / 30, floored
g = G(dur=DUR, reel=NN)
g.PANEL_TOP = 730

FIX = {
    u"джипек.": u"JPEG.", u"можуть": u"можна", u"спогінародовувати": u"спокійно",
    (u"будь", 37.2): u"будь-який", (u"який", 37.5): None, u"всім": u"з цим",
    (u"і", 33.7): u"І",
}
CAPS = load_caps(NN, FIX)
# «спокійно редагувати»: whisper heard one long token, split it in two
for i, c in enumerate(CAPS):
    if c["w"] == u"спокійно":
        m = round((c["s"] + c["e"]) / 2, 3)
        CAPS.insert(i + 1, dict(c, w=u"редагувати", s=m))
        c["e"] = round(m - 0.02, 3)
        break
W = Words(CAPS)
S, E = W.s, W.e
g.cta_start = S(u"Якщо", 42.53)

B, P, F, C, J = [], [], [], [], []
BLACKOUT, PLACE, HALF = [], [], []


def js(s):
    J.append(s)


P.append(u'<svg class="sk" id="skP" data-layout-allow-occlusion width="1080" height="1240" viewBox="0 0 1080 1240"></svg>')
EXTRA = u""

# 1 · BEHIND — the cover: «Каруселі, які можна редагувати» --------------------------
B.append(u'        <div id="bw1" class="big hid" data-layout-allow-occlusion style="top:300px; font-size:100px">'
         u'Каруселі, які<br>можна редагувати</div>')
g.matte("b1", 0.0, 3.0)
js(u'  rise("#bw1", %.3f); sink("#bw1", %.3f);' % (0.1, S(u"про", 2.31) + 0.15))
g.sfx("whoosh-short", 0.1)

# 2 · ABOVE — glass card: her client's carousel, every slide a flat JPEG --------------
t_zv, t_jpeg, t_kart, t_kozh, t_sl = S(u"звичайний", 6.13), S(u"JPEG.", 6.85), S(u"картинка", 7.80), S(u"кожен", 8.50), E(u"слайд.", 8.80)
SL = u""
for i in range(3):
    SL += (u'<div class="jp" id="jp%d"><div class="jt"><span></span><span></span></div>'
           u'<div class="jl"></div><div class="jl s"></div><div class="jl"></div>'
           u'<em id="jb%d">JPEG</em></div>' % (i, i))
F.append(u'        <div id="jc" class="glass hid">%s</div>' % SL)
EXTRA += u"""
    #jc { left: 125px; top: 300px; width: 830px; height: 245px; padding: 26px; display: flex; gap: 22px; }
    .jp { position: relative; flex: 1; border-radius: 18px; background: #F3E4E4; padding: 22px 20px;
          box-shadow: 0 1px 3px rgba(36,25,25,.10); overflow: hidden; }
    .jt span { display: block; height: 20px; border-radius: 6px; background: #7A1424; margin-bottom: 10px; width: 88%; }
    .jt span + span { width: 60%; }
    .jl { height: 12px; border-radius: 6px; background: #D9C3C3; margin-top: 14px; width: 92%; }
    .jl.s { width: 70%; }
    .jp em { position: absolute; right: 12px; bottom: 12px; font-style: normal; font-size: 24px; font-weight: 700;
             letter-spacing: .04em; color: #fff; background: #241919; border-radius: 10px; padding: 6px 12px; opacity: 0; }
"""
js(u'  rise("#jc", %.3f);' % (t_zv - 0.25))
for i in range(3):
    js(u'  tl.fromTo("#jb%d", {opacity: 0, scale: .6}, X({opacity: 1, scale: 1, duration: .4, ease: POP}), %.3f);' % (i, t_jpeg + 0.1 * i))
    # «картинка на кожен слайд»: the slides tick through one by one
    js(u'  tl.to("#jp%d", {y: -14, duration: .16, yoyo: true, repeat: 1, ease: "power1.out"}, %.3f);' % (i, t_kozh - 0.1 + 0.16 * i))
js(u'  sink("#jc", %.3f);' % (t_sl - 0.25))
g.sfx("pop", t_zv - 0.25); g.sfx("click-soft", t_jpeg)

# 3 · MEME — side-eye: a carousel that is just pictures -----------------------------
g.meme(F, J, "07", t_sl + 0.12, dur=1.05)

# 4 · HALF 1 — the scheme: JPEG is a picture, the design artifact edits like Figma -----
h1a = S(u"не всі", 11.45) - 0.15
h1b = E(u"Canva.", 18.28) + 0.2
HALF.append((h1a, h1b))
t_dart, t_red, t_fig, t_canva = S(u"дизайн-артефакт.", 13.96), S(u"редагувати,", 15.82), S(u"Figma", 17.64), S(u"Canva.", 18.28)
js(u'''
  sketch("a1", "skP"); box("a1", 80, 300, 340, 150, {seed: 3});
  label("a1", 250, 396, "JPEG", {size: 62});
  label("a1", 250, 510, "картинка", {size: 46});
  draw("a1", %.3f);
  sketch("a2", "skP"); box("a2", 600, 300, 400, 150, {seed: 7, fill: true});
  label("a2", 800, 382, "дизайн-", {size: 46}); label("a2", 800, 436, "артефакт", {size: 46});
  draw("a2", %.3f);
  sketch("a3", "skP"); ln("a3", 110, 320, 390, 430, {stroke: "#7A1424", strokeWidth: 7, seed: 9});
  ln("a3", 110, 430, 390, 320, {stroke: "#7A1424", strokeWidth: 7, seed: 13});
  draw("a3", %.3f, .3);
  sketch("a4", "skP"); label("a4", 800, 515, "редагується", {size: 46, color: "#7A1424"});
  draw("a4", %.3f);
  sketch("a5", "skP"); label("a5", 800, 590, "≈ Figma", {size: 50});
  draw("a5", %.3f);
  sketch("a6", "skP"); label("a6", 800, 650, "≈ Canva", {size: 50});
  draw("a6", %.3f);
  erase("a1", %.3f); erase("a2", %.3f); erase("a3", %.3f); erase("a4", %.3f); erase("a5", %.3f); erase("a6", %.3f);
''' % (h1a + 0.55, t_dart - 0.5, t_red - 0.05, t_red + 0.25, t_fig - 0.1, t_canva - 0.1,
       h1b, h1b, h1b, h1b, h1b, h1b))
g.sfx("whoosh-short", h1a); g.sfx("click", t_red); g.sfx("click-soft", t_fig); g.sfx("click-soft", t_canva)

# 5 · MEME — «deal with it» on «не треба нічого складного» ---------------------------
g.meme(F, J, "35", E(u"складного,", 23.14) + 0.08, dur=1.05)

# 6 · ABOVE — glass Claude prompt bar: the exact phrase types as she says it --------
t_skazhy, t_zroby, e_dart = S(u"скажи:", 30.19), S(u"зроби", 30.87), E(u"дизайн-артефакті.", 32.37)
PROMPT = u"Зроби мені дизайн в дизайн-артефакті"
F.append(u'''        <div id="pb" class="glass hid"><span class="pbm">%s</span>
          <span class="pbt"><span id="pbx">%s</span><i id="pbc"></i></span>
          <span id="pbs" class="pbs">&#8593;</span></div>''' % (mark("claude", 40), PROMPT))
EXTRA += u"""
    #pb { left: 100px; top: 330px; width: 880px; padding: 26px 26px 26px 30px; display: flex; align-items: center; gap: 20px; }
    .pbm { color: #D97757; flex: none; }
    .pbt { flex: 1; font-size: 34px; font-weight: 500; color: #241919; line-height: 1.25; white-space: nowrap; overflow: hidden; }
    #pbx { display: inline-block; vertical-align: bottom; overflow: hidden; max-width: 0; white-space: nowrap; }
    #pbc { display: inline-block; width: 3px; height: 38px; background: #241919; vertical-align: bottom; margin-left: 2px; }
    .pbs { flex: none; width: 62px; height: 62px; border-radius: 50%; background: #7D7272; color: #fff;
           font-size: 34px; font-weight: 700; display: flex; align-items: center; justify-content: center; }
"""
js(u'''
  rise("#pb", %.3f);
  tl.to("#pbx", {maxWidth: 640, duration: %.3f, ease: "steps(36)"}, %.3f);
  tl.to("#pbs", {backgroundColor: "#7A1424", duration: .15}, %.3f);
  tl.to("#pbs", {scale: .86, duration: .1, yoyo: true, repeat: 1}, %.3f);
  sink("#pb", %.3f);
''' % (t_skazhy - 0.3, e_dart - t_zroby, t_zroby, e_dart, e_dart + 0.15, e_dart + 0.45))
g.sfx("pop", t_skazhy - 0.3); g.sfx("typing", t_zroby); g.sfx("click", e_dart + 0.15)
BLACKOUT.append((t_zroby - 0.03, e_dart))       # the bar says it as she does

# 7 · FULL — the design artifact as a platform-ad sequence ----------------------------
# No screenshot of hers: a clean design-tool canvas (Claude design artifact) with a
# carousel slide, a slide strip, and three tools (text, colour, comment) — the three
# things she names. Window pixels 800 x 540.
f0 = S(u"Клод", 33.91) - 0.2
f1 = min(E(u"дизайном.", 41.88) - 0.25, g.cta_start - 0.9)
t_shtuku, t_redag, t_tekst = S(u"штуку,", 35.29), S(u"редагувати", 36.6), S(u"текст,", 37.73)
t_zminy, t_kom, t_sprav = S(u"зміни,", 38.95), S(u"коментувати", 39.41), S(u"зі справжнім", 41.27)
C.append(u"""
        <div id="stage">
          <div id="win">
            <div class="da-top"><span class="da-b">%(claude)s<span>Дизайн-артефакт</span></span>
              <span class="da-tools"><span id="toT" class="da-t">T</span><span id="toC" class="da-t"><i id="swB"></i></span><span id="toM" class="da-t">%(bub)s</span></span></div>
            <div class="da-strip">
              <div class="da-th on"><i></i></div><div class="da-th"><i></i></div><div class="da-th"><i></i></div><div class="da-th"><i></i></div>
            </div>
            <div id="slide">
              <div id="ttl"><span id="tA">Заголовок</span><span id="tB1">Каруселі, які можна</span><span id="tB2">редагувати</span></div>
              <div class="da-l"></div><div class="da-l s"></div><div class="da-l"></div>
              <div id="sel"></div>
            </div>
            <div id="pal"><i style="background:#FFFFFF"></i><i style="background:#F3E4E4"></i><i id="pk" style="background:#7A1424"></i><i style="background:#241919"></i></div>
            <div id="pin"><b>Р</b></div>
            <div id="cm"><b>Р</b><span>Тут шрифт крупніше</span></div>
          </div>
        </div>""" % {"claude": mark("claude", 22),
                     "bub": u'<svg width="20" height="20" viewBox="0 0 24 24"><path d="M4 4h16v12H8l-4 4z" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round"/></svg>'})
EXTRA += u"""
    #cover { background: radial-gradient(120% 80% at 50% 35%, #FFFFFF 0%, #F6EFEF 70%, #F1E7E7 100%); }
    #stage { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; perspective: 2200px; }
    #win { position: absolute; left: 0; top: 0; width: 800px; height: 540px; background: #F4F2EE;
           border-radius: 16px; font-family: "Google Sans", sans-serif; color: #1F1E1D; overflow: hidden;
           box-shadow: 0 2px 6px rgba(36,25,25,.10), 0 30px 80px rgba(36,25,25,.22);
           transform-origin: 0 0; will-change: transform; }
    .da-top { position: absolute; left: 0; top: 0; width: 800px; height: 52px; background: #FAF9F5;
              border-bottom: 1px solid #E6E3DA; display: flex; align-items: center; justify-content: space-between; padding: 0 18px; }
    .da-b { display: flex; align-items: center; gap: 9px; font-size: 15px; font-weight: 500; }
    .da-b .mark { color: #D97757; }
    .da-tools { display: flex; gap: 8px; }
    .da-t { width: 34px; height: 34px; border-radius: 9px; background: #EFEDE6; display: flex; align-items: center;
            justify-content: center; font-size: 18px; font-weight: 700; color: #1F1E1D; }
    .da-t i { width: 18px; height: 18px; border-radius: 50%; background: #F3E4E4; border: 1.5px solid #CFC6C6; }
    .da-strip { position: absolute; left: 0; top: 52px; width: 120px; height: 488px; padding: 16px 18px;
                border-right: 1px solid #E6E3DA; background: #FAF9F5; }
    .da-th { width: 84px; height: 105px; border-radius: 8px; background: #fff; border: 1.5px solid #E6E3DA;
             margin-bottom: 12px; padding: 12px 10px; }
    .da-th i { display: block; height: 8px; width: 80%; border-radius: 4px; background: #7A1424; }
    .da-th.on { border: 2px solid #D97757; }
    #slide { position: absolute; left: 290px; top: 78px; width: 352px; height: 440px; border-radius: 6px;
             background: #FFFFFF; box-shadow: 0 2px 10px rgba(31,30,29,.12); padding: 40px 32px; }
    #ttl { position: relative; font-size: 30px; font-weight: 700; line-height: 1.15; letter-spacing: -0.01em;
           color: #7A1424; min-height: 70px; }
    #tA { display: inline; }
    #tB1, #tB2 { display: block; width: max-content; white-space: nowrap; clip-path: inset(0 100% 0 0); }
    #sel { position: absolute; left: 24px; top: 32px; width: 304px; height: 92px; border: 2px solid #2C6BED;
           border-radius: 3px; opacity: 0; }
    .da-l { height: 10px; border-radius: 5px; background: #E9DCDC; margin-top: 18px; width: 92%; }
    .da-l.s { width: 68%; }
    #pal { position: absolute; left: 500px; top: 60px; display: flex; gap: 8px; padding: 10px; background: #fff;
           border-radius: 12px; box-shadow: 0 6px 20px rgba(31,30,29,.18); opacity: 0; visibility: hidden; }
    #pal i { width: 28px; height: 28px; border-radius: 50%; border: 1.5px solid #DDD; display: block; }
    #pin { position: absolute; left: 606px; top: 300px; width: 34px; height: 34px; border-radius: 50% 50% 50% 4px;
           background: #D97757; color: #fff; font-size: 16px; font-weight: 700; display: flex; align-items: center;
           justify-content: center; opacity: 0; visibility: hidden; }
    #cm { position: absolute; left: 600px; top: 340px; display: flex; align-items: center; gap: 10px;
          background: #fff; border-radius: 12px; padding: 10px 14px; font-size: 15px;
          box-shadow: 0 6px 20px rgba(31,30,29,.18); opacity: 0; visibility: hidden; white-space: nowrap; }
    #cm b { width: 26px; height: 26px; border-radius: 50%; background: #D97757; color: #fff; font-size: 13px;
            display: flex; align-items: center; justify-content: center; }
"""


def cam(px, py, sc, cx=540, cy=760):
    return (round(cx - 400 - sc * (px - 400), 1), round(cy - 270 - sc * (py - 270), 1))


WIDE = (1.25,) + cam(400, 270, 1.25)
TTL = (2.3,) + cam(470, 150, 2.3)        # the slide title
PALZ = (1.9,) + cam(520, 160, 1.9)        # colour tool + palette over the slide
CMZ = (1.9,) + cam(560, 320, 1.9)         # the comment
js(u"""
  gsap.set("#win", {transformOrigin: "400px 270px"});
  gsap.set("#win", {x: %(wx)s, y: %(wy)s + 220, scale: %(ws)s * .86, rotationX: 24, rotationY: -20, rotationZ: 5});
  tl.to("#win", {x: %(wx)s, y: %(wy)s, scale: %(ws)s, rotationX: 9, rotationY: -12, rotationZ: 2, duration: 1.2, ease: "power3.out"}, %(f0)s + .1);
  tl.to("#win", {rotationX: 6, rotationY: -7, rotationZ: 1, duration: 1.0, ease: "sine.inOut"}, %(f0)s + 1.3);
  tl.to("#win", {x: %(tx)s, y: %(ty)s, scale: %(ts)s, rotationX: 3, rotationY: 6, rotationZ: 0, duration: 1.0, ease: "power3.inOut"}, %(redag)s - .6);
  tl.to("#toT", {backgroundColor: "#D97757", color: "#fff", duration: .15}, %(redag)s - .1);
  tl.to("#sel", {opacity: 1, duration: .15}, %(redag)s);
  tl.to("#tA", {backgroundColor: "rgba(44,107,237,.25)", duration: .15}, %(redag)s + .15);
  tl.set("#tA", {display: "none"}, %(tekst)s - .35);
  tl.to("#tB1", {clipPath: "inset(0 0%% 0 0)", duration: .6, ease: "steps(19)"}, %(tekst)s - .3);
  tl.to("#tB2", {clipPath: "inset(0 0%% 0 0)", duration: .35, ease: "steps(10)"}, %(tekst)s + .3);
  tl.to("#toT", {backgroundColor: "#EFEDE6", color: "#1F1E1D", duration: .15}, %(zminy)s - .5);
  tl.to("#win", {x: %(px)s, y: %(py)s, scale: %(ps)s, rotationX: -2, rotationY: -6, duration: .8, ease: "power3.inOut"}, %(zminy)s - .7);
  tl.to("#toC", {backgroundColor: "#D97757", duration: .15}, %(zminy)s - .3);
  tl.fromTo("#pal", {autoAlpha: 0, y: -8}, X({autoAlpha: 1, y: 0, duration: .25, ease: "power2.out"}), %(zminy)s - .25);
  tl.to("#pk", {scale: 1.25, duration: .12, yoyo: true, repeat: 1}, %(zminy)s);
  tl.to("#slide", {backgroundColor: "#F3E4E4", duration: .3}, %(zminy)s + .05);
  tl.to("#swB", {backgroundColor: "#7A1424", duration: .2}, %(zminy)s + .05);
  tl.to("#pal", {autoAlpha: 0, duration: .2}, %(kom)s - .3);
  tl.to("#sel", {opacity: 0, duration: .15}, %(kom)s - .3);
  tl.to("#toC", {backgroundColor: "#EFEDE6", duration: .15}, %(kom)s - .3);
  tl.to("#win", {x: %(cx)s, y: %(cy)s, scale: %(cs)s, rotationX: 3, rotationY: 5, duration: .8, ease: "power3.inOut"}, %(kom)s - .45);
  tl.to("#toM", {backgroundColor: "#D97757", color: "#fff", duration: .15}, %(kom)s - .1);
  tl.fromTo("#pin", {autoAlpha: 0, scale: .4}, X({autoAlpha: 1, scale: 1, duration: .35, ease: POP}), %(kom)s);
  tl.fromTo("#cm", {autoAlpha: 0, y: 10}, X({autoAlpha: 1, y: 0, duration: .3, ease: "power2.out"}), %(kom)s + .3);
  tl.to("#toM", {backgroundColor: "#EFEDE6", color: "#1F1E1D", duration: .15}, %(sprav)s - .6);
  tl.to("#win", {x: %(wx)s, y: %(wy)s, scale: %(ws)s, rotationX: 10, rotationY: 14, rotationZ: -2, duration: 1.0, ease: "power3.inOut"}, %(sprav)s - .6);
  full(%(f0)s, %(f1)s);
""" % {"wx": WIDE[1], "wy": WIDE[2], "ws": WIDE[0], "tx": TTL[1], "ty": TTL[2], "ts": TTL[0],
       "px": PALZ[1], "py": PALZ[2], "ps": PALZ[0], "cx": CMZ[1], "cy": CMZ[2], "cs": CMZ[0],
       "f0": "%.3f" % f0, "f1": "%.3f" % f1, "redag": "%.3f" % t_redag, "tekst": "%.3f" % t_tekst,
       "zminy": "%.3f" % t_zminy, "kom": "%.3f" % t_kom, "sprav": "%.3f" % t_sprav})
g.sfx("whoosh-short", f0); g.sfx("whoosh-short", t_redag - 0.6); g.sfx("typing", t_tekst - 0.3)
g.sfx("click", t_zminy); g.sfx("pop", t_kom); g.sfx("whoosh-short", t_sprav - 0.6); g.sfx("whoosh-short", f1)

# 8 · CTA — «Підпишись» pill in the subtitle band ---------------------------------------
t_pidp = S(u"підпишись.", 43.70)
F.append(u'''        <div id="ctp" class="pill hid" style="left:0; right:0; margin:auto; width:max-content; top:1404px;
             font-size:46px; padding:28px 56px">Підпишись</div>''')
js(u'  pop("#ctp", %.3f);' % (t_pidp - 0.1))
g.sfx("pop", t_pidp - 0.1)
BLACKOUT.append((t_pidp - 0.05, DUR))

# ---------------------------------------------------------------- half screens + their mattes
for i, (a, b) in enumerate(HALF):
    g.matte("half%d" % (i + 1), round(a - 0.1, 3), round(b - a + 1.2, 3))
    js("  half(%.3f, %.3f);" % (a, b))
    PLACE.append((a + 0.4, b + 0.2, "bottom", 850))


def main():
    chunks = g.chunks(CAPS, place=PLACE)
    doc = g.document(title=u"Reel 92 — каруселі, які можна редагувати", plate="assets/base.mp4",
                     behind="\n".join(B), panel="\n".join(P), front="\n".join(F), cover="\n".join(C),
                     js="\n".join(J), chunks=chunks, blackout=BLACKOUT, extra_css=EXTRA)
    g.write(HERE, doc)
    print("index.html  %d caption chunks, %d sfx cues, %d mattes, %d memes" % (len(chunks), len(g.cues), len(g.mattes), len(g.memes)))


main()
